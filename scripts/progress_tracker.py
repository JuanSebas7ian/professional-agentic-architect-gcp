#!/usr/bin/env python3
"""Tracker CLI de progreso para la certificación Google Cloud Professional Agentic Architect."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROGRESS_FILE = ROOT / "progress.json"

DEFAULT_ITEMS = [
    {"id": "path-c1", "module": "01 - Fundamentos", "title": "Curso: Understand Google Cloud Agents (Google Skills)"},
    {"id": "path-c2", "module": "01 - Fundamentos", "title": "Curso: Agentic Strategy: Discover, Design, and Prototype"},
    {"id": "sec-01", "module": "02 - Low-Code (~13%)", "title": "Lectura sections/01-low-code-agents.md + 10 preguntas"},
    {"id": "lab-cx", "module": "02 - Low-Code (~13%)", "title": "Lab Google Skills: CX Agent Studio / Gemini Enterprise"},
    {"id": "path-c3", "module": "03 - Coding Agents (~17%)", "title": "Curso: Takeoff with Google Antigravity (Google Skills)"},
    {"id": "sec-02", "module": "03 - Coding Agents (~17%)", "title": "Lectura sections/02-coding-agents.md + 18 preguntas"},
    {"id": "sec-03", "module": "04 - Custom Agents (~33%)", "title": "Lectura sections/03-custom-agents.md + 23 preguntas"},
    {"id": "lab-adk", "module": "04 - Custom Agents (~33%)", "title": "Lab local: 04 - .../labs/01_adk_multi_agent.py"},
    {"id": "samples-adk", "module": "04 - Custom Agents (~33%)", "title": "Revisar adk-samples (deep-search, memory, rag)"},
    {"id": "path-c4", "module": "05 - AgentOps (~22%)", "title": "Curso: AgentOps: Operationalize AI Agents on Google Cloud"},
    {"id": "sec-04", "module": "05 - AgentOps (~22%)", "title": "Lectura sections/04-evaluate-deploy.md + 12 preguntas"},
    {"id": "lab-eval", "module": "05 - AgentOps (~22%)", "title": "Lab local: 05 - .../labs/01_eval_runner.py"},
    {"id": "sec-05", "module": "06 - Seguridad (~15%)", "title": "Lectura sections/05-security-governance.md + 20 preguntas"},
    {"id": "samples-sec", "module": "06 - Seguridad (~15%)", "title": "Revisar adk-samples (oauth-user-consent-flow, safety-plugins)"},
    {"id": "cheat-sheet", "module": "00 - Repaso Final", "title": "Repasar 19 mapas visuales + sections/06-cheat-sheet.md"},
    {"id": "mock-exam", "module": "00 - Repaso Final", "title": "Simulacro completo (83 preguntas) >= 80%"},
]


def load_state() -> dict[str, bool]:
    if PROGRESS_FILE.exists():
        return json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
    return {item["id"]: False for item in DEFAULT_ITEMS}


def save_state(state: dict[str, bool]) -> None:
    PROGRESS_FILE.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def show_status(state: dict[str, bool]) -> None:
    done = sum(1 for item in DEFAULT_ITEMS if state.get(item["id"], False))
    total = len(DEFAULT_ITEMS)
    pct = done / total * 100
    print(f"\n=== Progreso Professional Agentic Architect: {done}/{total} ({pct:.1f}%) ===\n")
    for item in DEFAULT_ITEMS:
        mark = "x" if state.get(item["id"], False) else " "
        print(f"  [{mark}] {item['id']:<12} | {item['module']:<24} | {item['title']}")
    print("")


def main() -> None:
    parser = argparse.ArgumentParser(description="Tracker de progreso de certificación")
    parser.add_argument("--done", metavar="ID", help="Marcar un ítem como completado")
    parser.add_argument("--undo", metavar="ID", help="Desmarcar un ítem")
    args = parser.parse_args()

    state = load_state()
    valid_ids = {item["id"] for item in DEFAULT_ITEMS}

    if args.done:
        if args.done not in valid_ids:
            print(f"ID inválido: {args.done}")
            return
        state[args.done] = True
        save_state(state)
    elif args.undo:
        if args.undo not in valid_ids:
            print(f"ID inválido: {args.undo}")
            return
        state[args.undo] = False
        save_state(state)

    show_status(state)


if __name__ == "__main__":
    main()
