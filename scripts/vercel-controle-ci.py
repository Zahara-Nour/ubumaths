#!/usr/bin/env python3
"""Vercel retient-il une version dont la CI n'est pas verte ? (lecture seule)

`pnpm deploy:prod` avance `production` dès le tag poussé : Vercel construit la
version pendant sa CI. Rien n'est en ligne avant ses tests seulement parce que
le projet Vercel porte un contrôle de déploiement « CI Summary », lu chez
GitHub, qui bloque l'attribution du domaine de production. Ce réglage vit dans
le tableau de bord de Vercel : ce script le relit avant chaque mise en prod.

Sortie 0 : le contrôle existe et retient le domaine. Sortie 1 : absent,
différent, ou illisible (CLI absente ou déconnectée, projet non lié) ; le
message dit pourquoi, et `deploy-prod.sh` revient à l'ordre d'avant (CI verte
d'abord, `production` ensuite).

Usage : python3 scripts/vercel-controle-ci.py   (à la racine du dépôt principal)
Tests : scripts/__tests__/vercel-controle-ci.test.ts.
"""

import json
import os
import subprocess
import sys

CONTROLE = "CI Summary"
DELAI = 30


def refuser(message: str) -> None:
    print(f"⛔ Garde Vercel : {message}")
    sys.exit(1)


def retient(controle: object) -> bool:
    """Vrai si ce contrôle est « CI Summary » de GitHub et bloque le domaine de production."""
    if not isinstance(controle, dict):
        return False
    source = controle.get("source")
    cibles = controle.get("targets")
    return (
        isinstance(source, dict)
        and source.get("provider") == "github"
        and source.get("externalCheckName") == CONTROLE
        and controle.get("blocks") == "deployment-alias"
        and isinstance(cibles, list)
        and "production" in cibles
    )


def main() -> None:
    # Dossier courant : deploy:prod se lance à la racine du dépôt principal, seul
    # dossier lié au projet Vercel (.vercel/ n'est pas suivi par git).
    lien = os.path.join(os.getcwd(), ".vercel", "project.json")
    try:
        with open(lien, encoding="utf-8") as f:
            projet = json.load(f)
        identifiant = projet["projectId"]
        equipe = projet.get("orgId", "")
    except (OSError, ValueError, KeyError, TypeError):
        refuser(".vercel/project.json absent ou illisible (vercel link).")

    chemin = f"/v2/projects/{identifiant}/checks"
    if equipe:
        chemin += f"?teamId={equipe}"
    try:
        lu = subprocess.run(
            ["vercel", "api", chemin],
            capture_output=True,
            text=True,
            timeout=DELAI,
            stdin=subprocess.DEVNULL,
        )
    except FileNotFoundError:
        refuser("la CLI vercel est introuvable.")
    except subprocess.TimeoutExpired:
        refuser(f"Vercel n'a pas répondu en {DELAI} s.")
    if lu.returncode != 0:
        refuser("réglage du projet illisible (vercel login ?).")
    try:
        controles = json.loads(lu.stdout)["checks"]
    except (ValueError, KeyError, TypeError):
        refuser("réponse de Vercel illisible.")
    if not isinstance(controles, list) or not any(retient(c) for c in controles):
        refuser(
            f"aucun contrôle « {CONTROLE} » (GitHub) ne bloque le domaine de production."
        )
    print(f"✅ Vercel retient la version tant que « {CONTROLE} » n'est pas vert.")


if __name__ == "__main__":
    main()
