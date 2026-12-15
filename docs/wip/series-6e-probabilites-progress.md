# Chantier `series-6e-probabilites` — séries « Je vérifie que j'ai compris », données et probabilités (6e)

## Reprendre ici

_Mis à jour le 2026-12-15, composition proposée._

- **État** : découpage et composition proposés (page à cocher publiée) · **Prochaine action** : après le « oui »,
  phase 0 du lot (30 neufs) et des erreurs prévues des modèles repris · **En attente de David** : les 4 questions
  ci-dessous · **Pièges en cours** : 6-182 et 6-183 sans aucun modèle ; modèles de 5e écartés (niveau suivant) ·
  **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Mesurer la chance : données et probabilités »**, `f6b65087-fd5c-4ab2-99b6-66b4b69598c0`,
  grades `6`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court : « 6e ».
- 7 points reliés : 6-182 (planifier une enquête) sur « Statistiques › Représenter des données » (`d5f49f81`) ;
  6-183 (mesures dans un tableau), 6-184 (construire un tableau), 6-185 (filtrer) sur « tableaux » (`5b23f7ba`) ;
  6-186 (probabilité de 0 à 1) sur « probabilité simple » (`a96ca5c4`), 6-187 (équiprobabilité) sur
  « équiprobabilité » (`52f15108`), 6-188 (fréquences) sur « fréquences » (`fee494e2`), sous « Probabilités ›
  Expériences aléatoires » (`ef42f135`).
- BO (`cycle-3/6-donnees.md`) : automatisme « lire un tableau, un diagramme en barres, un diagramme circulaire ou
  une courbe » (sans point) ; passer de « a chances sur b » au quotient a/b (fraction, décimal, pourcentage) ;
  approche fréquentiste. Ni démonstration, ni algorithme, ni approfondissement.

## Inventaire (prod, publiés, 2026-12-15)

Aucun brouillon sur ces nœuds. Exportés et lus variation par variation (scratchpad).

| Point / usage    | Modèles publiés (id8, nb de var.)                                                                                                   |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| 6-182, 6-183     | **aucun**                                                                                                                           |
| 6-184            | 6cabd2db (5 ; v3, v5 sont des mesures consignées : 6-183)                                                                           |
| 6-185            | b371908d (4)                                                                                                                        |
| 6-186            | 78dcb478 (7, 6e et 2de)                                                                                                             |
| 6-187            | 101cd4bd (5), cc4bd4ba (3)                                                                                                          |
| 6-188            | 4290259a (3)                                                                                                                        |
| lecture (autom.) | CM2-6e : c382e240 (tableau, 4), 04cccd58 (emploi du temps, 4), 9d601156 (barres, 5), d8a1484c (circulaire, 5), 4e196673 (courbe, 4) |
| Préparation      | CM1-CM2 : 5081e180, c8ea1f9a, 07fdaf1b, 0f60db1a, 400f5c43 (bf378626, deux épreuves, écarté)                                        |

Aucun Cours, aucune Méthode. Modèles de 5e (Interpréter un tableau, Calculer une fréquence, issues équiprobables…)
écartés : niveau suivant. Erreurs prévues : presque tous les repris n'en ont pas (101cd4bd v5, cc4bd4ba, 78dcb478
v6, 6cabd2db v4-v5, 9d601156 v5, 04cccd58 v3 en ont) ; liste dans `ERREURS_A_ECRIRE` de la composition.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-6e-probabilites-composition.py`](questions/series-6e-probabilites-composition.py)
(séries, modèles × quantité, variations, à écrire, notes, écartés ; totaux par le script). Page à cocher par
série : https://claude.ai/artifact/5xT95NMJ2esXtm7qgVs3Ao (capacité `db`).

| Partie                           | Groupes · types                                                                                                                                               | Séries | À écrire |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Organiser et lire des données | Lire un tableau, un diagramme ou une courbe C M A · Mener une enquête C M · Construire un tableau C M A · Filtrer les données d'un tableau M A P · Bilan (19) | 12     | 16       |
| 2. Probabilités                  | Une probabilité, de 0 à 1 C A · Calculer une probabilité C M A P · Fréquence et probabilité C M A P · Bilan (15)                                              | 11     | 14       |
| Préparation                      | Le hasard et les chances au CM2 : 5081e180 v1 · c8ea1f9a v1 · 07fdaf1b v1, v2 · 0f60db1a v2 · 400f5c43 v1                                                     | 1      | 0        |

Rangement : groupe « Lire… » et « Mener une enquête » → « Représenter des données » ; « Construire un tableau » et
« Filtrer… » → « tableaux » ; bilan 1 → « Représenter des données » ; groupes de la partie 2 → « probabilité
simple », « équiprobabilité », « fréquences » ; bilan 2 → « Expériences aléatoires ». Chaque groupe a un nom de
groupe. 24 séries, 110 questions (script ; cartes pour 0). **30 modèles à écrire** (`grades: ['6']`) : 6 cartes,
6 vrai/faux, 11 Méthodes, 1 Application (fréquence et probabilité), 6 Problèmes.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Le hasard et les chances au CM2 », `niveauxPreparation: ["CM1", "CM2"]` ? Recommandation : oui.
3. Erreurs prévues des modèles repris qui n'en ont pas, dans ce chantier, phase 0 à part ? Recommandation : oui.
4. Lecture d'un tableau, d'un diagramme, d'une courbe (automatisme sans point de 6e) en groupe 1, avec les modèles
   CM2-6e ? Recommandation : oui.

## Journal

- 2026-12-15 : chapitre retrouvé (7 points, 0 série) ; 33 modèles exportés et lus ; composition et page publiées.
