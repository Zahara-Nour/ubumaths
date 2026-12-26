# 0059 — Dans une formule d'énoncé en français, une virgule entre deux chiffres est décimale

- **Statut** : acceptée — complète l'[ADR 0031](0031-parseur-maison-langue-interne-bipm.md) et
  l'[ADR 0046](0046-registre-en-langue-interne-une-porte-traduit.md) (lot d'écarts
  `formules-virgule`, V345)
- **Date** : 2026-12-21 · **Décidée par** : David

## Contexte

Les ADR 0031 et 0046 règlent la custom syntax et les commandes (point décimal, virgule séparatrice,
traduction à l'entrée). Rien ne réglait les formules LaTeX `$…$` tapées par l'auteur dans un énoncé.
Le rendu (`toLocaleDecimal`) ne reconnaissait que `0.05` et `0{,}05` ; un prof qui tape `0,05`
voyait « 0, 05 » (virgule de ponctuation, espace après) et `0,12345` groupé comme un entier
(« 0, 12 345 »). Base locale du 2026-12-21 : ~800 formules à `{,}`, ~100 à virgule nue entre
chiffres, presque toutes décimales, une dizaine de listes (`\{1,2,3\}`, `(1,6)`, `[0,1)`).

## Décision

1. **Document en français** : une virgule nue entre deux chiffres d'une formule `$…$` est décimale ;
   elle devient `{,}` **à l'affichage** (`toLocaleDecimal`), à l'écran comme au PDF. Le texte en
   base n'est pas réécrit.
2. **Le séparateur est « ; »** (convention française) : `[0;1]`, `(1;6)`, `\{1;2;3\}`. Les listes
   à virgule de la base sont réécrites une fois au « ; ».
3. Pas touchés : `\text{…}`, une virgule suivie d'une espace, une virgule entre lettres, un
   document en anglais (`1,000` = mille).
4. La custom syntax ne change pas (ADR 0031).

Référence : [ecriture-des-nombres.md](../systeme/ecriture-des-nombres.md).

## Écarté

- **Refuser la virgule nue** (l'auteur écrit `{,}` ou le point) : un prof français tape `0,05`,
  le défaut reviendrait à chaque énoncé neuf.
- **Deviner comme pour la saisie de l'élève** (séparatrice dans un couple ou un ensemble) : sans
  réponse attendue pour trancher, `(1,5)` est ambigu et la règle se tromperait en silence.
- **Ajouter les accolades à l'enregistrement** : il faudrait couvrir chaque entrée (éditeur,
  import, scripts) et réécrire la base ; l'affichage les couvre toutes d'un coup.

## Conséquences

- Une liste écrite à la virgule (`\{1,2,3\}`, `a_{1,2}`) s'affiche serrée : visible, jamais une
  valeur fausse, puisqu'une formule d'énoncé n'est pas calculée.
- Les listes à virgule existantes sont à réécrire au « ; » (écriture en prod, par David).
