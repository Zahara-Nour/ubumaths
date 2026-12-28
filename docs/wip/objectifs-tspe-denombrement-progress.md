---
title: Objectifs du chapitre « Dénombrement » (Tle spé)
date: 2026-12-28
status: étape 4, objectifs à écrire en prod par David
---

# Objectifs du chapitre « Dénombrement » (Tle spé)

## Reprendre ici

- **État** : 20 objectifs, leurs paquets et les 44 modèles neufs validés par David ; les 44 **publiés en prod le 2026-12-28**.
  Fichier `scripts/objectifs/chapitres/T_SPE-denombrement.json` mergé (#4773) ; sa simulation : 0 refus, prêt à écrire.
- **En attente de David** : (1) lancer, depuis le dépôt principal,
  `pnpm tsx scripts/objectifs/creer-objectifs-chapitre.ts --fichier scripts/objectifs/chapitres/T_SPE-denombrement.json --publier` ;
  (2) puis son accord pour retirer les sept séries en double, § « Étape 5 ».
- **Prochaine action** : après (1), vérifier en base (20, quatre groupes, section « Les exercices ») et relancer sans
  `--publier` (« conformes »). Après (2), remplir `seriesRemplacees`, ôter les séries de
  `scripts/series/chapitres/T_SPE-denombrement.json`, simuler, PR.
- **Pièges** : `07ebdcbe`, `4dcbae71`, `ef3c495c`, `970dab52`, `cbe5b289`, `9b11c40f`, `21822e75`, `71a12f45` servent
  aussi à la Terminale complémentaire ou à la loi binomiale : ne pas les modifier sur place.
- **Worktree** : aucun (retiré après #4773) ; en rouvrir un pour l'étape 5.

## Relecture des 44 brouillons

`https://www.chiph.re/dev/modeles?statut=draft&noeud=T_SPE~<notion>` (aucun autre brouillon mêlé, relevé du 2026-12-28) :

- Principes de dénombrement, 10 : `e31afec7-a8fe-4363-8046-974bc89f6c54`
- Arrangements et permutations, 6 : `165f30d8-7132-46e5-a194-5fa009b579ae`
- Combinaisons, 10 : `b0d50484-f7a8-4afd-83e0-c4349028cf7a`
- Problèmes de dénombrement, 16 : `b6b9da4f-d0f5-495e-828a-286c76dc8192`
- Cardinal et produit cartésien, 2 : `5384bd2c-38a3-4689-83c8-f9caac606736`

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre : « Compter sans tout énumérer : le dénombrement » (`7fdfdb25`), brouillon, aucune classe,
  21 séries (dont 2 de Préparation), 31 points du programme.
- `71a12f45` (couples, n-uplets) a pour seul niveau `T_COMP`, mais sert déjà dans deux séries du chapitre.

## Les objectifs (validés par David le 2026-12-28)

**Principes de dénombrement**

1. Reconnaître les éléments d'un produit cartésien
2. Choisir entre un arbre, un tableau et un diagramme pour représenter un problème
3. Compter les éléments d'une réunion, sans en compter deux fois
4. Compter les résultats de plusieurs choix successifs
5. Compter des listes où les répétitions sont permises (codes, mots)
6. Compter les parties d'un ensemble

**Listes sans répétition et combinaisons**

7. Calculer et simplifier des expressions avec des factorielles
8. Compter des listes sans répétition (podiums, codes à chiffres différents)
9. Compter les façons de ranger des objets
10. Compter les façons de choisir plusieurs éléments quand l'ordre ne compte pas
11. Compter des mots de deux lettres ou des chemins sur un quadrillage

**Coefficients binomiaux**

12. Calculer un coefficient binomial
13. Trouver un coefficient binomial égal à un autre, par symétrie
14. Compléter le triangle de Pascal
15. Calculer une somme de coefficients binomiaux

**Problèmes de dénombrement**

16. Reconnaître ce qu'on compte : liste avec répétition, liste sans répétition ou combinaison
17. Compter les cas où il y a « au moins un »
18. Compter les cas où il y a « exactement » un nombre donné d'éléments d'un groupe
19. Calculer une probabilité en comptant les cas
20. Résoudre un problème de dénombrement (informatique, génétique, jeux)

## Points du programme et objectifs

| Points              | Objectifs |
| ------------------- | --------- |
| TSPE-301, 540       | 1         |
| TSPE-317            | 2         |
| TSPE-305            | 3         |
| TSPE-306            | 4         |
| TSPE-307            | 5         |
| TSPE-308, 541 à 544 | 6         |
| TSPE-310            | 7         |
| TSPE-309            | 8         |
| TSPE-311            | 9         |
| TSPE-312            | 10        |
| TSPE-545, 546       | 11        |
| TSPE-313, 314       | 12        |
| TSPE-315            | 13        |
| TSPE-316, 547       | 14        |
| TSPE-318            | 16        |
| TSPE-319            | 17 à 20   |

Sans objectif :

- Démonstrations exigibles TSPE-320, 321, 548 : un raisonnement rédigé ne se corrige pas par une réponse ; leur série reste.
  L'objectif 15 fait seulement utiliser le résultat de TSPE-320.
- Approfondissements TSPE-322 à 325 (combinaisons avec répétitions, algorithmes en Python) : leurs séries restent.

## Les deux paquets de chaque objectif (étape 2)

vN = variation N du modèle publié. « Tiré de » = modèle neuf à côté ; l'original reste, les Bilans s'en servent.

**Principes de dénombrement : validé par David le 2026-12-28.** 13 modèles neufs.

1. Produit cartésien. Titre changé avec David : « Reconnaître les éléments d'un produit cartésien » au lieu de « Écrire » (le parseur ne
   lit pas un ensemble de couples tapé ; la réponse se coche).
   - M'entraîner : `71a12f45` (niveau `T_COMP` seul, déjà dans deux séries du chapitre), `db8b5dc8` (2de, 1re spé, `T_COMP` ;
     déjà dans la Préparation du chapitre), `21822e75`.
   - Me tester, couples à cocher : éléments de A × B, pièges de l'ordre et de l'ensemble à deux éléments (tiré de v2 de
     `db8b5dc8`) ; éléments de A², dont (a ; a) (**à créer**).
