import requests
import sys

def analyze_web_vulns(url):
    """
    Basic web vulnerability analyzer that checks for missing security headers
    and common sensitive files.
    """
    if not url.startswith('http'):
        url = 'http://' + url

    print("-" * 50)
    print(f"Analyzing URL: {url}")
    print("-" * 50)

    try:
        response = requests.get(url, timeout=5)
        headers = response.headers

        # 1. Check Security Headers
        security_headers = {
            "Content-Security-Policy": "Prevents XSS and data injection attacks.",
            "X-Frame-Options": "Prevents Clickjacking attacks.",
            "X-Content-Type-Options": "Prevents MIME-sniffing.",
            "Strict-Transport-Security": "Forces HTTPS connections.",
            "Referrer-Policy": "Controls how much referrer information is passed."
        }

        print("\n[+] Checking Security Headers:")
        for header, description in security_headers.items():
            if header in headers:
                print(f"  [OK] {header} is present.")
            else:
                print(f"  [MISSING] {header} - {description}")

        # 2. Check Server Header for info leakage
        server = headers.get("Server")
        if server:
            print(f"\n[!] Server Header found: {server} (Potential info leakage)")
        else:
            print("\n[OK] No Server header found.")

        # 3. Check for common sensitive files
        print("\n[+] Checking for sensitive files:")
        sensitive_files = [
            "/robots.txt",
            "/.env",
            "/.git/config",
            "/admin/",
            "/phpinfo.php",
            "/.htaccess"
        ]
        
        for file in sensitive_files:
            test_url = url.rstrip('/') + file
            try:
                res = requests.get(test_url, timeout=3)
                if res.status_code == 200:
                    print(f"  [FOUND] Sensitive file/dir exposed: {test_url}")
                else:
                    print(f"  [NOT FOUND] {file}")
            except requests.RequestException:
                print(f"  [ERROR] Could not check {file}")

    except requests.RequestException as e:
        print(f"Error connecting to {url}: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_url = sys.argv[1]
    else:
        target_url = "example.com"
    
    analyze_web_vulns(target_url)
