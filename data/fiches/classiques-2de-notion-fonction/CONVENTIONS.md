# Conventions — grands classiques de « La notion de fonction », Seconde (2)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-2de-multiples-diviseurs/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py) ; figures et courbes : `data/fiches/classiques-1spe-derivation/`.
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (2de, `src/lib/server/programmes/transcriptions/2.md`, lignes 123 à 175 et 465 à 549)

**Cinquième chapitre de l'année** : après nombres réels, multiples, calcul algébrique, équations ; **avant** variations, fonctions de
référence, tableaux de signes, vecteurs, droites.

- Disponible : tout le collège (image, antécédent, f(x), fonctions linéaires et affines et leurs droites, volumes du cylindre et du cône,
  Thalès, Pythagore, sinus et cosinus dans le triangle rectangle, périmètre et aire du cercle, racine carrée) ; en 2de : intervalles, réunion,
  équations et inéquations du premier degré, ensemble de définition, courbe d'équation y = f(x), f(x) = k et f(x) < k ; logique
  (contre-exemple, disjonction de cas) ; Python : variables, `if`, `for`, `while`, fonctions.
- **Pas encore vu** : le vocabulaire « croissante », « décroissante », « maximum », tableau de variations (dire « la courbe monte, descend, de plus
  en plus vite »), la formule de la distance dans un repère (passer par Pythagore), coordonnées de vecteurs, dérivée, vitesse instantanée, suites,
  Σ, radian, sinus d'un angle obtus, **listes en Python**, symboles ∀ et ∃. Racine cubique : hors de l'énoncé.
- « Grands classiques » : rien d'autre que le disponible ; faisable seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé, avec un exemple, avant de servir, **y compris
  dans la variante autonome**. Un énoncé ne renvoie jamais à un autre exercice.
- **Niveau de langue** : phrases courtes, un exemple numérique avant chaque cas général, au plus deux lettres neuves par question. Pas de jargon.

## Déjà en base, à ne pas refaire

« Le remplissage d'une cuve » (évaluation, une cuve, fonction affine), « Le prix d'une course en taxi », « Deux tarifs de cinéma », « Louer une voiture »,
« La vidange d'un réservoir » (Terminale). Réservés à d'autres chapitres : le problème de Didon, la fourmi sur la boîte, l'horizon, la chute des corps.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (graph, input/image, « a value whose image is… » pour antécédent, domain, floor function, flow rate,
  cross-section, step function, car park, chord, wheel, cycloid, rolling without slipping, counterexample). Monnaie : € dans les deux langues.
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- **Données fictives** : aucune marque, aucun nom de personne privée. **Accords** : tournures neutres, sans genre imposé à l'élève.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; les intervalles
  entre `$` : `$[0\,;5[$`. Pas de crochets dans le texte brut. Partie entière : la fonction se note ~E~, jamais avec des crochets. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\lfloor`,
  `\rfloor`, `\pmod` (font échouer le PDF). Dans un même exercice, une lettre n'a qu'un sens.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais « 1. a. texte », jamais de paragraphe collé après une
  liste à puces (V388).
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues.
- Tableaux : formules des cellules en `$…$` ; au plus 6 colonnes de valeurs (couper en deux tableaux au-delà).
- Python : bloc ` ```python `, lignes de 45 caractères au plus ; dans le texte, identifiants entre backticks. Ni liste, ni compréhension. Tout programme
  donné ou attendu est exécuté dans `assert_all.py`, y compris l'énoncé à trous une fois complété.
- Figure : bloc natif ` ```figure ` ; courbe de fonction : bloc ` ```courbe ` (voir `docs/systeme/ubumark.md` § Courbe, et
  `data/fiches/classiques-1spe-derivation/`), `taille:` et `axes:` compris (4 couleurs au plus, noms de la palette), seulement si le plan le dit, avec une
  `description:`. Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : commencer par une phrase qui dit l'idée, justifier chaque étape, conclure en français. Une lecture graphique se dit « on lit », un calcul se justifie.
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
