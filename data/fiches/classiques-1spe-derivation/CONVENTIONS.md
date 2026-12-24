# Conventions — grands classiques de « Dérivation », 1re spécialité (1_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (blocs ` ```figure `, ` ```courbe `, ` ```variation ` compris).
Disposition et style à imiter : `data/fiches/classiques-1spe-suites/` (md, sol, en, sol-en, generic.txt,
verif/assert_all.py), validé par David. Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas
choisir un autre contenu.

## Programme (1re spé, `src/lib/server/programmes/transcriptions/1_SPE.md`, « Dérivation » et « Variations »)

- Disponible : taux de variation, nombre dérivé, tangente et son équation, f(a + h) ≈ f(a) + f′(a)h ; dérivées de x²,
  x³, xⁿ (n entier relatif), 1/x, √x ; somme, produit, inverse, quotient ; signe de f′ et variations, extremum,
  position relative de deux courbes, fonctions paires et impaires ; second degré ; Python.
- **Pas disponible en 1re** : dérivée d'une composée (même √u, uⁿ ou f(ax + b)), dérivée seconde, convexité, théorème des
  valeurs intermédiaires, continuité, limites hors du taux de variation. L'exponentielle vient APRÈS ce chapitre :
  aucun e^x dans ces deux fiches. Les dérivées de sinus et cosinus ne sont pas connues non plus.
- « Grands classiques » : rien d'autre que le disponible. Pas de `\lim` : écrire « se rapproche de ». Un élève de 1re doit
  pouvoir tout faire seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans la
  variante autonome), avec un petit exemple ou une question d'entraînement. Aucune connaissance de Terminale supposée.
  Un énoncé ne renvoie jamais à un autre exercice de la fiche.

## Déjà en base, à ne pas refaire

« Boîte ouverte de volume maximal », « La canette la plus économique », « Tangentes issues d'un point », « Position d'une
courbe par rapport à une tangente », « Tangentes particulières », « Extremum et inégalité », « Un enclos le long d'un mur »,
« Une porte sous une arche », « Coût marginal et bénéfice maximal », « Un métro entre deux stations ». Et « La méthode de
Héron » (Suites, Pour aller plus loin).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/`.
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues. Pas de
  crochets dans le texte brut (segment, intervalle : `$[AB]$`). Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`.
- Primes hors f, g, h, u, v, w, F, G, H : déclarer la lettre dans `generic.txt` (« C04: V ») ou écrire en `$…$`. `h` sert
  souvent d'accroissement : ne pas l'employer aussi comme fonction dans le même exercice.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*`.
- Python : bloc ` ```python ` ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu est exécuté
  dans `assert_all.py`.
- Figure : blocs natifs ` ```figure ` ou ` ```courbe ` (4 couleurs au plus, noms de la palette). Une figure d'énoncé ne donne
  aucune réponse. Pas d'image externe. Unités égales sur les deux axes quand un angle ou une symétrie se voit.
- Corrigé complet : chaque étape justifiée, signe de la dérivée justifié, tableau de variations quand on étudie une
  fonction, conclusion en français. Commencer par une phrase qui dit l'idée.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (sympy, Fraction), programmes exécutés compris.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
