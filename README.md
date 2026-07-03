# Caesar Cipher Encryption and Decryption

## Overview

This project is a Python-based implementation of the Caesar Cipher, a simple encryption technique that shifts each letter in a message by a specified number of positions in the alphabet. The program allows users to encrypt and decrypt messages through a user-friendly command-line interface.

## Features

- Encrypt plain text using a shift value.
- Decrypt encrypted text using the same shift value.
- Supports uppercase and lowercase letters.
- Preserves spaces, numbers, and special characters.
- Handles invalid user input gracefully.
- Simple menu-driven interface.

## Technologies Used

- Python 3.x

## Requirements

- Python 3.x installed on your system.

## Installation

1. Download or clone this repository.
2. Open a terminal or command prompt.
3. Navigate to the project directory.

## Running the Program

Run the following command:

```bash
python caesar_cipher.py
```

## Usage

1. Launch the program.
2. Select one of the following options:
   - **1** - Encrypt a message
   - **2** - Decrypt a message
   - **3** - Exit
3. Enter the message.
4. Enter the shift value.
5. The encrypted or decrypted message will be displayed.

## Example

### Encryption

**Input:**
```
Message: Hello World
Shift Value: 3
```

**Output:**
```
Encrypted Message: Khoor Zruog
```

### Decryption

**Input:**
```
Message: Khoor Zruog
Shift Value: 3
```

**Output:**
```
Decrypted Message: Hello World
```

## Project Structure

```
Caesar_Cipher_Project/
│── caesar_cipher.py
└── README.md
```

## Algorithm

### Encryption
1. Accept the user's message.
2. Accept the shift value.
3. Shift each alphabet character forward by the specified value.
4. Keep spaces, numbers, and symbols unchanged.
5. Display the encrypted message.

### Decryption
1. Accept the encrypted message.
2. Accept the same shift value.
3. Shift each alphabet character backward by the specified value.
4. Keep spaces, numbers, and symbols unchanged.
5. Display the decrypted message.

## Advantages

- Simple and easy to understand.
- Beginner-friendly Python project.
- Demonstrates basic cryptography concepts.
- Works with both uppercase and lowercase letters.

## Limitations

- Not secure for real-world data protection.
- Can be broken easily using brute-force methods.
- Suitable only for educational purposes.

## Future Enhancements

- Develop a graphical user interface (GUI) using Tkinter.
- Support encryption and decryption of text files.
- Add multiple classical encryption algorithms.
- Allow users to generate random encryption keys.

## Author

**Project:** Caesar Cipher Encryption and Decryption using Python

## License

This project is intended for educational and learning purposes. You are free to use and modify it.
