---
id: 7
type: story
title: "Premier appel au LLM"
parent: epic-fondations
covers: [E01-REQ-03, E01-REQ-27, E01-REQ-28, E01-REQ-29, E01-REQ-30, E01-REQ-31, E01-REQ-32, E01-REQ-33, E01-REQ-34]
okrs: [OKR-7]
invariants: [INV-8]
context: [_bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md]
after: [3, 6]
refined: false
hitl: false
risk: medium
---

# Premier appel au LLM

## Description

La configuration (`app/config.py`) lit le `.env`, et un script lancé à la main obtient une réponse du modèle et un vecteur de 1536 dimensions par `app/llm.py`. Les tests automatiques utilisent un faux modèle et n'ont besoin d'aucune clé, donc la CI de la story 3 les exécute.

## Requirements

- **E01-REQ-27 — Configuration :** La configuration doit lire les noms de modèles, les types de déploiement, la dimension et les secrets depuis l'environnement ou le `.env`.
- **E01-REQ-28 — Aucun nom de modèle :** Le code du paquet `app` ne doit contenir aucun nom de modèle.
- **E01-REQ-29 — Valeur manquante :** SI une valeur obligatoire de la configuration manque, ALORS la configuration doit échouer avec un message qui nomme cette valeur.
- **E01-REQ-30 — Réponse du modèle :** QUAND l'autrice lance le script d'essai, le script doit afficher une réponse du modèle de conversation.
- **E01-REQ-31 — Vecteur :** QUAND l'autrice lance le script d'essai, le script doit afficher la taille d'un vecteur d'embeddings, égale à 1536.
- **E01-REQ-32 — Faux modèle :** Les tests automatiques doivent utiliser un faux modèle et réussir sans clé Azure.
- **E01-REQ-33 — Rien côté serveur :** L'appel au modèle ne doit utiliser aucune fonction d'Azure OpenAI qui garde les conversations côté serveur.
- **E01-REQ-34 — Texte fictif :** Le script d'essai doit envoyer seulement un texte fictif, sans renseignement personnel.
- **E01-REQ-03 (OKR-7) — Note de décision :** Chaque story de E01 qui prend un choix technique doit l'ajouter à la note de décision de E01, avec un identifiant AD-n.

## Invariants & Boundaries

- Binding invariants : `INV-8` (Tests bloquants) — les tests de cette story tournent dans la CI sans clé, donc ils bloquent la fusion comme les autres.
- Must not change : la CI de la story 3 reste sans secret Azure.
- Hors story : l'API FastAPI, les prompts, le masquage (`app.masking`) et l'affichage mot par mot (E02).
- Must not change : l'ordre des couches de l'architecture. `app.config` et `app.llm` n'importent aucune couche plus haute ; le contrat import-linter de la story 3 les couvre dès leur création.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| E01-REQ-27 | `.env` rempli à partir de `.env.example` | La configuration expose les valeurs du `.env` ; une variable d'environnement a priorité sur le `.env` | Test automatique |
| E01-REQ-28 | Recherche des noms de modèles (gpt, text-embedding) dans `app/` | Aucun résultat | CLI |
| E01-REQ-29 | Configuration chargée sans une valeur obligatoire | Échec avec un message qui nomme la valeur | Test automatique |
| E01-REQ-30 | Script d'essai lancé à la main avec le vrai `.env` | Une réponse du modèle de conversation est affichée | Essai manuel |
| E01-REQ-31 | Même script | La taille du vecteur affichée est 1536 | Essai manuel |
| E01-REQ-32 | pytest sans `.env` ni variable Azure | Tous les tests réussissent ; aucun appel réseau | CLI et CI |
| E01-REQ-33 | Relecture de l'appel au modèle | Aucune réponse stockée de la Responses API, aucun fil d'Assistants, aucune complétion stockée | Relecture |
| E01-REQ-34 | Relecture du texte envoyé par le script | Texte fictif, sans nom, courriel ni téléphone | Relecture |
| E01-REQ-03 | Lire la note de décision | Les choix de cette story (classe LangChain retenue, version d'API, faux modèle) ont un AD-n | Relecture |

Verify: Le script d'essai affiche une réponse du modèle et la taille 1536. Sur la pull request, la CI passe sans aucun secret Azure.

## Documentation à lire avant de commencer

- doc — https://pydantic.dev/docs/validation/latest/concepts/pydantic_settings/ (pydantic-settings : lire un `.env`, priorité des variables d'environnement)
- doc — https://docs.langchain.com/oss/python/integrations/chat/azure_chat_openai (modèle de conversation Azure dans LangChain ; la page compare `ChatOpenAI` avec le point de terminaison v1 et `AzureChatOpenAI` avec une version d'API datée)
- doc — https://docs.langchain.com/oss/python/integrations/embeddings/azure_openai (embeddings Azure dans LangChain)
- doc — https://reference.langchain.com/python/langchain-core/ (référence de langchain-core ; chercher les faux modèles de conversation, par exemple `GenericFakeChatModel`)
- doc — https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy (données et confidentialité ; fonctions qui gardent des données côté serveur)

## References

- parent — _bmad-output/initiative-sst-quebec-agent/tickets/epic-fondations/epic-fondations.md, section Requirements
- architecture — _bmad-output/initiative-sst-quebec-agent/arch-spine-sst-quebec-agent/arch-spine-sst-quebec-agent.md, section AD-2 (configuration du modèle), section AD-3 (fonctions exclues, données fictives), section AD-4 (dimensions), section Consistency conventions (Configuration), section Structural seed and operations (ordre des couches)

## Notes

- Assumption: `app/llm.py` offre `get_chat_model()` et `get_embeddings()`, comme dans le plan. C'est le seul endroit pour changer de fournisseur.
- Assumption: Le script d'essai vit hors du paquet `app` (par exemple dans un dossier `scripts/`). Il n'entre pas dans le contrat import-linter.
- Assumption: `.env.example` est versionné, avec les noms des variables et sans aucune valeur secrète.
