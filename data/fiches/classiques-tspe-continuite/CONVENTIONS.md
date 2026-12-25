# Conventions — grands classiques de « Continuité », Terminale spécialité (T_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (bloc ` ```courbe ` : vers la ligne 1030) ; langage des figures :
`docs/systeme/geometrie/dsl-builtins.md`. Disposition et style à imiter : `data/fiches/classiques-1spe-suites/` et
`data/fiches/classiques-tspe-recurrence-limites/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py). Les
mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (Tle spé, `src/lib/server/programmes/transcriptions/T_SPE.md`, « Continuité des fonctions d'une variable réelle »)

Troisième chapitre de l'année, après récurrence et limites de suites, puis limites de fonctions.

- Disponible : tout le programme de 1re spé (dérivation, exponentielle, cos et sin d'un réel, lecture sur le cercle, parité,
  périodicité) ; récurrence, limites de suites, convergence monotone, gendarmes ; limites de fonctions ; continuité en un
  point (définie par les limites) et sur un intervalle ; dérivable ⇒ continue ; image d'une suite convergente par une
  fonction continue ; théorème des valeurs intermédiaires, cas strictement monotone ; dichotomie ; Python.
- **Pas encore vu** : dérivée d'une composée, dérivée seconde, convexité, logarithme, dérivées de cos et sin, intégrales.
  Sommes, produits et composées de fonctions continues : continues (admis, l'écrire « comme somme de fonctions continues »).
  La continuité de cos et sin sur ℝ est rappelée comme admise dans l'énoncé qui s'en sert.
- L'existence d'un maximum pour une fonction continue sur un segment n'est PAS au programme : admise dans l'énoncé si besoin.
- « Grands classiques » : rien d'autre que le disponible. Un élève de Terminale doit pouvoir tout faire seul, variantes
  autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé avant de servir (y compris dans une
  variante autonome). Aucune connaissance du supérieur supposée. Un énoncé ne renvoie jamais à un autre exercice.

## Déjà en base, à ne pas refaire

« Algorithme de dichotomie » (x³ + x − 1 sur 0 ; 1), « Encadrement par balayage », « Pourquoi la continuité est indispensable »
(x − 1 si x < 0, x + 1 sinon : prendre un autre contre-exemple), « Prolonger une fonction en un point », « Tarif d'une
course », « La suite u(n+1) = √(2 + u(n)) », « Une racine carrée, une suite et le nombre d'or ». Réservés à d'autres
chapitres : méthode de Newton (convexité), méthode de la sécante et taux d'un crédit (Terminale complémentaire), √2
irrationnel (2de : ici on l'admet).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (intermediate value theorem, continuous on,
  strictly increasing, fixed point, bisection, root).
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Limites : `$\lim\limits_{n \to +\infty} u_n = 0$`.
  Décimaux avec un POINT, dans les deux langues. Pas de crochets dans le texte brut (intervalle : `$[0\,;1]$`). Pas de
  `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon` (les deux dernières font échouer tout le PDF). Un produit de deux termes indicés s'écrit avec `\times` (`v_n u_n` collé casse le PDF). Dans un même exercice,
  une lettre n'a qu'un sens.
- Théorème des valeurs intermédiaires, dans tous les corrigés : fonction, **continue** sur l'intervalle (dire pourquoi), valeurs aux
  bornes, valeur intermédiaire, conclusion. Unicité : stricte monotonie, à part. Récurrence : propriété écrite,
  **initialisation**, **hérédité**, **conclusion**.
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

1. `verif/assert_all.py` : une assertion par résultat des corrigés (Fraction, Decimal, math : sympy n'est pas installé), programmes exécutés compris.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
