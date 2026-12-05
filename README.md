# Application Microservices avec Kubernetes et Agent IA

Projet réalisé par **Oumaima Assili** et **Molka Mhadhbi**.

## Description

Ce projet est une application web composée de **microservices indépendants** déployés sur un cluster **Kubernetes (Kind)**.
Elle gère un catalogue de produits et des commandes clients, et intègre un **agent IA (chatbot)** basé sur le modèle **Groq**. L'agent récupère les données des autres services et répond en langage naturel aux questions de l'utilisateur (existence d'un produit, nombre de produits, analyse globale produits/commandes).

**Points clés :**
- Haute disponibilité : plusieurs Pods par service (réplication)
- Scalabilité : autoscaling avec HPA (API Produits de 2 à 5 Pods)
- Microservices indépendants, conteneurisés avec Docker
- Tableau de bord web avec assistant IA intégré

## Architecture

![Architecture du projet](docs/architecture.png)

| Composant | Technologie | Rôle | Pods |
|---|---|---|---|
| Frontend | Nginx | Interface web et routage | - |
| API Produits | Flask (Python) | Catalogue : laptop, phone, tablet | 2 à 5 (HPA) |
| API Commandes | Flask (Python) | Liste et détails des commandes | 2 |
| API Chatbot | Flask (Python) | Récupère les données et interroge Groq | 2 |
| Groq | Modèle d'IA (API) | Génération des réponses | externe |
| Kubernetes | Kind, HPA, metrics-server | Orchestration, réplication, autoscaling | - |

## Intégration de l'agent IA

1. **Configuration de Groq** : création d'un compte gratuit et obtention d'une clé API.
2. **Microservice Chatbot** : API Flask qui récupère les produits et commandes, envoie les données et la question à Groq, puis retourne la réponse.
3. **Déploiement sur Kubernetes** : image Docker, configuration YAML (2 Pods + Service) et déploiement avec `kubectl apply`.
4. **Intégration dans le Dashboard** : interface « Assistant » pour poser des questions et afficher les réponses de l'IA.

## Résultats

### Tableau de bord des microservices
Catalogue, commandes, disponibilité sur les 60 dernières secondes et assistant IA.

![Tableau de bord](docs/dashboard.png)

### Analyse de données par l'agent IA
L'agent compare les produits disponibles avec les commandes enregistrées et fournit une analyse globale. Le tableau de bord affiche aussi la répartition de charge entre les Pods.

![Analyse par l'agent IA](docs/analyse-agent.png)

## Structure du dépôt
.
├── services/
│ ├── api-produits/
│ ├── api-commandes/
│ ├── api-chatbot/
│ └── frontend/
├── k8s/ # Deployments, Services, HPA
├── docs/ # Schéma d'architecture et captures
├── deploy.sh
├── kind-config.yaml
└── README.md  

## Déploiement

```bash
kind create cluster --config kind-config.yaml
./deploy.sh
kubectl get pods
```

## Clé API Groq

Ne jamais publier la clé dans le code ni sur GitHub. Utiliser un Secret Kubernetes :

```bash
kubectl create secret generic groq-secret --from-literal=GROQ_API_KEY=VOTRE_CLE
```