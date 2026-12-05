# kubernetes-microservices-project
<<<<<<< HEAD

api-commandes → api-produits, avec autoscaling (HPA) sur kind.

## Lancer
```bash
kind create cluster --config kind-config.yaml
./deploy.sh
```

## Tester
```bash
kubectl port-forward svc/api-commandes 5000:80 &
kubectl port-forward svc/api-produits 5001:80 &

curl http://localhost:5000/        # commandes -> produits
curl http://localhost:5001/        # produits
```

## Tester l'autoscaling
Terminal 1 :
```bash
kubectl get hpa -w
```
Terminal 2 (génère du CPU sur api-produits depuis l'intérieur du cluster) :
```bash
kubectl run load --rm -it --image=busybox --restart=Never -- /bin/sh -c \
  "while true; do wget -q -O- http://api-produits/load > /dev/null; done"
```
api-produits doit passer de 2 à 5 pods, puis redescendre ~2 min après l'arrêt (Ctrl+C).
=======
>>>>>>> 15d6fe41732177a3237c2d2d9f8672807865bfa6
