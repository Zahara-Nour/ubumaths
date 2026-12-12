# Chantier `seconde` — modèles de chapitre de Seconde

## Reprendre ici

_Mis à jour le 2026-12-12, découpage validé._

- **État** : découpage validé (14 chapitres neufs) · **Prochaine action** : relire en prod la création, puis
  répartition des points (validation 2) · **En attente de David** : passage du script SQL de création · **Pièges
  en cours** : aucun · **Worktree / branche** : aucun.

---

Skill `chapitres-niveau`, niveau `2`.

## Existant (prod, lecture seule, 2026-12-12)

Aucun modèle de chapitre `2`. Aucun fichier `scripts/series/chapitres/2-*.json`. (Un modèle sans niveau,
« Le modèle quadratique - les fonctions polynômes du second degré », `grades = {}` : hors Seconde, pas touché.)

306 points `2` non archivés :

| Rubrique                                                  | Points | Premier code |
| --------------------------------------------------------- | ------ | ------------ |
| Vocabulaire ensembliste et logique (transversale)         | 27     | 2-201        |
| Algorithmique › Variables et instructions (transversale)  | 14     | 2-218        |
| Algorithmique › Notion de fonction (transversale)         | 8      | 2-229        |
| Automatismes (6 blocs, transversale)                      | 14     | 2-489        |
| Nombres et calculs › Arithmétique                         | 10     | 2-235        |
| Nombres et calculs › Nombres réels                        | 20     | 2-243        |
| Nombres et calculs › Algèbre                              | 37     | 2-260        |
| Géométrie › Vecteurs et problèmes de géométrie            | 32     | 2-287        |
| Géométrie › Droites du plan                               | 21     | 2-311        |
| Fonctions › Représentation algébrique et graphique        | 47     | 2-325        |
| Fonctions › Variations et extrémums                       | 24     | 2-345        |
| Stats et probas › Information chiffrée et stat. descript. | 24     | 2-364        |
| Stats et probas › Croisement de deux variables qualit.    | 9      | 2-383        |
| Stats et probas › Probabilités (conditionnelles)          | 13     | 2-389        |

Le BO (§ Organisation) : « pas un plan de cours », enseignement en spirale ; les parties transversales « ne
donnent pas lieu à des séquences de cours spécifiques » ; pas de chapitre de révision du collège.

## Découpage validé (2026-12-12)

| #   | Chapitre                                                                | Contenu du BO                                         | Sem. |
| --- | ----------------------------------------------------------------------- | ----------------------------------------------------- | ---- |
| 1   | Situer et encadrer un nombre : les nombres réels                        | Nombres réels                                         | 2    |
| 2   | Décrire une dépendance : la notion de fonction                          | Représentation des fonctions (notion, lecture graph.) | 2,5  |
| 3   | Raisonner sur les entiers : multiples et diviseurs                      | Arithmétique                                          | 1,5  |
| 4   | Choisir la bonne écriture : le calcul algébrique                        | Algèbre (calcul)                                      | 3    |
| 5   | Mesurer une hausse ou une baisse : l'information chiffrée               | Information chiffrée (proportions, évolutions)        | 2    |
| 6   | Décrire un déplacement : les vecteurs                                   | Vecteurs et problèmes de géométrie                    | 3,5  |
| 7   | Trouver toutes les solutions : équations et inéquations                 | Algèbre (inégalités, comparaisons, résolution)        | 2,5  |
| 8   | Repérer un maximum : variations et extrémums                            | Variations et extrémums                               | 2,5  |
| 9   | Comparer deux séries : moyenne, médiane, dispersion                     | Statistique descriptive                               | 2    |
| 10  | Se faire un répertoire de courbes : les fonctions de référence          | Représentation des fonctions (fonctions de réf.)      | 2,5  |
| 11  | Décrire une droite par un calcul : les équations de droites             | Droites du plan                                       | 2,5  |
| 12  | Résoudre en étudiant le signe : les tableaux de signes                  | Signe (Algèbre) + tableaux de signes (Fonctions)      | 2    |
| 13  | Croiser deux caractères : les tableaux croisés                          | Croisement de deux variables qualitatives             | 1,5  |
| 14  | Ne pas se laisser piéger par un test : les probabilités conditionnelles | Probabilités                                          | 2,5  |

Total 32,5 semaines ; juin : révisions. Tous neufs.

Raisons de l'ordre : réels d'abord (intervalles et valeur absolue servent partout) ; notion de fonction tôt
(spirale, lecture graphique seule) ; arithmétique avant le calcul (fractions irréductibles) ; information chiffrée
avant le 1er degré (comparaison additive / multiplicative) ; 1er degré avant les variations (inégalité × négatif ↔
sens de variation affine) ; vecteurs avant les droites (déterminant) ; affines (ch. 8) avant les droites (pente =
m) ; signe en ch. 12 (produit nul, signe affine et des fonctions de référence) ; tableaux croisés juste avant les
probabilités (fréquence conditionnelle → P_A(B)) ; géométrie et statistiques intercalées.

## Choix de structure (validés)

- Algèbre coupée en deux : calculer (ch. 4), résoudre (ch. 7).
- Représentation des fonctions coupée en trois : notion (ch. 2), fonctions de référence (ch. 10), signe (ch. 12).
  Variations et signe de carré / inverse / valeur absolue → ch. 10 (exception à la répartition).
- Information chiffrée et statistique coupée en deux (ch. 5, ch. 9) : deux notions distinctes.
- Réunion : signe de A·B et A/B (Algèbre) avec les tableaux de signes (Fonctions), ch. 12 (le BO les lie).
- Tableaux croisés et probabilités : deux chapitres qui se suivent (fréquence observée ≠ modèle).
- Pas de variables aléatoires en Seconde (1re spé) : l'aléatoire de l'algorithmique va au ch. 14.

Raisons des titres : recommandations validées par David. Ch. 4 « choisir la bonne écriture » (capacité du BO) ;
ch. 6 « déplacement » (vecteur déplacement du BO) ; ch. 7 pas « le premier degré » (produit nul, x² = a) ; ch. 9
« comparer deux séries » (le BO insiste sur la comparaison) ; ch. 10 « répertoire » (mot du BO) ; ch. 14 les faux
positifs, situation phare du BO.

## Création en prod

Script SQL (une transaction, garde 14 modèles / 84 sections) donné à David le 2026-12-12 ; `created_at` =
2026-12-12 20:00:00 UTC + rang en secondes. En attente de son passage.
