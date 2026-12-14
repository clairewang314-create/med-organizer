# Third-party notices

This page uses open-source code and open data. Nothing here is copied from a
private or paid source, and none of it needs a licence fee or an API key.

## Code in this folder

| Part | Project | Licence | What it does |
| --- | --- | --- | --- |
| `ocr/` | [Tesseract.js](https://github.com/naptha/tesseract.js) 5.1.1 | Apache-2.0 | Reads text from label photos on your device. |
| `ocr/tesseract-core*` | [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) (WebAssembly build) | Apache-2.0 | The text engine that Tesseract.js runs. |
| `ocr/eng.traineddata.gz` | [tessdata](https://github.com/tesseract-ocr/tessdata_fast) | Apache-2.0 | English language data. |
| `barcode/zxing.min.js` | [ZXing](https://github.com/zxing-js/library) (`@zxing/library` 0.23.0) | Apache-2.0 | Reads UPC, EAN, Code 128, Code 39, ITF, QR, DataMatrix and PDF417 barcodes. |

Apache-2.0 lets you use, change and sell this software, including in a closed
product. You must keep the copyright and licence notice. The ZXing notice is in
`barcode/LICENSE-zxing.txt`.

## Product data (looked up only when you ask for it)

| Source | What it covers | Terms |
| --- | --- | --- |
| [NIH DSLD](https://dsld.od.nih.gov/) — Dietary Supplement Label Database | Supplement labels: brand, name, UPC, serving size, ingredient amounts, other ingredients, maker | CC0 1.0 (public domain). No key needed for normal use; NIH asks you to cite the DSLD and offers an API key for heavy use. |
| [openFDA NDC directory](https://open.fda.gov/apis/drug/ndc/) | US drug listings: brand and generic name, active ingredients and strengths, labeler, package NDCs | US Government work, public domain. No key needed. openFDA asks that you do not rely on it for medical decisions. |
| [openFDA drug labels](https://open.fda.gov/apis/drug/label/) | Drug boxes: finds a drug by the shop barcode (GTIN/UPC) on the box, and by the drug name typed on the Scan page. Returns brand and generic name, maker, active and inactive ingredients, purpose and directions. Only the barcode digits or the typed name are sent. | US Government work, public domain. No key needed. openFDA asks that you do not rely on it for medical decisions. |
| [Open Food Facts](https://world.openfoodfacts.org/) | Packaged food and some supplements: name, brand, ingredient list, serving size | Data under the ODbL 1.0. Credit is required; the database is share-alike. Do not build and publish a derived database without checking the ODbL terms. Rate limit: 15 product reads per minute per IP address. |

All of them show a warning to check every field. Data in them can be missing, old
or wrong. The page never writes to them.

Open Food Facts asks each client to send a custom `User-Agent` header. A page
opened in a browser cannot set that header. Keep lookups occasional, as the
page does (one lookup per scan). For bulk or server-side use, ask each source
for its own access method and key first.

## What this means for you

- You can host, change and sell this page. Keep the notices.
- You do not need a commercial licence for barcode reading or text reading.
- The data sources are free and public. Credit them where the page shows results.
- The page is not a medical device and gives no medical advice. Keep the
  disclaimer text if you publish it.
