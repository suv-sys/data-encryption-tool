
import os
import json
import base64

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes


def encrypt_file(input_path, output_path, public_key):
    """Encrypt a file using AES and protect the AES key using RSA."""

    # Read original file
    with open(input_path, "rb") as file:
        file_data = file.read()

    # Generate AES-256 key and nonce
    aes_key = AESGCM.generate_key(bit_length=256)
    nonce = os.urandom(12)

    # Encrypt file contents using AES-GCM
    aes = AESGCM(aes_key)
    ciphertext = aes.encrypt(nonce, file_data, None)

    # Encrypt AES key using RSA public key
    encrypted_key = public_key.encrypt(
        aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # Store encrypted data in a JSON container
    encrypted_data = {
        "nonce": base64.b64encode(nonce).decode("utf-8"),
        "encrypted_key": base64.b64encode(encrypted_key).decode("utf-8"),
        "ciphertext": base64.b64encode(ciphertext).decode("utf-8")
    }

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(encrypted_data, file)

    print("File encrypted successfully!")


def decrypt_file(input_path, output_path, private_key):
    """Recover the AES key using RSA and decrypt the file using AES."""

    # Read encrypted container
    with open(input_path, "r", encoding="utf-8") as file:
        encrypted_data = json.load(file)

    # Decode stored values
    nonce = base64.b64decode(encrypted_data["nonce"])
    encrypted_key = base64.b64decode(encrypted_data["encrypted_key"])
    ciphertext = base64.b64decode(encrypted_data["ciphertext"])

    # Recover AES key using RSA private key
    aes_key = private_key.decrypt(
        encrypted_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # Decrypt file using AES-GCM
    aes = AESGCM(aes_key)
    decrypted_data = aes.decrypt(nonce, ciphertext, None)

    # Save original contents
    with open(output_path, "wb") as file:
        file.write(decrypted_data)

    print("File decrypted successfully!")
