#!/usr/bin/env python33
import argparse
from PIL import Image
import os

def encode_message(image_path, message, output_path, password=None):
    """Hide a message in an image using LSB steganography"""
    try:
        img = Image.open(image_path)
        
        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        pixels = img.load()
        width, height = img.size
        
        # Add password if provided
        if password:
            message = f"{password}::{message}"
        
        # Add delimiter to mark end of message
        message += "<<<END>>>"
        binary_message = ''.join(format(ord(char), '08b') for char in message)
        
        message_index = 0
        message_length = len(binary_message)
        
        # Embed message
        for y in range(height):
            for x in range(width):
                if message_index >= message_length:
                    break
                    
                r, g, b = pixels[x, y]
                
                # Modify LSB of red channel
                if message_index < message_length:
                    r = (r & 0xFE) | int(binary_message[message_index])
                    message_index += 1
                
                # Modify LSB of green channel
                if message_index < message_length:
                    g = (g & 0xFE) | int(binary_message[message_index])
                    message_index += 1
                
                # Modify LSB of blue channel
                if message_index < message_length:
                    b = (b & 0xFE) | int(binary_message[message_index])
                    message_index += 1
                
                pixels[x, y] = (r, g, b)
            
            if message_index >= message_length:
                break
        
        img.save(output_path)
        print(f"✅ Message encoded successfully in {output_path}")
        print(f"📊 Message length: {len(message)-9} characters")  # Subtract delimiter
        
    except Exception as e:
        print(f"❌ Error encoding message: {e}")

def decode_message(image_path, password=None):
    """Extract hidden message from an image"""
    try:
        img = Image.open(image_path)
        
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        pixels = img.load()
        width, height = img.size
        
        binary_message = ""
        
        # Extract LSBs
        for y in range(height):
            for x in range(width):
                r, g, b = pixels[x, y]
                binary_message += str(r & 1)
                binary_message += str(g & 1)
                binary_message += str(b & 1)
        
        # Convert binary to text
        message = ""
        for i in range(0, len(binary_message), 8):
            byte = binary_message[i:i+8]
            if len(byte) == 8:
                char = chr(int(byte, 2))
                message += char
                
                # Check for end delimiter
                if message.endswith("<<<END>>>"):
                    message = message[:-9]  # Remove delimiter
                    break
        
        # Check password if provided
        if password:
            if message.startswith(f"{password}::"):
                message = message[len(password)+2:]
            else:
                print("❌ Incorrect password!")
                return
        elif "::" in message[:50]:  # Password protected but no password provided
            print("⚠️  This message appears to be password protected")
            return
        
        print(f"✅ Decoded message:\n{message}")
        
    except Exception as e:
        print(f"❌ Error decoding message: {e}")

def main():
    parser = argparse.ArgumentParser(description="Steganography Tool - Hide messages in images")
    parser.add_argument("-i", "--image", required=True, help="Input image path")
    parser.add_argument("-m", "--mode", choices=['encode', 'decode'], required=True, help="Mode: encode or decode")
    parser.add_argument("-t", "--text", help="Message to hide (for encode mode)")
    parser.add_argument("-o", "--output", help="Output image path (for encode mode)")
    parser.add_argument("-p", "--password", help="Password for encryption/decryption")
    
    args = parser.parse_args()
    
    print("="*60)
    print("🔐 LSB Steganography Tool")
    print("="*60)
    
    if args.mode == 'encode':
        if not args.text or not args.output:
            print("❌ Error: --text and --output are required for encode mode")
            return
        encode_message(args.image, args.text, args.output, args.password)
    
    elif args.mode == 'decode':
        decode_message(args.image, args.password)

if __name__ == "__main__":
    main()
