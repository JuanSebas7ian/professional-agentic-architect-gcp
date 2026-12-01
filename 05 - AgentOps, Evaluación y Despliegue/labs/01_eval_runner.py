#!/usr/bin/env python3
"""Lab 01 (AgentOps): Evaluador simple de trayectorias doradas (.evalset.json)."""

from __future__ import annotations

import json
from pathlib import Path


def evaluate_case(case: dict) -> tuple[bool, list[str]]:
    expected_tools = case["expected_tool_trajectory"]
    actual_tools = case["actual_tool_trajectory"]
    expected_keywords = case["expected_response_keywords"]
    actual_response = case["actual_response"].lower()

    issues: list[str] = []
    if expected_tools != actual_tools:
        issues.append(f"Trayectoria distinta: esperado={expected_tools}, actual={actual_tools}")

    missing_kw = [kw for kw in expected_keywords if kw.lower() not in actual_response]
    if missing_kw:
        issues.append(f"Faltan palabras clave en la respuesta: {missing_kw}")

    return len(issues) == 0, issues


def main() -> None:
    evalset_path = Path(__file__).with_name("sample.evalset.json")
    cases = json.loads(evalset_path.read_text(encoding="utf-8"))

    passed = 0
    for case in cases:
        ok, issues = evaluate_case(case)
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {case['id']} — {case['prompt']}")
        for issue in issues:
            print(f"       - {issue}")
        if ok:
            passed += 1

    print(f"\nResumen Evalset: {passed}/{len(cases)} casos aprobados.")


if __name__ == "__main__":
    main()
