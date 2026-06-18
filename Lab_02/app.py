from flask import Flask, render_template, request
from cipher.caesar import CaesarCipher
from cipher.vigenere import VigenereCipher
from cipher.railfence import RailFenceCipher
from cipher.playfair import PlayFairCipher
from cipher.transposition import TranspositionCipher

app = Flask(__name__)

# Khởi tạo các class thuật toán
caesar_cipher = CaesarCipher()
vigenere_cipher = VigenereCipher()
railfence_cipher = RailFenceCipher()
playfair_cipher = PlayFairCipher()
transposition_cipher = TranspositionCipher()

# Hàm cấu hình giao diện động
def get_cipher_config(cipher_type):
    configs = {
        "caesar": {"title": "Caesar Cipher", "cipher_type": "caesar", "key_type": "number"},
        "vigenere": {"title": "Vigenère Cipher", "cipher_type": "vigenere", "key_type": "text"},
        "railfence": {"title": "Rail Fence Cipher", "cipher_type": "railfence", "key_type": "number"},
        "playfair": {"title": "Playfair Cipher", "cipher_type": "playfair", "key_type": "text"},
        "transposition": {"title": "Transposition Cipher", "cipher_type": "transposition", "key_type": "number"},
    }
    return configs.get(cipher_type)

@app.route("/")
def home():
    return render_template('index.html')

@app.route("/<cipher_type>")
def cipher_page(cipher_type):
    config = get_cipher_config(cipher_type)
    if not config:
        return "Không tìm thấy thuật toán", 404
    return render_template('cipher.html', **config)

@app.route("/encrypt/<cipher_type>", methods=['POST'])
def encrypt_route(cipher_type):
    text = request.form['inputPlainText']
    raw_key = request.form['inputKeyPlain']
    config = get_cipher_config(cipher_type)
    
    output = ""
    if cipher_type == "caesar":
        output = caesar_cipher.encrypt_text(text, int(raw_key))
    elif cipher_type == "vigenere":
        output = vigenere_cipher.vigenere_encrypt(text, raw_key)
    elif cipher_type == "railfence":
        output = railfence_cipher.rail_fence_encrypt(text, int(raw_key))
    elif cipher_type == "playfair":
        matrix = playfair_cipher.create_playfair_matrix(raw_key)
        output = playfair_cipher.playfair_encrypt(text, matrix)
    elif cipher_type == "transposition":
        output = transposition_cipher.encrypt(text, int(raw_key))
        
    result = {"text": text, "key": raw_key, "output": output}
    return render_template('cipher.html', result=result, **config)

@app.route("/decrypt/<cipher_type>", methods=['POST'])
def decrypt_route(cipher_type):
    text = request.form['inputCipherText']
    raw_key = request.form['inputKeyCipher']
    config = get_cipher_config(cipher_type)
    
    output = ""
    if cipher_type == "caesar":
        output = caesar_cipher.decrypt_text(text, int(raw_key))
    elif cipher_type == "vigenere":
        output = vigenere_cipher.vigenere_decrypt(text, raw_key)
    elif cipher_type == "railfence":
        output = railfence_cipher.rail_fence_decrypt(text, int(raw_key))
    elif cipher_type == "playfair":
        matrix = playfair_cipher.create_playfair_matrix(raw_key)
        output = playfair_cipher.playfair_decrypt(text, matrix)
    elif cipher_type == "transposition":
        output = transposition_cipher.decrypt(text, int(raw_key))
        
    result = {"text": text, "key": raw_key, "output": output}
    return render_template('cipher.html', result=result, **config)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)