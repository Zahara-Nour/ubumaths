---
title: Objectifs de « Évoluer en continu au même taux : les fonctions exponentielles » (1re générale)
date: 2026-12-29
status: en cours
---

# Objectifs du chapitre « Évoluer en continu au même taux : les fonctions exponentielles » (1re générale)

## Reprendre ici

- **État** : étape 3 ; les 33 modèles neufs sont en brouillon en prod et rangés (#4844, migration `20261229190835`
  appliquée et contrôlée : 20, 5, 6 et 2 modèles sur quatre nœuds, un point chacun).
- **Prochaine action** : lire les verdicts de David, corriger les « À revoir », simuler `publier-lot.ts` sur les quatre
  dossiers `scripts/questions/1gen-objectifs-exponentielles-*`, lui donner la commande `--publier` ; puis étape 4.
- **En attente de David** : la relecture dans `/dev/modeles?statut=draft&noeud=…`, nœuds
  `c185c955-8e75-4c4b-b261-0e7915696cab` (fonctions x ↦ aˣ), `2872ee83-b40c-429b-bd0e-af50bdfc9ed2` (taux moyen),
  `9e567f65-f137-4506-b044-d4fff7be5d9d` (croissance), `a751dbea-ec1a-4e53-b0fc-14299cf28f91` (seuil).
- **Pièges** : x ⩾ 0 seulement (BO) : ni exposant négatif, ni logarithme (les modèles `T_TECHNO` seuls sont sur ℝ ou avec
  log). Suites géométriques, seuil par le calcul : lot voisin `1gen-geometriques`. Notation u(n) avant u_n.