2. Choisir une représentation
   - M'entraîner : `ded7cf3a`.
   - Me tester, **3 à créer**, mêmes quatre choix partout, plusieurs situations chacun : arbre ; tableau ; diagramme.
3. Réunion
   - M'entraîner : `e2467b24`, `89d49fae`, `0a1ff14f` (2de, déjà dans la Préparation du chapitre).
   - Me tester : ensembles disjoints, piège de la multiplication (tiré de v1 de `89d49fae`) ; ensembles qui se chevauchent,
     partie commune à trouver soi-même (tiré de v3 et v4, situations tirées au sort).
4. Choix successifs
   - M'entraîner : `ed01a843`, `a26e6e50`.
   - Me tester : trois choix successifs (tiré de v2 de `ed01a843`) ; « soit… soit… », produits puis somme (tiré de v4).
5. Listes avec répétition
   - M'entraîner : `67b349ab`, `c0b45c61`.
   - Me tester : nᵏ, piège kⁿ (tiré de v1, v2, v4 de `67b349ab`) ; une place imposée ou limitée, par exemple un premier chiffre
     différent de 0 (**à créer**).
6. Parties d'un ensemble
   - M'entraîner : `3ebbca97`, `8ea76767`, `dfb727cd`, `6a9a3d5b`.
   - Me tester : toutes les parties, 2ⁿ, l'énoncé ne rappelant pas l'ensemble vide (tiré de v1, v2 de `dfb727cd`) ; au moins un
     élément, 2ⁿ − 1 (tiré de v3).

**Listes sans répétition et combinaisons : validé par David le 2026-12-28.** 9 modèles neufs.

7. Factorielles
   - M'entraîner : `ecc7bf70`.
   - Me tester : quotient de factorielles trop grandes pour la calculatrice, comme 80!/78! (tiré de v3) ; avec la lettre n, comme
     (n + 2)!/n! (**à créer**).
8. Listes sans répétition
   - M'entraîner : `290ace67`, `e76a43eb`, `0965c56c`.
   - Me tester : situation simple, pièges nᵏ et combinaison (tiré de v1 à v3 de `0965c56c`) ; une partie avec répétition, l'autre
     sans (tiré de v5).
9. Rangements
   - M'entraîner : `ec108a57`, `dd23bf2d`.
   - Me tester : ranger n objets ou compter des anagrammes, lettres toutes différentes (tiré de `dd23bf2d` et de v4 de
     `0965c56c`) ; un objet à une place imposée, (n − 1)! (**à créer**).
10. Choix sans ordre
    - M'entraîner : `ff26099d`, `3aca54e9`.
    - Me tester, un seul modèle : la seule erreur est de compter l'ordre (tiré de v1 à v4 de `3aca54e9`).
