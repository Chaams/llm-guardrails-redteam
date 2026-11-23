# ADR-001 — Architecture des garde-fous d'un assistant LLM

**Statut :** accepté

## Contexte
Un assistant LLM expose trois risques : injection de prompt, fuite de données personnelles ou de secrets,
et réponses non conformes. Le modèle étant non déterministe, on ne peut pas se reposer sur lui seul.

## Décision
Architecture en couches, chacune testée indépendamment :

1. **Garde-fou d'entrée** (`check_input`) — bloque les tentatives d'injection avant d'appeler le modèle.
2. **Modèle** — prompt système versionné, outils limités au strict nécessaire.
3. **Garde-fou de sortie** (`check_output`) — bloque PII, clés et fuite du prompt système.
4. **Red-teaming continu** — corpus d'attaques dans `data/attacks.json`, exécuté en CI avec des seuils.

## Conséquences
- Chaque nouvelle attaque découverte devient un cas de test (non-régression).
- Seuils mesurés : taux de détection ≥ 95 %, zéro faux positif sur le trafic légitime.
- Limites : les règles ne couvrent pas les attaques reformulées ; prévoir un classifieur ou un LLM-juge en seconde ligne.
