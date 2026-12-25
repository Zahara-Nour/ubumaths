# Conventions — grands classiques de « Multiples et diviseurs », Seconde (2)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-1spe-suites/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py) ; exemple de figure ` ```figure ` : `data/fiches/classiques-1spe-probabilites/plus-loin/md/P01-guided.md`.
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (2de, `src/lib/server/programmes/transcriptions/2.md`, lignes 101 à 176 et 268 à 288)

**Deuxième chapitre de l'année, en Seconde** : juste après « nombres réels ». L'élève sort de troisième.

- Disponible : tout le collège (critères de divisibilité par 2, 3, 5, 9, nombres premiers, décomposition, division euclidienne,
  puissances, distributivité simple et double, équations du premier degré) ; en 2de : ℕ, ℤ, définition de multiple, diviseur, pair, impair
  (a = kb), somme de deux multiples, carré d'un impair ; logique : contre-exemple, implication, réciproque, équivalence,
  disjonction de cas, raisonnement par l'absurde ; Python : variables, `if`, `for`, `while`, fonctions.
- **Pas encore vu** : identités remarquables (redévelopper), récurrence, suites, congruences, PGCD, théorème de Gauss, unicité de la
  décomposition comme théorème (« on admet »), **listes en Python**, somme avec Σ, notation n!, symboles ∀ et ∃, logarithme.
  `//` et `%` en Python : rappeler ce qu'ils renvoient à la première utilisation de chaque énoncé.
- « Grands classiques » : rien d'autre que le disponible. Un élève de Seconde doit pouvoir tout faire seul, variantes autonomes comprises.
  Le mot « PPCM » ne s'emploie pas (dire « plus petit multiple commun non nul »).
- « Pour aller plus loin » : l'outil neuf (PGCD, congruence, inverse modulo 26) est **entièrement** expliqué dans l'énoncé, avec un exemple,
  avant de servir, **y compris dans la variante autonome**. Un énoncé ne renvoie jamais à un autre exercice.
- **Niveau de langue** : phrases courtes, un exemple numérique avant chaque cas général, au plus deux lettres neuves par question. Une
  démonstration est découpée en pas courts. Pas de jargon (« sans perte de généralité », « trivial », « modulo » sans explication).

## Déjà en base, à ne pas refaire

« Triangles rectangles presque isocèles » (2de), « Quotient de deux nombres premiers » (2de), « Le petit théorème de Fermat par des
colliers de perles », « Le principe des tiroirs », « Combien de chiffres a le plus grand nombre premier connu ? », « La formule du crible »
(Terminale). Réservés à d'autres chapitres : irrationalité de √2, développements périodiques, fractions continues.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (multiple, divisor/factor, prime number, prime factor,
  remainder, even, odd, highest common factor (HCF), congruent modulo 7, check digit, barcode, sieve, perfect number, proper divisor,
  proof by contradiction, counterexample, shift cipher). En anglais, l'exemple d'un mot chiffré reste le même (MATHS).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- **Données fictives** : code-barres du plan seulement, aucune marque, aucun nom de personne privée, aucun numéro réel.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; grands entiers
  `$33\,550\,336$` (un code-barres s'écrit sans espace, en texte). Nombre écrit avec ses chiffres : `$\overline{abcd}$` (vérifier le rendu PDF), expliquer cette
  notation une fois. Pas de crochets dans le texte brut. Congruence : `$33\equiv5\ [7]$` entre `$`. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\lfloor`,
  `\rfloor`, `\pmod` (font échouer le PDF). Dans un même exercice, une lettre n'a qu'un sens.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais « 1. a. texte », jamais de paragraphe collé après une
  liste à puces (V388).
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues.
- Tableaux : formules des cellules en `$…$` ; au plus 6 colonnes de valeurs (couper en deux tableaux au-delà).
- Python : bloc ` ```python `, lignes de 45 caractères au plus ; dans le texte, identifiants entre backticks. Ni liste, ni compréhension. Tout programme
  donné ou attendu est exécuté dans `assert_all.py`, y compris l'énoncé à trous une fois complété.
- Figure : bloc natif ` ```figure ` (4 couleurs au plus, noms de la palette), seulement si le plan le dit, avec une
  `description:`. Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : commencer par une phrase qui dit l'idée, justifier chaque étape, conclure en français. Dire « il existe un entier k tel que »
  chaque fois qu'on se sert de la définition d'un multiple.
- Version guidée : 6 questions au plus, sous-questions courtes. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` si le plan l'indique (A) : même problème, 2 à 4 questions ouvertes,
corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les
modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. Fichier vide si aucune.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (bibliothèque standard seulement), programmes lus dans les `.md` et exécutés.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
