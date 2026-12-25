# Conventions — grands classiques de « Probabilités conditionnelles », Seconde (2)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (blocs `probtree`, `barres`, `figure`).
Disposition et style à imiter : `data/fiches/classiques-2de-droites/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py) ; arbres et
simulations : `data/fiches/classiques-1spe-probabilites/`. Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (2de, `src/lib/server/programmes/transcriptions/2.md`, « Probabilités », et « Croisement de deux variables qualitatives »)

**Dernier chapitre de l'année.** Tout le programme de 2de est vu.

- Disponible : issues, équiprobabilité et P(A) = Card(A)/Card(Ω), évènement contraire, probabilité d'un évènement = somme des probabilités de ses
  issues, notations $\overline{A}$, $A\cap B$ ; tableau croisé d'effectifs, fréquences conditionnelles ; **ce chapitre** : probabilité conditionnelle
  $P_A(B)$, arbre pondéré, produit le long d'un chemin, distinguer $P_A(B)$ et $P_B(A)$, faux positifs, sensibilité, spécificité ; fréquence proche de la
  probabilité quand n est grand ; simulation en Python (`randint`, `random`, fonctions, `for`, `if`) ; fonctions, équations, inéquations du premier degré.
- **Pas disponible** : le mot et la définition de l'indépendance de deux évènements ; la formule des probabilités totales et le mot « partition » ;
  la formule de Bayes ; variable aléatoire, loi au sens de la 1re, espérance ; coefficients binomiaux ; listes en Python ; symboles ∀ et ∃.
- **Probabilité d'un évènement lu sur un arbre** : chaque chemin est une issue ; on additionne les probabilités des chemins qui réalisent l'évènement (somme des
  probabilités des issues). L'énoncé le rappelle en une phrase là où il s'en sert, sans nommer de formule. Quand le plan donne un tableau d'effectifs, le préférer.
- « Grands classiques » : rien d'autre que le disponible ; faisable seul, variantes autonomes comprises.
- « Pour aller plus loin » : l'outil neuf est **entièrement** expliqué dans l'énoncé, avec un exemple, avant de servir, **y compris dans la
  variante autonome**. Un énoncé ne renvoie jamais à un autre exercice.
- Dire que l'équiprobabilité est une **hypothèse du modèle** : c'est le fil de la fiche.
- **Niveau de langue** : phrases courtes, exemple numérique avant chaque cas général, au plus deux lettres neuves par question. Pas de jargon.

## Déjà en base, à ne pas refaire

« Test de dépistage » (maladie 2 %, sensibilité 0.95, spécificité 0.90 : autres données ici), « Lire un tableau croisé », « Compléter un arbre pondéré »,
« Des courriels classés indésirables par la messagerie » (bac : un seul filtre donné). Réservés ailleurs, n'en pas parler : le paradoxe de Simpson
(tableaux croisés, 2de), le chevalier de Méré, le problème des partis, les dés du duc de Toscane (1re spé), les anniversaires (Terminale).

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/` (tree diagram, two-way table, outcome, equally likely, conditional probability,
  given that, heads/tails, drawer, goat, host, defendant, trace, sensitivity, specificity, odds, spam).
- Deux ou trois phrases d'histoire au plus, celles du plan ; aucun autre fait historique, aucune citation.
- **Données fictives** : aucune marque, aucune personne privée ; mots neutres (« la personne accusée », « l'enfant »). Rien qui encourage le jeu d'argent.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche) : `P_A(B)`, barres et intersections toujours entre `$`. Décimaux avec un POINT, dans les deux
  langues. Pas de crochets dans le texte brut. Pas de `\quad`, `\boxed`, `\phantom`, `\varphi`. Dans un même exercice, une lettre n'a qu'un sens.
- Valeur exacte d'abord (fraction irréductible), valeur approchée ensuite, avec `\approx`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ». Jamais « 1. a. texte », jamais de paragraphe collé après une
  liste à puces (V388).
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*` à une seule colonne d'alignement. Colonne étroite au PDF : couper les lignes longues, celles
  de Python comprises.
- Tableaux : formules des cellules en `$…$` ; au plus 6 colonnes de valeurs. Arbre : bloc `probtree`, 3 niveaux au plus.
- Python : bloc ` ```python ` ; dans le texte, identifiants entre backticks. Tout programme est exécuté dans `assert_all.py`, graine fixée. Un résultat de
  simulation cité est présenté comme un exemple et vient d'une vraie exécution.
- Un arbre, un tableau ou une figure d'énoncé ne donne aucune réponse. 4 couleurs au plus. Pas d'image externe.
- Corrigé complet : commencer par une phrase qui dit l'idée, justifier chaque étape (hypothèse d'équiprobabilité dite), conclure en français.
- Version guidée : 6 questions au plus, sous-questions courtes.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` si le plan l'indique (A) : même problème, 2 à 4 questions ouvertes, corrigé
propre. Mêmes noms dans `sol/`, `en/`, `sol-en/`. `plan.json` et `chapitre.json` sont déjà écrits : ne pas les modifier. `generic.txt` :
« CLÉ: f,g » ; déclarer une lettre annule la liste par défaut (f, g, h, u, v, w…) : les citer toutes. Fichier vide si aucune.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (bibliothèque standard seulement, `Fraction` pour l'exact), programmes exécutés compris.
   `/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python -I <fichier>`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. `PYTHON_FICHES=/Users/david/Coding/js/ubumaths/scripts/fiches/.venv/bin/python pnpm fiche:verifier <dossier> "<titre>"`, et regarder les pages PNG, arbres compris.
4. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
