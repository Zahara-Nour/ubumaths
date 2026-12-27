# Les Péages — journal

## Reprendre ici

_Mis à jour le 2026-12-27 : récréation codée et relue, publication des 6 modèles attendue._

- **État** : récréation codée (PR 3, branche `feat/peages-recreation`) : deux campagnes, deux grilles du jour, un
  classement ; revues code et sécurité sans bloquant.
- **En attente de David** : jouer les 6 modèles dans `/dev/modeles`, dire ce qui ne va pas, puis les **publier avant** la
  mise en prod de la récréation (chaque grille compte comme une réponse à l'un d'eux) ; puis `deploy:prod`.
- **Prochaine action** : PR mergée, puis `db:migrate` (`20261227083736`, additive, accès tranché en Q21) ; après la mise
  en prod, versement et archivage du journal.
- **Pièges** : une commande donnée à David avec `--dir` porte le **chemin absolu du worktree**, sinon les ids s'écrivent
  dans le dépôt principal et bloquent le `git pull` de tous (arrivé ici) ; `test:verifs` : écrire
  `'verifs/<fichier>\.spec'`, pas `peages`.
- **Worktree** : `ubumaths-wt-peages` (retiré au merge).

Démarche : [nouveau-defi.md](../pratiques/nouveau-defi.md) · piste 2 de
[jeux-mathematiques-idees.md](jeux-mathematiques-idees.md).

## L'idée

Un nombre part d'une valeur donnée et traverse des guichets. Certains le **transforment** (« + 5 », « × (−2) »,
« au carré »), d'autres le **filtrent** (« passe si > 3 »). L'élève trouve le chemin qui donne la valeur demandée à la
sortie.

## Relevé (2026-12-26)

