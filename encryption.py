
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def generate_aes_key():
    """Generate a secure 256-bit AES key."""
    return AESGCM.generate_key(bit_length=256)


def encrypt_message(message, key):
    """Encrypt a message using AES-256-GCM."""

    aes = AESGCM(key)

    # Generate a unique 12-byte nonce
    nonce = os.urandom(12)

    # Convert message into bytes
    message_bytes = message.encode("utf-8")

    # Encrypt the message
    ciphertext = aes.encrypt(nonce, message_bytes, None)

    return nonce, ciphertext

def decrypt_message(nonce, ciphertext, key):
    """Decrypt a message using AES-256-GCM."""

    aes = AESGCM(key)

    decrypted_bytes = aes.decrypt(nonce, ciphertext, None)

    return decrypted_bytes.decode("utf-8")
