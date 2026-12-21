# Third-party notices

This page uses open-source code and free data sources. Nothing here needs a
licence fee or an API key for the use shown here. Each source has its own terms.

## Code in this folder

| Part | Project | Licence | What it does |
| --- | --- | --- | --- |
| `ocr/` | [Tesseract.js](https://github.com/naptha/tesseract.js) 5.1.1 | Apache-2.0 | Reads text from label photos on your device. |
| `ocr/tesseract-core*` | [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) (WebAssembly build) | Apache-2.0 | The text engine that Tesseract.js runs. |
| `ocr/eng.traineddata.gz` | [tessdata](https://github.com/tesseract-ocr/tessdata_fast) | Apache-2.0 | English language data. |
| `barcode/zxing-wasm.js`, `barcode/zxing_reader.wasm` | [zxing-wasm](https://github.com/Sec-ant/zxing-wasm) 3.1.9, a WebAssembly build of [ZXing-C++](https://github.com/zxing-cpp/zxing-cpp) | MIT (zxing-wasm) and Apache-2.0 (ZXing-C++) | Reads UPC, EAN, Code 128, Code 39, ITF, QR, DataMatrix and PDF417 barcodes on your device. |

Apache-2.0 lets you use, change and sell this software, including in a closed
product. You must keep the copyright and licence notice. The notices are in
`barcode/LICENSE-zxing-wasm.txt` (MIT, zxing-wasm) and
`barcode/LICENSE-zxing-cpp.txt` (Apache-2.0, ZXing-C++).

## Product data (looked up only when you ask for it)

| Source | What it covers | Terms |
| --- | --- | --- |
| [NIH DSLD](https://dsld.od.nih.gov/) — Dietary Supplement Label Database | Supplement labels: brand, name, UPC, serving size, ingredient amounts, other ingredients, maker | CC0 1.0 (public domain). No key needed for normal use; NIH asks you to cite the DSLD and offers an API key for heavy use. |
| [openFDA NDC directory](https://open.fda.gov/apis/drug/ndc/) | US drug listings: brand and generic name, active ingredients and strengths, labeler, package NDCs | US Government work, public domain. No key needed. openFDA asks that you do not rely on it for medical decisions. |
| [openFDA drug labels](https://open.fda.gov/apis/drug/label/) | Drug boxes: finds a drug by the shop barcode (GTIN/UPC) on the box, and by the drug name typed on the Scan page. Returns brand and generic name, maker, active and inactive ingredients, purpose and directions. Only the barcode digits or the typed name are sent. | US Government work, public domain. No key needed. openFDA asks that you do not rely on it for medical decisions. |
| [Open Food Facts](https://world.openfoodfacts.org/) | Packaged food and some supplements: name, brand, ingredient list, serving size | Data under the ODbL 1.0. Credit is required; the database is share-alike. Do not build and publish a derived database without checking the ODbL terms. Rate limit: 15 product reads per minute per IP address. |
| [UPCitemdb](https://www.upcitemdb.com/) | General shop barcodes, including many products that the other sources do not list: product name, brand and description | Free trial API, no key: 100 lookups per day per IP address, 6 lookups per minute, 1 request per 10 seconds. High-volume or commercial use needs a paid plan and key from UPCitemdb. The data belongs to UPCitemdb; use follows its terms of service. Check them before commercial use. |

All of them show a warning to check every field. Data in them can be missing, old
or wrong. The page never writes to them.

Open Food Facts asks each client to send a custom `User-Agent` header. A page
opened in a browser cannot set that header. Keep lookups occasional, as the
page does (one lookup per scan). For bulk or server-side use, ask each source
for its own access method and key first.

## What this means for you

- You can host, change and sell this page. Keep the notices.
- You do not need a commercial licence for barcode reading or text reading.
- The data sources are free to use. Credit them where the page shows results, and check each source's terms for commercial use.
- The page is not a medical device and gives no medical advice. Keep the
  disclaimer text if you publish it.
