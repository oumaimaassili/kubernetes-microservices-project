# ia-cyberdefense-mcp

## Agent IA pour la Cyberdéfense avec MCP

## 📌 Description

Agent IA local dédié à la surveillance réseau et à l'analyse des journaux
SSH, développé dans le cadre de mon Master en Systèmes de Réseaux et Cloud
Computing (2026).

## 🎯 Objectif

Détecter automatiquement les attaques par force brute et les scans TCP sur
un réseau, en s'appuyant sur un agent IA local plutôt que sur des règles
statiques classiques.

## 🛠️ Technologies utilisées

- **MCP (Model Context Protocol)** — orchestration des outils de l'agent
- **FastMCP** — framework Python pour construire le serveur MCP
- **LLaMA 3.2:3b** (via Ollama) — modèle de langage local pour l'analyse des logs
- **MCP Inspector** — validation et debug du pipeline
- **VS Code + extension Continue** — environnement de développement et tests

## ⚙️ Fonctionnement

1. Collecte des journaux SSH (tentatives de connexion, échecs, IP sources)
2. Analyse des patterns par l'agent IA via des outils MCP personnalisés
3. Détection des attaques par force brute et des scans TCP suspects
4. Génération d'alertes / rapport de synthèse

**Flux détaillé d'une requête :**

```
Utilisateur ─▶ Continue (VS Code) ─▶ Ollama (LLaMA 3.2:3b, port 11434)
                                            │
                                            ▼
                              Serveurs MCP (stdio)
                     ┌───────────────────┴───────────────────┐
              network_server.py                        log_server.py
           (surveillance réseau)                  (analyse logs SSH)
```

![Architecture générale](docs/screenshots/01-architecture-generale.png)

## 🔧 Outils MCP disponibles

**`network_server.py` — surveillance réseau**

| Outil MCP | Description |
|---|---|
| `scan_ports()` | Scanner TCP des ports ouverts d'un hôte (sans nmap, compatible Windows) |
| `ping_host()` | Vérification de la disponibilité d'un hôte avec temps de réponse |
| `check_connections()` | Listage des connexions `ESTABLISHED` actives avec détection de ports suspects |
| `get_network_stats()` | Statistiques réseau complètes (octets, paquets, erreurs, pertes) |
| `network_security_summary()` | Rapport de sécurité réseau consolidé |

**`log_server.py` — analyse de logs**

| Outil MCP | Description |
|---|---|
| `parse_auth_logs()` | Lecture des N dernières lignes du log SSH avec extraction des échecs |
| `detect_bruteforce()` | Identification des IPs ayant dépassé un seuil de tentatives |
| `get_failed_logins()` | Classement des comptes les plus ciblés |
| `search_log_pattern()` | Recherche par expression régulière dans un fichier de log |

## 🚀 Installation

```bash
git clone https://github.com/oumaimaassili/ia-cyberdefense-mcp.git
cd ia-cyberdefense-mcp

python -m venv venv
venv\Scripts\activate        # Windows

pip install fastmcp psutil requests fastapi uvicorn

ollama pull llama3.2:3b
ollama serve
```

## 🔐 Configuration

Copiez le modèle générique et adaptez-le à votre machine :

```bash
cp config.example.yaml config.yaml
```

```yaml
mcpServers:
  - name: network-security
    command: /chemin/vers/votre/venv/Scripts/python.exe
    args:
      - /chemin/vers/votre/network_server.py
```

> ⚠️ `config.yaml` est ignoré par Git — il contient un chemin absolu propre
> à votre machine et ne doit jamais être publié.

## ▶️ Utilisation

**Démarrer un serveur MCP :**
```bash
python network_server.py
```

**Tester avec MCP Inspector, indépendamment du LLM :**
```bash
npx @modelcontextprotocol/inspector python network_server.py
# Interface sur http://localhost:6274
```

**Via Continue (VS Code) :** demandez en langage naturel, par ex.
*"scanne les ports de 127.0.0.1"* — l'agent choisit automatiquement l'outil
MCP approprié.

## 🖼️ Captures d'écran

Disponibles dans [`docs/screenshots/`](docs/screenshots) :
- Installation et test d'Ollama
- Configuration de Continue
- MCP Inspector (liste des outils, exécution de `scan_ports`)
- Scénarios en conditions réelles via Continue (`scan_ports`, `ping_host`)

## 📊 Résultats

- **Scan de ports sur `127.0.0.1`** : 2 ports ouverts détectés — `135/MSRPC` et `445/SMB`.
- **`ping_host` vers `google.com`** : hôte joignable, résolution DNS confirmée.
- **Analyse de logs SSH simulés** : IPs suspectes détectées au-delà du seuil
  de tentatives, ciblant des comptes classiques (`root`, `admin`, `oracle`, etc.).
- Détection automatisée sans intervention manuelle.
- Pipeline validé avec MCP Inspector.

## 🧗 Difficultés rencontrées

- **Configuration du client MCP** : nécessité d'un chemin absolu vers
  l'exécutable Python du venv dans `config.yaml`.
- **Choix du modèle** : Mistral était envisagé, LLaMA 3.2:3b (2 Go) a été
  retenu pour sa légèreté sur la machine de développement.

## 🔭 Pistes d'amélioration

- [ ] Ajouter `log_server.py` à la configuration Continue.
- [ ] Blocage automatique des IPs suspectes (API Windows Firewall).
- [ ] Tableau de bord web temps réel (FastAPI + WebSocket).
- [ ] Détection d'autres vecteurs (scan UDP, ARP spoofing).
- [ ] Modèle plus puissant (Mistral 7B, LLaMA 3.1 8B).
- [ ] Persistance des alertes (SQLite).

## 📬 Contact

Oumaima Assili — assilioumaima47@gmail.com — LinkedIn
