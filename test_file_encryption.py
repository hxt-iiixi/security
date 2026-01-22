from file_encryptor import FileEncryptor
import os

def test_encryption():
    # Create encryptor with password
    encryptor = FileEncryptor("MySecretPassword123")

    # Test 1: Create and encrypt a file
    print("Test 1: Creating and encrypting test file")
    test_content = "This is a secret message!\nLine 2\nLine 3"
    encryptor.create_test_file(test_content, "test_secret.txt")

    success = encryptor.encrypt_file("test_secret.txt", "encrypted.bin")
    print(f" ✓ File encrypted: {success} (encrypted.bin)")

    # Test 2: Decrypt with correct password
    print("\nTest 2: Decrypting with correct password")
    encryptor2 = FileEncryptor("MySecretPassword123")
    success = encryptor2.decrypt_file("encrypted.bin", "decrypted.txt")
    print(f" ✓ Decryption successful: {success}")

    # Test 3: Verify content matches
    print("\nTest 3: Verifying decrypted content")
    if os.path.exists("decrypted.txt"):
        with open("decrypted.txt", "r", encoding="utf-8") as f:
            decrypted_content = f.read()
        print(f" Original matches decrypted: {test_content == decrypted_content}")
    else:
        print(" ✗ decrypted.txt not created")

    # Test 4: Try wrong password (should fail)
    print("\nTest 4: Testing wrong password (should fail)")
    wrong_encryptor = FileEncryptor("WrongPassword")
    success = wrong_encryptor.decrypt_file("encrypted.bin", "wrong_decrypt.txt")

    if success:
        print(" ✗ WRONG: Decryption should have failed!")
    else:
        print(" ✓ CORRECT: Decryption failed with wrong password")

if __name__ == "__main__":
    test_encryption()
