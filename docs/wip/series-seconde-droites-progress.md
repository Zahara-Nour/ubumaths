# Chantier `series-seconde-droites` — séries « Je vérifie que j'ai compris », Équations de droites (2de)

## Reprendre ici

_Mis à jour le 2026-12-15, séries écrites en prod par David, PR du fichier ouverte._

- **État** : 22 séries en prod (124 q.), rattachées au modèle de chapitre, Préparation dans sa section, aucune
  publication (aucun chapitre lié) ; ids commités dans `scripts/series/chapitres/2-droites.json` · **Prochaine
  action** : merger la PR du fichier, puis finir (§ 6 du skill `series-chapitre` : journal d'année, versement,
  archivage) · **En attente de David** : rien · **Pièges en cours** : modèle de chapitre en `draft`, lié à aucune
  classe · **Worktree / branche** : `../ubumaths-wt-series-seconde-droites-fichier`, `feat/series-seconde-droites-fichier`.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Décrire une droite par un calcul : les équations de droites »**,
  `468e3166-e709-4c7e-b4bb-65d96d25670f`, grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée.
- 21 points reliés (ADR 0055), toute la rubrique « Droites du plan » :
  - « vecteur directeur » (sous Géométrie repérée) : 2-311 (connaissance), 2-315, 442, 443, 444 ;
  - « équations de droites » (sous Géométrie repérée) : 2-312, 439 (connaissances), 2-314, 440, 441, 316, 445,
    **démonstration** 2-320, **algorithme** 2-322 ;
  - « coefficient directeur et ordonnée à l'origine » (sous Fonctions affines) : 2-313 ;
  - « colinéarité » (sous Vecteurs) : 2-317, **algorithme** 2-321 ;
  - « intersection de deux droites » (sous Géométrie repérée) : 2-318, 319 ;
  - « Géométrie repérée » : **approfondissements** 2-323 (points équidistants), 2-324 (inégalités sur les coordonnées).
- Nœuds communs lus en base : « vecteur directeur » + « équations de droites » → Géométrie repérée ; « colinéarité » +
  « intersection de deux droites » → Géométrie.

## Inventaire (prod, publiés, 2026-12-15)

~90 modèles lus (sous-arbre de Géométrie repérée, colinéarité, coefficient directeur, titres « droite », « pente »,
« aligné », tous niveaux), 36 exportés et lus variation par variation (scratchpad). **Aucun Cours ni aucune Méthode**
de droites en 2de (ceux du nœud « coefficient directeur » parlent de fonctions affines, ch. 8 ; ceux de 1re spé, de
vecteur normal). **Aucun problème** de droite en contexte. Les Applications couvrent toutes les capacités du BO,
la démonstration (c6a96fbf), les deux algorithmes (9a05a09f, 6564c2bf) et les deux approfondissements (64f54fc1,
8009fb19).

Écartés : 7d6cf480 v4, 6e074f0e v4, 8725107f (fonction affine par deux images, ch. 8) ; ae0ad163, 09f0c9ec, ddb2bf4e et
les Cours de fonctions affines (ch. 8) ; 2a98fb0b (position relative par une inéquation, ch. 7) ; 84227334, 930711ec,
f53ad892 v0 (ch. 6) ; dc5d7cb6 (1re seulement) ; 8df7498a (3e, fonctions affines en contexte).

Publiés retenus **sans erreur prévue** sur une case d'écriture (`question:specs`, variations depuis 0) : `2540ca82`
(v0, v1), `49df6491` (v0, v1), `6564c2bf` (v0), `6e074f0e` (v0 à v2), `7a3b209d` (v1), `7d6cf480` (v1), `7f308eb4`
(v2, v3), `8009fb19` (v0, v1), `9a05a09f` (v0), `c23f5a94` (v2), `c6a96fbf` (v0, v2), `e6552232` (v0, v1), `f381c646`
(v0, v1) : **13 à compléter**.

Alertes de la page à cocher : `c6a96fbf` (ranger) et `f381c646` v2 (associer) ne sont pas dessinés par la page : à voir
dans l'aperçu.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-15)

Données : [`questions/series-seconde-droites-composition.py`](questions/series-seconde-droites-composition.py)
(21 séries + 1 de Préparation, 118 + 6 questions comptées par script). Page à cocher, une fiche par série :
https://claude.ai/artifact/W7TaQa2pMA4ZZjrLYwnswE

