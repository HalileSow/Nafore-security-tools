import requests
import re
import sys
from bs4 import BeautifulSoup

def extract_emails(url):
    """
    Extracts email addresses from a given URL using regex and BeautifulSoup.
    """
    print("-" * 50)
    print(f"Extracting emails from: {url}")
    print("-" * 50)
    
    try:
        response = requests.get(url, timeout=5)
        # Using regex to find emails in the page content
        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', response.text)
        
        if emails:
            print(f"\n[+] Found {len(emails)} email(s):")
            for email in set(emails): # Use set to remove duplicates
                print(f"  - {email}")
        else:
            print("\n[-] No emails found on this page.")
            
    except requests.RequestException as e:
        print(f"Error connecting to {url}: {e}")

def find_subdomains(domain):
    """
    Tries to find subdomains using a basic wordlist (simulated for this tool).
    """
    print("\n" + "-" * 50)
    print(f"Searching for subdomains of: {domain}")
    print("-" * 50)
    
    common_subdomains = ["www", "mail", "ftp", "dev", "staging", "api", "admin", "blog", "test"]
    found_subdomains = []
    
    for sub in common_subdomains:
        url = f"http://{sub}.{domain}"
        try:
            # We only check if the domain resolves/responds
            requests.get(url, timeout=2)
            print(f"  [FOUND] {url}")
            found_subdomains.append(url)
        except requests.RequestException:
            pass
            
    if not found_subdomains:
        print("\n[-] No common subdomains found.")
    else:
        print(f"\n[+] Found {len(found_subdomains)} subdomain(s).")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        target = "example.com"
        
    # If it's a full URL, extract the domain
    domain = target.replace("http://", "").replace("https://", "").split('/')[0]
    
    extract_emails(f"http://{domain}")
    find_subdomains(domain)