- **Worktree** : aucun (retiré après #4844) ; prochaine PR → nouveau worktree.

Démarche : skill `/objectifs-chapitre`. Gabarits les plus proches : les lots `1gen-geometriques` et `1gen-variation-lineaire`.

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `3962d3c0-575d-4db0-af9f-369f490f87f5`, en brouillon, aucune classe liée, aucun objectif,
  ni document, ni exercice, ni fiche. Sections : Préparation, Le cours, Les exercices, Méthodes, Résumé, Bilan.
- 11 points du programme, tous attendus, aucun approfondissement, aucun partagé avec un autre chapitre.
- Séries : 21 dans [`1_GEN-exponentielles.json`](../../scripts/series/chapitres/1_GEN-exponentielles.json).
- Modèles des séries Applications et Problèmes, tous publiés avec `1_GEN` : `e4e65a69`, `60971c9a`, `2a9c316a`,
  `065eea60`, `9ead685c`, `fc27769e`, `3a8ef5f7`, `f84e23a3`, `a439df84`, `6c83bcee`, `4de7638a`, `33098914`, `1a82af47`.

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Calculer avec des exposants non entiers**

1. Calculer une puissance dont l'exposant n'est pas entier
2. Écrire une expression sous la forme d'une seule puissance
3. Calculer une puissance d'exposant 1/n
4. Retrouver un nombre positif quand on connaît une de ses puissances

**Sens de variation et courbe**

5. Donner le sens de variation d'une fonction x ↦ aˣ
6. Comparer deux puissances d'un même nombre
7. Placer des points de la courbe d'une fonction exponentielle
8. Lire une image ou un antécédent sur la courbe d'une fonction exponentielle
9. Reconnaître la courbe d'une fonction x ↦ aˣ
10. Trouver l'expression d'une fonction exponentielle à partir de sa courbe

**Taux d'évolution**

11. Trouver de quel pourcentage évolue une grandeur modélisée par une fonction exponentielle
12. Calculer le taux d'évolution moyen entre une valeur de départ et une valeur d'arrivée
13. Calculer le taux d'évolution moyen de plusieurs évolutions successives
14. Passer d'un taux annuel au taux mensuel équivalent, et inversement

**Modéliser une évolution continue**

15. Choisir entre une suite géométrique et une fonction exponentielle pour modéliser une situation
16. Écrire la fonction exponentielle qui modélise une situation
17. Calculer une valeur à n'importe quel instant d'une évolution exponentielle
18. Estimer l'ordre de grandeur d'une quantité qui double, ou diminue de moitié, un grand nombre de fois
19. Lire sur un graphique à partir de quand une évolution exponentielle franchit un seuil

### Points du programme

| Objectifs | Points (1GEN-) |
| --------- | -------------- |
| 1, 17     | 032            |
| 2         | 033            |
| 3, 4      | 036            |
| 5, 6      | 034            |
| 7         | 042            |
| 8 à 10    | 035, 059       |
| 12 à 14   | 037, 040       |
| 18        | 043            |
| 19        | 060            |

Les 11 points sont couverts. Les objectifs 11, 15 et 16 viennent de la capacité « reconnaître un phénomène discret ou
continu et savoir le modéliser » du BO : ses points sont rattachés au chapitre des suites géométriques, dont le journal
laisse ici la partie « continu ». « Linéaire ou exponentielle » reste là-bas (son objectif 8).

## Étape 2 : les deux paquets

Un paquet prend un modèle avec toutes ses variations. Les modèles neufs portent un coup de pouce, vu seulement dans
« M'entraîner ». Ni exposant négatif, ni logarithme : `634b55b8` (2de) et les modèles `T_TECHNO` seuls sont écartés.

**Calculer avec des exposants non entiers : validé par David le 2026-12-29.** 10 modèles à créer.

1. Puissance d'exposant non entier
   - M'entraîner : `e4e65a69`, et les deux modèles neufs.
   - Me tester, à créer : k × aˣ, exposant décimal (piège : (k × a)ˣ) ; exposant en fraction, comme 2^(3/4) (piège :
     parenthèses oubliées à la calculatrice).
2. Une seule puissance
   - M'entraîner : `67cb7665`, `60971c9a`, et les quatre modèles neufs.
   - Me tester, à créer, même énoncé : produit (dont a × aˣ) ; quotient ; puissance d'une puissance ; deux bases, même
     exposant.
3. Exposant 1/n
   - M'entraîner : `3a8ef5f7`, et les deux modèles neufs.
   - Me tester, à créer : valeur exacte ; valeur arrondie à la calculatrice.
4. Retrouver un nombre dont on connaît une puissance
   - M'entraîner : `3a8ef5f7`, et les deux modèles neufs.
   - Me tester, à créer : xⁿ = b ; k × xⁿ = b (piège : ne pas diviser d'abord par k).

Tous les modèles repris ont déjà `1_GEN`.

**Sens de variation et courbe : validé par David le 2026-12-29.** 8 modèles à créer.

5. Sens de variation de x ↦ aˣ
   - M'entraîner : `2a9c316a`, et le modèle neuf.
   - Me tester, à créer : a décimal proche de 1 (1,02 ; 0,97) ou en fraction (5/4 ; 2/3) (piège : comparer a à 0).
6. Comparer deux puissances d'un même nombre
   - M'entraîner : `2a9c316a`, et le modèle neuf.
   - Me tester, à créer : a plus grand ou plus petit que 1, exposants décimaux.
7. Placer des points
   - M'entraîner : `9ead685c`, et le modèle neuf.
   - Me tester, à créer : k × aˣ, croissante ou décroissante, valeurs non données.
8. Image et antécédent
   - M'entraîner : `fc27769e`, et les deux modèles neufs.
   - Me tester, à créer : lire une image ; lire un antécédent.
9. Reconnaître la courbe
   - M'entraîner : `065eea60`, et le modèle neuf.
   - Me tester, à créer : relier courbes et fonctions, sans le point (1 ; a) marqué.
10. Expression à partir de la courbe
    - M'entraîner : `0105b434`, `fc27769e`, et les deux modèles neufs.
    - Me tester, à créer : aˣ, lire a ; k × aˣ, lire k et a (piège : a = f(1)).

Tous les modèles repris ont déjà `1_GEN`. Écartés : `f6805041`, `069c1a53` (`T_TECHNO` : sur ℝ, k négatif).

**Taux d'évolution : validé par David le 2026-12-29.** 7 modèles à créer.

11. Pourcentage d'une évolution modélisée par k × aˣ
    - M'entraîner : `84f9823c`, et les deux modèles neufs.
    - Me tester, à créer : évolution par unité de temps, hausse ou baisse (piège : 0,85 → 85 %) ; évolution sur une
      autre durée (piège : multiplier le taux par la durée).
12. Taux moyen entre un départ et une arrivée
    - M'entraîner : `a2feb844`, `f84e23a3`, et les deux modèles neufs.
    - Me tester, à créer : deux valeurs données ; évolution globale en pourcentage donnée. Hausse ou baisse.
13. Taux moyen de plusieurs évolutions successives
    - M'entraîner : `a2feb844`, `a439df84`, et le modèle neuf.
    - Me tester : `a439df84` (2, 3 ou 4 évolutions) ; à créer : une évolution répétée plusieurs années, puis une autre
      (piège : mal compter les évolutions).
14. Taux annuel et taux mensuel
    - M'entraîner : `f84e23a3`, et les deux modèles neufs.
    - Me tester, à créer : annuel → mensuel (piège : diviser par 12) ; mensuel → annuel (piège : multiplier par 12).

Sans `1_GEN` : `84f9823c` (1re spé, sur une suite géométrique, déjà pris par `1gen-geometriques`). Écartés : `a8aab24a`,
`7c728b46` (1re spé).

**Modéliser une évolution continue : validé par David le 2026-12-29 (exposant t/8 compris).** 8 modèles à créer (33 en tout).

15. Suite géométrique ou fonction exponentielle
    - M'entraîner : `bfbe4db5`, `6c83bcee`, et le modèle neuf.
    - Me tester, à créer : associer quatre situations au modèle qui convient (comme `1gen-variation-lineaire`).
16. Écrire la fonction
    - M'entraîner : `4de7638a`, et les deux modèles neufs.
    - Me tester, à créer : pourcentage ou facteur pour chaque unité de temps ; facteur pour plusieurs unités, comme
      « divisé par 2 tous les 8 jours » (exposant t/8).
17. Valeur à n'importe quel instant
    - M'entraîner : `e4e65a69`, et les deux modèles neufs.
    - Me tester, à créer, sans donner la formule : durée à convertir, comme « 2 ans et 3 mois » (piège : 2,3) ; fraction
      de demi-vie.
18. Ordre de grandeur
    - M'entraîner : `33098914`, et le modèle neuf.
    - Me tester : `33098914` (par combien la quantité est multipliée ou divisée) ; à créer : quantité de départ donnée
      (piège : l'oublier).
19. Seuil sur un graphique
    - M'entraîner : `34a48107`, `1a82af47`, et les deux modèles neufs.
    - Me tester, à créer, sans la droite tracée, hausse ou baisse : seuil donné ; seuil à calculer, comme « a perdu
      80 % » (piège : prendre 80 % comme seuil).

Tous les modèles repris ont déjà `1_GEN`. `6c83bcee` contient aussi « linéaire ou exponentielle » (chapitre des suites
géométriques), `1a82af47` une variation sur un nuage de suite. Les modèles de 1re spé sont écartés (nombre e).

## Étape 3 : les modèles neufs (2026-12-29)

- Générateur : `docs/wip/questions/objectifs-1gen-exponentielles/` (`g1.py` à `g4.py`, `commun.py`, `verifier.sh`). Dossiers :
  `…-exposants` (10), `…-courbe` (8), `…-taux` (7), `…-modeliser` (8).
- Specs vertes pour les 33, sonde des courbes à 0 problème, simulation de création sans refus.
- À l'écran (base locale, format téléphone, Chrome) : les 74 variations, énoncé ; 67 corrections. Non joués au doigt : placer
  des points (O7a), relier (O9a), étiquettes (O15a) ; leurs corrections n'ont été lues qu'en texte.
- Corrigé après lecture : `1/n` en exposant devenait une grande fraction (écrire `1{/}n`), « 1 × 3ˣ » écarté, lectures
  graphiques données au dixième.
