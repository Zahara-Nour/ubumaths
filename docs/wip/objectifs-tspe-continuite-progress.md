---
title: Objectifs de « Parcourir sans rupture » (Tle spé)
date: 2026-12-28
status: étape 4, 48 modèles publiés, objectifs à écrire en prod par David
---

# Objectifs du chapitre « Parcourir sans rupture : la continuité » (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-28._

- **État** : les 48 modèles neufs, validés en bloc par David, sont publiés (2026-12-28). Le fichier des 18 objectifs,
  `scripts/objectifs/chapitres/T_SPE-continuite.json`, passe la simulation sans refus.
- **Prochaine action** : une fois les objectifs écrits, vérifier en base (18 objectifs, 4 groupes, section « Les exercices ») ;
  si David est d'accord, PR de retrait : remplir `seriesRemplacees` et ôter les 5 séries de
  `scripts/series/chapitres/T_SPE-continuite.json`, puis étapes 5 et 6 de la skill.
- **En attente de David** : (1) après le merge, depuis le dépôt principal à jour, `pnpm tsx
scripts/objectifs/creer-objectifs-chapitre.ts --fichier scripts/objectifs/chapitres/T_SPE-continuite.json --publier` ;
  (2) accord pour retirer du modèle de chapitre les 5 séries Applications et Problèmes (`849834fd`, `336deb9c`,
  `052148fa`, `f2613b79`, `4e770d32`), qui ne servent nulle part ailleurs. Cours, Méthodes, Algorithmes, Bilans restent.
- **Pièges** : le logarithme vient au chapitre suivant (`3603141b` v3 et `2491dd75` v4 s'en servent) ; la dérivée d'une
  composée vient au chapitre « convexité » ; plusieurs modèles servent aussi en Tle complémentaires.
- **Worktree / branche** : aucun après le merge du fichier des objectifs ; en créer un pour le retrait.

Démarche : skill `/objectifs-chapitre`. Pilote : [objectifs-chapitre-progress.md](objectifs-chapitre-progress.md).

## Relevé en prod (2026-12-28)

- Un seul modèle de chapitre pour ce sujet en Tle spé : `361aad6a-afa7-4ac7-bfa1-23daad057502`, publié, aucune classe
  liée, 13 séries, 14 points du programme (8 attendus, 6 approfondissements).
- Le BO précise : « La justification de la continuité ou de la dérivabilité d'une fonction sur un intervalle n'est pas un
  objectif du programme. »

## Étape 1 : la liste (validée par David le 2026-12-28, telle quelle)

**Reconnaître une fonction continue**

1. Repérer sur une courbe les nombres où une fonction n'est pas continue
2. Dire si une fonction définie par morceaux est continue en un nombre
3. Trouver la valeur d'un paramètre pour qu'une fonction soit continue
4. Repérer sur une courbe les nombres où une fonction est continue mais pas dérivable

**Compter les solutions d'une équation f(x) = k**

5. Dire si une équation a forcément une solution dans un intervalle
6. Trouver le nombre de solutions d'une équation dans un tableau de variations
7. Trouver le nombre de solutions d'une équation en étudiant une fonction
8. Trouver pour quelles valeurs de k l'équation f(x) = k a un nombre donné de solutions
9. Remettre dans l'ordre la démonstration qu'une équation a une unique solution

**Encadrer une solution et s'en servir**

10. Encadrer la solution d'une équation à l'aide d'un tableau de valeurs
11. Trouver l'arrondi de la solution d'une équation
12. Trouver le signe d'une fonction à partir de la solution de f(x) = 0
13. Trouver à quel moment une grandeur atteint un seuil dans une situation concrète

**Étudier une suite uₙ₊₁ = f(uₙ)**

14. Trouver la limite de f(uₙ) quand je connais celle de uₙ
15. Conjecturer sur un graphique le comportement d'une suite uₙ₊₁ = f(uₙ)
16. Trouver un intervalle qui contient tous les termes d'une suite uₙ₊₁ = f(uₙ)
17. Trouver la limite d'une suite convergente uₙ₊₁ = f(uₙ)
18. Mener l'étude complète d'une suite uₙ₊₁ = f(uₙ)

### Points du programme

| Objectifs      | Points (TSPE-) |
| -------------- | -------------- |
| 1, 2, 3        | 425            |
| 4              | 426            |
| 5              | 428            |
| 6, 7, 8, 9     | 429, 430       |
| 10, 11, 12, 13 | 431            |
| 14             | 427            |
| 15 à 18        | 432            |

Tous les attendus sont couverts. Approfondissements, donc jamais objectifs : 433 (dichotomie), 434 (Newton), 592
(sécante), 435 (démonstration du théorème), 436 (f(x + y) = f(x) + f(y)), 437 (prolongement par continuité).

Voisins, sans doublon : dans « suites », l'objectif 5 fait compléter l'hérédité d'un encadrement ; ici, 16 fait trouver
l'intervalle à partir des variations de f.

## Étape 2 : les deux paquets

(vN = variation N)

**Reconnaître une fonction continue : validé par David le 2026-12-28.** 10 modèles à créer. `10393ff9` sert aussi en Tle
complémentaires : repris tel quel. `147970b5` n'a que le niveau 1re spé.

1. Repérer où une fonction n'est pas continue
   - M'entraîner : `10393ff9`, `382698b8`, et les deux modèles neufs.
   - Me tester, à créer : un saut et un point anguleux sur la même courbe ; un point isolé, les deux côtés se rejoignent
     mais f(a) est ailleurs.
2. Fonction définie par morceaux
   - M'entraîner : `3aa3d33d`, `5923b589`, et un modèle neuf guidé (les deux limites, f(a), la conclusion ; tiré de v1 de
     `a94acfec`).
   - Me tester, à créer, mêmes trois choix (continue ; pas continue, limites différentes ; pas continue, limites égales mais
     différentes de f(a)) : deux expressions ; f(a) donnée à part.
