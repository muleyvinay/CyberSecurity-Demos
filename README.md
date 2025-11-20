# CyberSecurity Demo Applications

This repository contains a collection of Python-based cybersecurity tools and demonstration scripts created for a university project.

## Tools Included

### 1. Caesar Cipher
A CLI tool to encrypt and decrypt text using the Caesar Cipher algorithm. Supports brute-force decryption.
- **Location**: `caesar_cipher/cipher.py`
- **Usage**: `python caesar_cipher/cipher.py "text" -s 3 -m encrypt`

### 2. DNS Lookup Tool
A tool to query various DNS records (A, MX, NS, etc.) and perform reverse DNS lookups.
- **Location**: `dns_tool/dns_lookup.py`
- **Usage**: `python dns_tool/dns_lookup.py google.com`

### 3. Keylogger
A basic keylogger that captures keystrokes and logs them to a file. **For educational purposes only.**
- **Location**: `keylogger/logger.py`
- **Usage**: `python keylogger/logger.py` (Press F12 to stop)

### 4. Hash Cracker
A tool to crack MD5, SHA1, and SHA256 hashes using dictionary or brute-force attacks.
- **Location**: `hash_cracker/cracker.py`
- **Usage**: `python hash_cracker/cracker.py <hash> -w <wordlist> -a md5`

## Installation

1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Disclaimer
These tools are intended for **educational purposes only**. Do not use them on systems you do not own or have explicit permission to test. The author is not responsible for any misuse of these tools.
