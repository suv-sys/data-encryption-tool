from cryptography.exceptions import InvalidTag
from encryption import (
    generate_aes_key,
    encrypt_message,
    decrypt_message
)

# Generate AES key
key = generate_aes_key()

# Original message
message = "Hello! This is my first encryption project."

# Encrypt message
nonce, ciphertext = encrypt_message(message, key)

print("Original Message:", message)
print("AES Key:", key.hex())
print("Nonce:", nonce.hex())
print("Encrypted Message:", ciphertext.hex())

# Decrypt message
decrypted_message = decrypt_message(nonce, ciphertext, key)

print("\nDecrypted Message:", decrypted_message)

# Verify encryption and decryption
if message == decrypted_message:
    print("\nSUCCESS: Encryption and decryption verified!")
else:
    print("\nFAILED: Messages do not match!")

# Test tampering detection
print("\n--- Testing Data Integrity ---")

tampered_ciphertext = bytearray(ciphertext)

# Modify one byte of encrypted data
tampered_ciphertext[0] ^= 1

try:
    decrypt_message(nonce, tampered_ciphertext, key)
    print("WARNING: Tampering was not detected!")
except InvalidTag:
    print("SUCCESS: Unauthorized modification detected!")
