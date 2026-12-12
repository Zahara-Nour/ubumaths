# Chantier `terminale-spe` — modèles de chapitre de Terminale spécialité

## Reprendre ici

_Mis à jour le 2026-12-12, modèles créés en prod._

- **État** : 14 modèles de chapitre `T_SPE` en prod (13 brouillons neufs + « Continuité » renommée, publiée), plan
  Préparation · Le cours · Les exercices · Méthodes · Résumé · Bilan, contenu vide · **Prochaine action** : remplir
  les chapitres un par un (skill `series-chapitre` pour le bloc « Je vérifie que j'ai compris ») · **En attente de
  David** : choix du premier chapitre à remplir · **Pièges en cours** : aucun · **Worktree / branche** : aucun
  (journal sur `main`).

---

## Existant (prod, lecture seule, 2026-12-12)

- Un seul modèle de chapitre `T_SPE` : « Continuité » (publié le 2026-12-02), à renommer (ch. 6).
- Style des titres de 1re spé : « à quoi sert la notion : la notion » (« Modéliser un phénomène discret : les
  suites », « Quantifier le hasard - les probabilités »).

## Choix de structure (validés par les titres retenus)

- Suites : un seul chapitre (récurrence + limites).
- Géométrie dans l'espace : trois chapitres espacés (ch. 4, 8, 10), comme le BO.
- Probabilités de fin d'année : un seul chapitre (sommes de variables + loi des grands nombres).
- Parties transversales (logique, algorithmique) réparties dans les chapitres, pas de chapitre propre.

## Découpage validé (2026-12-12)

| #   | Période       | Titre                                                                                    | Contenu du BO                                                                                   | Durée   |
| --- | ------------- | ---------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ------- |
| 1   | Sept. – oct.  | Prouver pas à pas, prédire à l'infini : récurrence et limites de suites                  | Récurrence, limites, comparaison, gendarmes, qⁿ, monotone bornée ; listes Python                | 4 sem.  |
| 2   | Oct.          | Compter sans tout énumérer : le dénombrement                                             | k-uplets, permutations, combinaisons, Pascal ; ensembles                                        | 2 sem.  |
| 3   | Oct. – nov.   | Décrire le comportement aux bords : les limites de fonctions                             | Limites, asymptotes, opérations, croissances comparées (exp)                                    | 2 sem.  |
| 4   | Nov.          | Se repérer et se déplacer dans l'espace : les vecteurs                                   | Combinaisons linéaires, coplanarité, bases, repères, positions relatives                        | 2,5 sem |
| 5   | Nov. – déc.   | Décrire la courbure d'une courbe : la convexité                                          | Dérivée d'une composée, dérivée seconde, convexité, point d'inflexion                           | 2 sem.  |
| 6   | Déc.          | Parcourir sans rupture : la continuité _(modèle existant « Continuité », à renommer)_    | TVI, image d'une suite convergente, uₙ₊₁ = f(uₙ) ; dichotomie                                   | 1,5 sem |
| 7   | Janv.         | Ramener l'immense à l'échelle humaine : la fonction logarithme                           | ln réciproque de exp, propriétés, équations, limites, croissances comparées                     | 3 sem.  |
| 8   | Janv. – févr. | Mesurer l'espace : le produit scalaire                                                   | Orthogonalité, projeté orthogonal, distances, bases orthonormées                                | 2 sem.  |
| 9   | Févr.         | Prévoir le nombre de succès sur plusieurs essais : la loi binomiale                      | Épreuves indépendantes, schéma de Bernoulli, loi binomiale                                      | 2 sem.  |
| 10  | Mars          | De la figure aux calculs : représenter les objets de l'espace par des équations          | Représentations paramétriques, vecteur normal, équation cartésienne, intersections              | 2 sem.  |
| 11  | Mars          | Modéliser un phénomène périodique : sinus et cosinus                                     | Dérivées, parité, périodicité, variations, courbes, sin(x)/x                                    | 1,5 sem |
| 12  | Mars – avr.   | Trouver une fonction à partir de sa vitesse de variation : les équations différentielles | Primitives, y′ = ay, y′ = ay + b                                                                | 2,5 sem |
| 13  | Avr. – mai    | Mesurer une aire, mesurer une variation : le calcul intégral                             | Intégrale et aire, théorème fondamental, propriétés, valeur moyenne, IPP, rectangles            | 3 sem.  |
| 14  | Mai           | Dompter le hasard à grande échelle : la loi des grands nombres                           | Linéarité de l'espérance, variance d'une somme, échantillon, Bienaymé-Tchebychev, concentration | 3 sem.  |

Environ 33 semaines ; juin : révisions, épreuves de spécialité, Grand oral.

Raisons de l'ordre : récurrence utile toute l'année ; dénombrement avant la binomiale ; continuité avant ln
(réciproque de exp) ; primitives avant intégrales ; loi des grands nombres en clôture des probabilités ; espace et
probabilités intercalés dans l'analyse.

Raisons de quelques titres (pour ne pas refaire le débat) : ch. 6 « parcourir sans rupture » (idée de David) ;
ch. 9 « nombre de succès », pas « répéter » (la répétition mène aussi à d'autres lois) ; ch. 12 « vitesse de
variation », pas « variations » (confusion avec le sens de variation) ; ch. 13 deux idées : aire algébrique
(mesure de la fonction) et variation totale (théorème fondamental) ; ch. 14 l'imprévisible devient régulier
à grande échelle.

## Création en prod (2026-12-12)

Script SQL passé par David dans l'éditeur de Supabase (une transaction) : renommage de « Continuité »
(`361aad6a`, publié, 0 chapitre lié) et 13 modèles `draft`, `grades = {T_SPE}`, auteur = celui des modèles de
1re spé, `created_at` décalé d'une seconde par chapitre pour l'ordre de l'année, 6 sections chacun. Relu en
lecture seule : 14 modèles, 6 sections chacun.
