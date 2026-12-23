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
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "pdf"
MANIFEST = PDF / "build.json"


def volumes():
    # Keep gaps and accidentally deleted sources visible to the build.
    numbers = {6}
    for directory, extension in ((ROOT / "src", "tex"), (PDF, "pdf")):
        for file in directory.glob("vol*." + extension):
            match = re.fullmatch(r"vol([1-9][0-9]*)", file.stem)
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


VOLUMES = volumes()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def inputs(vol):
    return {"tex": digest(ROOT / "src" / (vol + ".tex")),
            "pdf": digest(PDF / (vol + ".pdf")), "builder": digest(Path(__file__))}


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
        for product in products:
            product.replace(PDF / product.name)
        data = {vol: inputs(vol) for vol in VOLUMES}
        state = scratch / "build.json"
        state.write_text(json.dumps(data, indent=2) + "\n")
        state.replace(MANIFEST)


if __name__ == "__main__":
    main()
