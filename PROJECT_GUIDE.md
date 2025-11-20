# 🎓 CyberSecurity Demo Tools - University Project Guide

## 📋 Project Overview

This repository contains 9 comprehensive cybersecurity demonstration tools developed as a university project. Each tool demonstrates important concepts in information security, cryptography, network analysis, and privacy protection.

## 🎯 Learning Objectives

By exploring these tools, students will understand:
- **Cryptography**: Caesar Cipher encryption/decryption
- **Network Security**: DNS queries, packet analysis, traffic monitoring
- **Password Security**: Hash cracking techniques and defense
- **Privacy Protection**: Metadata removal, steganography
- **Threat Detection**: Phishing URL analysis, vulnerability scanning
- **Attack Vectors**: Keylogging (educational only!)

## 🛠️ Tools Summary

| Tool | Category | Complexity | Use Case |
|------|----------|------------|----------|
| Caesar Cipher | Cryptography | ⭐⭐ | Learn basic encryption |
| DNS Lookup | Networking | ⭐⭐ | Understand DNS infrastructure |
| Keylogger | Offensive Security | ⭐⭐⭐ | Understand attack vectors |
| Hash Cracker | Password Security | ⭐⭐⭐⭐ | Password strength testing |
| Network Analyzer | Network Security | ⭐⭐⭐⭐ | Traffic analysis |
| Vulnerability Scanner | Security Auditing | ⭐⭐⭐ | Software vulnerability detection |
| Steganography | Privacy/Covert Comms | ⭐⭐⭐⭐ | Hidden message transmission |
| Metadata Scrubber | Privacy Protection | ⭐⭐⭐ | Digital privacy |
| Phishing Detector | Threat Detection | ⭐⭐⭐ | Social engineering defense |

## 🚀 Quick Start Demo

### 1. Caesar Cipher - Introduction to Cryptography
```bash
# Encrypt a message
python caesar_cipher/cipher.py "Attack at dawn" -s 13 -m encrypt
# Output: Nggnpx ng qnja

# Decrypt it
python caesar_cipher/cipher.py "Nggnpx ng qnja" -s 13 -m decrypt

# Crack it without knowing the key
python caesar_cipher/cipher.py "Nggnpx ng qnja" -m brute
```

### 2. DNS Lookup - Network Fundamentals
```bash
# Discover DNS records
python dns_tool/dns_lookup.py google.com

# Reverse lookup
python dns_tool/dns_lookup.py 8.8.8.8 --reverse
```

### 3. Hash Cracker - Password Security
```bash
# Create a test wordlist
echo -e "password\n123456\nadmin\nletmein" > test_wordlist.txt

# Hash to crack (MD5 of "password")
python hash_cracker/cracker.py 5f4dcc3b5aa765d61d8327deb882cf99 \
  -w test_wordlist.txt -a md5

# Try brute force (small passwords only!)
python hash_cracker/cracker.py 5f4dcc3b5aa765d61d8327deb882cf99 \
  -m brute -l 3 -a md5
```

### 4. Phishing URL Detector - Security Awareness
```bash
# Test a legitimate site
python phishing_detector/detector.py "https://google.com"

# Test a suspicious URL
python phishing_detector/detector.py "http://g00gle.com.suspicious-site.tk/login"

# Test a URL shortener
python phishing_detector/detector.py "https://bit.ly/xyz123"
```

### 5. Vulnerability Scanner - Security Auditing
```bash
# Scan Python packages for vulnerabilities
python vuln_scanner/scanner.py --python

# Scan system packages (macOS)
python vuln_scanner/scanner.py --system brew

# Complete scan
python vuln_scanner/scanner.py --all
```

### 6. Metadata Scrubber - Privacy Protection
```bash
# First, create a test image (or use your own)
# Then view its metadata
python metadata_scrubber/scrubber.py -i your_photo.jpg -m view

# Remove all metadata
python metadata_scrubber/scrubber.py -i your_photo.jpg \
  -o cleaned_photo.jpg -m remove
```

### 7. Steganography - Covert Communications
```bash
# Hide a secret message in an image
python steganography/stego.py -i cover_image.png -m encode \
  -t "Secret message for demo" -o secret_image.png

# Retrieve the message
python steganography/stego.py -i secret_image.png -m decode

# With password protection
python steganography/stego.py -i cover.png -m encode \
  -t "Password protected message" -o secret.png -p "mypassword"

python steganography/stego.py -i secret.png -m decode -p "mypassword"
```

