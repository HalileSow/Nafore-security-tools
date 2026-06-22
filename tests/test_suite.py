import unittest
import socket
import sys
import os

# Ajouter le dossier racine au path pour que les imports tools.* fonctionnent
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.network.port_scanner import scan_ports
from tools.web.vuln_analyzer import analyze_web_vulns
from tools.recon.recon_tool import extract_emails, find_subdomains

class TestNaforeTools(unittest.TestCase):

    def test_port_scanner_local(self):
        """Test si le scanner peut tenter de scanner localhost (doit s'exécuter sans erreur)."""
        try:
            # On scanne juste un port pour tester la logique
            scan_ports("127.0.0.1", [80])
            success = True
        except Exception as e:
            print(f"Port Scanner Test Failed: {e}")
            success = False
        self.assertTrue(success)

    def test_web_analyzer_request(self):
        """Test si l'analyseur web peut contacter un serveur."""
        try:
            analyze_web_vulns("example.com")
            success = True
        except Exception as e:
            print(f"Web Analyzer Test Failed: {e}")
            success = False
        self.assertTrue(success)

    def test_recon_emails(self):
        """Test l'extraction d'emails sur un domaine public."""
        try:
            extract_emails("http://example.com")
            success = True
        except Exception as e:
            print(f"Recon Tool Test Failed: {e}")
            success = False
        self.assertTrue(success)

if __name__ == "__main__":
    unittest.main()
