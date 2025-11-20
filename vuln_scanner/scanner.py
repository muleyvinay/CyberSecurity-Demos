#!/usr/bin/env python33
import subprocess
import json
import sys
import argparse

def check_pip_vulnerabilities():
    """Check Python packages for known vulnerabilities using pip-audit"""
    print("\n🔍 Scanning Python packages for vulnerabilities...")
    print("-" * 60)
    
    try:
        # First, try to import pip-audit
        result = subprocess.run(
            ['pip-audit', '--format', 'json'],
            capture_output=True,
            text=True
        )
        
        if result.returncode != 0 and "not found" in result.stderr:
            print("⚠️  pip-audit not found. Installing...")
            subprocess.run([sys.executable, '-m', 'pip', 'install', 'pip-audit'], check=True)
            result = subprocess.run(['pip-audit', '--format', 'json'], capture_output=True, text=True)
        
        if result.stdout:
            try:
                vulnerabilities = json.loads(result.stdout)
                if vulnerabilities.get('dependencies'):
                    print(f"\n⚠️  Found {len(vulnerabilities['dependencies'])} vulnerable packages:\n")
                    for vuln in vulnerabilities['dependencies']:
                        print(f"📦 Package: {vuln.get('name', 'Unknown')} v{vuln.get('version', 'Unknown')}")
                        for v in vuln.get('vulns', []):
                            print(f"   🔴 CVE: {v.get('id', 'N/A')}")
                            print(f"   📝 Description: {v.get('description', 'No description')[:100]}...")
                            print(f"   💡 Fixed in: {v.get('fix_versions', ['Unknown'])[0] if v.get('fix_versions') else 'No fix available'}")
                            print()
                else:
                    print("✅ No vulnerabilities found in Python packages!")
            except json.JSONDecodeError:
                print("✅ No vulnerabilities found!")
    
    except FileNotFoundError:
        print("❌ pip-audit not available. Install with: pip install pip-audit")
    except Exception as e:
        print(f"❌ Error running pip-audit: {e}")

def check_system_packages(package_manager):
    """Check system packages for outdated versions"""
    print(f"\n🔍 Checking system packages ({package_manager})...")
    print("-" * 60)
    
    try:
        if package_manager == 'brew':
            result = subprocess.run(['brew', 'outdated'], capture_output=True, text=True)
            if result.stdout.strip():
                print("⚠️  Outdated packages found:\n")
                print(result.stdout)
                print("\n💡 Update with: brew upgrade")
            else:
                print("✅ All Homebrew packages are up to date!")
        
        elif package_manager == 'apt':
            # Check if running on Linux with apt
            result = subprocess.run(['apt', 'list', '--upgradable'], capture_output=True, text=True)
            if result.stdout and len(result.stdout.split('\n')) > 1:
                print("⚠️  Upgradable packages found:\n")
                print(result.stdout)
                print("\n💡 Update with: sudo apt update && sudo apt upgrade")
            else:
                print("✅ All APT packages are up to date!")
        
        elif package_manager == 'yum':
            result = subprocess.run(['yum', 'check-update'], capture_output=True, text=True)
            if result.returncode == 100:  # Updates available
                print("⚠️  Updates available:\n")
                print(result.stdout)
                print("\n💡 Update with: sudo yum update")
            else:
                print("✅ All YUM packages are up to date!")
    
    except FileNotFoundError:
        print(f"❌ {package_manager} not found on this system")
    except Exception as e:
        print(f"❌ Error checking {package_manager}: {e}")

def display_recommendations():
    """Display security recommendations"""
    print("\n" + "="*60)
    print("🛡️  Security Recommendations")
    print("="*60)
    print("""
1. Keep all software up to date regularly
2. Use virtual environments for Python projects
3. Review dependencies before installing
4. Enable automatic security updates where possible
5. Monitor CVE databases for critical vulnerabilities
6. Use tools like Dependabot or Snyk for continuous monitoring
""")

def main():
    parser = argparse.ArgumentParser(description="Simple Vulnerability Scanner")
    parser.add_argument("-p", "--python", action="store_true", help="Scan Python packages only")
    parser.add_argument("-s", "--system", choices=['brew', 'apt', 'yum'], help="Scan system packages")
    parser.add_argument("-a", "--all", action="store_true", help="Scan everything")
    
    args = parser.parse_args()
    
    print("="*60)
    print("🔒 Vulnerability Scanner")
    print("="*60)
    
    if args.all or args.python or (not args.system and not args.python):
        check_pip_vulnerabilities()
    
    if args.all or args.system:
        package_manager = args.system if args.system else 'brew'  # Default to brew on macOS
        check_system_packages(package_manager)
    
    display_recommendations()

if __name__ == "__main__":
    main()