3. Paramètre
   - M'entraîner : `6e884659`, `c14ffe55`, `a94acfec` (v1 sans paramètre).
   - Me tester, à créer : constante à ajouter (tiré de v2 de `a94acfec`) ; coefficient devant x (tiré de v1, v2 de
     `c14ffe55`) ; avec une exponentielle (tiré de v3 des deux).
4. Continue mais pas dérivable
   - M'entraîner : `382698b8`, `147970b5`, et les deux modèles neufs.
   - Me tester, à créer : un saut, un point anguleux et une tangente horizontale sur la même courbe ; une tangente
     verticale.

**Compter les solutions d'une équation f(x) = k : validé par David le 2026-12-28.** 15 modèles à créer. `c10096eb`,
`928de202`, `3207b0f8`, `a476f893`, `bb7dc033`, `8f1bf0e5`, `8edbace3`, `f3957863` et `3bc9090d` servent aussi en Tle complémentaires : repris
tels quels. `2491dd75` n'est pas pris : sa v4 porte sur x − a ln x, avant le chapitre du logarithme. `29f4ca68` (1re spé,
discriminant) non plus.

5. Forcément une solution ?
   - M'entraîner : `c10096eb`, `a1795515`, `928de202`, `3207b0f8`, `a476f893`, `bb7dc033`.
   - Me tester, à créer, f donnée par ses propriétés et ses valeurs aux bornes, mêmes quatre choix (au moins une ; exactement
     une ; aucune ; on ne peut pas savoir) : f continue, k entre les deux valeurs ; f continue, k en dehors ; f non continue ;
     f continue et strictement monotone.
6. Nombre de solutions dans un tableau de variations
   - M'entraîner : `8f1bf0e5`, `18d38677`, `86a9382a`, et les trois modèles neufs.
   - Me tester, à créer : tableau avec des valeurs seulement ; tableau avec des limites, dont une finie qui n'est pas
     atteinte ; k égal à un extremum.
7. Nombre de solutions en étudiant une fonction, dérivée jamais donnée
   - M'entraîner : `8edbace3`, `b838be78`, `f3957863`.
   - Me tester, à créer : fonction strictement monotone sur un intervalle ; degré 3 sur ℝ ; avec une exponentielle, sur ℝ,
     sans dérivée de composée.
8. Pour quelles valeurs de k
   - M'entraîner : `1cebdc08`, et les trois modèles neufs.
   - Me tester, à créer, réponse en intervalle, à partir d'un tableau : trois solutions ; deux solutions, avec une limite
     finie ; une seule solution (réunion).
9. Remettre la démonstration dans l'ordre
   - M'entraîner : `3bc9090d`, `f3957863`.
   - Me tester, à créer : sur un intervalle [a ; b] ; sur ℝ, avec les limites.

**Encadrer une solution et s'en servir : validé par David le 2026-12-28.** 11 modèles à créer. `d3ae0f61`, `d5252b76`,
`2874ad8b`, `4e5a9b4b` et `0c7c7952` servent aussi en Tle complémentaires : repris tels quels. Aucun modèle publié trouvé pour l'objectif 12.

10. Encadrer avec un tableau de valeurs
    - M'entraîner : `d3ae0f61`, `d5252b76`, `2874ad8b` (une étape de dichotomie : le mot n'est pas exigible, le geste oui).
    - Me tester, à créer : f croissante, f(x) = k avec k non nul ; f décroissante ; f qui monte puis descend, encadrer la
      solution d'un intervalle donné.
