
# Data Encryption and Decryption Tool

A Python-based cybersecurity project that demonstrates secure message and file encryption using AES-256-GCM and RSA-2048.

The application provides a graphical user interface built with Tkinter, allowing users to encrypt and decrypt messages and files.

## Features

- AES-256-GCM symmetric message encryption and decryption.
- RSA-2048 asymmetric message encryption and decryption.
- Hybrid AES and RSA file encryption.
- Password-protected RSA private key storage.
- AES-GCM authentication for detecting unauthorized data modification.
- Performance comparison between AES and RSA.
- Dark-themed graphical user interface.
- Automated unit testing.

## Technologies Used

- Python 3
- Tkinter
- Cryptography library
- AES-256-GCM
- RSA-2048
- Unittest

## Project Structure

```text
data-encryption-tool/
│
├── gui.py
├── encryption.py
├── rsa_encryption.py
├── hybrid_encryption.py
├── key_manager.py
├── performance.py
│
├── test_aes.py
├── test_rsa.py
├── test_hybrid.py
├── test_keys.py
├── test_project.py
│
├── requirements.txt
├── README.md
├── .gitignore
│
├── keys/
│   └── Generated keys (not committed)
│
└── screenshots/
    └── Application screenshots
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/suv-sys/data-encryption-tool
```

2. Open the project folder:

```bash
cd data-encryption-tool
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate it on Windows:

```powershell
venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Start the graphical interface:

```bash
python gui.py
```

## How It Works

### AES-256-GCM

AES is a symmetric encryption algorithm that uses the same secret key for encryption and decryption.

GCM provides authenticated encryption, helping detect unauthorized modifications.

### RSA-2048

RSA is an asymmetric encryption algorithm that uses a public key for encryption and a private key for decryption.

The private key is stored in password-protected PEM format.

### Hybrid Encryption

For file encryption, AES encrypts the file contents, while RSA encrypts the AES key.

This combines the efficiency of symmetric encryption with asymmetric key protection.

## Performance Comparison

The following results were obtained during a sample test on the development computer.

| Algorithm | Average Encryption Time |
|---|---:|
| AES-256-GCM | 0.0017 ms |
| RSA-2048 | 0.0219 ms |

These measurements are specific to the test environment and are not universal performance guarantees.

AES is generally more suitable for bulk data encryption, while RSA is used for protecting encryption keys.

## Running Tests

Run the automated test suite:

```bash
python -m unittest test_project -v
```

The test suite covers:

- AES encryption and decryption.
- AES tampering detection.
- RSA encryption and decryption.
- RSA key saving and loading.
- Hybrid file encryption and decryption.

## Security Notes

- Never share or upload private RSA keys.
- Private keys are protected using password-based encryption.
- Keep encryption keys and passwords secure.
- AES-GCM requires a unique nonce for each encryption with the same key.
- RSA is not intended for directly encrypting large files.
- This project is an educational demonstration and should not be treated as a fully audited production security system.

## Author

Created as a Cybersecurity Internship Project.
