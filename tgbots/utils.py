import subprocess
import os


class Encrypyption:
    def __init__(self, password: str):
        if not password:
            raise ValueError("Encryption password is required")

        self.password = password
        self.passwd = password.encode()

    def encrypt(self, text: str) -> bytes:
        proc = subprocess.Popen(
            [
                "openssl", "enc", "-aes-256-cbc",
                "-pbkdf2", "-iter", "200000",
                "-salt",
                "-pass", "stdin"
            ],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        stdout, _ = proc.communicate(input=self.passwd + b"\n" + text.encode())
        return stdout

    def decrypt(self, ciphertext: bytes) -> str:
        proc = subprocess.Popen(
            [
                "openssl", "enc", "-d", "-aes-256-cbc",
                "-pbkdf2", "-iter", "200000",
                "-pass", "stdin"
            ],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        stdout, _ = proc.communicate(input=self.passwd + b"\n" + ciphertext)
        return stdout.decode()


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Encrypt or decrypt a message.")
    parser.add_argument("mode", choices=["encrypt", "decrypt"], help="Mode: encrypt or decrypt")
    parser.add_argument("message", help="Message to encrypt or decrypt")
    args = parser.parse_args()

    passwd = os.getenv("TGBOTS_ENCRYPTION_PASSWORD")
    if not passwd:
        raise ValueError("TGBOTS_ENCRYPTION_PASSWORD env variable is not set")

    enc = Encrypyption(passwd)
    if args.mode == "encrypt":
        ciphertext = enc.encrypt(args.message)
        print(ciphertext.hex())
    else:
        plaintext = enc.decrypt(bytes.fromhex(args.message))
        print(plaintext)


if __name__ == "__main__":
    main()