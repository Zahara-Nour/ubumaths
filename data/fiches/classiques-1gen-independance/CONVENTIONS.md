# Conventions — grands classiques de « Répéter une expérience : l'indépendance », 1re générale (1_GEN, mathématiques intégrées à l'enseignement scientifique)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire). Syntaxe ubumark : `docs/systeme/ubumark.md`
(bloc `probtree` vers la ligne 894, `courbe` vers la ligne 1068, `barres`, `tableau-croise`). Niveau, ton et disposition à imiter :
`data/fiches/classiques-1gen-lineaire/classiques/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py). Exemples de probabilités et d'arbres :
`data/fiches/classiques-2de-probabilites/`, `data/fiches/classiques-tcomp-loi-geometrique/plus-loin/`. Les mathématiques sont fixées par `PLAN-EXERCICES.md` :
rédiger, ne pas choisir un autre contenu.

## Programme (`src/lib/server/programmes/transcriptions/1_GEN.md`, « Phénomènes aléatoires »)

Cinquième chapitre de l'année. Public : élèves qui n'ont **pas** pris la spécialité mathématiques, parfois fâchés avec elles. Phrases courtes, une idée par
question, nombres faciles, chaque résultat interprété. Une version guidée se fait en 45 à 55 minutes : 4 ou 5 questions, 3 sous-questions au plus chacune.

- Disponible : programme de 2de (équiprobabilité, évènement contraire, réunion et intersection, probabilité conditionnelle, arbre pondéré, tableau croisé, simulation,
  Python simple) ; indépendance : A et B indépendants quand P_A(B) = P(B), c'est-à-dire P(A ∩ B) = P(A) × P(B) ; répétition d'épreuves de Bernoulli identiques
  et indépendantes, arbre pour n ≤ 4. Déjà vus dans l'année : fonctions affines, second degré **factorisé** (racines, signe), suites géométriques (qⁿ, seuil trouvé à la calculatrice).
- **Pas au programme** : variable aléatoire, loi, espérance (mot et notation) ; coefficients binomiaux, loi binomiale, factorielle ; loi géométrique ; fonctions x ↦ aˣ (chapitre suivant) ;
  logarithme ; limites (écrire « se rapproche de ») ; discriminant ; formule des probabilités totales sous ce nom (dire « on additionne les probabilités des chemins »).
- Plus de 4 épreuves : seulement « aucun succès en n épreuves », probabilité qⁿ, et l'énoncé rappelle que l'on multiplie les probabilités le long du chemin.
- Un élève doit pouvoir tout faire seul, variantes autonomes comprises. Dans « Pour aller plus loin », tout mot nouveau est expliqué dans l'énoncé, variante autonome comprise.

## Déjà en base, à ne pas refaire

« Le jeu du dé et de la pièce », « Épreuves de Bernoulli : deux ou trois répétitions », « … quatre répétitions » (1re générale), les paris du chevalier de Méré (1re spé),
« Pile-face ou pile-pile », « Le jeu du six » (Tle complémentaires), « Les tirs au but » (Tle), « Deux tests valent-ils mieux qu'un ? », « Le problème de Monty Hall »,
« Achille et la tortue » (1re spé). Un énoncé ne renvoie jamais à un autre exercice.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (independent events, tree diagram, trial, success, fair, draw, engine, failure).
  Deux ou trois phrases de contexte au plus ; aucun autre fait historique que ceux du plan. Rien qui encourage le jeu d'argent.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; milliers : `$456\,976$`. Pas de crochets dans le
  texte brut. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, ni d'espace négative `\!` (ils font échouer tout le PDF). Dans un même exercice, une lettre
  n'a qu'un sens. Une fraction dans le texte : `\dfrac`. Valeur exacte d'abord, valeur approchée ensuite avec `\approx`. Pourcentage : `~30~ %`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais de paragraphe collé après une liste à puces.
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement ; couper les lignes longues.
- Tableaux markdown : formules des cellules en `$…$` ; 6 colonnes au plus. Arbre : 3 épreuves au plus en arbre complet ; pour 4 épreuves, un seul chemin ou un arbre arrêté
  tôt. Un arbre d'énoncé ne donne aucune réponse demandée. 4 couleurs au plus.
- Python : bloc ` ```python `, lignes courtes ; identifiants entre backticks dans le texte. Tout programme est exécuté dans `assert_all.py` (graine fixée). Un résultat de
  simulation cité est présenté comme un exemple.
- Corrigé complet : commencer par une phrase qui dit l'idée ; dire où sert l'indépendance ; conclusion en français (que veut dire le nombre trouvé ?).

## Fichiers

`md/<CLÉ>-guided.md` et `md/<CLÉ>-autonomous.md` (même problème, 3 ou 4 questions ouvertes, corrigé propre). Mêmes noms dans `sol/`, `en/`, `sol-en/`.
`generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction` ; pas de sympy).
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
