# 🛡️ Nafore Security Tools

Nafore Security Tools est une suite d'outils de sécurité open-source conçue pour l'analyse réseau et l'audit de vulnérabilités web. Ce projet a été développé pour être multiplateforme et facile d'utilisation, permettant ainsi aux apprentis en cybersécurité et aux professionnels d'effectuer des tests rapides.

## 🚀 Fonctionnalités

La suite comprend quatre outils principaux :

### 1. 🌐 Scanner de Ports (Network Scanner)
- **Description** : Analyse les ports ouverts sur une adresse IP ou un nom d'hôte.
- **Fonctionnement** : Utilise des sockets TCP pour tenter de se connecter aux ports les plus communs. Effectue un "Banner Grabbing" pour identifier le service qui tourne sur le port.
- **Usage** : `python3 main.py` -> Option 1.

### 2. 🔍 Analyseur de Vulnérabilités Web (Web Vuln Analyzer)
- **Description** : Scanne un domaine pour détecter des configurations de sécurité manquantes.
- **Fonctionnement** : Vérifie la présence de headers de sécurité essentiels (CSP, X-Frame-Options, HSTS, etc.) et tente d'accéder à des fichiers sensibles commonly exposed (ex: `.env`, `.git/config`).
- **Usage** : `python3 main.py` -> Option 2.

### 3. 🕵️ Outil de Reconnaissance (OSINT Tool)
- **Description** : Collecte des informations publiques sur une cible.
- **Fonctionnement** : Extrait les adresses email présentes sur la page d'accueil et tente de découvrir des sous-domaines via une liste de mots-clés courants.
- **Usage** : `python3 main.py` -> Option 3.

### 4. 📦 Sniffer de Paquets (TCP Sniffer)
- **Description** : Capture le trafic TCP en temps réel.
- **Fonctionnement** : Utilise des sockets brutes (Raw Sockets) pour intercepter les paquets IP et afficher la source, la destination et la taille des données.
- **Note** : Nécessite des privilèges d'administrateur (`sudo` sur Linux/macOS).
- **Usage** : `python3 main.py` -> Option 4.

## 🛠️ Installation & Utilisation

### Pré-requis
- Python 3.x
- Bibliothèques requises : `requests`, `beautifulsoup4`

Installation des dépendances :
```bash
pip install requests beautifulsoup4
```

### Lancement
Pour lancer la suite d'outils, exécutez simplement le script principal :
```bash
python3 main.py
```

## ⚠️ Avertissement Légal
L'utilisation de ces outils à des fins malveillantes ou sur des systèmes sans autorisation est strictement interdite et illégale. Ce projet est fourni à des fins éducatives et de test de pénétration autorisé uniquement.

---
*Développé dans le cadre d'un apprentissage actif en cybersécurité.*
