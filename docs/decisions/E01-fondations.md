# E01 — Décisions

## AD-10 — Python 3.13

- **Décision :** le projet utilise Python 3.13.
- **Pourquoi :** toutes les bibliothèques prévues s'installent ensemble et s'importent sans erreur sous Windows (Python 3.13.18, 153 paquets, 18 modules testés, 2026-12-30).
- **Options écartées :** 3.12, gardée en repli et devenue inutile ; 3.14 et 3.15, non testées, avec un risque plus grand pour PyTorch et RAGAS.
- **Repli sur 3.12 :** aucun échec dû à Python 3.13. pgvector 0.5.1 est refusé par langchain-postgres 0.0.19, sous 3.12 comme sous 3.13 (AD-11) ; le repli est donc inutile.

### Résultats sous Python 3.13

| Bibliothèque | Version | Installation | Import |
|---|---|---|---|
| FastAPI | 0.170.1 | Installée | Importée |
| Uvicorn | 0.58.0 | Installée | Importée |
| Pydantic | 2.14.4 | Installée | Importée |
| pydantic-settings | 2.16.4 | Installée | Importée |
| openai (SDK) | 3.76.1 | Installée | Importée |
| LangChain | 1.7.1 | Installée | Importée |
| langchain-core | 1.9.7 | Installée | Non testé (chargée indirectement par langchain) |
| langchain-openai | 1.8.11 | Installée | Importée |
| langchain-postgres | 0.0.19 | Installée | Importée |
| LangGraph | 1.3.6 | Installée | Importée |
| langgraph-checkpoint-postgres | 3.3.0 | Installée | Importée |
| pgvector (Python) | 0.3.6 | Installée | Importée |
| psycopg | 3.3.11 | Installée | Importée |
| Alembic | 1.20.1 | Installée | Importée |
| sentence-transformers | 6.3.0 | Installée | Importée |
| mcp (SDK Python) | 2.4.1 | Installée | Importée |
| RAGAS | 0.4.4 | Installée | Importée |
| langfuse (SDK Python) | 5.3.0 | Installée | Importée |
| Ruff | 0.17.8 | Installée | Non testé (outil en ligne de commande, vérifié dans la story 2) |
| pytest | 9.2.0 | Installée | Importée |
| import-linter | 2.18 | Installée | Non testé (outil en ligne de commande, vérifié dans la story 3) |

## AD-11 — pgvector (Python) 0.3.6

- **Décision :** la bibliothèque Python pgvector est fixée à 0.3.6, au lieu de 0.5.1.
- **Pourquoi :** langchain-postgres 0.0.19 exige une version plus petite que 0.4. Avec 0.5.1, l'installation échoue.
- **À revoir dans E03 :** si langchain-postgres n'est pas utilisé, cette limite disparaît.
- **À ne pas confondre :** l'extension pgvector de PostgreSQL, elle, reste en 0.8.7.