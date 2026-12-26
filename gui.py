
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
import base64
import json
import os
import time

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from encryption import generate_aes_key, encrypt_message, decrypt_message
from rsa_encryption import generate_rsa_keys, encrypt_rsa, decrypt_rsa
from key_manager import save_keys, load_private_key, load_public_key
from hybrid_encryption import encrypt_file, decrypt_file


class EncryptionApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Data Encryption and Decryption Tool")
        self.root.geometry("950x750")
        self.root.configure(bg="#101827")

        self.root.minsize(750, 600)

        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.style.configure(
            "TNotebook",
            background="#101827",
            borderwidth=0
        )

        self.style.configure(
            "TNotebook.Tab",
            background="#253247",
            foreground="white",
            padding=[15, 8]
        )

        self.style.map(
            "TNotebook.Tab",
            background=[("selected", "#2563eb")],
            foreground=[("selected", "white")]
        )

        self.create_interface()

    def create_interface(self):

        title = tk.Label(
            self.root,
            text="DATA ENCRYPTION TOOL",
            font=("Arial", 22, "bold"),
            bg="#101827",
            fg="#60a5fa"
        )
        title.pack(pady=20)

        subtitle = tk.Label(
            self.root,
            text="Secure your messages and files using AES and RSA",
            font=("Arial", 11),
            bg="#101827",
            fg="#cbd5e1"
        )
        subtitle.pack(pady=5)

        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True, padx=20, pady=20)

        self.message_tab = tk.Frame(self.tabs, bg="#172337")
        self.file_tab = tk.Frame(self.tabs, bg="#172337")
        self.performance_tab = tk.Frame(self.tabs, bg="#172337")

        self.tabs.add(self.message_tab, text="Message Encryption")
        self.tabs.add(self.file_tab, text="File Encryption")
        self.tabs.add(self.performance_tab, text="Performance")

        self.create_message_tab()
        self.create_file_tab()
        self.create_performance_tab()

    def create_message_tab(self):

        tk.Label(
            self.message_tab,
            text="Choose Encryption Algorithm",
            bg="#172337",
            fg="white",
            font=("Arial", 11, "bold")
        ).pack(anchor="w", padx=20, pady=(20, 5))

        self.algorithm = tk.StringVar(value="AES")

        algorithm_box = ttk.Combobox(
            self.message_tab,
            textvariable=self.algorithm,
            values=["AES", "RSA"],
            state="readonly",
            width=20
        )
        algorithm_box.pack(anchor="w", padx=20)

        tk.Label(
            self.message_tab,
            text="Enter Message",
            bg="#172337",
            fg="white",
            font=("Arial", 11, "bold")
        ).pack(anchor="w", padx=20, pady=(20, 5))

        self.message_input = tk.Text(
            self.message_tab,
            height=5,
            bg="#253247",
            fg="white",
            insertbackground="white",
            font=("Arial", 11),
            wrap="word"
        )
        self.message_input.pack(fill="x", padx=20)

        tk.Label(
            self.message_tab,
            text="Encrypted Output / Decrypted Message",
            bg="#172337",
            fg="white",
            font=("Arial", 11, "bold")
        ).pack(anchor="w", padx=20, pady=(20, 5))

        self.message_output = tk.Text(
            self.message_tab,
            height=7,
            bg="#253247",
            fg="#86efac",
            insertbackground="white",
            font=("Consolas", 10),
            wrap="word"
        )
        self.message_output.pack(fill="x", padx=20)

        tk.Label(
            self.message_tab,
            text="AES Key (automatically generated during AES encryption)",
            bg="#172337",
            fg="#cbd5e1",
            font=("Arial", 9)
        ).pack(anchor="w", padx=20, pady=(12, 5))

        self.aes_key_entry = tk.Entry(
            self.message_tab,
            bg="#253247",
            fg="white",
            insertbackground="white",
            font=("Consolas", 10)
        )
        self.aes_key_entry.pack(fill="x", padx=20)

        buttons = tk.Frame(self.message_tab, bg="#172337")
        buttons.pack(pady=20)

        tk.Button(
            buttons,
            text="Encrypt Message",
            command=self.encrypt_text,
            bg="#2563eb",
            fg="white",
            width=18
        ).pack(side="left", padx=10)

        tk.Button(
            buttons,
            text="Decrypt Message",
            command=self.decrypt_text,
            bg="#059669",
            fg="white",
            width=18
        ).pack(side="left", padx=10)

        tk.Button(
            buttons,
            text="Clear",
            command=self.clear_messages,
            bg="#475569",
            fg="white",
            width=12
        ).pack(side="left", padx=10)

    def create_file_tab(self):

        tk.Label(
            self.file_tab,
            text="Hybrid File Encryption (AES + RSA)",
            font=("Arial", 16, "bold"),
            bg="#172337",
            fg="#60a5fa"
        ).pack(pady=25)

        tk.Label(
            self.file_tab,
            text=(
                "AES encrypts the file contents, while RSA protects "
                "the AES encryption key."
            ),
            bg="#172337",
            fg="white",
            wraplength=650
        ).pack(pady=10)

        tk.Button(
            self.file_tab,
            text="Generate / Replace RSA Keys",
            command=self.generate_keys,
            bg="#475569",
            fg="white",
            width=30
        ).pack(pady=20)

        tk.Button(
            self.file_tab,
            text="Encrypt File",
            command=self.encrypt_selected_file,
            bg="#2563eb",
            fg="white",
            width=25,
            height=2
        ).pack(pady=15)

        tk.Button(
            self.file_tab,
            text="Decrypt File",
            command=self.decrypt_selected_file,
            bg="#059669",
            fg="white",
            width=25,
            height=2
        ).pack(pady=15)

        self.file_status = tk.Label(
            self.file_tab,
            text="Ready",
            bg="#172337",
            fg="#cbd5e1",
            font=("Arial", 10)
        )
        self.file_status.pack(pady=20)

    def create_performance_tab(self):

        tk.Label(
            self.performance_tab,
            text="AES vs RSA Performance",
            font=("Arial", 16, "bold"),
            bg="#172337",
            fg="#60a5fa"
        ).pack(pady=30)

        tk.Label(
            self.performance_tab,
            text="Compare the average encryption time of AES and RSA.",
            bg="#172337",
            fg="white"
        ).pack(pady=10)

        tk.Button(
            self.performance_tab,
            text="Run Performance Test",
            command=self.run_performance_test,
            bg="#2563eb",
            fg="white",
            width=25,
            height=2
        ).pack(pady=20)

        self.performance_output = tk.Label(
            self.performance_tab,
            text="Results will appear here.",
            bg="#172337",
            fg="#86efac",
            font=("Consolas", 11),
            justify="left"
        )
        self.performance_output.pack(pady=20)

    def encrypt_text(self):

        message = self.message_input.get("1.0", "end-1c")

        if not message:
            messagebox.showwarning("Warning", "Please enter a message.")
            return

        try:
            if self.algorithm.get() == "AES":

                key = generate_aes_key()
                nonce, ciphertext = encrypt_message(message, key)

                package = {
                    "nonce": base64.b64encode(nonce).decode(),
                    "ciphertext": base64.b64encode(ciphertext).decode()
                }

                output = json.dumps(package, indent=4)

                self.aes_key_entry.delete(0, tk.END)
                self.aes_key_entry.insert(0, base64.b64encode(key).decode())

            else:

                public_key = load_public_key()
                ciphertext = encrypt_rsa(message, public_key)

                output = base64.b64encode(ciphertext).decode()

                self.aes_key_entry.delete(0, tk.END)

            self.message_output.delete("1.0", tk.END)
            self.message_output.insert(tk.END, output)

        except Exception as error:
            messagebox.showerror("Encryption Error", str(error))

    def decrypt_text(self):

        encrypted_text = self.message_input.get("1.0", "end-1c").strip()

        if not encrypted_text:
            messagebox.showwarning("Warning", "Enter encrypted data.")
            return

        try:
            if self.algorithm.get() == "AES":

                key_text = self.aes_key_entry.get().strip()

                if not key_text:
                    raise ValueError("Enter the AES key.")

                key = base64.b64decode(key_text, validate=True)
                package = json.loads(encrypted_text)

                nonce = base64.b64decode(
                    package["nonce"], validate=True
                )

                ciphertext = base64.b64decode(
                    package["ciphertext"], validate=True
                )

                message = decrypt_message(nonce, ciphertext, key)

            else:

                ciphertext = base64.b64decode(
                    encrypted_text, validate=True
                )

                password = simpledialog.askstring(
                    "Private Key Password",
                    "Enter your RSA private key password:",
                    show="*",
                    parent=self.root
                )

                if password is None:
                    return

                private_key = load_private_key(password)
                message = decrypt_rsa(ciphertext, private_key)

            self.message_output.delete("1.0", tk.END)
            self.message_output.insert(tk.END, message)

        except Exception as error:
            messagebox.showerror(
                "Decryption Error",
                "Unable to decrypt. Check your encrypted data, key "
                "and password.\n\n" + str(error)
            )

    def clear_messages(self):

        self.message_input.delete("1.0", tk.END)
        self.message_output.delete("1.0", tk.END)
        self.aes_key_entry.delete(0, tk.END)

    def generate_keys(self):

        password = simpledialog.askstring(
            "Protect Private Key",
            "Create a password for your RSA private key:",
            show="*",
            parent=self.root
        )

        if not password:
            return

        confirm = simpledialog.askstring(
            "Confirm Password",
            "Enter the password again:",
            show="*",
            parent=self.root
        )

        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match.")
            return

        try:
            private_key, public_key = generate_rsa_keys()
            save_keys(private_key, password)

            messagebox.showinfo(
                "Success",
                "New RSA keys generated and saved successfully."
            )

        except Exception as error:
            messagebox.showerror("Key Error", str(error))

    def encrypt_selected_file(self):

        input_path = filedialog.askopenfilename(
            title="Select a file to encrypt"
        )

        if not input_path:
            return

        output_path = filedialog.asksaveasfilename(
            title="Save encrypted file",
            defaultextension=".encrypted",
            filetypes=[("Encrypted files", "*.encrypted")]
        )

        if not output_path:
            return

        try:
            public_key = load_public_key()

            encrypt_file(input_path, output_path, public_key)

            self.file_status.config(
                text="File encrypted successfully!",
                fg="#86efac"
            )

            messagebox.showinfo(
                "Success",
                "Your file has been encrypted successfully."
            )

        except Exception as error:
            messagebox.showerror("File Encryption Error", str(error))

    def decrypt_selected_file(self):

        input_path = filedialog.askopenfilename(
            title="Select encrypted file",
            filetypes=[("Encrypted files", "*.encrypted"), ("All files", "*.*")]
        )

        if not input_path:
            return

        output_path = filedialog.asksaveasfilename(
            title="Save decrypted file"
        )

        if not output_path:
            return

        password = simpledialog.askstring(
            "Private Key Password",
            "Enter your RSA private key password:",
            show="*",
            parent=self.root
        )

        if password is None:
            return

        try:
            private_key = load_private_key(password)

            decrypt_file(input_path, output_path, private_key)

            self.file_status.config(
                text="File decrypted successfully!",
                fg="#86efac"
            )

            messagebox.showinfo(
                "Success",
                "Your file has been decrypted successfully."
            )

        except Exception as error:
            messagebox.showerror("File Decryption Error", str(error))

    def run_performance_test(self):

        message = "Performance testing message."
        iterations = 100

        try:
            aes_key = generate_aes_key()
            private_key, public_key = generate_rsa_keys()

            start = time.perf_counter()

            for _ in range(iterations):
                encrypt_message(message, aes_key)

            aes_time = (
                time.perf_counter() - start
            ) / iterations * 1000

            start = time.perf_counter()

            for _ in range(iterations):
                encrypt_rsa(message, public_key)

            rsa_time = (
                time.perf_counter() - start
            ) / iterations * 1000

            result = (
                f"Iterations: {iterations}\n\n"
                f"AES Average: {aes_time:.4f} ms\n\n"
                f"RSA Average: {rsa_time:.4f} ms"
            )

            self.performance_output.config(text=result)

        except Exception as error:
            messagebox.showerror("Performance Error", str(error))


if __name__ == "__main__":

    root = tk.Tk()
    app = EncryptionApp(root)
    root.mainloop()
