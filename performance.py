
import time

from encryption import generate_aes_key, encrypt_message
from rsa_encryption import generate_rsa_keys, encrypt_rsa


def compare_performance():
    message = "This is a sample message for performance testing."

    iterations = 100

    # Generate keys before measuring encryption time
    aes_key = generate_aes_key()
    private_key, public_key = generate_rsa_keys()

    # Measure AES encryption
    start = time.perf_counter()

    for _ in range(iterations):
        encrypt_message(message, aes_key)

    aes_time = time.perf_counter() - start

    # Measure RSA encryption
    start = time.perf_counter()

    for _ in range(iterations):
        encrypt_rsa(message, public_key)

    rsa_time = time.perf_counter() - start

    # Calculate average time in milliseconds
    aes_average = (aes_time / iterations) * 1000
    rsa_average = (rsa_time / iterations) * 1000

    print("\n--- AES vs RSA Performance Comparison ---")

    print(f"Iterations: {iterations}")

    print(f"\nAES-256-GCM Average: {aes_average:.4f} ms")

    print(f"RSA-2048 Average: {rsa_average:.4f} ms")

    if aes_average < rsa_average:
        print("\nAES is faster for this message in this test.")
    else:
        print("\nRSA was faster in this particular test.")


if __name__ == "__main__":
    compare_performance()
