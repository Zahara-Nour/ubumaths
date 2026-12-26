# Conventions — grands classiques de l'ajustement affine, 1re générale (1_GEN, mathématiques intégrées à l'enseignement scientifique)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire). Bloc ` ```nuage ` : `src/lib/ubumark/__tests__/stat-chart/scatter.test.ts` (options
`titre:`, `nom x:`, `nom y:`, `description:`, `taille:`, `ajustement: affine`, `indicateurs: point moyen ; équation`, `prévoir:`, `arrondi:`, `origine:`). Bloc `courbe` : `docs/systeme/ubumark.md`.
Disposition, ton et niveau à imiter : `data/fiches/classiques-1gen-second-degre/classiques/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py) ; exemples de nuages :
`data/fiches/classiques-tcomp-ajustement/classiques/`. Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/1_GEN.md`, « Analyse de l'information chiffrée »)

Public : élèves qui n'ont **pas** pris la spécialité mathématiques, parfois fâchés avec elles. Phrases courtes, une idée par question, nombres faciles, chaque résultat
interprété. Une version guidée se fait en 45 à 55 minutes : 4 ou 5 questions, 3 sous-questions au plus chacune.

- Disponible : nuage de points, point moyen, ajustement affine (au jugé, droite de Mayer, droite des moindres carrés **donnée par la calculatrice ou le tableur**), interpolation,
  extrapolation ; programme de 2de (fonctions affines, coefficient directeur, équations et inéquations du premier degré, pourcentages, lecture graphique).
- La droite de Mayer se rappelle en une phrase dans l'énoncé : on coupe le nuage en deux groupes selon les abscisses, et on trace la droite qui passe par les deux points moyens.
- **Pas au programme** : coefficient de corrélation (ni r, ni le mot « corrélation » comme notion : écrire « les points sont presque alignés »), formule de la pente des moindres carrés, somme des carrés,
  notation Σ, changement de variable, logarithme, dérivée, écart type.
- Ne jamais écrire qu'un bon alignement « prouve » un modèle ou une cause.
- Un élève doit pouvoir tout faire seul, variantes autonomes comprises. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« Le quartet d'Anscombe » (2de) ; loi de Moore, Hubble, Zipf, Galton, cigognes, moindres carrés (Terminale complémentaires).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (scatter plot, mean point, line of best fit, Mayer's line, interpolation, extrapolation, world record, sea level, booster, joint).
  Deux ou trois phrases de contexte au plus ; **aucun autre fait que ceux du plan**. Challenger : ton sobre, des personnes sont mortes.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`,
  `\varepsilon` (ils font échouer tout le PDF). Dans un même exercice, une lettre n'a qu'un sens. Pourcentage : `~30~ %`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement ; couper les lignes longues.
- Tableaux markdown : formules des cellules en `$…$` ; 6 colonnes au plus ; préférer un tableau vertical.
- Dans un bloc ` ```nuage `, nombres sans espace de milliers, avec un point.
- Une figure d'énoncé ne donne aucune réponse (ni droite, ni équation, ni point moyen si on les demande). 4 couleurs au plus. `description:`, `titre:` et noms des axes traduits dans `en/`.
- Toute question à la calculatrice donne sa précision ; la question suivante redonne les coefficients arrondis, pour que toute la classe ait les mêmes nombres.
- Corrigé complet : commencer par une phrase qui dit l'idée ; conclusion en français (que veut dire le nombre trouvé ?). N'arrondir qu'à la fin ; distinguer `=` et `\approx`.

## Fichiers

`md/<CLÉ>-guided.md` et `md/<CLÉ>-autonomous.md` (même problème, 3 ou 4 questions ouvertes, corrigé propre). Mêmes noms dans `sol/`, `en/`, `sol-en/`.
`generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. `plan.json` et `chapitre.json` sont écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `math` ; pas de sympy), droites des moindres carrés recalculées depuis les données de l'énoncé.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
