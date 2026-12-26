# Conventions — grands classiques de « Variations et extrémums », Seconde (2)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (blocs `figure`, `courbe`, `variation`) ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-2de-notion-fonction/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py, figures et courbes) ; figures planes : `data/fiches/classiques-2de-calcul-algebrique/` ; tangente et courbe :
`data/fiches/classiques-1spe-derivation/` ; solide en perspective : `data/fiches/classiques-tspe-espace-equations/classiques/md/C03-guided.md`.
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (2de, `src/lib/server/programmes/transcriptions/2.md`, lignes 517 à 549)

**Sixième chapitre de l'année** : après nombres réels, multiples, calcul algébrique, équations, notion de fonction ; **avant** fonctions de
référence, tableaux de signes, vecteurs, droites.

- Disponible : tout le collège (Pythagore, Thalès, patrons, aires, cercle circonscrit d'un triangle rectangle, vitesse moyenne, fonctions affines et
  leurs droites) ; en 2de : intervalles, identités remarquables, factoriser, comparer par la différence, équations et inéquations du premier degré, f(x) = k et f(x) < k
  à la lecture ; **ce chapitre** : croissante, décroissante (définition avec a < b), tableau de variations, maximum, minimum, variations d'une fonction
  affine, balayage ; Python : variables, `if`, `for`, `while`, fonctions.
- **Pas encore vu** : la fonction carré et ses variations, la parabole et son sommet (dire « la courbe »), résoudre x² = k ou x² < k comme méthode, tableau de signes, discriminant,
  équation de droite réduite au-delà de la fonction affine, distance dans un repère (passer par Pythagore), vecteurs, dérivée, vitesse instantanée, limite,
  **listes en Python**, symboles ∀ et ∃.
- Prouver un maximum M : montrer que f(x) = M − (un carré, ou un nombre positif fois un carré), ou par le tableau de variations.
- « Grands classiques » : rien d'autre que le disponible ; faisable seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé, avec un exemple, avant de servir, **y compris
  dans la variante autonome**. Un énoncé ne renvoie jamais à un autre exercice.
- **Niveau de langue** : phrases courtes, un exemple numérique avant chaque cas général, au plus deux lettres neuves par question. Pas de jargon.

## Déjà en base, à ne pas refaire

« Le plus grand enclos » et « Un enclos le long d'un mur » (1re spé), « Le symétrique d'un point et le plus court chemin » (1re spé), « Un rectangle d'aire maximale
sous une courbe » (Terminale), « Paris-New York par le plus court chemin » (Terminale). Réservés à d'autres chapitres : la chute des corps (Galilée, la fonction carré), le boulet de
Galilée, Galilée de l'accélération à la distance.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (increasing, decreasing, maximum, table of variations, net, cuboid, edge, face, average speed, instantaneous speed,
  slope, chord, semicircle, scan with a step). Monnaie : € dans les deux langues.
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation. Didon : dire « la légende raconte ».
- **Données fictives** : aucune marque, aucun nom de personne privée. **Accords** : tournures neutres, sans genre imposé à l'élève.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; les intervalles
  entre `$` : `$[0\,;8]$`. Pas de crochets dans le texte brut. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\pmod` (font échouer le PDF).
  Dans un même exercice, une lettre n'a qu'un sens.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais « 1. a. texte », jamais de paragraphe collé après une
  liste à puces (V388).
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues.
- Tableaux : formules des cellules en `$…$` ; au plus 6 colonnes de valeurs (couper en deux tableaux au-delà). Tableau de variations : bloc ` ```variation `.
- Python : bloc ` ```python `, lignes de 45 caractères au plus ; dans le texte, identifiants entre backticks. Ni liste, ni compréhension. Tout programme
  donné ou attendu est exécuté dans `assert_all.py`, y compris l'énoncé à trous une fois complété.
- Figure : bloc natif ` ```figure ` ; courbe de fonction : bloc ` ```courbe `, `taille:` et `axes:` compris (4 couleurs au plus, noms de la palette), avec une
  `description:`. Repère orthonormé visuel pour toute figure de géométrie (pas de triangle déformé). Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : commencer par une phrase qui dit l'idée, justifier chaque étape, conclure en français. Une lecture graphique se dit « on lit », un calcul se justifie.
- Version guidée : 6 questions au plus, sous-questions courtes. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` si le plan l'indique (A) : même problème, 2 à 4 questions ouvertes,
corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les
modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. Fichier vide si aucune.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (bibliothèque standard seulement, `Fraction` pour l'exact), programmes lus dans les `.md` et exécutés.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. `PYTHON_FICHES=/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python pnpm fiche:verifier <dossier> "<titre>"`, et regarder les pages PNG, figures comprises.
4. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