- **Patron le plus proche** : le labyrinthe de nombres (` ```labyrinthe `). Il donne déjà la grille HTML où l'élève
  touche des cases voisines, l'effacement de la dernière, la graine, le chemin écrit en réponse, le corrigé et le PDF.
- **Différence de fond** : dans le labyrinthe, une case est bonne ou mauvaise en soi. Ici, elle dépend du nombre qui
  arrive, donc du chemin : il faut un solveur.

### Salles à solution unique (essai jetable, non commité)

Guichets tirés au hasard, 400 à 1 500 salles par ligne, valeurs entre −200 et 200, un guichet pris au plus une fois. Part des
salles où au moins une valeur de sortie n'est atteinte que par un seul chemin, selon les opérations tirées :

| Forme de la salle                      | Chemins | Salles utilisables |
| -------------------------------------- | ------- | ------------------ |
| Quadrillage 3 × 3, d'un coin à l'autre | 12      | 71 à 84 %          |
| Quadrillage 4 × 3                      | 38      | 72 à 86 %          |
| Quadrillage 4 × 4                      | 184     | 72 à 87 %          |
| 3 rangées de 3, un guichet par rangée  | 27      | 90 à 95 %          |
| 4 rangées de 3                         | 81      | 89 à 93 %          |
| 4 guichets à mettre dans l'ordre       | 24      | 12 à 24 %          |
| 5 guichets à mettre dans l'ordre       | 120     | 8 à 14 %           |

Chercher toutes les solutions d'une salle prend moins de 0,1 ms en Python. Pas mesuré : si ces salles sont
**intéressantes** (détour utile, filtre qui sert, valeurs calculables de tête).

### Salles qui tiennent les règles de Q2 et Q3 (essai jetable, 2026-12-26)

Relatifs entiers, un quart de filtres, au plus 100 sur le bon chemin, 1 200 à 3 000 salles par ligne. « Détour » : le bon
chemin est plus long que le plus court.

| Salle | Une seule solution | et un filtre utile | et un détour |
| ----- | ------------------ | ------------------ | ------------ |
| 3 × 3 | 65 à 72 %          | 25 à 27 %          | 6 à 7 %      |
| 4 × 3 | 63 à 74 %          | 40 à 45 %          | 21 à 29 %    |
| 4 × 4 | 63 à 74 %          | 52 à 62 %          | 40 à 51 %    |

## Phase 0 de l'étape 1 (le bloc)

Questions à David, une par une :

- **Q1** : la forme de la salle ? → **Un quadrillage (David, 2026-12-26)** : entrée en haut à gauche, sortie en bas à
  droite, de case voisine en case voisine, chaque case une fois au plus.
- **Q2** : les nombres, les opérations et le niveau visé d'abord ? → **Relatifs entiers, + − × et carré (David,
  2026-12-26)**, dès la 4e ; la même salle sert en 2de par ses filtres. Aucune valeur au-delà de 100 (en distance à 0)
  sur le bon chemin. Fractions, racines et logarithmes : plus tard.
- **Q3** : les filtres du premier lot ? → **Comparaison, distance (`|x − 2| < 5`) et multiple (pair compris), au choix
  de l'auteur (David, 2026-12-26)**. Au moins un filtre sert vraiment : sans les filtres, un autre chemin donnerait
  aussi la bonne valeur.
- **Q4** : une seule solution, ou tout chemin juste accepté ? → **Une seule solution au tirage, et un juge qui refait
  le calcul (David, 2026-12-26)** : il suit le chemin de l'élève et dit où il casse (filtre qui bloque, avec la valeur ;
  valeur obtenue à la sortie).
- **Q5** : l'élève voit-il la valeur changer pendant qu'il avance ? → **Non, il calcule seul (David, 2026-12-26, après
  avoir reçu la maquette)**. Le corrigé montre la valeur case par case. À reposer pour la récréation.
- **Q6** : salle tirée par le bloc, ou écrite par l'auteur ? → **Tirée par le bloc (David, 2026-12-26)**, d'après les
  réglages de l'auteur ; chaque élève a la sienne. Pas d'éditeur de salles pour l'instant. Avant les modèles, regarder un
  échantillon de salles pour écarter les réglages qui donnent des énigmes plates.
- **Q7** : le nom du bloc ? → **` ```traverser `, « Grille à traverser » (David, 2026-12-26)**. Énoncé : « Trouve le
  chemin qui transforme 5 en 16. Pars de la case en haut à gauche, passe d'une case à sa voisine et sors par la case en
  bas à droite. Chaque case sert une fois au plus. » Les Péages : nom du jeu de récréation seulement.
- **Q8** : le découpage ? → proposé ci-dessous, avec les comportements.

## Comportements (validés par David le 2026-12-26)

**Nominal**

1. L'élève voit la grille, la valeur de départ et la valeur demandée. Il touche la première case, puis une case
   voisine, et ainsi de suite jusqu'à la sortie. Toucher la dernière case l'efface ; « Tout effacer ».
2. Pendant la recherche, ni valeur en cours, ni réaction d'un contrôle.
3. Juste si le chemin passe tous les contrôles et sort avec la valeur demandée. Le juge refait le calcul.
4. Le corrigé montre le bon chemin et la valeur après chaque case, à l'écran et au PDF.
5. L'auteur règle : la taille (de 2 × 2 à 4 × 4), les opérations (+, −, ×, carré), les contrôles (comparaison, distance,
   multiple, ou aucun), et s'il veut un détour obligatoire.
6. Chaque élève a sa grille ; elle reste la même s'il recharge la page.

**Limite**

7. Toute grille tirée a une seule solution. Avec des contrôles, au moins un sert vraiment.
8. Sur le bon chemin, aucune valeur au-delà de 100 en distance à 0 ; deux cases « au carré » au plus par grille.
9. Départ et valeur demandée toujours différents. Jamais « + 0 » ni « × 0 » ni « × 1 ».
10. Grille trop large pour un petit téléphone : refusée à l'écriture (largeur à mesurer, surtout avec « |x − 2| < 5 »).
11. Jamais tirée dans un jeu de classe ni dans la Descente.

**Erreur**

12. Contrôle non passé : « La case « passe si > 3 » bloque ton nombre : il vaut −1. »
13. Mauvaise sortie : « Tu sors avec 11, il fallait 6. »
14. Chemin qui n'arrive pas à la sortie : « Ton chemin n'arrive pas à la sortie. »
15. Réponse illisible ou chemin impossible (case sautée, case prise deux fois) : fausse, jamais une panne.
16. Réglages qui ne donnent aucune bonne grille : refusés à l'écriture, avec un message en français.

**Découpage**

- **PR 1** : le bloc (tirage, juge, écran, corrigé, PDF, catalogue, éditeur), et son retrait des jeux de classe.
- **PR 2** : les modèles, avec leur propre phase 0 (niveaux, points du programme, échantillon de grilles à regarder).
- **PR 3** : la récréation « Les Péages d'Empoche-les-Bains », avec sa propre phase 0.

