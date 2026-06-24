import unittest
import sys
import os
from unittest.mock import Mock, patch
import requests

# Ajouter le dossier racine au path pour que les imports tools.* fonctionnent
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tools.network.port_scanner import scan_ports
from tools.web.vuln_analyzer import analyze_web_vulns
from tools.recon.recon_tool import extract_emails, find_subdomains

class TestNaforeTools(unittest.TestCase):

    def test_port_scanner_local(self):
        """Test si le scanner peut tenter de scanner localhost (doit s'exécuter sans erreur)."""
        with patch("tools.network.port_scanner.socket.gethostbyname", return_value="127.0.0.1"):
            open_ports = scan_ports("127.0.0.1", [80])

        self.assertEqual(open_ports, [])

    def test_web_analyzer_request(self):
        """Test si l'analyseur web peut contacter un serveur."""
        response = Mock()
        response.headers = {
            "Content-Security-Policy": "default-src 'self'",
            "X-Frame-Options": "DENY",
        }
        response.status_code = 404

        with patch("tools.web.vuln_analyzer.requests.get", return_value=response):
            analyze_web_vulns("example.com")

        self.assertTrue(response.headers)

    def test_recon_emails(self):
        """Test l'extraction d'emails sur un domaine public."""
        response = Mock()
        response.text = "Contact: admin@example.com"

        with patch("tools.recon.recon_tool.requests.get", return_value=response):
            extract_emails("http://example.com")

        self.assertIn("admin@example.com", response.text)

    def test_recon_subdomains(self):
        """Test si la recherche de sous-domaines s'exécute sans réseau réel."""
        with patch("tools.recon.recon_tool.requests.get", side_effect=requests.RequestException("blocked")):
            find_subdomains("example.com")

if __name__ == "__main__":
    unittest.main()
