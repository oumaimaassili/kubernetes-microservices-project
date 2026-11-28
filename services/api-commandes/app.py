
from flask import Flask, jsonify
import socket
import os
import json
from urllib.request import urlopen

app = Flask(__name__)

PRODUCT_URL = os.environ.get("PRODUCT_URL", "http://api-produits")
PRODUCT_TIMEOUT = float(os.environ.get("PRODUCT_TIMEOUT_SECONDS", "3"))

# Données de démonstration des commandes
orders = [
    {
        "id": 1,
        "client": "Client A",
        "products": ["laptop"],
        "quantity": 1,
        "status": "En cours"
    },
    {
        "id": 2,
        "client": "Client B",
        "products": ["phone", "tablet"],
        "quantity": 2,
        "status": "Livrée"
    },
    {
        "id": 3,
        "client": "Client C",
        "products": ["laptop", "phone"],
        "quantity": 2,
        "status": "En attente"
    }
]


@app.route("/")
def home():
    try:
        with urlopen(PRODUCT_URL, timeout=PRODUCT_TIMEOUT) as r:
            products = json.loads(r.read())
    except Exception as e:
        return jsonify(
            service="api-commandes",
            pod=socket.gethostname(),
            error=str(e)
        ), 503

    return jsonify(
        service="api-commandes",
        pod=socket.gethostname(),
        reponse_produits=products,
        orders=orders,
        total_orders=len(orders)
    )


@app.route("/orders")
def get_orders():
    return jsonify(
        service="api-commandes",
        total_orders=len(orders),
        orders=orders
    )


@app.route("/health")
def health():
    return "ok", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
