import os
import sys
import subprocess

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    print("=" * 60)
    print("       🛡️  NAFORE SECURITY TOOLS - Suite de Sécurité 🛡️")
    print("=" * 60)
    print(" Un ensemble d'outils pour l'analyse réseau et web.")
    print(" Compatible Windows, Linux et macOS.")
    print("=" * 60)

def run_tool(script_path, target=None):
    """Exécute un outil en tant que processus séparé."""
    cmd = [sys.executable, script_path]
    if target:
        cmd.append(target)
    
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"
[!] Erreur lors de l'exécution de l'outil : {e}")
    except KeyboardInterrupt:
        print("
[!] Exécution interrompue par l'utilisateur.")

def main():
    # Chemins vers les outils
    tools = {
        "1": ("Scanner de Ports", "tools/network/port_scanner.py"),
        "2": ("Analyseur de Vulnérabilités Web", "tools/web/vuln_analyzer.py"),
        "3": ("Outil de Reconnaissance (OSINT)", "tools/recon/recon_tool.py"),
        "4": ("Sniffer de Paquets TCP", "tools/network/sniffer.py"),
    }

    while True:
        clear_screen()
        print_banner()
        print("
Menu Principal :")
        for key, value in tools.items():
            print(f" [{key}] {value[0]}")
        print(" [Q] Quitter")
        print("
" + "=" * 60)
        
        choice = input("Choisissez une option : ").strip().upper()
        
        if choice == 'Q':
            print("
Merci d'avoir utilisé Nafore Security Tools. À bientôt !")
            break
        
        if choice in tools:
            tool_name, tool_path = tools[choice]
            print(f"
Lancement de : {tool_name}...")
            
            # Demander une cible si l'outil n'est pas le sniffer
            target = None
            if choice != "4":
                target = input(f"Entrez la cible (IP ou domaine) pour {tool_name} : ").strip()
                if not target:
                    print("[!] Cible requise. Retour au menu.")
                    continue
            
            # Construction du chemin absolu pour éviter les erreurs de répertoire
            full_path = os.path.join(os.path.dirname(__file__), tool_path)
            
            run_tool(full_path, target)
            
            input("
Appuyez sur Entrée pour revenir au menu...")
        else:
            print("
[!] Option invalide, veuillez réessayer.")
            input("Appuyez sur Entrée pour continuer...")

if __name__ == "__main__":
    main()
