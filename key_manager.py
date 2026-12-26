
from pathlib import Path

from cryptography.hazmat.primitives import serialization


KEY_FOLDER = Path("keys")
PRIVATE_KEY_PATH = KEY_FOLDER / "private_key.pem"
PUBLIC_KEY_PATH = KEY_FOLDER / "public_key.pem"


def save_keys(private_key, password):
    """Save RSA keys to files, protecting the private key with a password."""

    KEY_FOLDER.mkdir(exist_ok=True)

    # Save encrypted private key
    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.BestAvailableEncryption(
            password.encode("utf-8")
        )
    )

    PRIVATE_KEY_PATH.write_bytes(private_pem)

    # Save public key
    public_pem = private_key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    PUBLIC_KEY_PATH.write_bytes(public_pem)

    print("RSA keys saved successfully!")


def load_private_key(password):
    """Load the password-protected RSA private key."""

    return serialization.load_pem_private_key(
        PRIVATE_KEY_PATH.read_bytes(),
        password=password.encode("utf-8")
    )


def load_public_key():
    """Load the RSA public key."""

    return serialization.load_pem_public_key(
        PUBLIC_KEY_PATH.read_bytes()
    )
