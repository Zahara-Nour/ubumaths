# Conventions — grands classiques de « Mesurer une hausse ou une baisse : l'information chiffrée », Seconde (2)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md`.
Disposition et style à imiter : `data/fiches/classiques-2de-equations/classiques/` et `data/fiches/classiques-2de-fonctions-reference/classiques/`
(md, sol, en, sol-en, generic.txt, verif/assert_all.py, bloc ` ```courbe `).
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (2de, `src/lib/server/programmes/transcriptions/2.md`, lignes 560 à 600)

**Onzième chapitre de l'année** : après les nombres, le calcul algébrique, les équations, toutes les fonctions, les tableaux de signes, les vecteurs et les droites ;
**avant** les statistiques, les tableaux croisés et les probabilités conditionnelles.

- Disponible : tout le collège ; en 2de : fractions littérales, puissances entières, équations et inéquations du premier degré, équation quotient, fonctions et variations,
  fonction inverse (décroissante sur ]0 ; +∞[) ; **dans ce chapitre** : proportion, pourcentage de pourcentage, variation absolue, coefficient multiplicateur, taux
  d'évolution, évolutions successives (produit), évolution réciproque (inverse) ; Python : `if`, `for`, `while`, fonctions.
- **Pas encore vu** : suites (ni mot « suite », ni notation indicée u_n), logarithme, exponentielle, racine n-ième et exposant fractionnaire, taux d'évolution moyen,
  limites, probabilités conditionnelles, **listes en Python**, symboles ∀ et ∃.
- Toujours dire **de quoi** on prend un pourcentage. Distinguer « point de pourcentage » (différence de deux proportions) et taux d'évolution : le terme
  « point de pourcentage » s'explique dans l'énoncé où il sert.
- Rien d'autre que le disponible ; faisable seul, variantes autonomes comprises. Un énoncé ne renvoie jamais à un autre exercice.
- Une approximation est annoncée comme telle.
- **Niveau de langue** : phrases courtes, un exemple numérique avant chaque cas général, au plus deux lettres neuves par question. Pas de jargon.

## Déjà en base ou réservé, à ne pas refaire

« Augmentations et réductions », « Proportions et pourcentages — séries 1 et 2 », « Évolutions — séries 1 et 2 » (2de). Réservés : le nénuphar qui double chaque jour (1re générale),
les suites géométriques et le seuil par logarithme (1re, Terminale), l'effet Will Rogers et les moyennes (chapitre « statistiques »), le paradoxe de Simpson (« tableaux croisés »).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (percentage, percentage point, rate of change, multiplier, percentage increase/decrease, dry matter, compound interest, savings account, double, halve, purchasing power, spoonful, spreadsheet). Monnaie : € dans les deux langues.
- Deux ou trois phrases d'histoire ou de contexte au plus ; aucun fait historique incertain, aucune citation.
- **Données fictives** : aucune marque, aucun nom de personne privée. **Accords** : tournures neutres, sans genre imposé à l'élève.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux langues ; les intervalles
  entre `$` : `$[0\,;5[$`. Pas de crochets dans le texte brut. Grands nombres : $6\,371\,000$. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`, `\varepsilon`, `\lfloor`,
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
modifier. `generic.txt` : « CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. Fichier vide si aucune. `h(…)`, `f(…)` se lisent
comme des fonctions par défaut : écrire un produit `h \times (…)`.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (bibliothèque standard seulement), programmes lus dans les `.md` et exécutés.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
