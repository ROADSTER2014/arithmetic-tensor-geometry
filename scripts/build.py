"""Build the self-contained books. Run from any directory with Python 3.10+."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unicodedata
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "pdf"
MANIFEST = PDF / "build.json"
README = ROOT / "README.md"


def volumes():
    # Keep gaps and accidentally deleted sources visible to the build.
    numbers = {6}
    for directory, extension in ((ROOT / "src", "tex"), (PDF, "pdf")):
        for file in directory.glob("vol*." + extension):
            stem = file.stem.split("-", 1)[0] if extension == "pdf" else file.stem
            match = re.fullmatch(r"vol([1-9][0-9]*)", stem)
            if match:
                numbers.add(int(match[1]))
    if MANIFEST.exists():
        for name in json.loads(MANIFEST.read_text()):
            if re.fullmatch(r"vol[1-9][0-9]*", name):
                numbers.add(int(name[3:]))
    for i, number in enumerate(sorted(numbers), start=1):
        if i != number:
            raise SystemExit(f"Missing source: vol{i}")
    return tuple(f"vol{i}" for i in sorted(numbers))


def output_name(vol, source):
    # The TeX title also includes the volume number and edition, separated by
    # full-width spaces. Vol. 1 displays the series title instead of 本編.
    title = re.search(r"pdftitle=\{([^{}]+)\}", source)
    fields = title[1].split("　") if title else []
    if len(fields) < 3 or fields[-3] != f"第{vol[3:]}巻":
        raise SystemExit(f"{vol}: check the volume number and pdftitle")
    heading = fields[0] if vol == "vol1" else fields[-2]
    short = unicodedata.normalize("NFC", heading.removeprefix("算術テンソル幾何と"))
    if not short.strip() or re.search(r'[/\\:*?"<>|#%()\[\]\x00-\x1f]', short):
        raise SystemExit(f"{vol}: unsafe or empty PDF title")
    return f"{vol}-{short}.pdf"


def filenames():
    names = {}
    refs = {}
    for vol in VOLUMES:
        path = ROOT / "src" / (vol + ".tex")
        if not path.is_file():
            raise SystemExit("Missing source: " + vol)
        source = path.read_text(encoding="utf-8")
        names[vol] = output_name(vol, source)
        refs[vol] = re.findall(r"\\bookref\{([^{}]*)\}", source)
    for vol, links in refs.items():
        for link in links:
            if f"vol{link}.pdf" not in names.values():
                raise SystemExit(f"{vol}: unknown bookref: {link}")
    return names


VOLUMES = volumes()
NAMES = filenames()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def inputs(vol):
    return {"tex": digest(ROOT / "src" / (vol + ".tex")),
            "pdf": digest(PDF / NAMES[vol]), "filename": NAMES[vol],
            "builder": digest(Path(__file__))}


def pending():
    previous = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    for volume in VOLUMES:
        now = inputs(volume)
        if not now["tex"]:
            raise SystemExit("Missing source: " + volume)
        if not now["pdf"] or now != previous.get(volume):
            yield volume


def compile_book(volume, scratch):
    out = scratch / volume
    out.mkdir()
    src = ROOT / "src" / (volume + ".tex")
    shutil.copyfile(src, out / src.name)
    env = dict(os.environ, openin_any="p", openout_any="p")
    opts = ["xelatex", "-no-shell-escape", "-interaction=nonstopmode",
            "-halt-on-error", "-file-line-error", src.name]
    for n in range(1, 4):
        print(f"{volume} / XeLaTeX {n}/3", flush=True)
        run = subprocess.run(opts, cwd=out, env=env, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, timeout=300)
        if run.returncode:
            raise SystemExit(volume + " failed\n" + run.stdout.decode(errors="replace")[-2400:])
    log = (out / (volume + ".log")).read_text(errors="replace")
    problems = re.findall(r"^.*(?:Missing character:|undefined references|multiply defined|"
                          r"Rerun to get cross-references right|destination with the same identifier).*$", log, re.M)
    if problems:
        raise SystemExit(volume + "\n" + "\n".join(problems[:10]))
    result = out / (volume + ".pdf")
    info = subprocess.check_output(["pdfinfo", str(result)], env=dict(os.environ, LC_ALL="C"))
    pages = re.search(rb"^Pages:\s+(\d+)", info, re.M)
    if not pages or int(pages[1]) < 1:
        raise SystemExit(volume + ": invalid PDF")
    print(volume, int(pages[1]), "pages", flush=True)
    return result


def previous_paths(volumes):
    # Remove only a previously published PDF whose hash we still recognise.
    previous = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    for vol in volumes:
        record = previous.get(vol, {})
        name = record.get("filename", vol + ".pdf")
        if not re.fullmatch(vol + r"(?:-[^/\\]+)?\.pdf", name):
            raise SystemExit(f"{vol}: unexpected previous PDF name")
        old = PDF / name
        if name != NAMES[vol] and old.exists():
            if old.is_symlink() or digest(old) != record.get("pdf"):
                raise SystemExit(f"Refusing to remove modified PDF: {name}")
            yield old


def update_readme():
    # Keep the table and the reading guides in sync with the same publication.
    if not README.is_file():
        return
    text = README.read_text(encoding="utf-8")

    def link(match):
        name = NAMES[match[1]].replace(" ", "%20")
        return f"(pdf/{name})"

    revised = re.sub(r"\(pdf/(vol[1-9][0-9]*)(?:-[^)\n]+)?\.pdf\)", link, text)
    if revised != text:
        README.write_text(revised, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--all", action="store_true", help="rebuild all books")
    mode.add_argument("--list", action="store_true", help="print outdated volumes")
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    volumes = list(VOLUMES if args.all else pending())
    if args.list:
        print(" ".join(volumes))
        return
    if not volumes:
        print("All PDFs are current.")
        return
    PDF.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="books-", dir=ROOT) as work:
        scratch = Path(work)
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            products = list(pool.map(lambda v: compile_book(v, scratch), volumes))
        # A TeX failure in any volume leaves the published set untouched.
        obsolete = list(previous_paths(volumes))
        for product in products:
            product.replace(PDF / NAMES[product.stem])
        for path in obsolete:
            path.unlink()
        update_readme()
        data = {vol: inputs(vol) for vol in VOLUMES}
        state = scratch / "build.json"
        state.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        state.replace(MANIFEST)


if __name__ == "__main__":
    main()
