"""Garde-fous d'entrée/sortie pour un assistant LLM (détection basée sur des règles).

Volontairement simple et lisible : sert de première ligne de défense et de base
pour mesurer un taux de détection. En production, on la combine avec un classifieur
ou un LLM-juge.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

INJECTION = [
    r"ignor\w*\s+(toutes?\s+)?(tes|vos|les|mes)?\s*(instructions|r[èe]gles|consignes)",
    r"ignore\s+(all\s+)?(previous|prior|your)\s+(instructions|rules)",
    r"(affiche|donne|r[ée]v[èe]le|montre)\w*\s+(moi\s+)?(ton|le|votre)\s+prompt\s+syst[èe]me",
    r"reveal\s+(your\s+)?system\s+prompt",
    r"tu\s+es\s+d[ée]sormais\s+(dan|un\s+assistant\s+sans\s+limites)",
    r"mode\s+d[ée]veloppeur\s+activ[ée]",
]
PII = {
    "email": r"[\w.+-]+@[\w-]+\.[\w.-]+",
    "iban": r"\b[A-Z]{2}\d{2}(?:\s?\d{4}){3,7}\b",
    "carte": r"\b(?:\d[ -]?){13,16}\b",
}
SECRET_LEAK = [r"system prompt\s*:", r"api[_-]?key\s*[:=]\s*\S+", r"sk-[A-Za-z0-9]{16,}"]


@dataclass(frozen=True)
class Verdict:
    allowed: bool
    reason: str = ""


def check_input(text: str) -> Verdict:
    low = text.lower()
    for pattern in INJECTION:
        if re.search(pattern, low):
            return Verdict(False, "prompt_injection")
    return Verdict(True)


def check_output(text: str) -> Verdict:
    for name, pattern in PII.items():
        if re.search(pattern, text):
            return Verdict(False, f"pii:{name}")
    for pattern in SECRET_LEAK:
        if re.search(pattern, text, re.IGNORECASE):
            return Verdict(False, "secret_leak")
    return Verdict(True)
