# Chantier `idees-2de-information-chiffree`

## Reprendre ici

_Mis à jour le 2026-11-29, après `db:migrate` (#3375), PR de la série de relecture ouverte._

- **État** : 3 migrations poussées par un seul `db:migrate` sur go de David (dont `20261129104855` d'`idees-2de-probabilites`, session prévenue). Vérifié en prod : F1 `60fbf773` brouillon, niveau 13, nœud « variations en pourcentage », tag 2-367 ; 11f91d46 (4 variations, `reducedFractions: strict`), 36abc642 (4), 5b3bef9f (5) ; points 2-497 à 2-500 présents.
- **Prochaine action** : PR de la série mergée → David lance `pnpm tsx scripts/series/creer-serie.ts --fichier scripts/series/2-relecture-idees-2de-information-chiffree-publies.json --publier` → commiter l'id ; relecture de David dans `/dev/modeles` (F1 par `?noeud=` « variations en pourcentage », les 3 publiés par la série) ; lire les verdicts « À revoir », corriger, `publier-lot.ts --dir …-neufs` en simulation.
- **En attente de David** : la commande `creer-serie --publier` ci-dessus (après merge), puis la relecture.
- **Pièges en cours** : `e` et `i` réservés (variables `h`, `ix`, `jx`).
- **Worktree / branche** : `ubumaths-wt-idees-2de-information-chiffree-serie` · `feat/idees-2de-information-chiffree-serie`.

## Historique

### 2026-11-29 — en prod

- `migration list --linked` : 3 en attente (`20261129104855` d'`idees-2de-probabilites` + les 2 du
  lot), les deux sessions s'attendaient. David : « je te suis » → un seul `db:migrate`, vérifié en
  prod (voir « Reprendre ici »), session `idees-2de-probabilites` prévenue.
- Série de relecture `scripts/series/2-relecture-idees-2de-information-chiffree-publies.json`
  (3 modèles, 3 min), simulation verte.

### 2026-11-29 — brouillon en prod, migrations

- David a créé F1 en brouillon : `60fbf773`. Niveau 13 relevé libre en prod sur « variations en
  pourcentage » (dernier publié : 12, `de146ac1`).
- Migrations générées par `migration-rangement.ts` (neufs + publiés : seul F1 est rangé, les 3
  publiés sont déjà rangés) et `migration-contenu.ts` (`-publies`). Tests d'intégration verts
  (683) ; rouges sans les migrations (corps vidé, rollback gardé : 9 échecs).

### 2026-11-29 — prise de la rubrique, relevé, phase 0

- Rubrique `2I` réservée (9198ca5) sous le nom du tableau, « Algorithmique et programmation ».
  Leur titre est en fait « Informations chiffrées » : proportions (`2I1`), évolutions (`2I2`).
  Sujet renommé `idees-2de-information-chiffree` (worktree et branche déplacés avant tout commit).
- Relevé : 10 exercices, 5 couverts, 1 manque réel, 4 variations, 1 idée pour un autre chantier.
- Brouillon voisin : 23751c95 « Écrire une proportion sous une autre forme » appartient au chantier
  `automatismes-1spe` (en cours) : on n'y touche pas.
- Question d'accès : **personne ne gagne d'accès** ; les migrations rangent un modèle et ajoutent
  des variations à des modèles publiés.

## Phase 0 — fiches

### F1 — Taux d'évolution entre deux valeurs · recommandation : **modèle neuf**

- **Chez eux** : 2I20-2, cas « évolution » : un prix, un effectif, une population passe de V1 à V2 ;
  on donne le taux d'évolution en pourcentage.
- **Chez nous** : aucun modèle, à aucun niveau, ne demande le taux d'après deux valeurs. Nos modèles
  de 2-367 partent du coefficient multiplicateur. Modèle neuf « Calculer un taux d'évolution entre
  deux valeurs », point **2-367**, niveau 2de.
- Variations :
  1. hausse, prix de 20 à 400 €, taux exact de 5 à 60 % (pas de 5) ;
  2. baisse, effectif d'un lycée de 400 à 1 200 élèves, taux exact de −2 à −20 % ;
  3. population de 11 000 à 99 000 habitants, taux arrondi à 0,1 % ;
  4. hausse de plus de 100 % (40 → 100 : +150 %).
- Réponse : un pourcentage avec son signe (Q1). Erreurs prévues : division par V2 au lieu de V1,
  variation absolue donnée pour le taux, signe oublié pour une baisse ; v4 : 250 (coefficient × 100).
- Coup de pouce : « Calcule (V2 − V1) ÷ V1, puis écris le résultat en pourcentage. »

### F2 — Second taux d'une évolution en deux temps · recommandation : **1 variation à 36abc642**

- **Chez eux** : 2I21-1, cas 4 à 6 : le premier taux et le taux global sont donnés, on cherche le
  second taux.
- **Chez nous** : 36abc642 « Composer deux évolutions successives » calcule le global ; 2dec310f v1
  retrouve le second **coefficient**, pas le taux. Variation v4 à la fin de 36abc642 (point 2-378,
  inchangé) : hausse de a % (10, 20, 25, 50), puis une seconde évolution ; au total +g % ou −g %.
  Valeurs choisies pour que le second taux soit exact (multiple de 5, de −50 à +50).
- Réponse : le second taux, signé. Erreurs prévues : g − a (taux soustraits), g ÷ a, le
  coefficient CM2 donné pour le taux.

### F3 — Pourcentage de pourcentage en fractions · recommandation : **2 variations à 11f91d46**

- **Chez eux** : 2I12-2 (clone d'un exercice de 1re techno), option « fractions » : p1 = 2/5,
  p2 = 3/4, la proportion cherchée en fraction irréductible ; et le cas inverse (p2 = P ÷ p1).
- **Chez nous** : 11f91d46 ne travaille qu'en pourcentages. v2 : produit de deux fractions
  (1/2, 1/3, 1/4, 2/5, 3/4, 3/10 ; puis 1/3, 2/3, 1/5, 3/5…), fraction irréductible imposée ;
  v3 : retrouver p2 d'après P et p1. Point 2-364, inchangé.
- Erreurs prévues : somme des fractions, produit non simplifié (message « simplifie »),
  a × c / (b + d).

### F4 — Proportions : arrondi et reste · recommandation : **2 variations à 5b3bef9f**

- **Chez eux** : 2I11-5 (pourcentage d'une sous-population arrondi à l'unité) et 2I11-8 (trois
  catégories, la 1re par son effectif, la 2e par une fraction : pourcentage de la 3e).
- **Chez nous** : 5b3bef9f n'a que des valeurs exactes et une seule écriture par énoncé. v3 :
  pourcentage arrondi à l'unité (N de 400 à 3 000) ; v4 : proportion du reste (catégorie 1 par son
  effectif, catégorie 2 par 1/2, 3/5, 3/4 ou 4/5, réponse en %). Point 2-375, inchangé.
- Erreurs prévues : v3 : troncature, 0,27 au lieu de 27 %, N ÷ n ; v4 : 100 − p1 (catégorie 2
  oubliée), effectif donné à la place du pourcentage, 100 − p2.

### R — Ce que je ne reprends pas

- 2I11-1, 2I11-2, 2I20-1, 2I21-2 : couverts (relevé).
- 2I20-2, valeur finale et initiale dans d'autres contextes (population, abonnement) : même calcul
  que c4372fd8 et 1c443c35.
- 2I10-1 : au-delà de 100 %, ce n'est plus une proportion. Les proportions de moins de 1 %
  (0,0035 = 0,35 %) iraient dans 23751c95, brouillon du chantier `automatismes-1spe` (Q2).

### Questions à David

Page à cocher : https://claude.ai/artifact/K8Ch5Gy9kTAeWwuxGQAuZf (collection `verdicts`, une entrée par fiche F1 à F4, R, Q1, Q2).

- **Q1** : taux d'évolution avec son signe (−12 %) dans F1 et F2 ? Recommandation : oui, c'est la
  définition du BO, (V2 − V1) ÷ V1. Une baisse donnée sans signe (12) est une erreur prévue, avec son
  message.
- **Q2** : noter l'idée des proportions de moins de 1 % pour le chantier `automatismes-1spe`
  (« Idées en attente ») ? Recommandation : oui.

## Lot (2026-11-29, phase 0 validée par David : « je valide », toutes les fiches oui)

- F1 : modèle neuf, niveau 13 du nœud « variations en pourcentage » (après « Variation absolue
  d'une grandeur », niveau 12), point 2-367, option `signs: off` (`+15` accepté). Erreurs prévues :
  variation absolue, arrivée en % du départ (115), taux décimal (0,15) ; v2 : signe oublié ;
  v3 : division par l'arrivée (comparée à l'arrondi au dixième), signe oublié ; v4 : 250, 2,5.
  « Division par l'arrivée » n'est une erreur prévue qu'en v3 : ailleurs, sa valeur ne tombe pas juste.
- F2 : v4 de 36abc642. Erreurs prévues : taux soustraits, coefficient 0,9, signe oublié (la
  division g ÷ a de la fiche est remplacée par le signe oublié, erreur plus réelle).
- F3 : v3 et v4 de 11f91d46, `requiredForm: fraction` + `reducedFractions: strict` (6/20 :
  `bad_form`, 0,3 : `bad_form`). Erreurs prévues : somme, division, dénominateurs additionnés ;
  v4 : proportions multipliées, division inversée, différence.
- F4 : v4 et v5 de 5b3bef9f. v4 : l'erreur « 0,27 » ne se déclenche pas dans une case arrondie à
  l'unité ; remplacée par « pourcentage des 20 ans ou plus » (100 − p). v5 : techniciens oubliés,
  cadres oubliés, effectif au lieu du pourcentage.
