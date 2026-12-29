---
title: Objectifs de « Ajouter la même quantité : la variation linéaire » (1re générale)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Ajouter la même quantité : la variation linéaire » (1re générale)

## Reprendre ici

- **État** : étape 3 ; 25 modèles neufs écrits (`scripts/questions/1gen-objectifs-lineaire-{suites,affines,modeliser}/`),
  specs vertes, chaque variation vue au format iPhone (question et correction), simulation en prod verte, branche poussée.
- **Prochaine action** : après la création des brouillons, commiter les `id`, écrire la migration de rangement
  (`migration-rangement.ts`), ouvrir **une** PR (modèles + migration), puis relecture dans `/dev/modeles`.
- **En attente de David** : lancer la création des 25 brouillons (`create-questions.ts --publier`, trois dossiers).
- **À inscrire au registre des écarts** (registre pris par une autre session le 2026-12-29) : `sonde-courbes.ts` ne lit que
  les avertissements du parseur ; « termes hors de la fenêtre » vient du dessin (`courbe-scene.ts`), l'élève le voit, la
  sonde dit « 0 problème ».
- **Pièges** : beaucoup de modèles sont partagés avec la 1re spé, la 2de et la 3e : rien ne se découpe sur place.
  Des modèles des séries n'ont pas `1_GEN` dans leurs niveaux (`98c3f740`, `89594aa7`, `05edc72b`, `51a8db37`,
  `7c0ee046`, `ddb2bf4e`) : le dire en proposant les paquets. L'ajustement affine est le lot voisin `1gen-ajustement`.
- **Worktree** : `../ubumaths-wt-objectifs-1gen-variation-lineaire`, branche `feat/objectifs-1gen-variation-lineaire`.

Démarche : skill `/objectifs-chapitre`. Gabarit le plus proche :
[suites (1re spé)](../archive/wip/objectifs-1spe-suites-progress.md), dont les modèles « Suites arithmétiques » existent déjà.

Scripts qui écrivent les modèles : `docs/wip/questions/objectifs-1gen-lineaire/` (`g1.py`, `g2.py`, `g3.py`, contrôle
par `verifier.sh`). Noms des fichiers : ceux des paquets, sauf O17c → `O17a`, O17d → `O17b`, O20b → `O20a`,
O20c → `O20b`, O21b → `O21a`.

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `33488b06-ef58-4d3c-9c89-6e6e63759c65`, en brouillon, aucune classe liée, 24 séries.
- 15 points du programme, tous attendus, aucun approfondissement.

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Suites arithmétiques**

1. Reconnaître une suite arithmétique
2. Trouver la raison d'une suite arithmétique
3. Exprimer le terme général d'une suite arithmétique en fonction de n
4. Calculer n'importe quel terme d'une suite arithmétique
5. Donner le sens de variation d'une suite arithmétique
6. Placer les premiers termes d'une suite arithmétique sur un graphique
7. Retrouver une suite arithmétique à partir de son nuage de points

**Fonctions affines**

8. Calculer le coefficient directeur d'une droite passant par deux points
9. Tracer une droite avec un point et son coefficient directeur
10. Tracer la droite d'une fonction affine
11. Lire une image ou un antécédent sur la droite d'une fonction affine
12. Trouver l'expression d'une fonction affine à partir de sa droite
13. Donner le sens de variation d'une fonction affine
14. Relier une suite arithmétique à une fonction affine

**Modéliser une évolution linéaire**

15. Dire si une évolution est linéaire
16. Choisir entre une suite arithmétique et une fonction affine pour modéliser une situation
17. Traduire une situation par une suite arithmétique ou une fonction affine
18. Trouver la formule d'un motif qui grandit toujours de la même quantité
19. Calculer la valeur d'un placement à intérêts simples
20. Trouver à partir de quand une évolution linéaire franchit un seuil
21. Trouver quand deux évolutions linéaires sont égales (deux tarifs, offre et demande)

### Points du programme

| Objectifs | Points (1GEN-)      |
| --------- | ------------------- |
| 1 à 5     | 013 à 015, 018, 049 |
| 6, 7      | 016, 019, 050       |
| 8, 9      | 063, 064            |
| 10 à 14   | 020, 051            |
| 15 à 19   | 017, 048            |
| 20        | 021                 |

Les 15 points sont couverts. L'objectif 21 ne vient d'aucun point : il vient de la situation « offre et demande, point
d'équilibre » du BO. La situation « barème de l'impôt » (fonction affine par morceaux) n'a ni objectif ni modèle.

## Étape 2 : les deux paquets

**Suites arithmétiques : validé par David le 2026-12-29.** 7 modèles à créer, avec la notation u(n) (BO) ; les modèles
sans `1_GEN` sont pris tels quels.

1. Reconnaître
   - M'entraîner : `61e2ac1f`, `f63408c5`, `d2943133`, `55bb8507`, `86db3cc4`, `2e6b5733`.
   - Me tester : `0ed78a9f` (listes de premiers termes) ; à créer, « coche les suites arithmétiques » : parmi des
     formules explicites ; parmi des relations de récurrence. Ceux de 1re spé (`4804425a`, `262525dd`) sont trop durs.
2. Raison
   - M'entraîner : `1315d326`, `c23840b6`.
   - Me tester : `c23840b6` (deux termes éloignés), `3a0720ae` (formule explicite).
3. Terme général
   - M'entraîner : `65e96f31`, `373fc5b4`, `0af4bf32`.
   - Me tester : `ad77ee99` (récurrence), `c5b892da` (un terme et la raison), `eab3089a` (deux termes).
