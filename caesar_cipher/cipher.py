import argparse
import string

def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    if mode == 'decrypt':
        shift = -shift

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            # Shift character and wrap around 26 letters
            shifted_char = chr((ord(char) - start + shift) % 26 + start)
            result += shifted_char
        else:
            # Preserve spaces and punctuation
            result += char
    return result

def brute_force_decrypt(text):
    print(f"Brute Force Decryption Results for: '{text}'\n")
    print(f"{'Shift':<6} | {'Decrypted Text'}")
    print("-" * 40)
    for shift in range(1, 27):
        decrypted = caesar_cipher(text, -shift, mode='encrypt') # shifting back is same as encrypting with negative, but let's use logic
        # Actually, if we encrypted with +N, decrypt is -N. 
        # Brute force tries all possible original shifts. 
        # If original was +1, we need -1 to decrypt.
        # So we try decrypting with shift 1 to 26.
        decrypted = caesar_cipher(text, shift, mode='decrypt')
        print(f"{shift:<6} | {decrypted}")

def main():
    parser = argparse.ArgumentParser(description="Caesar Cipher Tool")
    parser.add_argument("text", help="The text to encrypt or decrypt")
    parser.add_argument("-s", "--shift", type=int, help="The shift key (number of positions)", default=3)
    parser.add_argument("-m", "--mode", choices=['encrypt', 'decrypt', 'brute'], default='encrypt', help="Mode of operation")

    args = parser.parse_args()

    if args.mode == 'brute':
        brute_force_decrypt(args.text)
    else:
        result = caesar_cipher(args.text, args.shift, args.mode)
        print(f"Result ({args.mode}): {result}")

if __name__ == "__main__":
    main()
