# 🔒 CyberSecurity Demo Applications

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This repository contains a comprehensive collection of Python-based cybersecurity tools and demonstration scripts created as a university project. Each tool demonstrates different aspects of cybersecurity, from cryptography to network analysis.

## 📚 Table of Contents
- [Tools Overview](#tools-overview)
- [Installation](#installation)
- [Usage Examples](#usage-examples)
- [Educational Disclaimer](#educational-disclaimer)
- [Contributing](#contributing)

## 🛠️ Tools Overview

### 1. 🔐 Caesar Cipher
A command-line tool implementing the classic Caesar Cipher encryption algorithm.

**Features:**
- Encrypt and decrypt text with customizable shift values
- Brute-force decryption (tries all 26 possible shifts)
- Preserves spaces and punctuation

**Location:** `caesar_cipher/cipher.py`

**Usage:**
```bash
# Encrypt text
python caesar_cipher/cipher.py "Hello World" -s 3 -m encrypt

# Decrypt text
python caesar_cipher/cipher.py "Khoor Zruog" -s 3 -m decrypt

# Brute force decryption
python caesar_cipher/cipher.py "Khoor Zruog" -m brute
```

---

### 2. 🌐 DNS Lookup Tool
Query DNS records and perform reverse DNS lookups with clean table formatting.

**Features:**
- Query multiple DNS record types (A, AAAA, MX, TXT, NS, CNAME)
- Reverse DNS lookup functionality
- Clean table output format

**Location:** `dns_tool/dns_lookup.py`

**Usage:**
```bash
# Query DNS records
python dns_tool/dns_lookup.py google.com

# Reverse DNS lookup
python dns_tool/dns_lookup.py 8.8.8.8 --reverse
```

---

### 3. ⌨️ Keylogger
A basic keylogger for educational purposes demonstrating keyboard event capture.

**Features:**
- Captures all keyboard events
- Logs keystrokes with timestamps
- Toggle key (F12) to stop logging
- Clear educational disclaimers

**Location:** `keylogger/logger.py`

**Usage:**
```bash
python keylogger/logger.py
# Press F12 to stop logging
# Check keylog.txt for captured keystrokes
```

⚠️ **WARNING:** Only use on systems you own. Unauthorized use is illegal.

---

### 4. 🔓 Hash Cracker
Crack password hashes using dictionary or brute-force attacks.

**Features:**
- Supports MD5, SHA1, and SHA256 algorithms
- Dictionary attack mode with wordlist
- Brute-force mode with configurable length
- Salt support for salted hashes
- Performance metrics (hashes per second)

**Location:** `hash_cracker/cracker.py`

**Usage:**
```bash
# Dictionary attack
python hash_cracker/cracker.py 5f4dcc3b5aa765d61d8327deb882cf99 -w wordlist.txt -a md5

# Brute force attack (up to 4 characters)
python hash_cracker/cracker.py 5f4dcc3b5aa765d61d8327deb882cf99 -m brute -l 4 -a md5

# With salt
python hash_cracker/cracker.py <hash> -w wordlist.txt -a sha256 -s "mysalt"
```

---

### 5. 📡 Network Traffic Analyzer
Capture and analyze network packets with protocol distribution and bandwidth metrics.

**Features:**
- Real-time packet capture using Scapy
- Protocol distribution statistics (TCP, UDP, DNS, HTTP)
- Top talkers by bandwidth usage
- BPF filter support
- Export to CSV functionality
- Visual bar charts in terminal

**Location:** `network_analyzer/traffic_analyzer.py`

**Usage:**
```bash
# Capture 100 packets (default)
sudo python network_analyzer/traffic_analyzer.py

# Capture specific number of packets
sudo python network_analyzer/traffic_analyzer.py -c 500

# Filter specific traffic
sudo python network_analyzer/traffic_analyzer.py -f "tcp port 80" -c 100

# Export results to CSV
sudo python network_analyzer/traffic_analyzer.py -c 200 -o traffic_report.csv
```

---

### 6. 🛡️ Vulnerability Scanner
Check installed software for known vulnerabilities and outdated packages.

**Features:**
- Scans Python packages using pip-audit
- Checks system packages (Homebrew, APT, YUM)
- Lists CVEs and security advisories
- Provides update recommendations
- Security best practices summary

**Location:** `vuln_scanner/scanner.py`

**Usage:**
```bash
# Scan Python packages only
python vuln_scanner/scanner.py --python

# Scan system packages (macOS with Homebrew)
python vuln_scanner/scanner.py --system brew

# Scan everything
python vuln_scanner/scanner.py --all
```

---

### 7. 🖼️ Steganography Tool
Hide and extract secret messages in images using LSB (Least Significant Bit) technique.

**Features:**
- Hide messages in PNG/BMP images
- LSB steganography implementation
- Password protection option
- Encode and decode functionality
- Minimal image quality degradation

**Location:** `steganography/stego.py`

**Usage:**
```bash
# Hide message in image
python steganography/stego.py -i input.png -m encode -t "Secret message" -o output.png

# Hide message with password
python steganography/stego.py -i input.png -m encode -t "Secret" -o output.png -p mypassword

# Extract message
python steganography/stego.py -i output.png -m decode

# Extract with password
python steganography/stego.py -i output.png -m decode -p mypassword
```

---

### 8. 🧹 Metadata Scrubber
Analyze and remove metadata from images to protect privacy.

**Features:**
- Extract EXIF data from images
- Display GPS coordinates, camera info, author details
- Remove all metadata to create sanitized copies
- Batch processing support
- Privacy risk warnings
- Support for JPG, PNG, TIFF, BMP formats

**Location:** `metadata_scrubber/scrubber.py`

**Usage:**
```bash
# View metadata
python metadata_scrubber/scrubber.py -i photo.jpg -m view

# Remove metadata
python metadata_scrubber/scrubber.py -i photo.jpg -o clean_photo.jpg -m remove

# Batch process directory
python metadata_scrubber/scrubber.py -i photos/ -o cleaned/ -m batch
```

---

### 9. 🎣 Phishing URL Detector
Analyze URLs for phishing indicators and provide risk assessment.

**Features:**
- Checks for suspicious TLDs (.tk, .ml, .ga, etc.)
- Detects typosquatting of popular domains
- Identifies URL shorteners
- Flags IP addresses used as domains
- Suspicious keyword detection
- HTTPS verification
- Risk scoring system (0-100)

**Location:** `phishing_detector/detector.py`

**Usage:**
```bash
# Analyze a URL
python phishing_detector/detector.py "https://example.com/login"

# Without protocol (auto-adds http://)
python phishing_detector/detector.py "suspicious-site.tk"

# Verbose output
python phishing_detector/detector.py "https://g00gle.com" --verbose
```

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Administrator/sudo privileges (for network analyzer)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <your-repository-url>
   cd CyberSecurity-Demos
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**
   ```bash
   python caesar_cipher/cipher.py "Test" -s 1 -m encrypt
   ```

## 📖 Usage Examples

### Example 1: Complete Steganography Workflow
```bash
# Create a secret message
python steganography/stego.py -i cover.png -m encode \
  -t "Meet at the park at 3pm" -o secret.png -p "password123"

# Send secret.png to recipient...

# Recipient extracts message
python steganography/stego.py -i secret.png -m decode -p "password123"
```

### Example 2: Analyzing Network Traffic
```bash
# Capture HTTP traffic and analyze
sudo python network_analyzer/traffic_analyzer.py \
  -f "tcp port 80 or tcp port 443" -c 1000 -o web_traffic.csv
```

### Example 3: Privacy Check Before Sharing Photos
```bash
# Check what metadata your photo contains
python metadata_scrubber/scrubber.py -i vacation_photo.jpg -m view

# Remove all metadata before sharing
python metadata_scrubber/scrubber.py -i vacation_photo.jpg \
  -o safe_photo.jpg -m remove
```

## ⚠️ Educational Disclaimer

### Important Legal and Ethical Notice

**These tools are created strictly for EDUCATIONAL PURPOSES as part of a university cybersecurity curriculum.**

#### ⚖️ Legal Compliance
- Only use these tools on systems you **own** or have **explicit written permission** to test
- Unauthorized use of these tools may violate:
  - Computer Fraud and Abuse Act (CFAA) in the USA
  - Computer Misuse Act in the UK
  - Similar laws in other countries
- The author(s) assume **NO responsibility** for misuse of these tools

#### 🎓 Educational Use
- These tools are designed to teach cybersecurity concepts
- They demonstrate security vulnerabilities and defensive techniques
- Use them in controlled environments (virtual machines, personal networks)
- Always obtain proper authorization before security testing

#### 🚫 Prohibited Uses
- **DO NOT** use the keylogger on systems you don't own
- **DO NOT** use network analyzers on networks without permission
- **DO NOT** attempt to crack passwords you're not authorized to access
- **DO NOT** use these tools for malicious purposes

#### ✅ Recommended Practices
- Set up a home lab environment for testing
- Use virtual machines (VirtualBox, VMware)
- Practice on CTF (Capture The Flag) platforms
- Join ethical hacking communities

## 🤝 Contributing

This is a university project, but suggestions and improvements are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Create a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Course instructors and cybersecurity community
- Python libraries: Scapy, PIL, dnspython, pynput
- Open-source security tools that inspired this project

## 📧 Contact

For questions about this project, please open an issue on GitHub.

---

**Remember: With great power comes great responsibility. Use these tools ethically and legally.**
