
from getpass import getpass

from key_manager import load_private_key, load_public_key
from hybrid_encryption import encrypt_file, decrypt_file

# Get password securely
password = getpass("Enter your private key password: ")

# Load previously saved RSA keys
private_key = load_private_key(password)
public_key = load_public_key()

# File paths
original_file = "sample.txt"
encrypted_file = "sample.encrypted"
decrypted_file = "sample_decrypted.txt"

# Encrypt file
print("\n--- File Encryption ---")
encrypt_file(original_file, encrypted_file, public_key)

# Decrypt file
print("\n--- File Decryption ---")
decrypt_file(encrypted_file, decrypted_file, private_key)

# Verify files
with open(original_file, "rb") as file:
    original_data = file.read()

with open(decrypted_file, "rb") as file:
    decrypted_data = file.read()

if original_data == decrypted_data:
    print("\nSUCCESS: Persistent key encryption verified!")
else:
    print("\nFAILED: File contents do not match!")
