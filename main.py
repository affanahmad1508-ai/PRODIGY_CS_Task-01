def encrypt(text, shift):
    encrypted = ""

    # Ensure the shift stays within the alphabet range
    shift = shift % 26

    for char in text:
        if char.isalpha():
            if char.isupper():
                encrypted += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                encrypted += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            # Keep spaces, numbers, and symbols unchanged
            encrypted += char

    return encrypted


def decrypt(text, shift):
    decrypted = ""

    shift = shift % 26

    for char in text:
        if char.isalpha():
            if char.isupper():
                decrypted += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            else:
                decrypted += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
        else:
            decrypted += char

    return decrypted


def get_shift():
    while True:
        try:
            shift = int(input("Enter shift value: "))
            return shift
        except ValueError:
            print("Invalid input! Please enter a number.")


def main():
    while True:
        print("\n========== Caesar Cipher ==========")
        print("1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            message = input("Enter the message: ")
            shift = get_shift()

            encrypted = encrypt(message, shift)
            print("\nEncrypted Message:")
            print(encrypted)

        elif choice == "2":
            message = input("Enter the encrypted message: ")
            shift = get_shift()

            decrypted = decrypt(message, shift)
            print("\nDecrypted Message:")
            print(decrypted)

        elif choice == "3":
            print("\nThank you for using Caesar Cipher!")
            break

        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
