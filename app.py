import io
import os
from flask import Flask, render_template, request, send_file, abort

app = Flask(__name__)

# Քո գաղտնի բանալին
KEY = 129

def xor_process(data, key):
    """Ֆունկցիա, որը XOR է անում ամեն մի բայթը"""
    return bytearray(b ^ key for b in data)

@app.route('/')
def index():
    return render_template('index.html', key=KEY)

@app.route('/encrypt', methods=['POST'])
def encrypt():
    if 'file' not in request.files:
        return "Ֆայլ չկա", 400
    file = request.files['file']
    if file.filename == '':
        return "Ֆայլ չի ընտրվել", 400
    
    data = file.read()
    processed = xor_process(data, KEY)
    
    # Ուղարկում ենք գաղտնագրված ֆայլը (ավելացնելով .bin վերջավորություն կամ նախդիր)
    return send_file(
        io.BytesIO(processed),
        as_attachment=True,
        download_name=f"encrypted_{file.filename}",
        mimetype='application/octet-stream'
    )

@app.route('/decrypt', methods=['POST'])
def decrypt():
    if 'file' not in request.files:
        return "Ֆայլ չկա", 400
    file = request.files['file']
    if file.filename == '':
        return "Ֆայլ չի ընտրվել", 400
    
    data = file.read()
    processed = xor_process(data, KEY)
    
    # Վերծանելիս ֆայլը հետ է ստանում իր սկզբնական բայթերը
    return send_file(
        io.BytesIO(processed),
        as_attachment=True,
        download_name=f"decrypted_{file.filename}",
        mimetype='application/octet-stream'
    )

if __name__ == "__main__":
    # Render-ի համար պարտադիր է այս հատվածը
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
