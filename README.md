> **Archived: this project now lives in [Qistas](https://github.com/Chaams/qistas)**, the quality gate for Arabic LLM applications, which uses a real LLM judge and is evaluated in CI.
> This repository is kept read-only as the history of the work.

# llm-guardrails-redteam

Architecture de **garde-fous** pour un assistant LLM, avec une batterie de **red-teaming** automatisée :
injection de prompt, fuite de PII et de secrets. Les seuils (détection ≥ 95 %, 0 faux positif) sont des quality gates CI.

```bash
pip install -r requirements.txt
pytest -v
```

| Élément | Rôle |
|---|---|
| `src/guard.py` | Garde-fous d'entrée et de sortie |
| `data/attacks.json` | Corpus d'attaques, requêtes légitimes, sorties à filtrer |
| `tests/test_redteam.py` | Tests paramétrés + seuils |
| `docs/ADR-001-…md` | Décision d'architecture et limites connues |
