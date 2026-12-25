# Conventions — grands classiques de « Trigonométrie », 1re spécialité (1_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (blocs ` ```figure `, ` ```courbe `, ` ```variation ` compris).
Disposition et style à imiter : `data/fiches/classiques-1spe-suites/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py), validé par David. Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas
choisir un autre contenu.

## Programme (1re spé, `src/lib/server/programmes/transcriptions/1_SPE.md`, « Trigonométrie »)

- Disponible : cercle trigonométrique, radian, longueur d'arc (rayon × angle en radians), enroulement, cosinus et sinus
  d'un réel, valeurs remarquables, angles associés lus sur le cercle, cos² x + sin² x = 1. Du collège et de la 2de :
  cosinus, sinus et tangente dans le triangle rectangle (touches de la calculatrice comprises), Pythagore, Thalès, triangles
  semblables, somme des angles, distance dans un repère orthonormé. Déjà vus dans l'année : second degré, dérivation,
  exponentielle, Python.
- **Pas disponible en 1re** : produit scalaire et Al-Kashi (chapitre SUIVANT), loi des sinus, formules d'addition et de
  duplication, dérivées de sinus et cosinus, fonction tangente, angle inscrit, limites, complexes. La tangente à un cercle
  est perpendiculaire au rayon : le rappeler dans l'énoncé.
- « Grands classiques » : rien d'autre que le disponible. Un élève de 1re doit pouvoir tout faire seul, variantes autonomes
  comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir, avec un petit exemple ou
  une question d'entraînement, variante autonome comprise. Aucune connaissance de Terminale supposée. Pas de `\lim` : écrire
  « se rapproche de ». Un énoncé ne renvoie jamais à un autre exercice de la fiche.

## Déjà en base, à ne pas refaire

« Approcher π comme Archimède », « Archimède encadre π », « Du méridien au mètre » (R = longueur d'arc / angle, Paris-Barcelone),
« Démontrer les valeurs remarquables », « Angles associés », « Équations cos x = a et sin x = a », « Combien de solutions ? »,
« Distance inaccessible », « L'horloge », « La grande roue », « La marée », « La tension du secteur ». Second degré : « Le
rectangle d'or ».

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/`.
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues. Pas de
  crochets dans le texte brut (segment, intervalle : `$[AB]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`.
- Primes hors f, g, h, u, v, w, F, G, H : déclarer la lettre dans `generic.txt` (« C04: V ») ou écrire en `$…$`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*`.
- Python : bloc ` ```python ` ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu est exécuté
  dans `assert_all.py`.
- Angles en radians, sauf données en degrés : dire alors l'unité, et rappeler le mode de la calculatrice.
- Figure : blocs natifs ` ```figure ` ou ` ```courbe ` (4 couleurs au plus, noms de la palette). Une figure d'énoncé ne donne
  aucune réponse. Pas d'image externe. Unités égales sur les deux axes quand un angle ou une symétrie se voit.
- Corrigé complet : chaque étape justifiée, signe de la dérivée justifié s'il y en a une, conclusion en français. Commencer par une phrase qui dit l'idée.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (sympy, Fraction ; python : celui que donne le brief), programmes exécutés compris.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