## PR 1 : le bloc (2026-12-26)

- **Mesure des réglages** (1 212 réglages, 7 s) : réussite d'un tirage, au pire 1,1 % (3 x 3, + × carré, distance, détour),
  0,2 ms par grille gardée. Avec 3 000 essais, l'échec est négligeable. Refusés à l'écriture, car presque aucun
  tirage n'y convient : ni + ni − ; moins de 6 cases avec contrôle ou détour ; moins de 3 x 3 avec les deux.
- **Largeur** : 4 colonnes à 375 px, cases de 65 x 64 px, aucun débordement. Donc 4 x 4 permis partout (la limite prévue
  au point 10 des comportements n'a pas lieu d'être).
- **Vu à l'écran** : `/dev/carte-question?sorte=traverser` (modèle inventé, graine 51), fiche
  `/aide-ecriture/blocs/traverser`, PDF.
- **À regarder pour les modèles** : hors du bon chemin, un nombre peut dépasser 1 000 (deux carrés) ; un élève qui
  explore calcule alors de grands nombres. Écarter `carré` des premiers niveaux, ou borner aussi les autres chemins.
- **Revue (Opus)** : aucun bloquant ; juge et tirage comparés à une force brute sur 7 272 grilles, 0 désaccord. Corrigés :
  valeur sur « passe si » au PDF, chemin dit au lecteur d'écran, 2e grille figée, `labyrinthe-chemins.ts` étendu.
