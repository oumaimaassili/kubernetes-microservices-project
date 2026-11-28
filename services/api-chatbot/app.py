from flask import Flask, request, jsonify, send_from_directory
from groq import Groq
from urllib.request import urlopen
import os
import json

app = Flask(__name__)

PRODUCT_URL = os.environ.get("PRODUCT_URL", "http://api-produits")
ORDERS_URL = os.environ.get("ORDERS_URL", "http://api-commandes")
GROQ_MODEL = os.environ.get("GROQ_MODEL", "openai/gpt-oss-20b")


# 1. Communication avec les microservices

def get_service_data(url):
    try:
        with urlopen(url, timeout=5) as response:
            return json.loads(response.read().decode("utf-8"))
    except Exception as error:
        return {"error": str(error)}


def get_products():
    return get_service_data(PRODUCT_URL)


def get_orders():
    return get_service_data(ORDERS_URL)


# 2. Outils disponibles pour l'agent IA

AGENT_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_products",
            "description": "Recuperer les produits depuis api-produits",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_orders",
            "description": "Recuperer les commandes depuis api-commandes",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
                "additionalProperties": False
            }
        }
    }
]


# 3. Execution des outils

def execute_tool(tool_name):
    if tool_name == "get_products":
        return get_products()

    if tool_name == "get_orders":
        return get_orders()

    return {"error": "Outil inconnu"}


# 4. Agent IA

def run_agent(question):

    api_key = os.environ.get("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY non configuree")

    client = Groq(api_key=api_key)

    messages = [
        {
            "role": "system",
            "content": (
                "Tu es un agent IA pour une application de gestion "
                "des produits et commandes. "
                "Tu disposes de deux outils : get_products et get_orders. "
                "Choisis toi-meme les outils necessaires selon la question. "
                "Pour les produits, utilise get_products. "
                "Pour les commandes, utilise get_orders. "
                "Pour les deux, utilise les deux outils. "
                "Pour une salutation ou une question generale, "
                "reponds directement sans appeler les outils. "
                "N'invente aucune information. "
                "Utilise uniquement les resultats des outils. "
                "Reponds en francais de facon claire et concise."
            )
        },
        {
            "role": "user",
            "content": question
        }
    ]

    used_tools = []

    for iteration in range(5):

        completion = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            tools=AGENT_TOOLS,
            tool_choice="auto",
            temperature=0.2,
            max_completion_tokens=3000
        )

        assistant_message = completion.choices[0].message

        if not assistant_message.tool_calls:
            return {
                "answer": assistant_message.content or "",
                "tools_used": used_tools,
                "iterations": iteration + 1
            }

        messages.append(
            assistant_message.model_dump(exclude_none=True)
        )

        for tool_call in assistant_message.tool_calls:

            tool_name = tool_call.function.name

            if tool_name not in ["get_products", "get_orders"]:
                result = {"error": "Outil non autorise"}
            else:
                result = execute_tool(tool_name)

            used_tools.append(tool_name)

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result, ensure_ascii=False)
            })

    raise RuntimeError("Nombre maximal d'iterations atteint")


# 5. Routes Flask

@app.route("/health")
def health():
    return jsonify(
        status="ok",
        service="api-chatbot",
        mode="agent"
    ), 200


@app.route("/")
def home():
    return jsonify(
        service="api-chatbot",
        status="running",
        mode="agent",
        model=GROQ_MODEL
    )


@app.route("/ui")
def ui():
    return send_from_directory("static", "dashboard.html")


@app.route("/api/data")
def api_data():

    output = {}

    for key, function in [
        ("produits", get_products),
        ("commandes", get_orders)
    ]:

        data = function()

        up = not (
            isinstance(data, dict)
            and "error" in data
        )

        output[key] = {
            "up": up,
            "data": data if up else None
        }

    return jsonify(output)


# 6. Chat avec l'agent IA

@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json(silent=True) or {}
    question = data.get("question", "").strip()

    if not question:
        return jsonify(error="La question est obligatoire"), 400

    if len(question) > 1000:
        return jsonify(error="Question trop longue"), 400

    try:
        result = run_agent(question)

        return jsonify(
            question=question,
            answer=result["answer"],
            model=GROQ_MODEL,
            agent="active",
            tools_used=result["tools_used"],
            iterations=result["iterations"],
            sources=result["tools_used"]
        )

    except Exception:
        app.logger.exception("Erreur pendant l'execution de l'agent")

        return jsonify(
            error="Erreur pendant l'execution de l'agent IA"
        ), 502


# 7. Demarrage du serveur

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
