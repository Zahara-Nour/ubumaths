---
title: Objectifs de « Mesurer une hausse ou une baisse : l'information chiffrée » (2de)
date: 2026-12-29
status: étape 3, 44 brouillons rangés en prod, relecture de David
---

# Objectifs du chapitre « Mesurer une hausse ou une baisse : l'information chiffrée » (2de)

## Reprendre ici

- **État** : étape 3. Liste (23 objectifs) et paquets validés. 44 brouillons rangés en prod, un point chacun, et coup de
  pouce des quatre modèles publiés du n° 12 (PR #4854 et #4857 mergées ; migrations poussées le 2026-12-30 par la session
  « notion de fonction », accès acceptés ensuite par David, résultat contrôlé en base).
- **Prochaine action** : lire les verdicts (`question_template_reviews`), corriger les « À revoir », jouer O23a et O23b dans le
  navigateur (jamais fait), simuler `publier-lot.ts` sur les 5 dossiers ; David publie. Puis étape 4 (fichier d'objectifs).
- **En attente de David** : relecture, `/dev/modeles?statut=draft&noeud=2~<id>` : `c1718129-d89c-4291-8015-905e41307b0d` (4),
  `e1dc7fcc-c4bf-4ad1-af8a-1e8277f264cf` (6), `a013145c-68ee-4c45-aba0-2fa403973841` (6),
  `2472a2e3-5807-4054-848d-8030f45ce821` (5), `704c7760-9f25-4fa0-8e6b-9f2b1795c543` (19),
  `62ad4a4b-d704-423e-99fc-54c6f2e701a8` (4, Python).
- **Pièges** : relancer un générateur efface les `id` des fichiers ; bloc `associer` de l'O9a : la réponse attendue est
  la place affichée de l'étiquette.
- **Worktree** : retiré après le merge ; en ouvrir un pour l'étape 4 (branche `feat/objectifs-2de-information-chiffree-ecriture`).

Démarche : skill `/objectifs-chapitre`.

## Relevé en prod (2026-12-29)

- Un seul modèle de chapitre : `35bbd2f5-fc0d-48f7-a1df-c6549c407873`, en brouillon, aucune classe liée, aucun
  document, aucun objectif. Section « Les exercices » présente.
- 21 points du programme, tous attendus, aucun approfondissement.
- 20 séries, aucune rattachée ailleurs : [`2-information-chiffree.json`](../../scripts/series/chapitres/2-information-chiffree.json).

## Étape 1 : la liste (validée par David le 2026-12-29, telle quelle)

**Proportions**

1. Écrire une proportion sous forme de fraction, de nombre décimal ou de pourcentage
2. Calculer la proportion d'une partie dans un tout
3. Calculer une partie quand je connais le tout et la proportion
4. Retrouver le tout quand je connais une partie et sa proportion
5. Comparer des proportions écrites sous des formes différentes
6. Calculer un pourcentage de pourcentage

**Comparer deux quantités**

7. Comparer deux quantités en calculant leur différence
8. Comparer deux quantités positives en calculant leur rapport
9. Choisir entre la différence et le rapport pour comparer
10. Dire ce que signifie une différence ou un rapport dans une situation

**Évolutions**

11. Dire si un pourcentage exprime une proportion ou une évolution
12. Passer d'un pourcentage d'évolution au coefficient multiplicateur, et inversement
13. Calculer la variation absolue et le taux d'évolution entre deux valeurs
14. Calculer une valeur après une hausse ou une baisse en pourcentage
15. Retrouver la valeur de départ avant une hausse ou une baisse en pourcentage
16. Lire un graphique de taux d'évolution

**Évolutions successives et réciproque**

17. Calculer le taux d'évolution global de plusieurs évolutions successives
18. Retrouver une évolution quand je connais l'autre et l'évolution globale
19. Calculer le taux d'évolution réciproque
20. Dire si une valeur a augmenté ou baissé après deux évolutions
21. Calculer l'effet d'une même évolution répétée plusieurs fois

**Répéter un calcul avec Python**

22. Trouver la valeur calculée par une boucle for
23. Écrire une boucle for en Python

### Points du programme

| Objectifs | Points (2-)          |
| --------- | -------------------- |
| 1, 5      | 501, 375             |
| 2, 3      | 375                  |
| 4         | 490                  |
| 6         | 364, 376             |
| 7         | 264, 276             |
| 8         | 425, 427             |
| 9         | 264, 425 (choix)     |
| 10        | 277, 428             |
| 11        | BO, sans point relié |
| 12        | 366, 367             |
| 13        | 365, 367, 377        |
| 14, 15    | 377                  |
| 16        | 367                  |
| 17, 21    | 368, 378             |
| 18        | 368                  |
| 19        | 478, 379             |
| 20        | 368                  |
| 22        | 222                  |
| 23        | 226                  |

Les 21 points sont couverts. Le n° 11 vient du texte du BO : « Les élèves doivent distinguer si un pourcentage exprime
une proportion ou une évolution ».

## Étape 2 : les deux paquets

Les modèles neufs vont dans les deux paquets ; leur coup de pouce n'est vu que dans « M'entraîner ».

**Proportions : validé par David le 2026-12-29.** 16 modèles à créer.

1. Écrire une proportion sous une autre forme
   - M'entraîner : les quatre modèles neufs.
   - Me tester, à créer : décimal → % ; % → décimal (4 %, 0,5 %) ; fraction → % ; % → fraction irréductible.
2. Calculer une proportion
   - M'entraîner : `ade95ae4`, `c8d4c7e8`, `46ee9412`, et les trois modèles neufs.
   - Me tester, à créer : partie et tout donnés, résultat à arrondir ; tout non donné (12 filles et 18 garçons) ; part du
     reste parmi trois catégories.
3. Calculer une partie
   - M'entraîner : `dfc918af`, `7eed695f`, `723c3b0b`, et les deux modèles neufs.
   - Me tester, à créer : la partie elle-même, proportion en % ou en fraction ; ceux qui n'en font pas partie.
4. Retrouver le tout
   - M'entraîner : `39b4823d`, `b193d6e2`, et les trois modèles neufs.
   - Me tester, à créer : la partie et son % ; l'effectif des autres ; le montant d'une remise et son %.
5. Comparer des proportions
   - M'entraîner : `7650255d`, et le modèle neuf.
   - Me tester : `7650255d` ; à créer : le plus grand effectif n'a pas la plus grande proportion.
6. Pourcentage de pourcentage
   - M'entraîner : `11f91d46`, `afbfa8c6`, et les trois modèles neufs.
   - Me tester, à créer : la proportion dans le tout ; la seconde proportion à retrouver ; un effectif final.

Sans `2` dans leurs niveaux : `ade95ae4`, `46ee9412`, `dfc918af` (5e), `c8d4c7e8`, `7eed695f`, `723c3b0b`, `b193d6e2` (4e).

Écartés, car un paquet prend un modèle avec toutes ses variations : `23751c95` (v7 et v8 ne sont pas des proportions),
`5b3bef9f` (mêle 2 et 3), `526af634` (mêle 2, 3, 4 et 6 ; reste dans la série Méthodes).

**Comparer deux quantités : validé par David le 2026-12-29.** 5 modèles à créer.

7. Par la différence
   - M'entraîner : `5ffcde13`, `9660771f`, et les deux modèles neufs.
   - Me tester : `5ffcde13` ; à créer : deux nombres écrits en fractions (signe de la différence) ; deux expressions avec x
     (x² + 9 et 6x, « cela dépend de x »).
8. Par le rapport
   - M'entraîner : `313ae1a2`, `d8b9e814`, et le modèle neuf.
   - Me tester : `313ae1a2` ; à créer : deux nombres en notation scientifique.
9. Choisir différence ou rapport
   - M'entraîner : `b752e9ac`, et le modèle neuf.
   - Me tester, à créer : associer quatre questions chiffrées à « différence » ou « rapport », une seule bonne réponse.
10. Dire ce que signifie une différence ou un rapport
    - M'entraîner : `52516a54`, `1d25a492`, et le modèle neuf.
    - Me tester : `52516a54`, `1d25a492` ; à créer : rapport de deux quantités au même moment (0,8 : 20 % de moins).

Écarté : `3326ea25` (une seule variation sur six sert ici). `b752e9ac` : pour 7/9 et 5/6, seule « la différence » est comptée
juste, alors que le rapport marche aussi.

**Évolutions : validé par David le 2026-12-29.** 10 modèles à créer, et un coup de pouce à ajouter à quatre modèles publiés.

11. Proportion ou évolution
    - M'entraîner : `698b2684`, et le modèle neuf.
    - Me tester, à créer : trier quatre phrases tirées au sort.
12. Pourcentage et coefficient multiplicateur
    - M'entraîner : `d727be44`, `e12e58cb`, `d98aa53a`, `2562438e`, `e05bb79b`.
    - Me tester : `e12e58cb`, `d98aa53a`, `2562438e`, `e05bb79b`. Leur ajouter un coup de pouce, sans toucher aux questions
      (validé par David) ; ils ne servent que dans ce chapitre.
13. Variation absolue et taux
    - M'entraîner : `de146ac1`, `60fbf773`, et les trois modèles neufs.
    - Me tester, à créer : une baisse (signe, division par la valeur d'arrivée) ; une hausse de plus de 100 % ; deux
      articles, le plus augmenté en euros, puis en pourcentage.
14. Valeur après une évolution
    - M'entraîner : `c4372fd8`, `290dcf6f`, `1cc70556`, et les deux modèles neufs.
    - Me tester, à créer : après une hausse, petits taux compris (1,3 pour 3 %) ; après une baisse.
15. Valeur de départ
    - M'entraîner : `1c443c35`, et les deux modèles neufs.
    - Me tester, à créer : avant une hausse ; avant une baisse (erreur : appliquer le taux inverse).
16. Graphique de taux
    - M'entraîner : `45c55dcc`, et les deux modèles neufs.
    - Me tester, à créer : le sens et le pourcentage d'une année ; ce que fait la grandeur sur trois ans, quand le taux
      baisse mais reste positif.

Sans `2` dans leurs niveaux : `d727be44`, `1cc70556` (4e), `290dcf6f` (3e).

Écartés : `ccb51039`, `76f5f143` (mêlent 12, 13 et 14) ; `8dbdf966`, `2132870c` (mêlent 14 et 15 ; restent dans la série
Méthodes).

**Évolutions successives et réciproque : validé par David le 2026-12-29.** 9 modèles à créer.

17. Taux global
    - M'entraîner : `eb0a9cb2`, et les deux modèles neufs.
    - Me tester, à créer : une hausse et une baisse ; deux ou trois évolutions dans le même sens.
18. Retrouver l'autre évolution
    - M'entraîner : `2dec310f`, et le modèle neuf.
    - Me tester, à créer : retrouver la seconde évolution, ou la première.
19. Taux réciproque
    - M'entraîner : `7a763528`, `bbd511cb`, et les deux modèles neufs.
    - Me tester, à créer : revenir au départ après une hausse ; après une baisse.
20. A augmenté ou baissé
    - M'entraîner : `2b2fe947`, et les deux modèles neufs.
    - Me tester, à créer : même taux à la hausse et à la baisse ; taux différents, où la comparaison des taux trompe
      (−20 % puis +24 %).
21. Évolution répétée
    - M'entraîner : `8b59ca4b`, et les deux modèles neufs.
    - Me tester, à créer : valeur finale après n hausses ; taux global après n baisses.

Écarté : `36abc642` (v4 porte sur le n° 18, le reste sur le n° 17). `8b59ca4b` et `36abc642` servent aussi à des séries de 1re
générale : ne pas y toucher.

**Répéter un calcul avec Python : validé par David le 2026-12-29.** 4 modèles à créer.

22. Valeur calculée par une boucle
    - M'entraîner : `2ffa6d80`, et les deux modèles neufs.
    - Me tester, à créer : la boucle utilise son compteur, `range(5)` ou `range(1, 5)` ; la boucle répète une évolution
      (`p = p * 1.1`).
23. Écrire une boucle
    - M'entraîner : `333c2268`, et les deux modèles neufs.
    - Me tester, à créer (`python-a-ecrire`, première ligne et `return` donnés) : une évolution en pourcentage répétée n
      fois ; un même montant ajouté n fois.

**Total : 44 modèles à créer.** Aucun modèle de 1re repris (suites, listes, factorielles).
