# Conventions — grands classiques de « Suites géométriques », 1re générale (1_GEN, mathématiques intégrées à l'enseignement scientifique)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire). Syntaxe ubumark : `docs/systeme/ubumark.md`
(blocs `courbe` vers la ligne 1060, `figure` vers la ligne 1325). Disposition et style à imiter : `data/fiches/classiques-1gen-lineaire/classiques/`
(même public, même notation ; md, sol, en, sol-en, generic.txt, verif/assert_all.py).
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/1_GEN.md`, « Variation exponentielle »)

Public : élèves qui n'ont **pas** pris la spécialité mathématiques, parfois fâchés avec elles. Phrases courtes, une idée par question, nombres faciles,
chaque résultat interprété. Une version guidée se fait en 45 minutes environ : 4 questions (5 au plus), 3 sous-questions au plus chacune.

- Disponible : programme de 2de (puissances, notation scientifique, pourcentages, coefficient multiplicateur) ; suites arithmétiques ; suites géométriques à termes
  strictement positifs : relation de récurrence, terme de rang n, sens de variation (raison comparée à 1), représentation graphique ; ordres de grandeur ;
  seuil d'une croissance ou d'une décroissance exponentielle, par essais à la calculatrice ou au tableur.
- **Pas au programme** : somme des termes d'une suite géométrique, logarithme, limite, récurrence, dérivée, le signe Σ, suites arithmético-géométriques.
  À éviter aussi : a^x pour x non entier, racine n-ième et taux d'évolution moyen (chapitre suivant).
- Un élève doit pouvoir tout faire seul, variantes autonomes comprises.
- Notation des suites : `u(n)`, comme le programme (pas `u_n`).
- Un coefficient multiplicateur se justifie : + 50 % → × 1.5 ; − 60 % → × 0.4.

## Déjà en base, à ne pas refaire

« La légende de l'échiquier », « Doubler sa mise à chaque perte », « Début d'une épidémie », « Propagation d'une rumeur », « Culture de bactéries » (1re spé),
« Intérêts composés ou simples », « Pourquoi une feuille A4 mesure 21 sur 29,7 », « Combien d'années pour doubler ? » (2de). Un énoncé ne renvoie jamais à un autre exercice.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (geometric sequence, common ratio, general term, growth rate, threshold, generation, investor, herd immunity). Deux ou trois phrases de contexte au plus ;
  aucun autre fait historique que ceux du plan. Montants en euros dans les deux langues.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; milliers : `$30\,000$`.
  Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (ils font échouer tout le
  PDF). Dans un même exercice, une lettre n'a qu'un sens. Pourcentage : `~30~ %`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement ; couper les lignes longues.
- Tableaux markdown : formules des cellules en `$…$` ; 6 colonnes au plus.
- Figures : blocs natifs `figure` ou `courbe` là où le plan le dit (4 couleurs au plus, noms de la palette ; pas seulement rouge contre vert), avec une
  `description`. Une figure d'énoncé ne donne aucune réponse.
- Corrigé complet : commencer par une phrase qui dit l'idée ; justifier « géométrique » par le quotient constant (« on passe d'un terme au suivant en multipliant toujours par … ») ; conclusion en français
  (que veut dire le nombre trouvé ?). Seuil : essais à la calculatrice, puis donner les **deux** termes qui encadrent le seuil (« u(21) < … et u(22) ≥ … ») et rappeler que la suite est croissante (ou décroissante). Aucun logarithme.

## Fichiers

`md/<CLÉ>-guided.md` et `md/<CLÉ>-autonomous.md` (même problème, 3 ou 4 questions ouvertes, corrigé propre). Mêmes noms dans `sol/`, `en/`, `sol-en/`.
`generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. `plan.json` et `chapitre.json`
sont déjà écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction` ; pas de sympy).
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
