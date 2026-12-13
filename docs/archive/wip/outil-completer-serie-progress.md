---
title: Lot d'outils completer-serie (n° 123)
date: 2026-12-13
status: clos le 2026-12-13 (#4003), journal archivé
---

# Lot `completer-serie` — outil n° 123

## Reprendre ici

_Mis à jour le 2026-12-13, après #4003._

- **État** : lot clos, outil 123 livré (#4003), journal archivé · **Prochaine action** : aucune ; la session
  « Préparations de Terminale » prévue par les journaux d'année peut s'en servir · **En attente de David** : rien.

---

## Outil 123 : compléter une série déjà enregistrée depuis le fichier du chapitre

Ligne d'`outils-manquants.md` : `creer-series-chapitre.ts` ajoute des modèles (en tête, ou à une place donnée) à
une série de Préparation déjà en base, au lieu de signaler l'écart ; écriture en prod par David, simulation
d'abord. Décidé par David le 2026-12-13 : le fichier reste la référence, pas de retouche dans l'appli.

Aujourd'hui : une série déjà enregistrée n'est jamais modifiée ; un écart de composition est signalé
(`⚠️ … la base diffère du fichier (items)`), à corriger dans l'appli.

### Phase 0 (envoyée le 2026-12-13)

Proposition : pas de syntaxe neuve. On ajoute les modèles dans la liste `items` du fichier, à la place voulue
(en tête ou ailleurs) ; le script compare la base au fichier.

- **Nominal** : la série en base a les modèles B, C ; le fichier dit A, B, C. Simulation : « à compléter :
  - 1 modèle en tête (A) ». Avec `--publier` : la série est réécrite A, B, C. Les élèves qui la lancent ensuite
    ont une question de plus ; un résultat déjà obtenu reste.
- **Limite** : ajout au milieu (B, A, C) ou à la fin : accepté de même, la place est celle du fichier.
- **Refus (rien n'est écrit pour cette série, l'écart reste signalé)** : un modèle de la base absent du fichier,
  ordre des modèles de la base changé, réglages d'un modèle de la base changés (nombre, délai, variations) — ce
  sont des retraits ou des retouches, pas des ajouts ; série verrouillée par une évaluation.

Questions posées : (1) seulement les séries de Préparation, ou toutes ? (2) les titres, types, notions restent
seulement signalés ?

**Réponse de David (2026-12-13)** : « je suis tes recos » — Préparation seulement ; titre, type, notion
seulement signalés.

### Fait

- `scripts/lib/series-chapitre.ts` : `completionSerie(itemsDeLaBase, serieDuFichier)` rend les ajouts (place
  dans le fichier) ou un refus ; tests dans `scripts/__tests__/series-chapitre.test.ts`.
- `creer-series-chapitre.ts` : série de Préparation enregistrée dont le fichier ajoute des modèles → plan
  « à compléter : + n modèle(s) — n° 1 « … » » ; `--publier` réécrit sa composition (`.select()` vérifié).
  Série verrouillée (évaluation avec une séance, trigger `series_lock_guard`) : signalée, laissée.
- Essai en base locale sur une copie de `T_SPE-suites.json` (série « Notations et calcul de termes » créée sans
  son Cours, puis complétée) : Cours remis en n° 1, relance sans rien à faire ; retrait refusé ; série
  verrouillée laissée à 4 modèles. Données d'essai effacées.
- Skill `series-chapitre` § 6 mis à jour.
