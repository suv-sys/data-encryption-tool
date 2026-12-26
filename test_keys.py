
from rsa_encryption import generate_rsa_keys
from key_manager import save_keys, load_private_key, load_public_key

# Generate RSA keys
private_key, public_key = generate_rsa_keys()

# Set a password for this demonstration
password = "DemoKeyPassword@2026"

# Save keys
save_keys(private_key, password)

# Load keys again
loaded_private_key = load_private_key(password)
loaded_public_key = load_public_key()

# Verify that the loaded keys match
message = b"Testing saved RSA keys"

encrypted = loaded_public_key.encrypt(
    message,
    __import__("cryptography.hazmat.primitives.asymmetric.padding",
               fromlist=["OAEP"]).OAEP(
        mgf=__import__("cryptography.hazmat.primitives.asymmetric.padding",
                       fromlist=["MGF1"]).MGF1(
            algorithm=__import__(
                "cryptography.hazmat.primitives.hashes",
                fromlist=["SHA256"]
            ).SHA256()
        ),
        algorithm=__import__(
            "cryptography.hazmat.primitives.hashes",
            fromlist=["SHA256"]
        ).SHA256(),
        label=None
    )
)

# A simpler verification: the loaded private key can decrypt
from rsa_encryption import decrypt_rsa

decrypted = decrypt_rsa(encrypted, loaded_private_key)

if decrypted == message.decode("utf-8"):
    print("SUCCESS: Saved RSA keys work correctly!")
else:
    print("FAILED: Key verification failed!")
