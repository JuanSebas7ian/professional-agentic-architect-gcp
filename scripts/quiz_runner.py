#!/usr/bin/env python3
"""Simulador interactivo de preguntas para Google Cloud Professional Agentic Architect."""

from __future__ import annotations

import argparse
import random
import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTIONS_DIR = ROOT / "resources" / "exam-guide" / "sections"

SECTION_FILES = {
    1: ("Sección 1: Low-Code Agents (~13%)", "01-low-code-agents.md"),
    2: ("Sección 2: Coding Agents (~17%)", "02-coding-agents.md"),
    3: ("Sección 3: Custom Agents (~33%)", "03-custom-agents.md"),
    4: ("Sección 4: Evaluate & Deploy (~22%)", "04-evaluate-deploy.md"),
    5: ("Sección 5: Security & Governance (~15%)", "05-security-governance.md"),
}


@dataclass
class Question:
    section: int
    number: str
    prompt: str
    options: list[str]
    answer: str
    explanation: str


def parse_questions(section_num: int, path: Path) -> list[Question]:
    text = path.read_text(encoding="utf-8")
    marker = "### Practice questions"
    if marker in text:
        text = text.split(marker, 1)[1]

    chunks = re.split(r"(?m)^\*\*Q(\d+)\.\*\*\s*", text)
    questions: list[Question] = []
    for i in range(1, len(chunks), 2):
        q_num = f"Q{chunks[i]}"
        body = chunks[i + 1]
        m = re.match(
            r"(.*?)\n\s*((?:-\s*\*\*[A-D]\.\*\*\s+.*\n?)+)\s*\*\*Answer:\s*([A-D])\.\*\*\s*(.*?)(?=\n---|\n##|\Z)",
            body,
            re.DOTALL,
        )
        if not m:
            continue
        prompt, opts_block, ans, explanation = m.groups()
        options = [
            re.sub(r"^-\s*\*\*([A-D])\.\*\*\s*", r"\1. ", line.strip())
            for line in opts_block.strip().splitlines()
            if line.strip()
        ]
        questions.append(
            Question(
                section=section_num,
                number=q_num,
                prompt=" ".join(prompt.strip().split()),
                options=options,
                answer=ans.strip().upper(),
                explanation=" ".join(explanation.strip().split()),
            )
        )
    return questions


def load_all_questions(sections: list[int]) -> list[Question]:
    all_q: list[Question] = []
    for sec in sections:
        _, fname = SECTION_FILES[sec]
        path = SECTIONS_DIR / fname
        if path.exists():
            all_q.extend(parse_questions(sec, path))
    return all_q


def run_quiz(questions: list[Question], shuffle: bool, limit: int | None) -> None:
    if not questions:
        print("No se encontraron preguntas.")
        return

    if shuffle:
        random.shuffle(questions)
    if limit:
        questions = questions[:limit]

    correct = 0
    total = len(questions)
    print(f"\n=== Simulador Professional Agentic Architect ({total} preguntas) ===")
    print("Escribe A, B, C o D (o 'q' para salir).\n")

    for idx, q in enumerate(questions, start=1):
        sec_title = SECTION_FILES[q.section][0]
        print(f"[{idx}/{total}] ({sec_title} · {q.number})")
        print(q.prompt)
        for opt in q.options:
            print(f"  {opt}")

        while True:
            user_ans = input("\nTu respuesta [A/B/C/D/q]: ").strip().upper()
            if user_ans in {"A", "B", "C", "D", "Q"}:
                break
            print("Por favor ingresa A, B, C, D o Q.")

        if user_ans == "Q":
            answered = idx - 1
            if answered > 0:
                print(f"\nSesión terminada. Puntaje parcial: {correct}/{answered} ({correct / answered * 100:.1f}%)")
            return

        if user_ans == q.answer:
            correct += 1
            print("✔ ¡Correcto!")
        else:
            print(f"✘ Incorrecto. Respuesta correcta: {q.answer}")
        print(f"Explicación: {q.explanation}\n" + "-" * 60 + "\n")

    pct = correct / total * 100
    print(f"=== Resultado Final: {correct}/{total} ({pct:.1f}%) ===")


def main() -> None:
    parser = argparse.ArgumentParser(description="Quiz interactivo Professional Agentic Architect")
    parser.add_argument("--section", type=int, choices=[1, 2, 3, 4, 5], help="Filtrar por sección (1-5)")
    parser.add_argument("--limit", type=int, help="Número máximo de preguntas")
    parser.add_argument("--no-shuffle", action="store_true", help="Mantener orden original")
    parser.add_argument("--count", action="store_true", help="Solo mostrar conteo de preguntas disponibles")
    args = parser.parse_args()

    sections = [args.section] if args.section else [1, 2, 3, 4, 5]
    questions = load_all_questions(sections)

    if args.count:
        for sec in sections:
            cnt = sum(1 for q in questions if q.section == sec)
            print(f"Sección {sec}: {cnt} preguntas")
        print(f"Total: {len(questions)} preguntas")
        return

    run_quiz(questions, shuffle=not args.no_shuffle, limit=args.limit)


if __name__ == "__main__":
    main()