### 8. Network Traffic Analyzer - Network Security
```bash
# Capture and analyze network traffic (requires sudo)
sudo python network_analyzer/traffic_analyzer.py -c 50

# Filter specific traffic
sudo python network_analyzer/traffic_analyzer.py \
  -f "tcp port 443" -c 100 -o https_traffic.csv

# Monitor DNS traffic
sudo python network_analyzer/traffic_analyzer.py \
  -f "udp port 53" -c 200
```

### 9. Keylogger - Understanding Threats (Educational Only!)
```bash
# WARNING: Only on your own system!
python keylogger/logger.py
# Type some text, then press F12 to stop
# Check keylog.txt for captured keys
```

## 📚 Educational Use Cases

### For Students:
1. **Cryptography Lab**: Use Caesar Cipher to understand encryption basics
2. **Network Analysis**: Capture your own browsing traffic to see protocols
3. **Password Security**: Learn why strong passwords matter with hash cracker
4. **Privacy Awareness**: See what metadata your photos contain
5. **Phishing Defense**: Train yourself to spot suspicious URLs

### For Educators:
1. **Demonstrations**: Show real-time packet capture in networking classes
2. **Security Awareness**: Demonstrate phishing techniques safely
3. **Hands-on Labs**: Students can modify and extend these tools
4. **CTF Practice**: Use these as starting points for challenges

## 🔒 Security & Ethics

### ✅ Acceptable Use:
- Personal learning and experimentation
- Academic research with proper authorization
- Controlled lab environments
- CTF competitions and practice platforms
- Security testing on your own systems

### ❌ Prohibited Use:
- Unauthorized access to any system
- Intercepting others' communications
- Violating privacy laws
- Malicious intent of any kind
- Testing without explicit permission

## 🎓 Project Structure

```
CyberSecurity-Demos/
├── caesar_cipher/        # Cryptography basics
├── dns_tool/            # Network reconnaissance
├── hash_cracker/        # Password analysis
├── keylogger/           # Threat demonstration
├── metadata_scrubber/   # Privacy tools
├── network_analyzer/    # Traffic analysis
├── phishing_detector/   # Social engineering defense
├── steganography/       # Covert communications
├── vuln_scanner/        # Security auditing
├── README.md           # Main documentation
├── requirements.txt    # Dependencies
├── setup.sh           # Quick setup script
└── LICENSE            # MIT License
```

## 📝 Assessment Criteria

This project demonstrates:
- ✅ **Technical Skills**: Python programming, networking, cryptography
- ✅ **Security Knowledge**: Understanding of common attacks and defenses
- ✅ **Best Practices**: Code organization, documentation, error handling
- ✅ **Ethics**: Clear disclaimers and responsible use guidelines
- ✅ **Completeness**: 9 fully functional tools with examples

## 🔧 Troubleshooting

### Permission Errors (Network Analyzer)
```bash
# On macOS/Linux, use sudo:
sudo python network_analyzer/traffic_analyzer.py
```

### Missing Dependencies
```bash
# Reinstall all dependencies:
pip install -r requirements.txt --upgrade
```

### Scapy Issues on macOS
```bash
# Install libpcap:
brew install libpcap
```

## 📖 Further Learning

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Cybrary Free Courses](https://www.cybrary.it/)
- [HackTheBox](https://www.hackthebox.com/) - Practice CTF challenges
- [OverTheWire](https://overthewire.org/) - Wargames for beginners

## 🎯 Future Enhancements

Potential additions for extended projects:
- MAC Address Spoofer (Linux/Windows compatibility)
- File Integrity Monitor (checksum-based monitoring)
- Security News Scraper (automated threat intelligence)
- Simple Port Scanner (network service discovery)
- Password Strength Analyzer (ZXCVBN implementation)

## 📧 Academic Integrity

This project is meant to be a learning resource. If you use it for academic purposes:
- Cite this repository appropriately
- Understand the code, don't just copy it
- Add your own improvements and insights
- Follow your institution's academic integrity policies

---

**Remember**: These tools are educational. Always act ethically and legally!