| Partie               | Groupe                                 | Notion                       | Types                                             |
| -------------------- | -------------------------------------- | ---------------------------- | ------------------------------------------------- |
| Équations de droites | Vecteur directeur et pente             | vecteur directeur            | Cours · Méthodes · Applications                   |
| Équations de droites | Équation réduite, équation cartésienne | équations de droites         | Cours · Méthodes · Applications · Démonstrations  |
| Équations de droites | Déterminer une équation de droite      | équations de droites         | Méthodes · Applications · Problèmes · Algorithmes |
| Équations de droites | —                                      | Géométrie repérée            | Bilan (22)                                        |
| Positions relatives  | Points alignés                         | colinéarité                  | Méthodes · Applications · Algorithmes             |
| Positions relatives  | Droites parallèles ou sécantes         | intersection de deux droites | Cours · Méthodes · Applications · Problèmes       |
| Positions relatives  | —                                      | Géométrie                    | Bilan (11)                                        |
| Positions relatives  | Pour aller plus loin                   | Géométrie repérée            | Problèmes (hors bilan)                            |

**14 modèles à écrire** : 3 cartes (vecteur directeur et pente ; équations d'une droite ; deux droites), 3 vrai/faux,
6 Méthodes (trouver la pente ou un vecteur directeur ; que faire avec une équation ; quelle démarche pour une
équation ; étapes à ranger ; trois points alignés ; parallèles, sécantes, intersection), P1 (une droite dans une
situation), P2 (intersection en contexte). Pas de Cours de points alignés : le critère est au ch. 6. Préparation :
« Lire une droite (3e) » (6 questions).

### Questions posées à David

1. Préparation « Lire une droite (3e) » (d4886570, 5f352295, bd86ee42, 51a8db37), `niveauxPreparation: ["3"]` ?
   Recommandation : oui.

**Réponse de David (2026-12-15)** : « oui » à la composition et à la Préparation « Lire une droite (3e) »,
`niveauxPreparation: ["3"]`. Pas de `niveauxAcceptes` (tous les modèles des séries ont le niveau `2`).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-15)

Tous `grades: ['2']`, un point chacun, **sur le nœud du modèle** (`node_id` des points lu en prod). Titres vérifiés
absents de la prod le 2026-12-15 (voisins : « Cours : vecteur normal ou vecteur directeur ? » de 1re spé, Cours de
fonctions affines de 3e). Consignes et énoncés selon [enonces-redaction.md](../pratiques/enonces-redaction.md) : phrase à
trou plutôt que question, consigne courte de la liste fermée en `exerciseInstruction`. Cartes, vrai/faux, choix simples
et étapes à ranger : pas d'erreur prévue (cases écrites par l'auteur, outil n° 124), le piège de chaque option dans la
correction. P1 et P2 : trois erreurs prévues par case d'écriture, parcourues sur les tirages. Contenu : celui de la
composition validée.

| N   | Série                                      | Titre proposé                                             | Forme                | Point | Nœud                         |
| --- | ------------------------------------------ | --------------------------------------------------------- | -------------------- | ----- | ---------------------------- |
| C1  | Vecteur directeur et pente · Cours         | Cours : vecteur directeur et pente d'une droite           | carte                | 2-311 | vecteur directeur            |
| C2  | Vecteur directeur et pente · Cours         | Cours : vecteur directeur et pente, vrai ou faux          | vrai/faux, 5 var.    | 2-311 | vecteur directeur            |
| M1  | Vecteur directeur et pente · Méthodes      | Méthode : trouver la pente ou un vecteur directeur        | choix simple, 5 var. | 2-442 | vecteur directeur            |
| C3  | Équation réduite… · Cours                  | Cours : équations d'une droite                            | carte                | 2-312 | équations de droites         |
| C4  | Équation réduite… · Cours                  | Cours : équations d'une droite, vrai ou faux              | vrai/faux, 5 var.    | 2-439 | équations de droites         |
| M2  | Équation réduite… · Méthodes               | Méthode : que faire avec une équation de droite ?         | choix simple, 5 var. | 2-316 | équations de droites         |
| M3  | Déterminer une équation… · Méthodes        | Méthode : quelle démarche pour une équation de droite ?   | choix simple, 5 var. | 2-314 | équations de droites         |
| M4  | Déterminer une équation… · Méthodes        | Méthode : équation de droite par deux points, les étapes  | ranger, 2 var.       | 2-314 | équations de droites         |
| P1  | Déterminer une équation… · Problèmes       | Problème : une droite dans une situation                  | saisie, 3 var.       | 2-314 | équations de droites         |
| M5  | Points alignés · Méthodes                  | Méthode : trois points alignés, comment le savoir ?       | choix simple, 5 var. | 2-317 | colinéarité                  |
| C5  | Droites parallèles ou sécantes · Cours     | Cours : positions relatives de deux droites               | carte                | 2-318 | intersection de deux droites |
| C6  | Droites parallèles ou sécantes · Cours     | Cours : positions relatives de deux droites, vrai ou faux | vrai/faux, 5 var.    | 2-318 | intersection de deux droites |
| M6  | Droites parallèles ou sécantes · Méthodes  | Méthode : parallèles, sécantes, point d'intersection      | choix simple, 5 var. | 2-319 | intersection de deux droites |
| P2  | Droites parallèles ou sécantes · Problèmes | Problème : quand deux droites se croisent                 | saisie, 3 var.       | 2-319 | intersection de deux droites |

