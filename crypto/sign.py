from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.serialization import load_pem_private_key

def sign_document(file_path, private_key_pem):
    try:
        with open(file_path, "rb") as f:
            data = f.read()

        private_key = load_pem_private_key(private_key_pem.encode(), password=None)
        signature = private_key.sign(
            data,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )

        sig_path = file_path + ".sig"
        with open(sig_path, "wb") as f:
            f.write(signature)

        return True
    except Exception as e:
        print(f"Error: {e}")
        return False
