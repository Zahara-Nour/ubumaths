# Conventions — grands classiques de « Sinus et cosinus », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-tspe-limites-fonctions/` ; figures de géométrie :
`data/fiches/classiques-1spe-trigonometrie/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py, verif/figures.py). Les
mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, « Fonctions sinus et cosinus », lignes 497 à 513)

Chapitre placé après récurrence et limites de suites, limites de fonctions, continuité, convexité, logarithme.

- Disponible : tout le programme de 1re spé (cercle trigonométrique, radian, valeurs remarquables, angles associés, produit scalaire,
  second degré, exponentielle) ; récurrence ; limites ; continuité et théorème des valeurs intermédiaires ; dérivée d'une composée ;
  dérivée seconde, convexité ; logarithme népérien ; sinus et cosinus : dérivées, variations, parité, périodicité, courbes,
  cos x = a, cos x ≤ a. Cosinus, sinus et tangente **dans le triangle rectangle** (collège).
- **Pas disponible** : formules d'addition et de duplication (Terminale maths expertes), fonction tangente, arcsin / arccos /
  arctan (« la touche cos⁻¹ de la calculatrice » se dit), inégalité des accroissements finis, primitives, intégrales, équations différentielles
  (chapitres suivants), loi des sinus et théorème de l'angle inscrit, notation Σ (écrire des points de suspension).
- « Grands classiques » : rien d'autre que le disponible. Un élève de Terminale doit pouvoir tout faire seul, variantes
  autonomes comprises. Une formule de physique est donnée, avec le sens et l'unité de chaque lettre.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans une
  variante autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« Une fonction continue de [0 ; 1] dans [0 ; 1] a un point fixe » (existence de la solution de cos x = x), « Pourquoi sin x est
proche de x », « Approcher le sinus par un polynôme », « Les formules d'addition », « La fonction sin(x)/x sur ]0 ; 2π] », « sin(1/x) n'a
pas de limite en 0 », « L'échelle qui glisse » (1re), « La marée », « La grande roue », « La tension du secteur ». Réservé au chapitre des
équations différentielles : le ressort y″ + ω²y = 0 (ici, on vérifie seulement une relation par le calcul, sans rien résoudre).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (sine, cosine, tangent, period, odd / even
  function, envelope, damping, angle of incidence, angle of refraction).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Dans `~…~`, le grec s'écrit avec l'antislash (`~\theta~`). Limites :
  `$\lim\limits_{x \to +\infty} f(x) = 0$`. Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut
  (intervalle : `$[0\,;1]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi` (écrire `\phi`), `\varepsilon`, `\lfloor` : ils cassent le PDF.
  Dans un même exercice, une lettre n'a qu'un sens.
- Angles en radians ; quand on donne des degrés, dire l'unité et rappeler le mode de la calculatrice.
- Primes hors f, g, h, u, v, w, F, G, H : `$…$`, ou déclarer la lettre dans `generic.txt`. Attention : déclarer une lettre annule
  la liste par défaut, il faut alors déclarer TOUTES les lettres de fonctions de l'exercice (« C01: A,B,g »).
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues.
- Python : bloc ` ```python `, lignes courtes ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu
  est exécuté dans `assert_all.py`.
- Figure : bloc natif ` ```figure ` ou ` ```courbe ` (4 couleurs au plus, noms de la palette), seulement si le plan le dit.
  Une figure d'énoncé ne donne aucune réponse. Pas d'image externe. Unités égales sur les deux axes quand un angle se voit. Coordonnées
  calculées, contrôlées dans `verif/`.
- Corrigé complet : chaque étape justifiée, signe de la dérivée justifié, théorème nommé avec ses hypothèses vérifiées, conclusion en
  français. Commencer par une phrase qui dit l'idée. N'arrondir qu'à la fin ; distinguer `=` et `\approx`.
- Version guidée : 6 questions principales au plus ; si le plan en propose davantage, regrouper.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (`Fraction`, `Decimal`, `math` ; pas de sympy dans ce venv),
   programmes exécutés compris. `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
