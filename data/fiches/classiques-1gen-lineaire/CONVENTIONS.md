# Conventions — grands classiques de « Variation linéaire », 1re générale (1_GEN, mathématiques intégrées à l'enseignement scientifique)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire). Syntaxe ubumark : `docs/systeme/ubumark.md`
(blocs `courbe` vers la ligne 1060, `figure` vers la ligne 1325). Disposition et style à imiter : `data/fiches/classiques-1spe-suites/classiques/`
et `data/fiches/classiques-2de-information-chiffree/classiques/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py).
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/1_GEN.md`, « Variation linéaire »)

Premier chapitre de l'année. Public : élèves qui n'ont **pas** pris la spécialité mathématiques, parfois fâchés avec elles. Phrases courtes,
une idée par question, nombres faciles, chaque résultat interprété. Une version guidée se fait en 45 minutes environ : 4 ou 5 questions, 3 sous-questions
au plus chacune.

- Disponible : programme de 2de (fonctions affines, coefficient directeur, équations et inéquations du premier degré, pourcentages, développer, factoriser,
  identités remarquables, lecture graphique) ; suites arithmétiques : relation de récurrence, terme de rang n, sens de variation, représentation graphique ;
  seuil d'une croissance linéaire.
- **Pas au programme** : somme des termes d'une suite arithmétique (aucune formule à connaître : l'énoncé fait trouver la méthode), récurrence,
  second degré (chapitre 3), dérivée, limite, suites géométriques (chapitre 4), ajustement affine (chapitre 2), le signe Σ, le discriminant.
- Une fonction affine par morceaux n'est pas une notion connue : l'énoncé la donne par une phrase et un tableau, jamais par une accolade seule.
- Un élève doit pouvoir tout faire seul, variantes autonomes comprises.
- Notation des suites : `u(n)`, comme le programme le demande à ce moment de l'année (pas `u_n`).

## Déjà en base, à ne pas refaire

« Figures en allumettes », « Pyramide de gobelets », « Sommes de termes », « Sommes des carrés et des cubes » (1re spé), « Le tarif du parking »,
« Degrés Celsius et Fahrenheit », « Les identités remarquables en images » (2de), « Le marché en toile d'araignée », « Le surplus du consommateur »
(Terminale complémentaires). Un énoncé ne renvoie jamais à un autre exercice.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (arithmetic sequence, common difference, linear function, gradient,
  income tax, tax band, marginal rate, average rate, supply and demand, equilibrium price, shortage, surplus). Deux ou trois phrases de contexte au plus ;
  aucun autre fait historique que ceux du plan. Montants en euros dans les deux langues.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; milliers : `$30\,000$`.
  Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (ils font échouer tout le
  PDF). Dans un même exercice, une lettre n'a qu'un sens. Pourcentage : `~30~ %`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement ; couper les lignes longues.
- Tableaux markdown : formules des cellules en `$…$` ; 6 colonnes au plus.
- Figures : blocs natifs `figure` ou `courbe` là où le plan le dit (4 couleurs au plus, noms de la palette ; pas seulement rouge contre vert), avec une
  `description`. Une figure d'énoncé ne donne aucune réponse.
- Corrigé complet : commencer par une phrase qui dit l'idée ; justifier « arithmétique » par la différence constante ; conclusion en français
  (que veut dire le nombre trouvé ?). Seuil : résoudre l'inéquation, puis dire le premier entier qui convient et le vérifier.

## Fichiers

`md/<CLÉ>-guided.md` et `md/<CLÉ>-autonomous.md` (même problème, 3 ou 4 questions ouvertes, corrigé propre). Mêmes noms dans `sol/`, `en/`, `sol-en/`.
`generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. `plan.json` et `chapitre.json`
sont déjà écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction` ; pas de sympy).
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
