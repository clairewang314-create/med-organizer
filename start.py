#!/usr/bin/env python3
"""Local launcher for the Medication & Supplement Organizer.

Run:  python3 start.py     (Windows: py start.py)

What it does:
  1. First run only: downloads two open-source helper libraries
     into this folder, next to the page.
       ocr/      Tesseract.js text reader and English language data (Apache-2.0)
       barcode/  ZXing barcode reader (Apache-2.0)
     Only open-source code and language data are downloaded from
     registry.npmjs.org. No personal data is sent.
  2. Starts a small web server that listens ONLY on your own computer
     (127.0.0.1) and opens the page in your browser.
Press Ctrl+C in this window to stop it. Your inventory is never saved.
"""
import http.server, io, json, os, socketserver, subprocess, sys, tarfile, urllib.request, webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
OCR = os.path.join(HERE, "ocr")
BAR = os.path.join(HERE, "barcode")
PAGES = ("index.html", "session-organizer.html")
OCR_PKGS = [
    ("tesseract.js", "5.1.1"),
    ("tesseract.js-core", "5.1.1"),
    ("@tesseract.js-data/eng", "latest"),
]
ZX_PKG = ("@zxing/library", "0.23.0")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "med-organizer-setup"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def page():
    for name in PAGES:
        if os.path.exists(os.path.join(HERE, name)):
            return name
    return None


def have_ocr():
    f = os.listdir(OCR) if os.path.isdir(OCR) else []
    # eng.model.txt only exists once the better language data has been chosen, so folders
    # downloaded by an older version of this script are refreshed once on the next run.
    return all(x in f for x in ("tesseract.min.js", "worker.min.js", "eng.traineddata.gz", "eng.model.txt")) and any(
        x.startswith("tesseract-core") for x in f)


def have_zx():
    p = os.path.join(BAR, "zxing.min.js")
    return os.path.isfile(p) and os.path.getsize(p) > 100000


def save(folder, name, data):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name), "wb") as fh:
        fh.write(data)


def tarball(name, ver, get=fetch):
    key = name.replace("/", "%2F")
    meta = json.loads(get(f"https://registry.npmjs.org/{key}/{ver}"))
    return tarfile.open(fileobj=io.BytesIO(get(meta["dist"]["tarball"])), mode="r:gz")


def setup_ocr(get=fetch):
    for name, ver in OCR_PKGS:
        print(f"Downloading {name} ...")
        tar = tarball(name, ver, get)
        data_pick, data_rank = None, -1
        for m in tar.getmembers():
            if not m.isfile():
                continue
            base = os.path.basename(m.name)
            if name == "tesseract.js" and m.name.endswith(("dist/tesseract.min.js", "dist/worker.min.js")):
                save(OCR, base, tar.extractfile(m).read())
            elif name == "tesseract.js-core" and base.startswith("tesseract-core"):
                save(OCR, base, tar.extractfile(m).read())
            elif name.endswith("/eng") and base == "eng.traineddata.gz":
                # Prefer the more accurate "best" model (the one Tesseract.js itself uses by default),
                # then the standard 4.0.0 model, then anything else in the package.
                rank = 2 if "/4.0.0_best_int/" in m.name else 1 if "/4.0.0/" in m.name else 0
                if data_pick is None or rank > data_rank:
                    data_pick, data_rank = m, rank
        if data_pick:
            save(OCR, "eng.traineddata.gz", tar.extractfile(data_pick).read())
            save(OCR, "eng.model.txt", data_pick.name.encode())
    if not have_ocr():
        raise RuntimeError("Some text reader files were not found in the downloaded packages.")


def setup_barcode(get=fetch):
    print(f"Downloading {ZX_PKG[0]} ...")
    tar = tarball(ZX_PKG[0], ZX_PKG[1], get)
    for m in tar.getmembers():
        if not m.isfile():
            continue
        if m.name.endswith("umd/index.min.js"):
            save(BAR, "zxing.min.js", tar.extractfile(m).read())
        elif m.name.endswith("/LICENSE"):
            save(BAR, "LICENSE-zxing.txt", tar.extractfile(m).read())
    if not have_zx():
        raise RuntimeError("The barcode reader file was not found in the downloaded package.")


class Quiet(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=HERE, **k)

    def log_message(self, *a):
        pass


def serve(pg):
    for port in range(8000, 8020):
        try:
            srv = socketserver.TCPServer(("127.0.0.1", port), Quiet)
            break
        except OSError:
            continue
    else:
        sys.exit("Could not find a free port between 8000 and 8019.")
    url = f"http://localhost:{port}/{pg}"
    print(f"\nOpen this address if the browser does not open by itself:\n  {url}\nPress Ctrl+C to stop.")
    webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


def run_tests(argv):
    """python start.py --test   -> offline pytest suite;  python start.py --probe -> live NIH DSLD response probe (needs internet)."""
    here = os.path.dirname(os.path.abspath(__file__)); t = os.path.join(here, "tests")
    if "--probe" in argv:
        sys.exit(subprocess.call([sys.executable, os.path.join(t, "live_dsld_probe.py")] + [a for a in argv if a not in ("--probe",)][1:]))
    sys.exit(subprocess.call([sys.executable, "-m", "pytest", t, "-q"], cwd=here))


def main():
    if "--test" in sys.argv or "--probe" in sys.argv:
        run_tests(sys.argv)
    pg = page()
    if not pg:
        sys.exit("Put index.html in the same folder as start.py, then run this again.")
    if not have_ocr():
        try:
            setup_ocr()
        except Exception as e:
            print("\nCould not download the text reader files:", e)
            print("Check your internet connection and try again. On macOS with python.org Python, run")
            print("'Install Certificates.command' once if you see a certificate error.")
            print("You can still use the page by typing label text and using the barcode field.\n")
    else:
        print("Text reader files already present.")
    if not have_zx():
        try:
            setup_barcode()
        except Exception as e:
            print("\nCould not download the barcode reader:", e)
            print("The page falls back to its simpler built-in reader.\n")
    else:
        print("Barcode reader already present.")
    if "--setup-only" in sys.argv:
        print("\nTo publish, upload the whole folder to any HTTPS static host:")
        print(f"  {pg}, the 'ocr' folder and the 'barcode' folder.")
        print("Visitors then need no setup.")
        sys.exit(0 if have_ocr() and have_zx() else 1)
    serve(pg)


if __name__ == "__main__":
    main()