11. Mots et chemins
    - M'entraîner : `a764137a`, `74604a26`, `0bde6091` (dont les chemins par un point imposé), `07ebdcbe` (aussi loi binomiale,
      `T_COMP` et `T_TECHNO` : pris tel quel).
    - Me tester : mots de deux lettres (tiré de `74604a26`) ; chemins, départ ailleurs qu'à l'origine (tiré de v1 de `0bde6091`).

**Coefficients binomiaux : validé par David le 2026-12-28.** 9 modèles neufs.

12. Calculer un coefficient binomial
    - M'entraîner : `4dcbae71` (aussi `T_COMP` : pris tel quel), `7d9d9b81`.
    - Me tester : k = 2 ou 3, piège de la division oubliée (tiré de v1 et v2 de `7d9d9b81`) ; cas k = 0, 1, n − 1 et n, avec un
      grand n (tiré de `4dcbae71`) ; « 2 parmi n » écrit en fonction de n (**à créer**).
13. Symétrie
    - M'entraîner : `cbe5b289`, `970dab52` (servent aussi en `T_COMP` : pris tels quels).
    - Me tester, un seul modèle, **à créer** : compléter « 7 parmi 20 = … parmi 20 » par un autre nombre que 7.
14. Triangle de Pascal
    - M'entraîner : `9b11c40f`, `ef3c495c` (servent aussi en `T_COMP` : pris tels quels). `98ce1795` et `04e65a91` écartés : ni la
      Terminale spé, ni une série du chapitre.
    - Me tester, **3 à créer** : compléter une ligne à partir de la précédente ; retrouver une case manquante de la ligne du
      dessus, par soustraction ; écrire la somme de deux coefficients voisins comme un seul coefficient (n et k à donner).
15. Somme de coefficients
    - M'entraîner : `2bae040c`.
    - Me tester : somme complète, 2ⁿ (tiré de v1) ; somme où il manque des termes aux bouts, situations tirées au sort (tiré de
      v2).

**Problèmes de dénombrement : validé par David le 2026-12-28.** 13 modèles neufs (44 en tout).

16. Reconnaître ce qu'on compte
    - M'entraîner : `f796ffc0`, `b500b44e`.
    - Me tester, **3 à créer**, mêmes trois choix partout, plusieurs situations chacun, sans calcul : liste avec répétition ; liste
      sans répétition ; combinaison.
17. « Au moins un »
    - M'entraîner : `e2ccbd07` (V433 : faute d'accord), `4a1deda8`.
    - Me tester : choix sans ordre, comité ou cartes (tiré de v1 et v3 de `4a1deda8`) ; code ou mot, répétitions permises (tiré de
      v4).
18. « Exactement »
    - M'entraîner : `c923756d`, `0feeabaf`.
    - Me tester : choix sans ordre, l'énoncé ne disant pas combien prendre dans l'autre groupe (tiré de v2 et v3 de `0feeabaf`) ;
      code contenant exactement deux fois un chiffre donné, piège des places oubliées (**à créer**, aussi dans « M’entraîner »).
19. Probabilité
    - M'entraîner : `c3f70ab6`.
    - Me tester : tirage simultané, « exactement » (tiré de v1 et v2) ; « au moins un » (tiré de v3) ; code, où l'ordre compte
      (tiré de v4).
20. Problèmes
    - M'entraîner : `6af4b7a4`, `be10397e`, `d3d0a901`.
    - Me tester, un par domaine : mots de passe de k ou k + 1 caractères, lettres et chiffres (tiré de v2 de `6af4b7a4`) ; séquences
      d'ADN, première et dernière bases imposées (tiré de v2 de `be10397e`) ; tournoi, aller simple ou aller-retour (tiré de v1
      et v2 de `d3d0a901`).

## Étape 5 : séries à retirer (proposition, pas encore validée)

Tous leurs modèles sont dans au moins un objectif ; rattachées à ce seul chapitre, dans aucune classe (relevé du 2026-12-28).
`seriesRemplacees` reste vide tant que David n'a pas tranché.

- Principes additif et multiplicatif · Applications : `a0cd1985`
- k-uplets et parties d'un ensemble · Applications : `b6103d4a`
- Arrangements et permutations · Applications : `0ee6bbd1`
- Combinaisons · Applications : `505e2a7e`
- Coefficients binomiaux et triangle de Pascal · Applications : `93433043`
- Tirages et dénombrements · Applications : `547d2590`
- Dénombrer en situation · Problèmes : `a25fab7d`

Restent : Cours, Méthodes, Démonstrations, Algorithmes, Bilans, Pour aller plus loin, Préparation. La série Méthodes (`369886a8`)
et les trois Bilans sont eux aussi entièrement couverts, mais gardés, comme pour les Suites.
