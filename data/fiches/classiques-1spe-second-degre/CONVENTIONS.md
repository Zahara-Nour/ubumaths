# Conventions — grands classiques de « Second degré », 1re spécialité (1_SPE)

Démarche et pièges : `docs/pratiques/fiches-exercices.md` (§ 2.3, § 3, § 4, § 5 : à lire).
Syntaxe ubumark : `docs/systeme/ubumark.md` (bloc ` ```figure ` compris). **Disposition et style à imiter** :
`data/fiches/classiques-1spe-suites/` (md, sol, en, sol-en, plan.json, generic.txt, verif/assert_all.py).
Les mathématiques sont fixées par `PLAN-EXERCICES.md` : rédiger, ne pas choisir un autre contenu.

## Programme (1re spé, `src/lib/server/programmes/transcriptions/1_SPE.md`, lignes 210 à 295)

- Disponible : formes développée, factorisée, canonique (complétion du carré sur des cas simples) ; discriminant ;
  factorisation ; signe ; somme et produit des racines ; sommet et variations d'une parabole.
- Approfondissements possibles, permis dans « Grands classiques » en guidant : factoriser un polynôme du troisième degré
  dont une racine est connue ; deux nombres de somme et de produit donnés.
- Le chapitre vient avant la dérivation : **aucune dérivée** nulle part.
- **Interdit dans « Grands classiques »** : nombres complexes, division euclidienne de polynômes, « formules de Viète »
  au degré 3, limites. Dire « n'a pas de solution réelle ».
- Fiche « Pour aller plus loin » : l'outil neuf est **entièrement expliqué dans l'énoncé avant de servir**. L'élève est
  en 1re et travaille seul : aucune connaissance de Terminale supposée. Ce qui est admis est dit « admis ».

## Déjà en base, à ne pas refaire

« Le plus grand enclos », « Un enclos le long d'un mur », « Un cercle et une parabole », trois petits exercices techniques
« Un polynôme à paramètre » (discriminant seul), « La formule de Binet » (φ et ψ dans les suites), trajectoires.

## Écriture

- Consignes à l'infinitif. Anglais britannique scolaire dans `en/` et `sol-en/`.
- Deux ou trois phrases d'histoire au plus ; seulement les faits écrits dans le plan, aucune citation.
- `~…~` pour les calculs, `$…$` pour le reste (§ 4 de la démarche). Décimaux avec un POINT, dans les deux
  langues. Pas de crochets dans le texte brut. Pas de `\quad`. Pas de `\boxed`. Pas de `\varphi` (le PDF échoue) : `\phi`.
  Pas de `\phantom`. `\sqrt[3]{…}` pour la racine cubique : vérifier son rendu à l'écran et au PDF.
- Listes : `1.` puis `   a. …` à la ligne ; affichage 1) a) ; renvois « question 2) b) ».
- Calcul de plus de ~35 caractères ou plus de 2 « = » : `align*`.
- Figure : bloc natif ` ```figure ` (4 couleurs au plus, noms de la palette), avec `description:`. Une figure d'énoncé ne
  donne aucune réponse. Pas d'image externe.
- Corrigé complet : chaque étape justifiée, conclusion en français, valeur exacte puis arrondie.
- Une lettre employée comme fonction (`P(x)`) se déclare dans `generic.txt` (« CLÉ: P ») ; f, g, h le sont déjà, mais une
  liste déclarée REMPLACE les lettres par défaut.

## Fichiers

`md/<CLÉ>-guided.md` pour tous ; `<CLÉ>-autonomous.md` seulement si le plan l'indique (A) (même problème, 2 à 4
questions ouvertes, corrigé propre). Mêmes noms dans `sol/`, `en/`, `sol-en/`.
`plan.json` et `chapitre.json` : déjà écrits, ne pas les modifier.

## Vérifications obligatoires (avant de rendre)

1. `verif/assert_all.py` : une assertion par résultat des corrigés (sympy, Fraction). Python : `scripts/fiches/.venv/bin/python -I`.
2. `pnpm check:ubumark <dossier>` : 0 problème.
3. `pnpm fiche:verifier <dossier> "<titre>"` : passe ; regarder les pages PNG (figures, débords, lignes coupées).
4. Rendre la liste des **écarts au plan** et toute erreur trouvée dans le plan.
