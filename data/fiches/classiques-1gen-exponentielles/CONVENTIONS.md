# Conventions — grands classiques de « Fonctions exponentielles », 1re générale (1_GEN, mathématiques intégrées à l'enseignement scientifique)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire). Syntaxe ubumark : `docs/systeme/ubumark.md`
(blocs `courbe` vers la ligne 1060, `figure` vers la ligne 1325). Disposition et style à imiter : `data/fiches/classiques-1gen-lineaire/classiques/`
(même niveau, même public) (md, sol, en, sol-en, generic.txt, verif/assert_all.py).
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/1_GEN.md`, « Variation exponentielle »)

Public : élèves qui n'ont **pas** pris la spécialité mathématiques, parfois fâchés avec elles. Phrases courtes, une idée par question, chaque résultat
interprété. Une version guidée se fait en 45 à 55 minutes : 5 questions, 3 sous-questions au plus chacune.

- Disponible : suites géométriques (récurrence, terme de rang n, sens de variation) ; fonction x ↦ aˣ pour a > 0 et **x ≥ 0** ; propriétés
  algébriques admises (a^(x+y) = aˣ × a^y, a^(x−y) avec x ≥ y, (aˣ)^y = a^(xy)) ; variations (croissante si a > 1, décroissante si 0 < a < 1) ; courbe ; exposant 1/n :
  a^(1/n) est le nombre positif dont la puissance n-ième est a ; taux d'évolution moyen ; seuil **par la calculatrice, le tableur ou la courbe**. Fonctions affines.
- **Pas au programme** : le logarithme, le nombre e, la fonction exp, la dérivée, les limites, les racines n-ièmes notées avec un radical (écrire a^(1/n)),
  les exposants négatifs dans un modèle (x ≥ 0), la somme d'une suite géométrique, les suites arithmético-géométriques.
- Résoudre aˣ = k ou aˣ ≥ k se fait **toujours** par essais à la calculatrice : montrer les deux valeurs qui encadrent, puis conclure par le sens de
  variation. Résoudre cⁿ = k (c > 0 cherché) : c = k^(1/n).
- Un élève doit pouvoir tout faire seul, variantes autonomes comprises.
- Une fonction s'écrit f(x) = C × aˣ ; multiplier par C > 0 ne change pas le sens de variation.

## Déjà en base, à ne pas refaire

« Intérêts composés ou simples » (2 000 € à 3 %), « La datation au carbone 14 », « Les intérêts de Bernoulli et le nombre e » (1re spé),
« Le vrai taux d'un crédit » (mensualités ; Terminale complémentaires). Un énoncé ne renvoie jamais à un autre exercice.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (exponential growth / decay, growth rate, average rate of change per year → « mean annual growth rate », geometric sequence, common ratio, compound / simple interest, half-life, retention, revision). Deux ou trois phrases de contexte au plus ;
  aucun autre fait historique que ceux du plan. Montants en euros (C01) ou en dollars (C02) dans les deux langues.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; milliers : `$30\,000$`.
  Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (ils font échouer tout le
  PDF). Dans un même exercice, une lettre n'a qu'un sens. Pourcentage : `~30~ %`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement ; couper les lignes longues.
- Tableaux markdown : formules des cellules en `$…$` ; 6 colonnes au plus.
- Figures : blocs natifs `figure` ou `courbe` là où le plan le dit (4 couleurs au plus, noms de la palette ; pas seulement rouge contre vert), avec une
  `description`. Une figure d'énoncé ne donne aucune réponse.
- Corrigé complet : commencer par une phrase qui dit l'idée ; justifier « exponentiel » par le taux constant (même coefficient multiplicateur sur des durées égales) ; conclusion en français
  (que veut dire le nombre trouvé ?). Distinguer `=` et `\approx` ; n'arrondir qu'à la fin : garder a^(1/n) exact dans les calculs.

## Fichiers

`md/<CLÉ>-guided.md` et `md/<CLÉ>-autonomous.md` (même problème, 3 ou 4 questions ouvertes, corrigé propre). Mêmes noms dans `sol/`, `en/`, `sol-en/`.
`generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. `plan.json` et `chapitre.json`
sont déjà écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `math` ; pas de sympy).
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
