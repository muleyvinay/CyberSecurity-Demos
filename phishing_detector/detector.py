#!/usr/bin/env python33
import argparse
import re
import sys
from urllib.parse import urlparse

try:
    import requests
except ImportError:
    print("Error: 'requests' library is required. Please install it using: pip install requests")
    sys.exit(1)

# Common phishing indicators
SUSPICIOUS_TLDS = ['.tk', '.ml', '.ga', '.cf', '.gq', '.xyz', '.top', '.work', '.click']
TRUSTED_DOMAINS = ['google.com', 'facebook.com', 'amazon.com', 'microsoft.com', 'apple.com']
URL_SHORTENERS = ['bit.ly', 'tinyurl.com', 'goo.gl', 't.co', 'ow.ly']

def check_suspicious_tld(url):
    """Check if URL uses a suspicious TLD"""
    parsed = urlparse(url)
    domain = parsed.netloc.lower()
    
    for tld in SUSPICIOUS_TLDS:
        if domain.endswith(tld):
            return True, f"Uses suspicious TLD: {tld}"
    return False, None

def check_typosquatting(url):
    """Check for typosquatting of popular domains"""
    parsed = urlparse(url)
    domain = parsed.netloc.lower()
    
    # Remove 'www.' prefix
    domain = domain.replace('www.', '')
    
    for trusted in TRUSTED_DOMAINS:
        # Check for similar domains
        if domain != trusted and trusted.replace('.', '') in domain.replace('.', ''):
            return True, f"Possible typosquatting of {trusted}"
        
        # Check for extra characters
        if trusted in domain and domain != trusted:
            return True, f"Suspicious variation of {trusted}"
    
    return False, None

def check_url_shortener(url):
    """Check if URL uses a URL shortener"""
    parsed = urlparse(url)
    domain = parsed.netloc.lower()
    
    for shortener in URL_SHORTENERS:
        if shortener in domain:
            return True, f"Uses URL shortener: {shortener}"
    return False, None

def check_ip_address(url):
    """Check if URL uses IP address instead of domain"""
    parsed = urlparse(url)
    domain = parsed.netloc
    
    # Simple IP address pattern
    ip_pattern = r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}'
    if re.match(ip_pattern, domain):
        return True, "Uses IP address instead of domain name"
    return False, None

def check_excessive_subdomains(url):
    """Check for excessive subdomain usage"""
    parsed = urlparse(url)
    domain = parsed.netloc.lower()
    
    subdomain_count = domain.count('.')
    if subdomain_count > 3:
        return True, f"Excessive subdomains ({subdomain_count} dots)"
    return False, None

def check_suspicious_keywords(url):
    """Check for suspicious keywords in URL"""
    suspicious_words = ['login', 'verify', 'account', 'secure', 'update', 'confirm', 
                       'banking', 'suspend', 'urgent', 'alert', 'unlock']
    
    url_lower = url.lower()
    found_words = [word for word in suspicious_words if word in url_lower]
    
    if found_words:
        return True, f"Contains suspicious keywords: {', '.join(found_words)}"
    return False, None

def check_https(url):
    """Check if URL uses HTTPS"""
    if not url.startswith('https://'):
        return True, "Does not use HTTPS"
    return False, None

def analyze_url(url):
    """Analyze URL for phishing indicators"""
    print(f"\n🔍 Analyzing URL: {url}")
    print("="*60)
    
    risk_score = 0
    max_score = 100
    findings = []
    
    # Run all checks
    checks = [
        (check_https, 15),
        (check_suspicious_tld, 20),
        (check_typosquatting, 25),
        (check_url_shortener, 10),
        (check_ip_address, 20),
        (check_excessive_subdomains, 10),
        (check_suspicious_keywords, 15)
    ]
    
    for check_func, weight in checks:
        is_suspicious, message = check_func(url)
        if is_suspicious:
            risk_score += weight
            findings.append(f"🚨 {message} (+{weight} risk)")
        else:
            findings.append(f"✅ {check_func.__name__.replace('check_', '').replace('_', ' ').title()}")
    
    # Display findings
    print("\n📋 Analysis Results:")
    print("-"*60)
    for finding in findings:
        print(f"  {finding}")
    
    # Calculate and display risk score
    print("\n" + "="*60)
    print(f"🎯 RISK SCORE: {risk_score}/{max_score}")
    
    if risk_score >= 50:
        status = "🔴 HIGH RISK - Likely Phishing"
        recommendation = "❌ DO NOT visit this URL or enter any credentials!"
    elif risk_score >= 25:
        status = "🟡 MEDIUM RISK - Suspicious"
        recommendation = "⚠️  Exercise extreme caution. Verify the source before proceeding."
    else:
        status = "🟢 LOW RISK - Appears Safe"
        recommendation = "✅ URL appears relatively safe, but always verify important links."
    
    print(f"📊 Status: {status}")
    print(f"💡 Recommendation: {recommendation}")
    print("="*60)

def main():
    parser = argparse.ArgumentParser(description="Phishing URL Detector")
    parser.add_argument("url", help="URL to analyze")
    parser.add_argument("-v", "--verbose", action="store_true", help="Show detailed analysis")
    
    args = parser.parse_args()
    
    # Add protocol if missing
    url = args.url
    if not url.startswith(('http://', 'https://')):
        url = 'http://' + url
    
    print("="*60)
    print("🎣 Phishing URL Detector")
    print("="*60)
    
    analyze_url(url)

if __name__ == "__main__":
    main()
