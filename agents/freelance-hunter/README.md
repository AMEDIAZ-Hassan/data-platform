# 🎯 Freelance Hunter : agent IA local de chasse aux missions

Agent 100 % local qui collecte des offres de missions freelance, leur attribue un score
selon ton profil et rédige des propositions personnalisées. Tu relis et tu envoies.

Voir l'étude complète (faisabilité, coûts, feuille de route) : [ETUDE.md](ETUDE.md).

## Structure

```
freelance-hunter/
├── ETUDE.md                  # étude de faisabilité
├── freelance_hunter/         # code de l'agent
│   └── llm.py                # client Ollama écrit from scratch (stdlib)
├── scripts/
│   └── step0_check_ollama.py # étape 0 : test du LLM local
└── data/                     # base SQLite, ChromaDB (non versionnés)
```

## Étape 0 : installer le LLM local

1. **Installer Ollama** : <https://ollama.com/download> (Windows, macOS, Linux).
   Sous Linux :
   ```bash
   curl -fsSL https://ollama.com/install.sh | sh
   ```
2. **Télécharger les modèles** :
   ```bash
   ollama pull qwen2.5:7b
   ollama pull nomic-embed-text
   ```
   | Ta machine | Modèle conseillé |
   |---|---|
   | 8 Go de RAM, pas de GPU | `qwen2.5:3b` |
   | 16 Go de RAM ou GPU avec 8 Go de VRAM | `qwen2.5:7b` (par défaut) |
   | GPU avec 12 Go de VRAM ou plus | `qwen2.5:14b` |
3. **Lancer le test** (Python 3.10 ou plus récent, aucune dépendance à installer) :
   ```bash
   cd agents/freelance-hunter
   python scripts/step0_check_ollama.py
   ```
   Pour changer de modèle : `LLM_MODEL=qwen2.5:3b python scripts/step0_check_ollama.py`

## Configuration (variables d'environnement)

| Variable | Défaut | Rôle |
|---|---|---|
| `OLLAMA_HOST` | `http://localhost:11434` | Adresse du serveur Ollama |
| `LLM_MODEL` | `qwen2.5:7b` | Modèle de génération |
| `EMBED_MODEL` | `nomic-embed-text` | Modèle d'embeddings |

## Avancement

- [ ] Étape 0 : LLM local opérationnel
- [ ] Étape 1 : collecteur RSS et SQLite
- [ ] Étape 2 : profil et score par embeddings
- [ ] Étape 3 : rédaction des propositions
- [ ] Étape 4 : boucle de l'agent
- [ ] Étape 5 : notifications et cron
- [ ] Étape 6 : boucle de retour
