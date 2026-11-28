# Microservices Architecture with AI Agent and Kubernetes

## 1. Project Overview

This project aims to design and deploy a cloud-native application based on a microservices architecture, integrating an AI Agent capable of dynamically selecting and executing tools according to user requests.

The application allows users to interact with a product catalog, consult customer orders, and ask questions in natural language through an AI-powered interface.

The solution uses Docker for containerization and Kubernetes (Kind) for orchestration and deployment.

## 2. Project Objectives

- Design a distributed microservices architecture.
- Develop independent REST APIs.
- Enable communication between microservices.
- Integrate an AI Agent using Groq Function Calling.
- Implement dynamic tool selection based on user questions.
- Deploy and manage services using Kubernetes.
- Monitor application resources and configure autoscaling.

## 3. Global Architecture

The application consists of four main components:

| Component | Description |
|---|---|
| Frontend | Web interface and dashboard |
| API Produits | Product catalog management |
| API Commandes | Customer order management |
| API Chatbot / AI Agent | Natural language processing and tool orchestration |

## 4. AI Agent Architecture

The AI Agent is implemented using Python, Flask, Groq and Function Calling.

It can dynamically select the appropriate tools depending on the user's question.

### Available Tools

- `get_products()` : retrieves product information.
- `get_orders()` : retrieves customer order information.

### Agent Workflow

1. The user submits a question through the interface.
2. The AI Agent analyzes the request.
3. The model determines which tool or tools are needed.
4. The Agent executes the selected functions.
5. The results are sent back to the AI model.
6. The Agent generates a natural language response.

### Examples

| User question | Selected tool |
|---|---|
| What products are available? | `get_products()` |
| Show me the customer orders. | `get_orders()` |
| Analyze products and orders. | Both tools |
| Explain Docker and Kubernetes. | No business tool |

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | REST API development |
| Groq | AI model inference |
| Function Calling | Dynamic tool selection |
| Docker | Containerization |
| Kubernetes | Container orchestration |
| Kind | Local Kubernetes cluster |
| metrics-server | Resource metrics |
| HPA | Horizontal Pod Autoscaling |
| HTML, CSS, JavaScript | Frontend |
| Git and GitHub | Version control |

## 6. Project Structure

```text
kubernetes-microservices-project/
│
├── k8s/
│   ├── api-chatbot.yaml
│   ├── api-commandes.yaml
│   ├── api-produits.yaml
│   ├── api-produits-deployment.yaml
│   └── hpa.yaml
│
├── services/
│   ├── api-chatbot/
│   │   ├── app.py
│   │   ├── Dockerfile
│   │   ├── requirements.txt
│   │   └── static/
│   │       └── dashboard.html
│   │
│   ├── api-commandes/
│   │   ├── app.py
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   │
│   ├── api-produits/
│   │   ├── app.py
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   │
│   └── frontend/
│       ├── Dockerfile
│       ├── default.conf
│       └── index.html
│
├── kind-config.yaml
├── deploy.sh
└── README.md
```

## 7. Deployment

### Prerequisites

- Docker Desktop
- kubectl
- Kind
- Git
- Groq API key

### Clone the repository

```bash
git clone https://github.com/oumaimaassili/kubernetes-microservices-project.git
cd kubernetes-microservices-project
```

### Configure the Groq API Secret

```powershell
$env:GROQ_API_KEY = Read-Host "Enter your Groq API key"

kubectl create secret generic groq-secret `
  --from-literal="GROQ_API_KEY=$env:GROQ_API_KEY"
```

### Deploy Kubernetes resources

After creating the Kind cluster and loading the required Docker images:

```powershell
kubectl apply -f k8s/
```

### Verify deployment

```powershell
kubectl get pods
kubectl get services
kubectl get deployments
kubectl get hpa
```

### Access the application

Frontend:

```powershell
kubectl port-forward svc/frontend 8082:80
```

Open: http://localhost:8082

AI Agent API:

```powershell
kubectl port-forward svc/api-chatbot 5000:80
```

Health check: http://localhost:5000/health

## 8. Main Features

- Microservices-based application.
- REST API communication.
- Product and order management.
- AI Agent with Groq Function Calling.
- Dynamic selection and execution of tools.
- Natural language interaction.
- Docker containerization.
- Kubernetes deployment using Kind.
- Monitoring and horizontal autoscaling.

## 9. Future Improvements

- Add more tools to the AI Agent.
- Improve security and access control.
- Enhance microservices monitoring.
- Deploy the application on a remote Kubernetes cluster.
- Implement CI/CD using GitHub Actions.

## 10. Author

**Oumaima Assili**

Professional Master's Student in Systems, Networks and Cloud Computing

Faculty of Sciences of Sfax

Academic Project – 2026