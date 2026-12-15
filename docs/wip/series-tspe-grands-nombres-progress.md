# Chantier `series-tspe-grands-nombres` — séries « Je vérifie que j'ai compris », Loi des grands nombres (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-15, découpage et composition proposés._

- **État** : inventaire fait, découpage et composition proposés sur la page à cocher (validations 1 et 2 réunies) ·
  **Prochaine action** : sur réponse de David, phase 0 du lot (14 neufs, erreurs prévues de 20 publiés) ·
  **En attente de David** : « oui » (ou cases décochées) sur la page, et les 6 questions ci-dessous · **Pièges** :
  aucun · **Worktree / branche** : aucun (journal sur `main`).

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Dompter le hasard à grande échelle : la loi des grands nombres »**,
  `ca3db65f-d553-4971-af74-0c343696abc3`, grades `T_SPE`, `draft`. Chapitres de classe liés : **0**. Aucune série.
  Dernier chapitre de l'année.
- 27 points reliés (ADR 0055) :
  - espérance et variance d'une somme (`8e93b86a`) : TSPE-518, 519, 520, 521, 525, 526, 527, 529 (approfondissement) ;
  - espérance et variance de la binomiale (`aa1217ed`, sous Loi binomiale) : TSPE-522, 621, 528 et 623 (démonstrations) ;
  - échantillons (`b1201df6`) : TSPE-523, 524, 622 ;
  - Bienaymé-Tchebychev (`3dfa48d4`) : TSPE-530, 534 et 624 (algorithmes) ;
  - inégalité de concentration (`b1884eb8`) : TSPE-531, 533 ;
  - loi des grands nombres (`33ccee06`) : TSPE-532, 536 (algorithme), 539 (approfondissement) ;
  - épreuves indépendantes successives (`7f3ef718`, ch. 9 dans l'arbre) : TSPE-535 (algorithme), 538 (approfondissement) ;
  - estimation d'une proportion (`61acfd7a`, Statistiques) : TSPE-537 (approfondissement).
- Nœuds communs lus en base : « Sommes et concentration » (`4b942a44`) porte sommes, échantillons, BT, concentration et
  loi des grands nombres ; « espérance et variance » est sous « Loi binomiale » (`7f0932c3`) ; leur nœud commun est
  « Probabilités » (`99d61abc`).

## Inventaire (prod, publiés, 2026-12-15)

34 modèles publiés rangés sous les nœuds du chapitre ou tagués d'un de ses points, plus 5 de Bernoulli (ch. 9 de Tle
comp.) et 23 de 1re spé (espérance, variance, pour la Préparation) : 57 exportés, lus variation par variation,
`question:specs` sur chacun. **37 retenus** ; écartés : liste `ECARTES` du fichier de composition.

- Chaque point du BO a au moins un modèle. Manquent les cartes (somme et linéarité, variance d'une somme, E et V de la
  binomiale, échantillon, Bienaymé-Tchebychev, concentration, loi des grands nombres), les Méthodes, deux vrai ou faux
  de Cours et trois problèmes : **14 neufs** (N1 à N14).
- **Sans erreur prévue** sur une case à écriture (variations retenues) : **20 modèles** (`SANS_ERREUR`), presque tous
  ceux du chapitre. À compléter dans le lot.
- `ec2ccb2b` (1re spé) écarté : `\textcolor` hors `$`, `question:specs` en code 1.
- `b107cbf1`, `c1e35c06` (simuler un échantillon) : déjà dans les Algorithmes du ch. 9.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-tspe-grands-nombres-composition.py`](questions/series-tspe-grands-nombres-composition.py)
(27 séries du bloc, 157 questions ; 1 Préparation, 8 questions ; compte du script). Page à cocher, une fiche par modèle
publié retenu, dans l'ordre des séries : https://claude.ai/artifact/Qc4EGMGWVAEwjijMQmgNR3 (capacité `db`).

| Partie                                | Groupe (rangement)                                                   | Types · questions                                         | À écrire  |
| ------------------------------------- | -------------------------------------------------------------------- | --------------------------------------------------------- | --------- |
| Sommes de variables aléatoires        | Somme et linéarité (espérance et variance d'une somme)               | Cours 4 · Méthodes 4 · Applications 9                     | N1, N2    |
| Sommes de variables aléatoires        | Variance d'une somme (espérance et variance d'une somme)             | Cours 4 · Applications 8 · Problèmes 3                    | N3, N4    |
| Sommes de variables aléatoires        | Espérance et variance de la loi binomiale (espérance et variance)    | Cours 2 · Applications 9 · Démonstrations 8 · Problèmes 3 | N5, N6    |
| Sommes de variables aléatoires        | Échantillons (échantillons)                                          | Cours 5 · Applications 4                                  | N7, N8    |
| Sommes de variables aléatoires        | Pour aller plus loin (espérance et variance d'une somme), hors bilan | Problèmes 5                                               | —         |
| Sommes de variables aléatoires        | Bilan (Probabilités)                                                 | 18                                                        | —         |
| Concentration, loi des grands nombres | Inégalité de Bienaymé-Tchebychev (Bienaymé-Tchebychev)               | Cours 5 · Applications 6                                  | N9, N10   |
| Concentration, loi des grands nombres | Probabilité d'un écart à np (Bienaymé-Tchebychev)                    | Algorithmes 6                                             | —         |
| Concentration, loi des grands nombres | Comparer avec Bienaymé-Tchebychev (Bienaymé-Tchebychev)              | Algorithmes 6                                             | —         |
| Concentration, loi des grands nombres | Inégalité de concentration (inégalité de concentration)              | Cours 1 · Méthodes 4 · Applications 5 · Problèmes 3       | N11 à N13 |
| Concentration, loi des grands nombres | Loi des grands nombres (loi des grands nombres)                      | Cours 4 · Algorithmes 6                                   | N14       |
| Concentration, loi des grands nombres | Marche aléatoire (épreuves indépendantes successives)                | Algorithmes 6                                             | —         |
| Concentration, loi des grands nombres | Pour aller plus loin (Sommes et concentration), hors bilan           | Problèmes 12                                              | —         |
| Concentration, loi des grands nombres | Bilan (Sommes et concentration)                                      | 7                                                         | —         |
| Préparation                           | Espérance, variance, écart type (rappels de 1re)                     | 8 questions de 1re spé                                    | —         |

Titres de groupe grepés dans `scripts/series/chapitres/T_SPE-*.json` : aucun déjà pris.

### Questions posées à David

1. Espérance et variance de la binomiale (laissées au ch. 9) ici, avec leurs deux démonstrations. Recommandation : oui.
2. `niveauxAcceptes: ["1_SPE", "T_COMP"]` (Préparation ; Bernoulli de Tle comp.). Recommandation : oui.
3. Erreurs prévues de 20 modèles publiés à compléter dans le lot. Recommandation : oui.
4. « Pour aller plus loin » de la partie 2 : 12 questions (un modèle par approfondissement du BO, 4 variations
   chacun). Recommandation : la garder entière.
5. Bilan 1 de notion « Probabilités » (nœud commun lu en base). Recommandation : oui.
6. Marche aléatoire (Algorithmes et approfondissement) dans la partie 2, comme au BO, ses modèles restant rangés sous
   « épreuves indépendantes successives ». Recommandation : oui.
