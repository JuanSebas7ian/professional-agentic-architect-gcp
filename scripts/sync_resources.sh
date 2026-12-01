#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RES_DIR="$ROOT_DIR/resources"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

echo "=== Actualizando recursos desde GitHub ==="

echo "[1/2] Descargando última versión de google-cloud-agentic-architect-exam-guide..."
git clone --depth 1 https://github.com/vishal-bulbule/google-cloud-agentic-architect-exam-guide.git "$TMP_DIR/exam-guide"
curl -sL "https://github.com/vishal-bulbule/google-cloud-agentic-architect-exam-guide/releases/latest/download/Google-Cloud-Agentic-Architect-Exam-Guide.pdf" \
  -o "$TMP_DIR/exam-guide/Google-Cloud-Agentic-Architect-Exam-Guide.pdf"
rm -rf "$TMP_DIR/exam-guide/.git"
rm -rf "$RES_DIR/exam-guide"
mv "$TMP_DIR/exam-guide" "$RES_DIR/exam-guide"

echo "[2/2] Descargando últimas muestras seleccionadas de google/adk-samples..."
git clone --depth 1 --filter=blob:none --sparse https://github.com/google/adk-samples.git "$TMP_DIR/adk-samples"
(
  cd "$TMP_DIR/adk-samples"
  git sparse-checkout set \
    core/python/cross-session-memory \
    core/python/deep-search \
    core/python/oauth-user-consent-flow \
    core/python/rag-agent-search \
    core/python/rag-vector-search \
    core/python/safety-plugins
)
rm -rf "$TMP_DIR/adk-samples/.git"
rm -rf "$RES_DIR/adk-samples"
mv "$TMP_DIR/adk-samples" "$RES_DIR/adk-samples"

echo "=== Recursos actualizados correctamente ==="
