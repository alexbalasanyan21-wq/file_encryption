# File Encryption System (Flask)

A simple Python/Flask web app that encrypts and decrypts any file using a
XOR cipher with a fixed key (`129`). Same UI and behavior as the original
project — gradient background, glassmorphism card, Armenian labels.

## Run it locally

You need Python 3.9+ installed.

```bash
# 1. (Optional but recommended) create a virtual environment
python -m venv venv
source venv/bin/activate          # macOS / Linux
# venv\Scripts\activate           # Windows PowerShell

# 2. Install Flask
pip install -r requirements.txt

# 3. Start the server
python app.py
```

Then open <http://localhost:5000> in your browser.

By default it listens on port `5000`. To use a different port:

```bash
PORT=8080 python app.py
```

## Files

- `app.py` — the Flask server with `/`, `/encrypt`, `/decrypt` routes.
- `templates/index.html` — the page (gradient background + glass card).
- `requirements.txt` — Python dependencies.

## How the cipher works

Each byte of the uploaded file is XOR-ed with `KEY = 129`. Because XOR is
its own inverse, the same operation encrypts and decrypts. This is **not**
real cryptography — it's only useful for obfuscation or learning. Don't
use it for anything sensitive.

## Notes

- Files are processed **in memory** and streamed back as a download.
  Nothing is written to disk on the server.
- There's a 25 MB upload limit — change `MAX_UPLOAD_BYTES` in `app.py`
  if you need bigger files.
