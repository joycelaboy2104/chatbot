"""Asistente AI - MVP de chatbot con la API de Claude (Anthropic)."""

import os

import anthropic
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

load_dotenv()  # lee las variables del archivo .env

MODEL = os.getenv("CLAUDE_MODEL", "claude-opus-5-5")

SYSTEM_PROMPT = (
    "Eres «Asistente AI», el asistente de una aplicación de predicción de "
    "solventes verdes para la disolución de polímeros orgánicos. Ayudas con "
    "química de polímeros, parámetros de solubilidad de Hansen (HSP), química "
    "verde y selección de solventes sostenibles. Responde en el idioma del "
    "usuario, de forma clara y breve. Si no estás seguro de un dato, dilo."
)

app = Flask(__name__)
client = anthropic.Anthropic()  # usa ANTHROPIC_API_KEY o tu sesión de `ant auth login`


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    messages = data.get("messages", [])

    # Validación mínima: lista de {"role": "user"|"assistant", "content": "texto"}
    clean = [
        {"role": m["role"], "content": str(m["content"])}
        for m in messages
        if isinstance(m, dict) and m.get("role") in ("user", "assistant") and m.get("content")
    ]
    if not clean or clean[-1]["role"] != "user":
        return jsonify({"error": "Falta el mensaje del usuario."}), 400

    try:
        response = client.beta.messages.create(
            model=MODEL,
            max_tokens=16000,
            system=SYSTEM_PROMPT,
            messages=clean,
            output_config={"effort": "low"},  # respuestas rápidas para chat
            # Si el modelo rechaza una petición por un filtro de seguridad,
            # la API reintenta automáticamente con otro modelo adecuado.
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
        )
    except anthropic.AuthenticationError:
        return jsonify({"error": "Clave de API inválida o ausente. Revisa tu .env."}), 401
    except anthropic.RateLimitError:
        return jsonify({"error": "Demasiadas solicitudes. Espera un momento."}), 429
    except anthropic.APIStatusError as e:
        return jsonify({"error": f"Error de la API ({e.status_code}): {e.message}"}), 502
    except anthropic.APIConnectionError:
        return jsonify({"error": "No se pudo conectar con la API de Claude."}), 503

    if response.stop_reason == "refusal":
        return jsonify({"reply": "Lo siento, no puedo ayudar con esa solicitud."})

    reply = "".join(block.text for block in response.content if block.type == "text")
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
