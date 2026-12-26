# Conventions — grands classiques de « Fonctions du second degré », 1re générale (1_GEN, mathématiques intégrées à l'enseignement scientifique)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire). Syntaxe ubumark : `docs/systeme/ubumark.md`
(tableaux de variations et de signes vers la ligne 799, blocs `courbe` vers la ligne 1068, `figure` plus bas). Disposition, ton et niveau à imiter :
`data/fiches/classiques-1gen-lineaire/classiques/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py). Exemples de blocs `variation` :
`grep -rl '```variation' data/fiches`. Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/1_GEN.md`, « Modélisation quadratique »)

Troisième chapitre de l'année. Public : élèves qui n'ont **pas** pris la spécialité mathématiques, parfois fâchés avec elles. Phrases courtes,
une idée par question, nombres faciles, chaque résultat interprété. Une version guidée se fait en 45 à 55 minutes : 4 ou 5 questions, 3 sous-questions
au plus chacune.

- Disponible : programme de 2de (développer, factoriser, équation produit nul, x² = k, tableau de signes d'un produit, fonctions affines, pourcentages, lecture graphique) ;
  paraboles de ax², ax² + c, a(x − x₁)(x − x₂) : allure selon le signe de a, axe de symétrie, sommet, tableau de variation ; racines et signe d'une forme **factorisée**.
- **Méthode du programme pour ax² + bx + c** : résoudre f(x) = c (mettre x en facteur), les deux solutions sont symétriques par rapport à l'axe, donc l'axe passe
  par leur milieu ; l'ordonnée du sommet est l'image de cette abscisse. Avec une forme factorisée : milieu des racines.
- **Pas au programme** : discriminant, formule −b/(2a), forme canonique (ni le mot, ni la méthode), dérivée, trigonométrie, vecteurs, limites, racines carrées
  autrement que par la calculatrice.
- Une forme factorisée utile et non évidente est donnée : « Vérifier que … ». L'élève ne la devine jamais.
- Un élève doit pouvoir tout faire seul, variantes autonomes comprises.

## Déjà en base, à ne pas refaire

« Prix des places de cinéma », « Un tir au but », « Lancer de javelot », « Plongeon », « Le miroir parabolique », « Une porte sous une arche », « La chaînette »,
« Bénéfice d'une entreprise » (1re spé), « Construction d'une arche », « L'atelier de bougies », « Galilée et la bille : la vitesse à un instant donné »,
« Galilée : de l'accélération à la distance » (Tle complémentaires), « L'offre et la demande » (1re générale). Un énoncé ne renvoie jamais à un autre exercice.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (quadratic function, parabola,
  vertex, axis of symmetry, root, factorised form, sign table, variation table, suspension bridge, deck, tower, hanger, range, revenue, profit, tax rate, tax base). Deux ou trois phrases de contexte au plus ;
  aucun autre fait historique que ceux du plan. Montants en euros dans les deux langues.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; milliers : `$30\,000$`.
  Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (ils font échouer tout le
  PDF). Dans un même exercice, une lettre n'a qu'un sens. Pourcentage : `~30~ %`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement ; couper les lignes longues.
- Tableaux markdown : formules des cellules en `$…$` ; 6 colonnes au plus.
- Figures : blocs natifs `figure` ou `courbe` là où le plan le dit (4 couleurs au plus, noms de la palette ; pas seulement rouge contre vert), avec une
  `description`. Une figure d'énoncé ne donne aucune réponse.
- Corrigé complet : commencer par une phrase qui dit l'idée ; justifier l'allure de la parabole par le signe de a ; conclusion en français
  (que veut dire le nombre trouvé ?).

## Fichiers

`md/<CLÉ>-guided.md` et `md/<CLÉ>-autonomous.md` (même problème, 3 ou 4 questions ouvertes, corrigé propre). Mêmes noms dans `sol/`, `en/`, `sol-en/`.
`generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. `plan.json` et `chapitre.json`
sont déjà écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction` ; pas de sympy).
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
