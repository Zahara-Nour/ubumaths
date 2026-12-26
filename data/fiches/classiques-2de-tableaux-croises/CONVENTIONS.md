# Conventions — « Croiser deux caractères : les tableaux croisés », Seconde (2)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md`.
Disposition et style à imiter : `data/fiches/classiques-2de-information-chiffree/classiques/` et `data/fiches/classiques-2de-droites/plus-loin/`
(md, sol, en, sol-en, generic.txt, verif/assert_all.py).
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (2de, `src/lib/server/programmes/transcriptions/2.md`, lignes 604 à 626)

**Avant-dernier chapitre de l'année** : après tous les autres, information chiffrée et statistiques comprises ; **avant** les probabilités conditionnelles.

- Disponible : tout le collège (probabilité d'une issue, équiprobabilité) ; en 2de : proportions, pourcentage de pourcentage, taux d'évolution, coefficient
  multiplicateur, inégalités, inéquations du premier degré, moyenne pondérée ; Python : `if`, `for`, `while`, fonctions, `random()` ;
  **dans ce chapitre** : tableau croisé d'effectifs, fréquence marginale, fréquence conditionnelle, filtrer deux listes avec `and`, `or`, `not`.
- **Pas encore vu** : probabilité conditionnelle et sa notation, arbre pondéré, indépendance, loi, espérance, symboles ∀, ∃, Σ, suites.
  Les listes ne sont pas exigibles : expliquer `liste[i]` dans l'énoncé où elles servent.
- Vocabulaire : « fréquence conditionnelle » se dit toujours avec sa population (« parmi les femmes, la fréquence des admissions »). « Point de
  pourcentage » s'explique dans l'énoncé où il sert.
- « Grands classiques » : rien d'autre que le disponible ; faisable seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé, avec un exemple, avant de servir, **y compris dans la variante autonome**.
- Un énoncé ne renvoie jamais à un autre exercice. Une approximation est annoncée comme telle. Arrondir seulement à la fin.
- **Niveau de langue** : phrases courtes, un exemple numérique avant chaque cas général, au plus deux lettres neuves par question. Pas de jargon.

## Déjà en base ou réservé, à ne pas refaire

« Statistiques — série 2 », « Probabilités — série 1 » (2de), « Du tableau à l'arbre et retour » (1re). Réservés au chapitre « probabilités conditionnelles » :
tests de dépistage, Monty Hall, les deux enfants, l'erreur du procureur. Au chapitre « statistiques » : l'effet Will Rogers.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (two-way table, marginal frequency, conditional frequency, percentage point, percentage change, survivor, crew, first class, maternity ward/clinic, midwife, death, applicant, admitted, rejected, department, placebo, treatment, chi-squared, threshold, sample).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- **Données fictives** : aucune marque, aucun nom de personne privée. Les données historiques du plan sont réelles, celles dites inventées le sont : le dire dans l'énoncé. **Accords** : tournures neutres, sans genre imposé à l'élève.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; les intervalles
  entre `$` : `$[0\,;5[$`. Pas de crochets dans le texte brut. Grands nombres : $6\,371\,000$. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\lfloor`,
  `\rfloor`, `\pmod` (font échouer le PDF). Dans un même exercice, une lettre n'a qu'un sens.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais « 1. a. texte », jamais de paragraphe collé après une
  liste à puces (V388).
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues.
- Tableaux croisés : tableau markdown (cases à remplir laissées vides ou `$\ldots$`), ou bloc ` ```tableau-croise ` (option `masquer:`) si son rendu convient ; pas de mélange dans un exercice.
- Diagramme : bloc natif ` ```barres ` (option `couches:`), au corrigé, un par exercice au plus, s'il éclaire vraiment.
- Tableaux : formules des cellules en `$…$` ; au plus 6 colonnes de valeurs (couper en deux tableaux au-delà).
- Python : bloc ` ```python `, lignes de 45 caractères au plus ; dans le texte, identifiants entre backticks. Pas de compréhension ; listes seulement dans C01, expliquées. Tout programme
  donné ou attendu est exécuté dans `assert_all.py`, y compris l'énoncé à trous une fois complété.
- Figure : bloc natif ` ```figure ` ; courbe de fonction : bloc ` ```courbe ` (voir `docs/systeme/ubumark.md` § Courbe, et
  `data/fiches/classiques-1spe-derivation/`), `taille:` et `axes:` compris (4 couleurs au plus, noms de la palette), seulement si le plan le dit, avec une
  `description:`. Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : commencer par une phrase qui dit l'idée, justifier chaque étape, conclure en français. Une lecture graphique se dit « on lit », un calcul se justifie.
- Version guidée : 6 questions au plus, sous-questions courtes. Si le plan est plus riche, garder tout mais en regroupant.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` si le plan l'indique (A) : même problème, 2 à 4 questions ouvertes,
corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les
modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. Fichier vide si aucune. `h(…)`, `f(…)` se lisent
comme des fonctions par défaut : écrire un produit `h \times (…)`.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (bibliothèque standard seulement), programmes lus dans les `.md` et exécutés.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. `PYTHON_FICHES=/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python pnpm fiche:verifier <dossier> "<titre>"`, et regarder les pages PNG.
4. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
