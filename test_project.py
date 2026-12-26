
import os
import tempfile
import unittest
from pathlib import Path

from cryptography.exceptions import InvalidTag

from encryption import (
    generate_aes_key,
    encrypt_message,
    decrypt_message
)

from rsa_encryption import (
    generate_rsa_keys,
    encrypt_rsa,
    decrypt_rsa
)

from hybrid_encryption import (
    encrypt_file,
    decrypt_file
)

from key_manager import (
    save_keys,
    load_private_key,
    load_public_key
)


class TestEncryptionProject(unittest.TestCase):

    def test_aes_encryption_decryption(self):
        message = "Testing AES encryption!"

        key = generate_aes_key()
        nonce, ciphertext = encrypt_message(message, key)

        decrypted = decrypt_message(nonce, ciphertext, key)

        self.assertEqual(decrypted, message)

    def test_aes_tampering_detection(self):
        message = "Testing data integrity!"

        key = generate_aes_key()
        nonce, ciphertext = encrypt_message(message, key)

        modified = bytearray(ciphertext)
        modified[0] ^= 1

        with self.assertRaises(InvalidTag):
            decrypt_message(nonce, bytes(modified), key)

    def test_rsa_encryption_decryption(self):
        message = "Testing RSA encryption!"

        private_key, public_key = generate_rsa_keys()

        encrypted = encrypt_rsa(message, public_key)
        decrypted = decrypt_rsa(encrypted, private_key)

        self.assertEqual(decrypted, message)

    def test_key_saving_and_loading(self):
        private_key, public_key = generate_rsa_keys()

        with tempfile.TemporaryDirectory() as folder:
            original_directory = os.getcwd()

            try:
                os.chdir(folder)

                password = "TestPassword@2026"

                save_keys(private_key, password)

                loaded_private = load_private_key(password)
                loaded_public = load_public_key()

                message = "Testing saved keys!"

                encrypted = encrypt_rsa(message, loaded_public)
                decrypted = decrypt_rsa(encrypted, loaded_private)

                self.assertEqual(decrypted, message)

            finally:
                os.chdir(original_directory)

    def test_hybrid_file_encryption_decryption(self):
        private_key, public_key = generate_rsa_keys()

        with tempfile.TemporaryDirectory() as folder:
            original = Path(folder) / "original.txt"
            encrypted = Path(folder) / "encrypted.bin"
            decrypted = Path(folder) / "decrypted.txt"

            original.write_text(
                "Testing hybrid AES and RSA file encryption!",
                encoding="utf-8"
            )

            encrypt_file(str(original), str(encrypted), public_key)
            decrypt_file(str(encrypted), str(decrypted), private_key)

            self.assertEqual(
                original.read_bytes(),
                decrypted.read_bytes()
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
