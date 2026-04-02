from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.serialization import load_pem_public_key

def verify_signature(file_path, sig_path, public_key_pem):
    try:
        with open(file_path, "rb") as f:
            data = f.read()

        with open(sig_path, "rb") as f:
            signature = f.read()

        public_key = load_pem_public_key(public_key_pem.encode())
        public_key.verify(
            signature,
            data,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False