**Erreurs prévues de 13 modèles publiés** (`export-question-templates.ts`, puis `update-published-questions.ts
--publier` lancé par David), confirmées par `question:specs` le 2026-12-15 (variations depuis 0). Trois par case
d'écriture, parcourues sur les tirages ; un avertissement gardé seulement avec sa raison écrite ici. Pistes :

| Modèle   | Variations   | Pistes d'erreurs                                                                                   |
| -------- | ------------ | -------------------------------------------------------------------------------------------------- |
| 2540ca82 | v0, v1       | coordonnées échangées (m ; 1) ; signe (1 ; −m) ; coordonnées d'un point de la droite               |
| 49df6491 | v0, v1       | v0 : p pris pour la pente ; −m ; 1/m · v1 : a/b ; −b/a ; a                                         |
| 6564c2bf | v0           | déterminant des points (sans soustraire x_A, y_A) ; opposé (ordre inversé) ; produit des écarts    |
| 6e074f0e | v0 à v2      | pente Δx/Δy ; p = y_A ; signe de p · v2 (x = c) : y = c ; x = y_A ; y = x_A                        |
| 7a3b209d | v1           | p oublié (y = k x_C) ; x_C recopié ; signe de p                                                    |
| 7d6cf480 | v1           | Δx/Δy ; signe ; différences dans des ordres différents                                             |
| 7f308eb4 | v2, v3       | v2 : sans diviser par b ; signe de p ; m = a/b · v3 : y = y_A ; x = y_A ; y = x_A                  |
| 8009fb19 | v0, v1       | v0 : k − 1 ; 2k ; abscisse d'un autre point · v1 : bornes échangées ; largeur a₂ − a₁ ; b ↔ a₂     |
| 9a05a09f | v0 (2 cases) | m : Δx/Δy ; signe · p : y_A ; y_A + m x_A                                                          |
| c23f5a94 | v2           | m = a ; signe opposé ; rapport renversé (b β / a)                                                  |
| c6a96fbf | v0, v2       | v0 : y + y_A ; y_A − y ; x − x_A · v2 : signe de c ; un seul terme ; α y_A + β x_A (démonstration) |
| e6552232 | v0, v1       | p = y_A ; p = y_A + m x_A ; x et y échangés                                                        |
| f381c646 | v0, v1       | 1/m (horizontal sur vertical) ; −m (droite qui descend) ; p                                        |

Lot neuf dans `scripts/questions/2-series-droites/`, erreurs des publiés dans `scripts/questions/2-series-droites-publies/`
(générateurs Python sous `docs/wip/questions/`), dans le worktree `ubumaths-wt-series-seconde-droites`. Puis :
simulation, essai en base locale, brouillons créés en prod par David, migration de rangement, relecture dans
`/dev/modeles`, publication par David.

## Journal

- 2026-12-15 : chapitre retrouvé, 21 points relevés, 36 modèles lus ; découpage et composition publiés sur une seule
  page.
- 2026-12-15 : composition et Préparation validées par David (« oui ») ; phase 0 du lot proposée (14 neufs, 13 publiés
  à compléter).
