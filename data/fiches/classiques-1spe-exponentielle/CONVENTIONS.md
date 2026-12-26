# Conventions — grands classiques de « Fonction exponentielle », 1re spécialité (1_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (blocs ` ```courbe ` et ` ```figure ` compris). Disposition et style à
imiter, validés par David : `data/fiches/classiques-1spe-suites/` (md, sol, en, sol-en, generic.txt, verif/assert_all.py).
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (1re spé, `src/lib/server/programmes/transcriptions/1_SPE.md`, lignes 295 à 410)

- Disponible : dérivées (somme, produit, inverse, quotient, xⁿ), dérivée de t ↦ e^(at), « dérivée nulle sur ℝ ⇒ fonction
  constante », signe de f′ et variations, inégalités par les variations, approximation linéaire f(a + h) ≈ f(a) + f′(a)h,
  propriétés algébriques, signe et variations de l'exponentielle, suites géométriques, Python (boucles, fonctions, listes).
- **Interdit dans « Grands classiques »** : logarithme (ln, bouton ln compris), dérivée d'une composée générale, dérivée
  seconde nommée, convexité, équations différentielles nommées, intégrale, raisonnement par récurrence, limite formelle.
  Une équation e^(−kt) = c se résout par un tableau de valeurs, la calculatrice ou un programme.
- Limite : « semble se rapprocher de », « devient aussi grand qu'on veut ». Jamais `\lim`, jamais « converge ».
- Fiche « Pour aller plus loin » : l'élève est en 1re et travaille **seul**. Tout outil neuf est expliqué entièrement dans
  l'énoncé, sur un exemple, AVANT de servir, dans **chaque** variante (guidée et autonome). Pas de logarithme.

## Déjà en base, à ne pas refaire

- « Un encadrement du nombre e » : 1 + x ⩽ eˣ, puis (1 + 1/n)ⁿ ⩽ e ⩽ (1 − 1/n)⁻ⁿ et un algorithme. C03 garde l'inégalité,
  mais part des intérêts de Bernoulli et va vers l'erreur en 3/n et la panne des flottants.
- « Fonctions hyperboliques » : étude complète de sinh et cosh, sans contexte. C05 est un problème de câble.
- « Intérêts continus », « Comparer exp(x) et x », « Convexité de la fonction exponentielle », « Exponentielle d'une suite
  arithmétique », « Enquête : l'heure du décès », « Propagation d'une rumeur », « Refroidissement d'un café ».

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/`.
- Deux ou trois phrases de contexte au plus ; aucun fait historique incertain, aucune citation. Données de mesure
  présentées comme telles (« on suppose qu'il reste… »).
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux
  langues. Pas de crochets dans le texte brut. Pas de `\quad`. Pas de `\boxed`.
- Primes : dans `~…~`, seulement sur f, g, h, u, v, w, F, G, H ; sinon `$…$`. `\varphi` et `\phantom` cassent le PDF : les
  éviter (nommer les fonctions f, g, h, q). `\exp(x)` s'écrit en `$…$`.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*`.
- Python : bloc ` ```python ` ; dans le texte, identifiants entre backticks. Tout programme donné ou attendu est
  exécuté dans `assert_all.py`.
- Courbes : bloc natif ` ```courbe ` ; schémas : ` ```figure ` (4 couleurs au plus, noms de la palette). Une figure
  d'énoncé ne donne aucune réponse. Pas d'image externe.
- Corrigé complet : chaque étape justifiée, chaque « de proche en proche » écrit, conclusion en français.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) (même problème, 2 à 4
questions ouvertes, corrigé propre). Mêmes noms dans `sol/`, `en/`, `sol-en/`. `generic.txt` : lettres déclarées comme
fonctions, « CLÉ: N,P ». `plan.json` et `chapitre.json` sont écrits : ne pas les modifier, signaler.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (sympy, Fraction), programmes exécutés compris.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