4. N'importe quel terme
   - M'entraîner : `7247dbb0`, `337d31c3`, `8ed02829`, `a8b51d16`, `c494b6f9`, et les deux modèles neufs.
   - Me tester : `5844f452` (rang plus petit), `1da60cc6` (deux termes, sans la raison) ; à créer : par la formule
     explicite ; par la relation de récurrence, rang éloigné.
5. Sens de variation
   - M'entraîner : `5cb7f6ce`.
   - Me tester : `306b2644` (premier terme et raison de signes contraires), `e953e528` (formule explicite).
6. Placer les premiers termes
   - M'entraîner : `96668141`.
   - Me tester, à créer : par la formule explicite ; par la relation de récurrence.
7. Du nuage à la suite
   - M'entraîner : `817d257f`, `8d4e5302`.
   - Me tester : `8d4e5302` (lire u₀ et r) ; à créer : écrire u(n) en fonction de n, nuage qui commence au rang 1.

Niveaux : `61e2ac1f`, `f63408c5`, `d2943133`, `86db3cc4`, `2e6b5733` (déjà dans les séries du chapitre), `55bb8507`,
`0ed78a9f`, `3a0720ae`, `ad77ee99`, `c5b892da`, `eab3089a`, `5844f452`, `1da60cc6`, `306b2644`, `e953e528` n'ont pas `1_GEN`.

**Fonctions affines : validé par David le 2026-12-29.** 9 modèles à créer.

8. Coefficient directeur par deux points
   - M'entraîner : `912d267f`, `7d6cf480`, `ddb2bf4e`.
   - Me tester, à créer : deux points, coefficient entier ou fractionnaire, souvent négatif (`7d6cf480` peut tirer
     « la droite a-t-elle une pente ? »).
9. Tracer avec un point et le coefficient directeur
   - M'entraîner : `dc5d7cb6`.
   - Me tester, à créer : coefficient fractionnaire, positif ou négatif.
10. Tracer la droite d'une fonction affine
    - M'entraîner : `3b107d4d`, `216555e7`.
    - Me tester, à créer : formule écrite b − ax ; coefficient fractionnaire.
11. Image et antécédent sur la droite
    - À créer, dans les deux paquets : lire une image ; lire un antécédent. (`e17ce5be` mélange quatre questions : dans
      aucun paquet, il reste dans le Bilan.)
12. Expression à partir de la droite
    - M'entraîner : `bd86ee42`, `51a8db37`, `f5585668`.
    - Me tester, à créer : coefficient fractionnaire.
13. Sens de variation
    - M'entraîner : `7c0ee046`.
    - Me tester, à créer, même question et mêmes choix : par la formule (b − ax, k(x − c)) ; par deux images.
14. Suite arithmétique et fonction affine
    - M'entraîner : `bd27e002`.
    - Me tester : `baffdda7` (droite → u₀ et r), `43dfabd8` (suite → droite).

Sans `1_GEN` : `912d267f`, `ddb2bf4e`, `7c0ee046` (2de), `3b107d4d`, `51a8db37`, `bd86ee42` (3e), `f5585668`, `baffdda7`,
`43dfabd8`.

**Modéliser une évolution linéaire : validé par David le 2026-12-29.** 9 modèles à créer. Les suites géométriques viennent
plus tard dans l'année : aucun modèle retenu ne demande de les connaître.

15. Dire si une évolution est linéaire
    - M'entraîner : `f328edd9`, `ea0131d3`.
    - Me tester, à créer : cocher parmi des situations (dont une hausse en pourcentage) ; cocher parmi des relevés (dont un
      à pas irrégulier).
16. Suite arithmétique ou fonction affine
    - M'entraîner : `73f42371`, `7e52c74a`.
    - Me tester, à créer : associer quatre situations au modèle qui convient.
17. Traduire une situation
    - M'entraîner : `2d014bcb`, `98c3f740`, `0a331b42`, `fe19c664`.
    - Me tester : `d571ea93` (formule), `7873a333` (rang 1) ; à créer : relation de récurrence ; fonction affine donnée
      par deux relevés.
18. Motif
    - M'entraîner : `9cbe0e49`, `212e9bf5`.
    - Me tester, à créer : motifs du BO (forme de T, carré bordé).
19. Intérêts simples : `103cf8d9`, dans les deux paquets.
20. Seuil
    - M'entraîner : `b81374bd`, `eb9517ed`, `c7708047`, `f745bb2a`.
    - Me tester : `f745bb2a` (discret, entier à arrondir) ; à créer : continu (instant exact) ; lu sur un graphique.
21. Deux évolutions égales
    - M'entraîner : `691d31b1`, `c741448b`.
    - Me tester : `c741448b` (offre et demande) ; à créer : deux situations (tarifs, réservoirs).

Dans aucun paquet : `45da9678` (pourcentage puis ajout), `c90fa022`, `bb7ea1ae`, `54a012bf` (suites géométriques),
`89594aa7` et `05edc72b` (motifs en triangle ou en carré, avec n²). Ils restent dans les Bilans, Cours ou Méthodes, sauf
`89594aa7`, qui n'est que dans « Reconnaître et modéliser · Problèmes ».

Sans `1_GEN` : `2d014bcb`, `691d31b1` (2de), `98c3f740`, `d571ea93`, `7873a333`, `9cbe0e49`, `212e9bf5` (1re spé).