- 2026-12-15 : phase 0 validée par David (« oui ») ; worktree `../ubumaths-wt-series-seconde-droites` (branche
  `feat/series-seconde-droites`). **14 neufs** (`docs/wip/questions/series-seconde-droites.py` →
  `scripts/questions/2-series-droites/`) : specs vertes, aucun avertissement ; erreurs de P1, P2 parcourues sur tous les
  tirages (aucune ne vaut la réponse ; deux conditions ajoutées contre des erreurs en doublon) ; P2 v2 (carrefour) :
  deux erreurs sur l'abscisse seulement. Simulation prod : 14 à créer, 0 refus. Essai local (copie) : 14 brouillons ;
  aperçus admin de P1, P2, M4 sur petit téléphone, 0 erreur de console. **13 publiés** (agent `pedagogy-expert`,
  `docs/wip/questions/series-seconde-droites-publies.py` → `scripts/questions/2-series-droites-publies/`, lot
  `series-2de-droites`) : 96 erreurs prévues sur 25 cases, 110 specs, toutes vertes, aucun avertissement ; 440 000
  tirages par le vrai juge, aucune erreur jugée juste ; seuls `expectedErrors` et des specs changent ; simulation : 13
  cibles, aucun refus. Écarts aux pistes : `6e074f0e` v2 (y = c = y = x_A, remplacé), `7d6cf480` v1 (−Δx/Δy) ; erreurs
  qui reprennent une erreur précédente sur une part des tirages (doublon inerte, jamais la réponse) : `2540ca82` v0
  (6 %), `6564c2bf` (7 %), `8009fb19` v1 (7 à 17 %), `9a05a09f` (4 à 8 %), `f381c646` v0 (11 %), quand m = ±1 ou de
  petites valeurs rendent les erreurs égales. Hors lot, non touché : erreurs déjà publiées en doublon entre elles dans
  `7d6cf480` v0, `7f308eb4` v1, `e6552232` v2, v3.
- 2026-12-15 : #4137 mergée. Worktree de rangement `ubumaths-wt-series-seconde-droites-rangement`. Écritures en prod
  par David : `create-questions --publier` (14 brouillons créés, ids commités) ; `update-published-questions --lot
series-2de-droites --publier` (13/13 modifiés, relus conformes). Migration
  `20261215125439_questions_2de_series_droites_rangement_tags.sql` (outil) : test d'intégration vert avec, 4 échecs
  sans. `security-auditor` : aucun finding bloquant
  (non bloquant : état prod non relu, MCP en panne ; les gardes arrêtent la migration si un modèle est déjà rangé ou
  tagué, et `create-questions` force le statut `draft`). Question d'accès : aucune policy ne change, personne ne gagne
  ni ne perd de lecture ; les brouillons restent invisibles aux élèves.
- 2026-12-15 : #4141 mergée (migration de rangement). Prod injoignable (maintenance Supabase jusqu'à 15 h GMT) :
  `migration list --linked` et `db:migrate` reportés.
- 2026-12-15 : migration de rangement jouée en prod (par une autre voie), rangement relu : 14/14 conformes. Relecture
  dans `/dev/modeles` : David valide les 14 brouillons. Simulation `publier-lot` : 14 passent le contrôle.
- 2026-12-15 : David publie les 14 neufs (`publier-lot --publier`, 14/14). Worktree
  `ubumaths-wt-series-seconde-droites-fichier`. Fichier des séries généré (22 séries dont la Préparation, 124 questions,
  comme la composition) ; ids des 31 modèles existants (tous publiés) et des 6 nœuds lus en prod. Simulation prod : 22
  prêtes, 0 refus. Essai local sur une copie : les 14 neufs locaux (brouillons d'un essai précédent) publiés en SQL,
  chapitre « Équations de droites (essai) » créé dans « Seconde Locale », lié au modèle, Préparation reliée par
  `source_id` ; 22 enregistrées, rattachées, publiées ; relance : 0 écriture ; `pnpm voir` prof (ordi) et élève (petit
  téléphone) : Préparation dans sa section, deux parties, groupes, deux bilans, « Pour aller plus loin », 0 erreur de
  console.
- 2026-12-15 : David lance `creer-series-chapitre --publier` : 22 séries enregistrées, 22 rattachées, 0 publication.
  Relu en prod : 22 séries, 22 rattachements au modèle, Préparation en section (seule sans notion ni partie, voulu),
  0 publication.
