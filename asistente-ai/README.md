# Asistente AI (MVP)

Chatbot web mínimo para la app de predicción de solventes verdes para polímeros orgánicos.
El usuario escribe un mensaje, el backend (Flask) lo envía a la API de Claude con un system prompt sencillo y la respuesta aparece en pantalla.

## Estructura

```
asistente-ai/
├── app.py              # Backend Flask + llamada a la API de Claude
├── templates/
│   └── index.html      # Interfaz del chat (HTML + CSS + JS)
├── requirements.txt    # Dependencias de Python
├── .env.example        # Plantilla de variables de entorno
└── .gitignore
```

## Cómo correrlo (Python 3.10 o superior)

macOS / Linux:

```bash
cd asistente-ai
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # luego edita .env y pega tu ANTHROPIC_API_KEY
python app.py
```

Windows (PowerShell):

```powershell
cd asistente-ai
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env    # luego edita .env y pega tu ANTHROPIC_API_KEY
python app.py
```

Abre http://localhost:5000 en tu navegador.

## Variables de entorno (.env)

| Variable | Obligatoria | Descripción |
|---|---|---|
| `ANTHROPIC_API_KEY` | Sí (salvo que uses `ant auth login`) | Tu clave de la API, de https://platform.claude.com/settings/keys |
| `CLAUDE_MODEL` | No | Modelo a usar. Por defecto `claude-opus-5-5` |

Nunca subas tu archivo `.env` a GitHub (ya está en `.gitignore`).
