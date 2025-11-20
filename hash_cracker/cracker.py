import hashlib
import argparse
import time
import itertools
import string

def crack_hash_dictionary(target_hash, wordlist_path, algorithm, salt=""):
    print(f"[*] Starting Dictionary Attack on {target_hash} ({algorithm})...")
    start_time = time.time()
    count = 0
    
    try:
        with open(wordlist_path, 'r', encoding='latin-1') as f:
            for line in f:
                word = line.strip()
                count += 1
                
                # Apply salt if provided
                payload = salt + word # Prepend salt
                # You might want to support append salt too, but let's stick to one for now
                
                if algorithm == 'md5':
                    hashed = hashlib.md5(payload.encode()).hexdigest()
                elif algorithm == 'sha1':
                    hashed = hashlib.sha1(payload.encode()).hexdigest()
                elif algorithm == 'sha256':
                    hashed = hashlib.sha256(payload.encode()).hexdigest()
                else:
                    print("Unsupported algorithm")
                    return

                if hashed == target_hash:
                    end_time = time.time()
                    print(f"\n[+] Password Found: {word}")
                    print(f"[*] Time taken: {end_time - start_time:.2f} seconds")
                    print(f"[*] Hashes per second: {count / (end_time - start_time):.2f}")
                    return word
                
                if count % 100000 == 0:
                    print(f"[*] Checked {count} passwords...", end='\r')

    except FileNotFoundError:
        print(f"[-] Wordlist file not found: {wordlist_path}")
    
    print("\n[-] Password not found in wordlist.")

def crack_hash_brute(target_hash, algorithm, length, salt=""):
    print(f"[*] Starting Brute Force Attack on {target_hash} ({algorithm}) up to length {length}...")
    start_time = time.time()
    count = 0
    chars = string.ascii_lowercase + string.digits # Simplified charset
    
    for l in range(1, length + 1):
        for guess_tuple in itertools.product(chars, repeat=l):
            guess = "".join(guess_tuple)
            count += 1
            
            payload = salt + guess
            
            if algorithm == 'md5':
                hashed = hashlib.md5(payload.encode()).hexdigest()
            elif algorithm == 'sha1':
                hashed = hashlib.sha1(payload.encode()).hexdigest()
            elif algorithm == 'sha256':
                hashed = hashlib.sha256(payload.encode()).hexdigest()
            
            if hashed == target_hash:
                end_time = time.time()
                print(f"\n[+] Password Found: {guess}")
                print(f"[*] Time taken: {end_time - start_time:.2f} seconds")
                print(f"[*] Hashes per second: {count / (end_time - start_time):.2f}")
                return guess
    
    print("\n[-] Password not found with brute force.")

def main():
    parser = argparse.ArgumentParser(description="Simple Hash Cracker")
    parser.add_argument("hash", help="The hash to crack")
    parser.add_argument("-w", "--wordlist", help="Path to wordlist file (required for dictionary mode)")
    parser.add_argument("-a", "--algo", choices=['md5', 'sha1', 'sha256'], default='md5', help="Hash algorithm")
    parser.add_argument("-m", "--mode", choices=['dict', 'brute'], default='dict', help="Attack mode")
    parser.add_argument("-l", "--length", type=int, default=4, help="Max length for brute force (default: 4)")
    parser.add_argument("-s", "--salt", default="", help="Salt to prepend to the password")

    args = parser.parse_args()

    if args.mode == 'dict':
        if not args.wordlist:
            print("Error: Dictionary mode requires a wordlist file (-w)")
        else:
            crack_hash_dictionary(args.hash, args.wordlist, args.algo, args.salt)
    elif args.mode == 'brute':
        crack_hash_brute(args.hash, args.algo, args.length, args.salt)

if __name__ == "__main__":
    main()
