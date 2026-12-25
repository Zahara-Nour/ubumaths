# Conventions — grands classiques de « Limites de fonctions », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` ; langage des figures : `docs/systeme/geometrie/dsl-builtins.md`.
Disposition et style à imiter : `data/fiches/classiques-tspe-recurrence-limites/` et, pour les figures,
`data/fiches/classiques-1spe-derivation/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py). Les mathématiques sont
fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, « Limites des fonctions »)

Troisième chapitre de l'année (oct.-nov.), après « Récurrence et limites de suites ».

- Disponible : tout le programme de 1re spé (dérivation, taux de variation, second degré, exponentielle, sinus et cosinus
  d'un réel, valeur absolue, dérivée de x ↦ f(ax + b)) ; limites de suites ; limite finie ou infinie d'une fonction en un point, en
  +∞, en −∞ ; asymptotes horizontales et verticales ; opérations ; composition des limites « en contexte » (poser X = …) ;
  comparaison, gendarmes ; croissance comparée : e^x / x^n tend vers +∞ en +∞.
- **Pas encore vu** : continuité (ne jamais écrire « car f est continue » ; ne pas parler de prolongement par continuité),
  théorème des valeurs intermédiaires, dérivée d'une composée quelconque (donc pas de dérivée de e^(−1/x) ni de √(1 − x²) :
  les variations se prouvent en comparant deux images), dérivées de sin et cos, convexité, logarithme, intégrales.
- « Grands classiques » : rien d'autre que le disponible. Un élève de Terminale doit pouvoir tout faire seul, variantes
  autonomes comprises. Une formule de physique est donnée, avec le sens et l'unité de chaque lettre.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans une
  variante autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« L'exponentielle l'emporte sur les puissances » (croissance comparée démontrée), « La règle de L'Hôpital », « Prolonger une
fonction en un point » ((x² − 4)/(x − 2), (e^x − 1)/x, 1/x), « La fonction sin(x)/x sur ]0 ; 2π] », « Une exponentielle de racine
carrée ». Réservés à d'autres chapitres : la fonction tangente, sin x ≈ x (1re).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (limit, vertical / horizontal / oblique
  asymptote, squeeze theorem, indeterminate form, tends to).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Limites : `$\lim\limits_{x \to +\infty} f(x) = 0$`.
  Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de
  `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (font échouer tout le PDF : écrire `\epsilon`). Dans un même exercice,
  une lettre n'a qu'un sens.
- Limites, dans tous les corrigés : dire d'où vient le résultat (opérations, comparaison, gendarmes, croissance comparée,
  composition « en posant X = … », définition). Une forme indéterminée est nommée. Chaque limite infinie ou finie qui
  donne une asymptote est interprétée. Jamais « 1/0 » ni « 0⁺ » dans un calcul : écrire « le dénominateur tend vers 0 en
  restant strictement positif ». Limite d'un seul côté : `$\lim\limits_{x \to 1,\ x<1}$` si le PDF le rend, sinon une phrase ;
  une seule forme dans toute la fiche.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF :
  couper les lignes longues.
- Python : bloc ` ```python `, lignes courtes ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu
  est exécuté dans `assert_all.py`.
- Figure : bloc natif ` ```figure ` ou ` ```courbe ` (4 couleurs au plus, noms de la palette), seulement si le plan le dit.
  Une figure d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : chaque étape justifiée, théorème nommé avec ses hypothèses vérifiées, conclusion en français. Commencer
  par une phrase qui dit l'idée. N'arrondir qu'à la fin ; distinguer `=` et `\approx`.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) : même problème, 2 à 4
questions ouvertes, corrigé propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà
écrits : ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (sympy, Fraction), programmes exécutés compris.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
