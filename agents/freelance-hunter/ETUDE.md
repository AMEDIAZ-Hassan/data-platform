# Étude : agent « chasseur de missions freelance »

## 1. Le besoin
Chaque jour, l'agent :
1. **collecte** de nouvelles offres de missions
2. leur **attribue un score** selon le profil (compétences, tarif, télétravail, durée)
3. **rédige** une proposition personnalisée pour les meilleures
4. **envoie un résumé** : « 5 missions intéressantes aujourd'hui, avec les brouillons prêts »

L'humain garde la main sur l'envoi : l'agent ne postule jamais tout seul
(pas de spam, pas de risque de bannissement).

## 2. Faisabilité technique : 🟢 facile à 🟡 moyenne

| Composant | Solution locale | Faisabilité |
|---|---|---|
| Collecte des offres | Flux RSS / API publiques (RemoteOK, We Work Remotely…), alertes e-mail des plateformes (Malt, Upwork, Free-Work) | 🟢 |
| Score de pertinence | Embeddings (`nomic-embed-text`) comparés au CV, puis LLM qui justifie la note | 🟢 |
| Rédaction des propositions | LLM local de 7 à 14 milliards de paramètres (Qwen, Mistral, Llama) | 🟢 |
| Mémoire | SQLite (offres déjà vues) et ChromaDB (CV, propositions passées) | 🟢 |
| Notifications | E-mail, Telegram ou tableau de bord Streamlit | 🟢 |
| Scraping direct des plateformes | ⚠️ Souvent interdit par leurs conditions d'utilisation | 🔴 à éviter |

**Limites :** un modèle de 7 milliards de paramètres écrit correctement, mais il faut relire.
La qualité dépend surtout du profil fourni et des exemples de bonnes propositions.

## 3. Architecture

```
[Sources: RSS / API / e-mails d'alerte]
            │
            ▼
   ① Collecteur (Python)  ──►  SQLite (dédoublonnage)
            │
            ▼
   ② Score  ◄── ChromaDB (CV, projets, tarifs)
      (embeddings + LLM)
            │  garde le score > 70
            ▼
   ③ Rédacteur (LLM via Ollama)  ◄── meilleures propositions passées
            │
            ▼
   ④ Résumé quotidien ──► Telegram / e-mail / Streamlit
            │
            ▼
   ⑤ Humain : relire → envoyer → noter le résultat (gagné / perdu)
            │
            └──► la boucle de retour améliore le score
```

**Stack :** Python, Ollama, SQLite, ChromaDB, feedparser, httpx, Streamlit ou un bot Telegram, cron.

## 4. Coûts

| Poste | Coût |
|---|---|
| Logiciels | 0 € (open source) |
| Matériel minimal (16 Go de RAM, sans GPU) | 0 € si déjà disponible. Lent (30 à 60 s par proposition), acceptable en arrière-plan |
| Matériel confortable (GPU avec 12 à 16 Go de VRAM) | environ 500 à 900 € (optionnel) |
| Électricité | quelques euros par mois |
| Temps de développement V1 | 2 à 3 week-ends |
| Comparaison avec une API cloud | environ 5 à 20 €/mois, mais les données ne restent pas privées |

Une seule mission gagnée rembourse l'investissement. Le gain principal est le temps :
environ 1 h de recherche par jour remplacée par 10 minutes de relecture.

## 5. Feuille de route

**V1 (MVP) :** collecte RSS, score, brouillons, résumé Telegram.

**V2 :** apprentissage à partir des missions gagnées ou perdues, conseiller de tarif (TJM),
plusieurs profils, rappels de relance.

**V3 :** multi-agents (chercheur, rédacteur, critique), devis et factures après la signature,
tableau de bord de conversion, prospection active d'entreprises.

## 6. Plan de construction

| Étape | Ce qu'on code | Ce qu'on apprend | Statut |
|---|---|---|---|
| 0 | Installer Ollama et tester un modèle | L'inférence locale | 🚧 en cours |
| 1 | Collecteur RSS, enregistré dans SQLite | La collecte de données | ⏳ |
| 2 | Profil dans ChromaDB et score par embeddings | Le RAG et la similarité | ⏳ |
| 3 | Prompt de rédaction avec des exemples | Le prompt engineering | ⏳ |
| 4 | Boucle de l'agent : outils, décision, action | Le cœur d'un agent | ⏳ |
| 5 | Notifications Telegram et cron | La mise en production | ⏳ |
| 6 | Boucle de retour (gagné / perdu) | L'amélioration continue | ⏳ |