- **À montrer à David avec l'échantillon (PR 2)** : dans la moitié des grilles à contrôles, le bon chemin ne traverse
  aucun contrôle (celui-ci sert parce qu'il ferme un autre chemin). C'est la règle validée, mais pour « comparer des
  relatifs » il vaudrait peut-être mieux en exiger un sur le bon chemin.

## PR 2 : les modèles, phase 0 (ouverte le 2026-12-26)

**Relevé des points (prod, lecture seule)** : tous ont déjà des modèles publiés, ces grilles sont des défis en plus.

| Point | Libellé                                             | Modèles publiés (niveaux pris) |
| ----- | --------------------------------------------------- | ------------------------------ |
| 5-023 | Enchainer additions et soustractions de relatifs    | 4 (1, 4)                       |
| 4-003 | Calculer un enchainement d'opérations avec relatifs | 7 (1, 3, 4)                    |
| 4-060 | Appliquer un programme de calcul à un nombre donné  | 3 (1)                          |
| 2-246 | Inéquation du type \|x − a\| ⩽ r                    | 3 (1, 2)                       |
| 2-420 | Distance entre deux nombres réels                   | 3 (1, 2, 9)                    |

**Mesures** (1 000 graines par ligne). « Exploration » : plus grande distance à 0 rencontrée en essayant tous les
chemins, arrêtés au contrôle qui bloque. Dernière colonne : contrôle sur le bon chemin **et** exploration ⩽ 200.

| Grille                               | Contrôle sur le bon chemin | Exploration ⩽ 200 | Les deux |
| ------------------------------------ | -------------------------- | ----------------- | -------- |
| 3 × 3, + −                           | sans objet                 | 100 %             |          |
| 3 × 3, + − ×                         | sans objet                 | 80 %              |          |
| 4 × 3, + − ×                         | sans objet                 | 50 %              |          |
| 3 × 3, + − ×, comparaison            | 33 %                       | 96 %              | 32 %     |
| 4 × 3, + − ×, comparaison            | 52 %                       | 83 %              | 43 %     |
| 3 × 3, + − ×, distance               | 23 %                       | 98 %              | 22 %     |
| 4 × 3, + − × carré, distance         | 41 %                       | 30 %              | 15 %     |
| 4 × 4, + − × carré, distance, détour | 56 %                       | 9 %               | 7 %      |

Aucun modèle en prod ne contient ` ```traverser ` (compté le 2026-12-26) : le tirage peut changer avant la PR 2.

**Questions à David, une par une**

- **Q9** : le bon chemin doit-il passer par un contrôle au moins ? → **Oui (David, 2026-12-26)**, dans toute grille
  qui a des contrôles.
- **Q10** : borner aussi les nombres hors du bon chemin ? → **Oui, 200 sur tous les chemins (David, 2026-12-26)**.
  Mesuré avec Q9 et Q10 (20 000 essais par ligne) : tous les réglages du lot ci-dessous gardent au moins 2 % des
  essais, 1 ms par grille au plus ; 4 × 4 avec carrés compris (2,6 %). Le plus dur (3 × 3, + × carré, distance,
  détour) tombe à 0,45 %, soit 2 échecs sur un million en 3 000 essais : refaire la mesure de tous les réglages,
  puis refuser ou augmenter les essais.
- **Q11** : le lot. → **Ces 6 modèles (David, 2026-12-26)** ; « multiple » dans aucun, plus tard.

  | Modèle                  | Niveau | Point | Variations   | Cases                  | Niv. | Durée |
  | ----------------------- | ------ | ----- | ------------ | ---------------------- | ---- | ----- |
  | Relatifs, petite grille | 5e     | 5-023 | 3 × 3, 4 × 3 | + −                    | 5    | 3 min |
  | Relatifs, grande grille | 5e     | 5-023 | 4 × 3, 4 × 4 | + −, comparaisons      | 6    | 5 min |
  | Produits, petite grille | 4e     | 4-003 | 3 × 3, 4 × 3 | + − ×                  | 5    | 3 min |
  | Produits, grande grille | 4e     | 4-003 | 4 × 3, 4 × 4 | + − ×, comparaisons    | 6    | 5 min |
  | Distances, petite       | 2de    | 2-246 | 3 × 3, 4 × 3 | + − ×, distances       | 3    | 3 min |
  | Distances, grande       | 2de    | 2-246 | 4 × 3, 4 × 4 | + − × carré, distances | 4    | 5 min |

- **Q12** : les textes. → **Validés (David, 2026-12-26)**.
  - Énoncé (les 6) : « Trouve le chemin qui donne la valeur demandée à la sortie. Pars de la case en haut à gauche,
    passe d'une case à sa voisine et sors par la case en bas à droite. Chaque case sert une fois au plus. » ; avec
    contrôles, en plus : « Une case « passe si » ne change pas le nombre : elle le laisse passer ou le bloque. »
  - Coup de pouce sans contrôle : partir de la sortie (« quel nombre doit arriver dans la dernière case ? »).
  - Avec comparaisons : le même, plus calculer son nombre avant d'entrer dans une case « passe si ».
  - Avec distances : « |x − 2| < 5 » se lit « x est à moins de 5 de 2 », donc entre −3 et 7.
  - Corrigé : la méthode, un exemple fixe, puis la grille résolue, ajoutée par le bloc.

## PR 2 : écriture (2026-12-26)

- **Tirage** : Q9 et Q10 dans `essayerTraverser` ; « tous les chemins » = les chemins complets, jusqu'au contrôle qui
  bloque (une impasse n'est pas comptée). Tests rouges d'abord (7), puis verts.
- **Mesure des 1 212 réglages** : `carré` sans contrôle dès 12 cases ne convient presque jamais (moins de 0,1 %, zéro
  en 4 × 4) → refusé à l'écriture (36 réglages). Les 1 176 autres : au pire 0,27 % (4 × 4, + × carré, comparaison) ;
  essais portés de 3 000 à 10 000 (50 ms au plus pour ce réglage).
- **Modèles** : `docs/wip/questions/lot-traverser.py` ; simulation de `create-questions` : 6 verts, 36 specs.
- **Vu à l'écran** (iPhone SE, banc de la carte, trois modèles posés provisoirement) : 4 × 3 en saisie, corrigés juste,
  faux et vide, textes de correction. Pas vus : les coups de pouce et les grilles 4 × 4 de ces modèles.
- Cas `traverser` du banc recalé sur la nouvelle grille ; il reste « inventé » jusqu'à la publication d'un vrai modèle.

## Revue de la PR 2 (Opus, 2026-12-26) : aucun bloquant

- **Q13 → oui (David, 2026-12-26 : « je suis tes reco »)** : coup de pouce et corrigé des distances n'expliquent que `|x − 2|`, alors que 63 à 86 % des
  grilles de 2de ont une case comme `|x + 3| < 5`. Reco : ajouter « `|x + 3| < 5` : x + 3 = x − (−3), donc x est à
  moins de 5 de −3 : strictement entre −8 et 2 ». Textes validés en Q12, donc à David de trancher.
- **Q14 → oui (David, 2026-12-26)** : la limite de 200 ne compte pas les impasses (tracés qui ne peuvent plus atteindre la sortie).
  En comptant tout, elle est dépassée dans 63 grilles sur 300 (4 × 3) et 118 (4 × 4) du modèle 06, jusqu'à
  57 millions ; modèle 04 : 9 et 21. David avait dit oui à « tous les chemins ». Reco : borner aussi les impasses, si
  la mesure de tous les réglages le permet.
- **Corrigé** : « strictement entre −3 et 7 » (coup de pouce, 3e exemple du catalogue) ; dire l'exception des
  impasses dans le catalogue, `ubumark.md` et la JSDoc de `tirerTraverser` si elle reste ; pire réglage mal nommé : sur
  300 000 tirages, 0,29 % pour 4 × 4, + × carré, comparaison et multiple, détour.
- **Appliqué (2026-12-26)** : `explorationTenue` borne à 200 tout ce que l'élève peut parcourir, impasses comprises.
  Remesuré sur les 1 176 réglages : au pire 0,12 % des tirages conviennent (4 × 4, + × carré, comparaison, détour ;
  200 000 tirages) → 20 000 essais au lieu de 10 000 (environ 70 ms au pire). 0 grille au-delà de 200 sur les 1 800 tirées
  des modèles 03, 04 et 06. Coup de pouce et corrigé des distances expliquent `|x + 3| < 5`. Les 6 modèles vus en
  375 px (grande grille de chacun, coup de pouce ouvert, corrigé) : rien ne déborde, 0 erreur console.

## PR 3 : la récréation, phase 0 (ouverte le 2026-12-27)

Déjà acquis : chaque grille vérifiée compte comme une réponse (ADR 0060), donc les 6 modèles doivent être publiés avant
l'ouverture du jeu ; `traverser` est déjà dans `CHALLENGE_KINDS`.

**Questions à David, une par une**

- **Q15** : une seule campagne, ou deux ? → **Deux (David, 2026-12-27)**, de 9 à 12 grilles, ouvertes toutes les deux
  dès le départ : « Les Péages » (relatifs, 5e et 4e) et « Les Écluses de Turingrad » (distances, 2de). Jeu, juge et
  gidouille du jour communs.
- **Q16** : l'élève voit-il son nombre changer pendant qu'il avance ? → **Non, sauf dans les deux premières grilles de
  chaque campagne (David, 2026-12-27)** ; ces grilles d'apprentissage ne comptent pas comme des réponses.
- **Q17** : la grille du jour, une pour tous ou une par campagne ? → **Deux, « Péage du jour » et « Écluse du jour »,
  un seul classement de l'école (David, 2026-12-27)** : réussir l'une ou l'autre compte pour 1 ce jour-là, faire les
  deux ne rapporte pas plus.
- **Q18** : jouable sans compte ? → **Oui (David, 2026-12-27)** ; avancement dans le navigateur, gidouilles, classement
  et réponses comptées réservés à l'élève connecté.
- **À valider avec les comportements** : écrire le niveau à côté du nom, « Péage du jour (collège) » et « Écluse du jour
  (lycée) » (David a demandé la différence entre les deux).
- **Q19** : les gains ? → **Validés (David, 2026-12-27)** : 1 gidouille à la première grille réussie du jour, toutes
  campagnes confondues ; bonus de la semaine = valeur de la meilleure grille. Valeurs : 5e petite 1, grande 2 ; 4e
  petite 3, grande 4 ; 2de petite 4, grande 6 ; Péage et Écluse du jour 4 ; grilles d'apprentissage : rien.
- **Q20** : les grilles de chaque campagne ? → **Validées (David, 2026-12-27)**. Réussir une grille ouvre la suivante ;
  les mêmes pour tous, à regarder une par une pour écarter les plates. Après la dernière, une **grille libre** du
  niveau le plus dur de la campagne (valeur 4 aux Péages, 6 aux Écluses).

  | Campagne | Grilles | Contenu                                    | Taille            |
  | -------- | ------- | ------------------------------------------ | ----------------- |
  | Péages   | 1 et 2  | apprentissage, + −, nombre affiché         | 3 × 3             |
  | Péages   | 3       | + −                                        | 4 × 3             |
  | Péages   | 4 à 6   | + −, comparaisons                          | 4 × 3, puis 4 × 4 |
  | Péages   | 7 à 9   | + − ×                                      | 3 × 3, puis 4 × 3 |
  | Péages   | 10 à 12 | + − ×, comparaisons                        | 4 × 3, puis 4 × 4 |
  | Écluses  | 1 et 2  | apprentissage, + − ×, distances, nombre vu | 3 × 3             |
  | Écluses  | 3 à 5   | + − ×, distances                           | 3 × 3, puis 4 × 3 |
  | Écluses  | 6 à 9   | + − × carré, distances                     | 4 × 3, puis 4 × 4 |

- **Q21** : la question d'accès ? → **Validée (David, 2026-12-27)**, comme les Épures. Un élève : les jours où il a
  réussi, et le classement du mois de son école (rang, prénom, nombre). Prof et autres comptes rattachés à l'école : ce
  classement seulement. Autre école, visiteur : rien. Table écrite par le serveur seul (élève, date), sans dire Péage ou
  Écluse ; dans l'export RGPD, effacée avec le compte.

### Comportements de la récréation (validés par David le 2026-12-27, ligne du Compendium comprise)

**Nominal**

1. Carte « Les Péages d'Empoche-les-Bains » dans « Jeux », page publique `/games/peages`. Quatre entrées : les deux
   campagnes, « Péage du jour (collège) », « Écluse du jour (lycée) ».
2. Le geste, la grille et le juge sont ceux du bloc. L'énoncé n'est pas déguisé ; le décor reste autour.
3. Grilles d'apprentissage (1 et 2 de chaque campagne) : le nombre s'affiche à chaque case, un contrôle bloque aussitôt.
   Elles ouvrent la suite, mais ne comptent ni comme réponse ni pour les gidouilles.
4. Ailleurs, le nombre reste caché ; « Vérifier » dit où le chemin casse. On corrige et on revérifie sans limite.
5. Grille réussie : la suivante s'ouvre ; la grille libre s'ouvre après la dernière.
6. Élève connecté : chaque grille vérifiée, juste ou fausse, compte comme une réponse au modèle de même sorte et de même
   taille.
7. Grilles du jour, les mêmes pour tous, tirées de la date (Paris) : Péage 4 × 3, + − × et comparaisons ; Écluse 4 × 3,
   - − × carré et distances. Réussir l'une, l'autre ou les deux compte pour 1 au classement.
8. Gains de Q19 ; le serveur retire la grille et refait le calcul avant de verser.

**Limite**

9. Sans compte, prof ou parent : tout se joue, rien n'est enregistré ni gagné ; le visiteur est invité à se connecter.
10. Élève sans consentement parental : pareil, avec le message habituel. Sans école : la réponse compte, pas de gidouille.
11. Grille déjà réussie : rejouable, sans seconde gidouille le même jour. Même chemin revérifié : une seule réponse.
12. Autre appareil ou navigateur effacé : on repart du début.
13. Grille du jour commencée hier, vérifiée après minuit : elle compte comme réponse, ni gain ni classement, et la grille
    d'aujourd'hui est proposée.
14. Pas de corrigé dans le jeu.

**Erreur**

15. Chemin faux : le message du bloc, rien d'effacé.
16. Envoi forgé (grille inconnue, chemin impossible) : 400, rien d'enregistré ni versé.
17. Serveur en panne : la grille reste réussie à l'écran, « Gidouille non enregistrée, réessaie plus tard ».

**Compendium** (🟡, à la fiche de Mère Ubu, après les Comptes) : « **Les Péages d'Empoche-les-Bains** : jeu de l'Arène des
Polonais. Mère Ubu fait payer chaque passage à ses guichets : l'élève trouve le chemin qui mène son nombre à la valeur
demandée. Au lycée, le jeu passe aux Écluses de Turingrad, qui ne s'ouvrent qu'aux nombres assez proches. »

### Écriture (2026-12-27)

- Graines des 21 grilles choisies en lisant 100 tirages par place ; « Vérifier » ne s'active qu'à la sortie.
- Intégration rouge sans la migration (table et type absents), verte avec ; vu à l'écran (téléphone) : les 21 grilles,
  un visiteur, un élève et le classement (`e2e/verifs/peages-recreation.spec.ts`).
- **Revues** (code, sécurité) : aucun bloquant. Corrigés : focus après une réussite, même chemin faux compté deux fois,
  renvoi après minuit, classement lu sans consentement parental, tests d'accès du prof et du visiteur.
- **Accepté, comme les Comptes** : la solution se calcule depuis le code de la page (gain plafonné) ; une réponse fausse
  perdue par une coupure n'est pas renvoyée ; un envoi rejoué à la main compte, 20 par minute au plus.
