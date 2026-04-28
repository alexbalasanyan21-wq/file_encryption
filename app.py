"""
File Encryption / Decryption — Flask version

Same XOR cipher (key = 129) as the original. Files are processed
on the server but nothing is stored permanently — the encrypted/
decrypted bytes are streamed straight back to the browser.

Run locally:
    pip install -r requirements.txt
    python app.py

Then open http://localhost:5000
"""

import io
import os

from flask import Flask, render_template, request, send_file, abort

app = Flask(__name__)

KEY = 129
MAX_UPLOAD_BYTES = 25 * 1024 * 1024  # 25 MB safety limit

app.config["MAX_CONTENT_LENGTH"] = MAX_UPLOAD_BYTES


def xor_process(data: bytes, key: int) -> bytes:
    """XOR every byte of `data` with `key`."""
    return bytes(b ^ key for b in data)


def _process_request(default_output_name: str):
    """Read uploaded file, XOR it, return as a downloadable file."""
    if "file" not in request.files:
        abort(400, "No file part in the request.")

    file = request.files["file"]
    if not file or file.filename == "":
        abort(400, "No file selected.")

    data = file.read()
    if not data:
        abort(400, "Uploaded file is empty.")

    processed = xor_process(data, KEY)

    # Name the download after the original file when we can
    base, _ext = os.path.splitext(file.filename)
    if default_output_name.endswith(".bin"):
        out_name = f"{base or 'file'}.bin"
    else:
        out_name = f"{base or 'file'}.dec"

    return send_file(
        io.BytesIO(processed),
        as_attachment=True,
        download_name=out_name,
        mimetype="application/octet-stream",
    )


@app.route("/")
def index():
    return render_template("index.html", key=KEY)


@app.route("/encrypt", methods=["POST"])
def encrypt():
    return _process_request("encrypted.bin")


@app.route("/decrypt", methods=["POST"])
def decrypt():
    return _process_request("decrypted.txt")


@app.errorhandler(413)
def too_large(_e):
    return (
        f"File too large. Max allowed is {MAX_UPLOAD_BYTES // (1024 * 1024)} MB.",
        413,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    # debug=False is safer; flip to True locally if you want auto-reload.
    app.run(host="0.0.0.0", port=port, debug=False)
