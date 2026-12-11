"""Étape 0 : vérifier que le LLM local fonctionne.

Usage (depuis agents/freelance-hunter/) :
    python scripts/step0_check_ollama.py
    LLM_MODEL=mistral:7b python scripts/step0_check_ollama.py
"""

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from freelance_hunter.llm import (  # noqa: E402
    DEFAULT_EMBED_MODEL,
    DEFAULT_MODEL,
    OLLAMA_HOST,
    OllamaError,
    embed,
    generate,
    list_models,
)


def main() -> int:
    print(f"1) Connexion à Ollama sur {OLLAMA_HOST} ...")
    try:
        models = list_models()
    except OllamaError as e:
        print(f"   ❌ {e}")
        return 1
    print(f"   ✅ Modèles installés : {', '.join(models) or '(aucun)'}")

    missing = [m for m in (DEFAULT_MODEL, DEFAULT_EMBED_MODEL)
               if not any(name.startswith(m) for name in models)]
    if missing:
        print("   ⚠️  Il manque des modèles. Installe-les avec :")
        for m in missing:
            print(f"      ollama pull {m}")
        return 1

    print(f"\n2) Test de génération avec {DEFAULT_MODEL} ...")
    mission = (
        "Recherche Data Engineer freelance, 3 mois, full remote. "
        "Stack : dbt, Snowflake, Airflow. Démarrage ASAP."
    )
    t0 = time.time()
    answer = generate(
        f"Voici une offre de mission :\n{mission}\n\n"
        "Résume-la en une phrase, puis liste les 3 compétences clés demandées.",
        system="Tu es un assistant qui aide un freelance data à analyser des offres. Réponds en français.",
        temperature=0.2,
    )
    print(f"   ✅ Réponse en {time.time() - t0:.1f} s :\n")
    print("   " + answer.strip().replace("\n", "\n   "))

    print(f"\n3) Test d'embedding avec {DEFAULT_EMBED_MODEL} ...")
    vectors = embed(["Data Engineer dbt Snowflake", "Développeur React mobile"])
    print(f"   ✅ {len(vectors)} vecteurs de dimension {len(vectors[0])}")

    print("\n🎉 Étape 0 validée : ton LLM local est prêt pour l'agent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
