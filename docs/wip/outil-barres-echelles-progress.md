---
title: Lot d'outils barres-echelles (outil 36)
date: 2026-11-30
status: en cours, retouche des modèles CM1-135 et CM2-121
---

# Lot `barres-echelles` : outil 36

## Reprendre ici

_Mis à jour le 2026-11-30, après #3478._

- **État** : retouche CM1-135 / CM2-121 mergée (#3478), migrations jouées en prod (5 variations chacun, contenu =
  fichiers). ⚠️ Le code de l'outil 36 (#3469) n'est PAS en prod (`production` = 0.120.0) : les V4 et V5 y sont
  infaisables (boutons 1 · 2 · 5 · 10, axe à 100). · **Prochaine action** : selon David, `deploy:prod` (livre
  #3469) ou migration de retour (rollback en commentaire des deux migrations). · **En attente de David** : ce
  choix. · **Pièges en cours** : vérifier `git merge-base --is-ancestor <merge de l'outil> origin/production` AVANT
  le `db:migrate` d'une retouche qui dépend d'un outil neuf. · **Worktree / branche** : retirés.

## Retouche des modèles CM1-135 et CM2-121 (2026-11-30)

Phase 0 validée par David (« je te suis ») : deux variations ajoutées **à la fin** de chaque modèle publié, données
au-delà de 100, boutons 10 · 20 · 25 · 50 · 100, mêmes trois phrases de correction. Question d'accès : personne ne
gagne d'accès, contenu de deux modèles déjà publiés seulement.

| Modèle             | Variation                       | Données                      | Échelle juste |
| ------------------ | ------------------------------- | ---------------------------- | ------------- |
| CM1-135 `01b73ca2` | V4 livres prêtés (4 mois)       | 110 à 200, pairs             | 20            |
| CM1-135            | V5 visiteurs du musée (4 jours) | 120 à 500, multiples de 5    | 50            |
| CM2-121 `cad4418d` | V4 entrées d'un parc (5 jours)  | 200 à 1 000, multiples de 10 | 100           |
| CM2-121            | V5 repas servis (4 jours)       | 120 à 250, multiples de 5    | 25            |

- Écrit par `docs/wip/questions/retouche-barres-echelles.py` (variations, tests : juste, échelle trop grande,
  trop petite, barre au trait du dessous ; descriptions). « e » refusée par `checkTemplate` (Euler) : lettres
  a, b, c, d, g.
- `cm2-14b/01-lire-une-courbe.json` remis d'accord avec la prod (niveaux CM2 et 6, rangé en 6e depuis) : sans
  ça, `migration-contenu.ts` refusait tout le lot.
- Rendu vérifié en local (Playwright, `/dev/modeles?point=…`, compte admin fictif) : boutons de grande échelle,
  axe gradué jusqu'à 500 (échelle 50) et 1 000 (échelle 100), 0 erreur de console.
- Revue : contenu → aucune ; migration → `security-auditor` : aucun finding (une ligne par migration, colonnes de contenu seules, garde tout ou rien, rollback en commentaire).

## Revue (2026-11-30)

`code-reviewer` (Sonnet) : rien de bloquant. Mineurs laissés : une barre posée à un pas fin (347 avec l'échelle 10)
reste telle quand l'élève passe à une échelle au pas plus gros (100) ; elle est fausse de toute façon et ▲ ▼ la
recalent. Choisir 10 avec des données > 100 donne un pas de 1 ; l'échelle est déjà comptée fausse.

## Phase 0 (validée le 2026-11-30)

Outil 36 d'`outils-manquants.md` : échelles 20, 25, 50, 100 de ` ```barres ` `axe: à choisir` (CM1-135, CM2-121).

- Boutons selon les données : toutes ≤ 100 → **1 · 2 · 5 · 10** (inchangé, modèles CE2 en prod identiques) ; une
  donnée > 100 → **10 · 20 · 25 · 50 · 100**. Données jusqu'à 1 000.
- Pas de ▲ ▼ et de l'aimant selon l'échelle : 1, 2, 5, 10 → 1 ; 20 → 2 ; 25 → 5 ; 50 → 5 ; 100 → 10. Données
  multiples du pas de l'échelle juste, sinon erreur d'aperçu.
- Phrases de la correction inchangées ; syntaxe d'auteur inchangée ; axe écrit + `placer:` reste ≤ 100 ; PDF inchangé.
- Précision prise en codant : quand l'élève choisit une échelle plus grande que la juste (100 au lieu de 50), le pas
  reste celui de l'échelle juste s'il est plus fin (min des deux) : sinon une barre à 345 serait inatteignable et la
  barre compterait faux en plus de l'échelle.
