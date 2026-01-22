from password_manager import PasswordManager

def test_password_manager():
    pm = PasswordManager('test_passwords.json')

    print("Test 1: Adding user 'alice'")
    try:
        pm.add_user('alice', 'Password123!', 'admin')
    except ValueError:
        print(" (alice already exists, continuing...)")

    print("\nTest 2: Authenticating with correct password")
    success, role = pm.authenticate('alice', 'Password123!')
    print(f" Success: {success}, Role: {role}")

    print("\nTest 3: Authenticating with wrong password")
    success, role = pm.authenticate('alice', 'WrongPassword')
    print(f" Success: {success}, Role: {role}")

    print("\nTest 4: Changing password")
    try:
        pm.change_password('alice', 'Password123!', 'NewPassword456!')
        print(" Password changed successfully")
    except ValueError as e:
        print(f" Change password failed: {e}")

    print("\nTest 5: Verifying new password")
    success, role = pm.authenticate('alice', 'NewPassword456!')
    print(f" Success: {success}, Role: {role}")

    print("\nTest 6: Old password should fail")
    success, role = pm.authenticate('alice', 'Password123!')
    print(f" Success: {success} (should be False)")

if __name__ == "__main__":
    test_password_manager()
