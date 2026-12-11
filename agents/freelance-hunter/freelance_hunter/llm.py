"""Client minimal pour Ollama, écrit from scratch avec la bibliothèque standard.

Ollama expose une API HTTP locale (par défaut http://localhost:11434) :
  - GET  /api/tags      -> liste des modèles installés
  - POST /api/generate  -> génère du texte à partir d'un prompt
  - POST /api/embed     -> transforme du texte en vecteurs (utile à l'étape 2)

On n'utilise aucune dépendance externe pour bien voir ce qui se passe.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request

OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
DEFAULT_MODEL = os.environ.get("LLM_MODEL", "qwen2.5:7b")
DEFAULT_EMBED_MODEL = os.environ.get("EMBED_MODEL", "nomic-embed-text")


class OllamaError(RuntimeError):
    """Erreur de communication avec le serveur Ollama."""


def _request(path: str, payload: dict | None = None, timeout: float = 300) -> dict:
    """Envoie une requête HTTP à Ollama et renvoie la réponse JSON décodée."""
    url = f"{OLLAMA_HOST}{path}"
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST" if data is not None else "GET",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise OllamaError(f"Ollama a répondu {e.code} sur {path} : {body}") from e
    except urllib.error.URLError as e:
        raise OllamaError(
            f"Impossible de joindre Ollama sur {OLLAMA_HOST}. "
            "Lance-le avec `ollama serve` (ou ouvre l'application Ollama)."
        ) from e


def list_models() -> list[str]:
    """Renvoie le nom des modèles installés localement."""
    return [m["name"] for m in _request("/api/tags").get("models", [])]


def generate(
    prompt: str,
    *,
    model: str = DEFAULT_MODEL,
    system: str | None = None,
    temperature: float = 0.7,
    json_mode: bool = False,
) -> str:
    """Génère une réponse texte.

    - system      : consignes de rôle (« Tu es un expert freelance… »)
    - temperature : 0 = déterministe, 1 = créatif
    - json_mode   : force le modèle à répondre en JSON valide (utile pour le score)
    """
    payload: dict = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": temperature},
    }
    if system:
        payload["system"] = system
    if json_mode:
        payload["format"] = "json"
    return _request("/api/generate", payload)["response"]


def embed(texts: list[str], *, model: str = DEFAULT_EMBED_MODEL) -> list[list[float]]:
    """Transforme une liste de textes en vecteurs (embeddings)."""
    return _request("/api/embed", {"model": model, "input": texts})["embeddings"]
