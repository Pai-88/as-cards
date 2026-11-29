"""Download the embedding model the app uses (Xenova/all-MiniLM-L6-v2, quantized ONNX) into ml/model/ and check it.

The app loads the same files in the browser through transformers.js, so training features and phone features come
from byte-identical weights. Run: python3 ml/get_model.py
"""
import hashlib
import os
import urllib.request

BASE = "https://huggingface.co/Xenova/all-MiniLM-L6-v2/resolve/main/"
FILES = {   # path in the repo -> sha256 of the file the app was built and evaluated with
    "onnx/model_quantized.onnx": "afdb6f1a0e45b715d0bb9b11772f032c399babd23bfc31fed1c170afc848bdb1",
    "tokenizer.json": "da0e79933b9ed51798a3ae27893d3c5fa4a201126cef75586296df9b4d2c62a0",
    "config.json": "7135149f7cffa1a573466c6e4d8423ed73b62fd2332c575bf738a0d033f70df7",
}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main():
    os.makedirs(OUT, exist_ok=True)
    for src, want in FILES.items():
        dst = os.path.join(OUT, os.path.basename(src))
        if not (os.path.exists(dst) and sha256(dst) == want):
            print("downloading", src)
            urllib.request.urlretrieve(BASE + src, dst)
        got = sha256(dst)
        if got != want:
            raise SystemExit(f"{src}: sha256 {got[:16]}... does not match the evaluated model {want[:16]}...; "
                             "the upstream file changed, so features would no longer match the shipped marker")
        print("ok", os.path.basename(src), want[:16])


if __name__ == "__main__":
    main()
