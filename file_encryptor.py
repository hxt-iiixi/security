import hashlib

class FileEncryptor:
    def __init__(self, key):
        """
        Initialize with encryption key
        key: String password (will be hashed to 32 bytes)
        """
        # Convert key string to 32-byte key using SHA-256
        self.key = hashlib.sha256(key.encode("utf-8")).digest()

    def _xor_encrypt(self, data, key):
        """Simple XOR encryption (for learning purposes)"""
        # For each byte in data, XOR with key byte (cycle through key)
        return bytes(data[i] ^ key[i % len(key)] for i in range(len(data)))

    def _pad_data(self, data, block_size=16):
        """Add PKCS7 padding"""
        padding_length = block_size - (len(data) % block_size)
        padding = bytes([padding_length] * padding_length)
        return data + padding

    def _unpad_data(self, data):
        """Remove PKCS7 padding"""
        if not data:
            raise ValueError("Invalid data (empty)")

        padding_length = data[-1]

        # Basic validation
        if padding_length < 1 or padding_length > 16:
            raise ValueError("Invalid padding length (wrong key or corrupted data)")

        padding = data[-padding_length:]
        if padding != bytes([padding_length] * padding_length):
            raise ValueError("Invalid padding (wrong key or corrupted data)")

        return data[:-padding_length]

    def encrypt_file(self, input_path, output_path):
        """Encrypt a file"""
        try:
            # 1. Read input file
            with open(input_path, "rb") as f:
                data = f.read()

            # 2. Pad data
            padded = self._pad_data(data)

            # 3. Encrypt
            encrypted = self._xor_encrypt(padded, self.key)

            # 4. Write encrypted output
            with open(output_path, "wb") as f:
                f.write(encrypted)

            return True
        except Exception as e:
            print(f"Encryption error: {e}")
            return False

    def decrypt_file(self, input_path, output_path):
        """Decrypt a file"""
        try:
            # 1. Read encrypted file
            with open(input_path, "rb") as f:
                encrypted = f.read()

            # 2. Decrypt (XOR symmetric)
            decrypted_padded = self._xor_encrypt(encrypted, self.key)

            # 3. Remove padding (this will FAIL if wrong password)
            decrypted = self._unpad_data(decrypted_padded)

            # 4. Write decrypted output
            with open(output_path, "wb") as f:
                f.write(decrypted)

            return True
        except Exception as e:
            print(f"Decryption error: {e}")
            return False

    def create_test_file(self, content, filename):
        """Create a test file with given content"""
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
