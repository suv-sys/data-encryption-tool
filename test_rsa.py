
from rsa_encryption import (
    generate_rsa_keys,
    encrypt_rsa,
    decrypt_rsa
)

# Generate RSA keys
private_key, public_key = generate_rsa_keys()

# Original message
message = "Hello! This message is encrypted using RSA."

# Encrypt using public key
ciphertext = encrypt_rsa(message, public_key)

print("Original Message:", message)
print("\nEncrypted Message:", ciphertext.hex())

# Decrypt using private key
decrypted_message = decrypt_rsa(ciphertext, private_key)

print("\nDecrypted Message:", decrypted_message)

# Verify the result
if message == decrypted_message:
    print("\nSUCCESS: RSA encryption and decryption verified!")
else:
    print("\nFAILED: Messages do not match!")
