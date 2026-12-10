#!/usr/bin/env python3
"""Local launcher for the Medication & Supplement Organizer.

Run:  python3 start.py     (Windows: py start.py)

What it does:
  1. First run only: downloads the OCR engine files (Tesseract.js, about 15-30 MB)
     into an "ocr" folder next to this script. Only open-source code and English
     language data are downloaded from registry.npmjs.org. No personal data is sent.
  2. Starts a small web server that listens ONLY on your own computer
     (127.0.0.1) and opens the page in your browser.
Press Ctrl+C in this window to stop it. Your inventory is never saved.
"""
import http.server, io, json, os, socketserver, sys, tarfile, urllib.request, webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
OCR = os.path.join(HERE, "ocr")
PAGE = "session-organizer.html"
PKGS = [("tesseract.js", "5.1.1"), ("tesseract.js-core", "5.1.1"), ("@tesseract.js-data/eng", "latest")]


def fetch(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return r.read()


def have():
    f = os.listdir(OCR) if os.path.isdir(OCR) else []
    return all(x in f for x in ("tesseract.min.js", "worker.min.js", "eng.traineddata.gz")) and any(
        x.startswith("tesseract-core") for x in f)


def save(name, data):
    os.makedirs(OCR, exist_ok=True)
    with open(os.path.join(OCR, name), "wb") as fh:
        fh.write(data)


def setup(get=fetch):
    for name, ver in PKGS:
        print(f"Downloading {name} ...")
        meta = json.loads(get(f"https://registry.npmjs.org/{name.replace('/', '%2F')}/{ver}"))
        tar = tarfile.open(fileobj=io.BytesIO(get(meta["dist"]["tarball"])), mode="r:gz")
        data_pick = None
        for m in tar.getmembers():
            if not m.isfile():
                continue
            base = os.path.basename(m.name)
            if name == "tesseract.js" and m.name.endswith(("dist/tesseract.min.js", "dist/worker.min.js")):
                save(base, tar.extractfile(m).read())
            elif name == "tesseract.js-core" and base.startswith("tesseract-core"):
                save(base, tar.extractfile(m).read())
            elif name.endswith("/eng") and base == "eng.traineddata.gz":
                if data_pick is None or "/4.0.0/" in m.name:
                    data_pick = m
        if data_pick:
            save("eng.traineddata.gz", tar.extractfile(data_pick).read())
    if not have():
        raise RuntimeError("Some OCR files were not found in the downloaded packages.")


class Quiet(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=HERE, **k)

    def log_message(self, *a):
        pass


def serve():
    for port in range(8000, 8020):
        try:
            srv = socketserver.TCPServer(("127.0.0.1", port), Quiet)
            break
        except OSError:
            continue
    else:
        sys.exit("Could not find a free port between 8000 and 8019.")
    url = f"http://localhost:{port}/{PAGE}"
    print(f"\nOpen this address if the browser does not open by itself:\n  {url}\nPress Ctrl+C to stop.")
    webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    if not os.path.exists(os.path.join(HERE, PAGE)):
        sys.exit(f"Put {PAGE} in the same folder as start.py, then run this again.")
    if not have():
        try:
            setup()
        except Exception as e:
            print("\nCould not download the OCR files:", e)
            print("Check your internet connection and try again. On macOS with python.org Python, run")
            print("'Install Certificates.command' once if you see a certificate error.")
            print("You can still use the page without OCR.\n")
    else:
        print("OCR files already present.")
    if "--setup-only" in sys.argv:
        print("\nTo put OCR on your own website, upload session-organizer.html and the whole 'ocr' folder")
        print("together, in the same folder, to any HTTPS static host. Visitors then need no setup.")
        sys.exit(0 if have() else 1)
    serve()
