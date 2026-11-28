#!/usr/bin/env bash
set -euo pipefail
CLUSTER="${1:-kind}"

docker build -t api-produits:1.0.0  ./services/api-produits
docker build -t api-commandes:1.0.0 ./services/api-commandes

kind load docker-image api-produits:1.0.0 api-commandes:1.0.0 --name "$CLUSTER"

# metrics-server (nécessaire aux HPA) + flag requis sur kind
if ! kubectl get deploy metrics-server -n kube-system >/dev/null 2>&1; then
  kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
  kubectl patch -n kube-system deployment metrics-server --type=json \
    -p '[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'
fi

kubectl apply -f k8s/
kubectl rollout restart deployment/api-produits deployment/api-commandes
kubectl get pods
echo "Test : kubectl port-forward svc/api-commandes 5000:80  puis curl http://localhost:5000/"
