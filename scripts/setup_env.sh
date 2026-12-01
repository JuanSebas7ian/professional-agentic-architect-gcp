#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "=== Configurando entorno: Google Cloud Professional Agentic Architect ==="

if command -v uv >/dev/null 2>&1; then
  echo "[1/3] Creando entorno virtual con uv..."
  uv venv .venv --python 3.12 2>/dev/null || uv venv .venv
  # shellcheck disable=SC1091
  source .venv/bin/activate
  echo "[2/3] Instalando google-adk, google-genai y pytest..."
  uv pip install --upgrade google-adk google-genai pytest pydantic
else
  echo "[1/3] uv no encontrado, usando python3 -m venv..."
  python3 -m venv .venv
  # shellcheck disable=SC1091
  source .venv/bin/activate
  echo "[2/3] Instalando google-adk, google-genai y pytest..."
  pip install --upgrade pip google-adk google-genai pytest pydantic
fi

echo "[3/3] Verificando gcloud CLI y variables de entorno..."
if command -v gcloud >/dev/null 2>&1; then
  gcloud --version | head -n 1
  ACTIVE_PROJ="$(gcloud config get-value project 2>/dev/null || true)"
  echo "Proyecto activo en gcloud: ${ACTIVE_PROJ:-'(ninguno configurado)'}"
else
  echo "AVISO: gcloud CLI no está instalado. Instálalo para los labs en Google Cloud."
fi

if [[ ! -f .env && ! -f .env.example ]]; then
  cat > .env.example <<'EOF'
# Copia este archivo a .env y completa tus credenciales
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=tu_api_key_de_gemini
# Para Vertex AI / Agent Platform:
# GOOGLE_GENAI_USE_VERTEXAI=TRUE
# GOOGLE_CLOUD_PROJECT=tu-proyecto-gcp
# GOOGLE_CLOUD_LOCATION=us-central1
EOF
fi

echo ""
echo "Listo. Activa el entorno con: source .venv/bin/activate"