11. Arrondi
    - M'entraîner : `4e5a9b4b`, et les deux modèles neufs.
    - Me tester, à créer : à partir d'un tableau de valeurs plus fin ; à partir du signe au milieu de l'encadrement.
12. Signe d'une fonction à partir de la solution
    - M'entraîner : un modèle neuf guidé (tableau de signes à compléter), et les trois autres modèles neufs.
    - Me tester, à créer : fonction strictement monotone ; fonction non monotone qui s'annule une seule fois ; f′ a le signe de
      g, en déduire les variations de f.
13. Seuil dans une situation concrète
    - M'entraîner : `0c7c7952`, et les deux modèles neufs.
    - Me tester, à créer, contextes différents : grandeur qui ne fait que monter ou descendre ; grandeur qui monte puis descend,
      deux instants, durée au-dessus du seuil.

**Étudier une suite uₙ₊₁ = f(uₙ) : validé par David le 2026-12-28.** 12 modèles à créer, 48 en tout. `667a3618` sert aussi
en Tle complémentaires : repris tel quel. `3603141b` n'est pas pris : sa v3 porte sur le logarithme.

14. Limite de f(uₙ)
    - M'entraîner : `5c0555c3`, et les deux modèles neufs.
    - Me tester, à créer : exponentielle ou racine carrée d'un quotient (tiré de v1, v2 de `3603141b`) ; cosinus ou sinus (tiré
      de v4).
15. Conjecturer sur un graphique
    - M'entraîner : `667a3618` (escalier déjà tracé), et les trois modèles neufs.
    - Me tester, à créer, courbe et droite y = x tracées, sans l'escalier ; sens de variation puis limite : suite monotone ;
      termes de part et d'autre de la limite ; deux points d'intersection, la limite dépend de u₀.
16. Intervalle qui contient tous les termes
    - M'entraîner : `f8782027`, `d1aee0b9`, et les deux modèles neufs.
    - Me tester, à créer, à partir de u₀ et du tableau de variations de f : f croissante ; f décroissante ou non monotone.
17. Limite d'une suite convergente
    - M'entraîner : `4cd360af`, `77e32237`, `57063ada`, `b0dea00d`.
    - Me tester, à créer, sans rappeler ℓ = f(ℓ) : avec une racine carrée ; deux solutions, choisir avec l'intervalle ; deux
      solutions, choisir avec u₀ et le sens de variation.
18. Étude complète, questions enchaînées : encadrement, sens de variation, convergence, limite
    - M'entraîner : `ed95b1fe`, et les deux modèles neufs.
    - Me tester, à créer : suite croissante majorée ; suite décroissante minorée.

## Étape 3 : les modèles neufs (écrits le 2026-12-28)

Générateurs : `docs/wip/questions/objectifs-tspe-continuite/` (`g1.py` à `g4.py`, `lib.py`) ; ne jamais corriger un JSON à la
main. Après un changement : `python3 gN.py`, `./specs.sh <groupe>`, `python3 msgs.py`, relancer les deux, puis prettier.

| Groupe        | Objectifs | Modèles |
| ------------- | --------- | ------- |
| `reconnaitre` | 1 à 4     | 10      |
| `compter`     | 5 à 9     | 15      |
| `encadrer`    | 10 à 13   | 11      |
| `suites`      | 14 à 18   | 12      |

Commandes de David, depuis le dépôt principal à jour, une par groupe :
`pnpm tsx scripts/create-questions.ts --dir scripts/questions/tspe-objectifs-continuite-<groupe> --publier`
(`--publier` écrit les modèles, en brouillon). Le script écrit l'`id` dans chaque fichier : à commiter.

Contrôles : specs toutes vertes, sonde des courbes sans problème sur `reconnaitre`, `compter` et `suites` (aucune courbe
dans `encadrer`), énoncés des 48 modèles regardés à l'écran avec un tirage par variation. **Pas vus à l'écran** : les
corrections, les coups de pouce et les messages d'erreur (textes relus en partie seulement).

Constats :

- α n'est **pas** accepté comme borne d'une réponse `answerKind: intervalles` ; il l'est dans un tableau de signes. D'où des
  choix d'intervalles dans l'objectif 12.
- Un tableau de variations n'a pas d'écriture pour une valeur au milieu d'une flèche (`middle` efface les flèches, specs
  vertes) : la donner dans une phrase, « De plus, f(a) = … » (objectif 16).
- Point isolé d'une courbe : deux morceaux ouverts et `points: A(a ; y)` ; l'intervalle `[a ; a]` est refusé.
- `answerKind: intervalles` accepte une réunion avec un nombre isolé (objectif 8).
- 48 brouillons d'essai sont dans la base **locale**, avec d'autres `id` que ceux de la prod.
