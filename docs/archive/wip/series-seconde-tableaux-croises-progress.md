# Chantier `series-seconde-tableaux-croises` — séries « Je vérifie que j'ai compris », Tableaux croisés (2de)

## Reprendre ici

_Mis à jour le 2026-12-16, chantier clos._

- **État** : clos. 8 modèles neufs publiés, 2 publiés complétés, 15 séries (14 + 1 de Préparation) enregistrées et
  rattachées au modèle de chapitre (0 chapitre de classe lié : rien de publié dans une classe) · **Prochaine action** :
  aucune · **En attente de David** : rien · **Worktree** : aucun (retiré au merge de la PR du fichier).

---

## Chapitre (prod, lecture seule, 2026-12-16)

- Modèle de chapitre **« Croiser deux caractères : les tableaux croisés »**, `2bd7ed41-9e2d-4a0f-af85-c648ecf52208`,
  grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 9 points reliés (ADR 0055) :
  - « tableau croisé d'effectifs » (`20901f3c`, sous-notion) : 2-383, 2-386, 2-487, 2-388 ;
  - « fréquences marginales et conditionnelles » (`794d04f6`, sous-notion) : 2-384, 2-485, 2-385, 2-486 ;
  - « Tableaux croisés » (`6924738e`, notion, sous « Statistiques ») : 2-387 (filtres ET, OU, NON).
- Ni démonstration au BO ; deux « Exemples d'algorithme » (2-387, 2-388). Nœud commun des deux sous-notions lu en base :
  « Tableaux croisés ».

## Inventaire (prod, publiés, 2026-12-16)

Modèles des trois nœuds, des points, et titres « croisé », « conditionnel », « marginal », « fréquence », « double
entrée », tous niveaux ; 20 exportés et lus variation par variation (scratchpad).

- **2de** (Applications seulement, aucun Cours ni Méthode) : eb0dcd85 (lire), 89e928a4 (compléter par les effectifs),
  b6ab5599 (compléter avec une fréquence conditionnelle, 1 variation), ba16b4f4, d64946e4 (reconnaître la fraction),
  62105594, ed96107e (calculer), 82101744, e5da67bb (Python).
- **1re G** (chapitre « ajustement », `1_GEN-ajustement.json`, même contenu que le BO de 2de, rangés sous les nœuds de
  2de) : 82ffb442, 0757d69d (Cours), f60a9ce4 (Méthode), bb9b2cc5 (Cours), b08b60c8 (Problème), 9bedbaf4. **1re
  techno** : 2405ca31 (tableau croisé d'après des données brutes).
- Écartés : 23ceafb0 (2-394, finit par une probabilité) et les modèles « tableaux croisés » des probabilités (ch. 14) ;
  2e898e54 (tableur, 1re G, hors BO de 2de) ; 9bedbaf4 v0, v3 (diagrammes circulaires).
- `question:specs --template` sur les 16 retenus hors Préparation : tous verts ; **sans erreur prévue** : 82101744 v0,
  e5da67bb v0 (case du nombre calculé) → **2 à compléter**.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-16)

Données : [`questions/series-seconde-tableaux-croises-composition.py`](../../wip/questions/series-seconde-tableaux-croises-composition.py)
(14 séries + 1 de Préparation, 77 + 6 items comptés par script, cartes comprises). Page à cocher :
https://claude.ai/artifact/8D4amoX4mu2ci3n1PjTEeh

| Partie                                   | Groupe                                   | Notion                                   | Types                                       |
| ---------------------------------------- | ---------------------------------------- | ---------------------------------------- | ------------------------------------------- |
| Tableau croisé d'effectifs               | Tableau croisé d'effectifs               | tableau croisé d'effectifs               | Cours · Méthodes · Applications             |
| Tableau croisé d'effectifs               | Fichier des individus                    | tableau croisé d'effectifs               | Applications · Algorithmes                  |
| Tableau croisé d'effectifs               | —                                        | tableau croisé d'effectifs               | Bilan (8)                                   |
| Fréquences conditionnelles et marginales | Fréquences marginales et conditionnelles | fréquences marginales et conditionnelles | Cours · Méthodes · Applications · Problèmes |
| Fréquences conditionnelles et marginales | Comparer deux groupes                    | Tableaux croisés                         | Cours · Méthodes · Problèmes                |
| Fréquences conditionnelles et marginales | —                                        | Tableaux croisés                         | Bilan (13)                                  |

**8 modèles à écrire** : 2 cartes (C1 tableau croisé, C2 fréquences marginale et conditionnelle), C3 vrai/faux
(fréquences), M1 (compléter : quel calcul pour cette case ?), M2 (phrase des médias : on divise par l'effectif de
qui ?), A1 (ET, OU, NON lus dans un tableau croisé), P1 (un tableau croisé à partir d'un texte), P2 (lire une
statistique dans les deux sens). Préparation « Fréquences et pourcentages (6e, 5e) » : 278487f5, ade95ae4, 21ebfb57
v0 à v2, c382e240 v3 (6 items).

### Questions posées à David

1. Emprunter 6 modèles de 1re G et 1 de 1re techno (`niveauxAcceptes: ["1_GEN", "1_TECHNO"]`) : une année suivante,
   pas antérieure. Recommandation : oui.
2. Préparation « Fréquences et pourcentages (6e, 5e) », `niveauxPreparation: ["6", "5"]` ? Recommandation : oui.
3. Deux parties, chacune son bilan (8 et 13), ou une seule (bilan de 21) ? Recommandation : deux.
4. A1 relié à 2-383 (tableau croisé d'effectifs) plutôt qu'à 2-387 (exemple d'algorithme) ? Recommandation : 2-383.

**Réponse de David (2026-12-16)** : « je valide » : la composition et les quatre recommandations (emprunts de 1re G et
1re techno, `niveauxAcceptes: ["1_GEN", "1_TECHNO"]` ; Préparation « Fréquences et pourcentages (6e, 5e) »,
`niveauxPreparation: ["6", "5"]` ; deux parties ; A1 relié à 2-383).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-16)

Tous `grades: ['2']`, un point chacun, **sur le nœud du modèle** (`node_id` des points lu en prod : 2-383, 2-386,
2-487 sur « tableau croisé d'effectifs » ; 2-384, 2-385 sur « fréquences marginales et conditionnelles »). Titres
vérifiés absents de la prod le 2026-12-16 (voisin : « Cours : fréquence marginale ou conditionnelle ? », 1re G).
Intention : `course` (C1 à C3), `method` (M1, M2), rien pour A1, P1, P2. Énoncés selon
[enonces-redaction.md](../../pratiques/enonces-redaction.md) : phrase à trou plutôt que question ; aucun énoncé n'est une
formule seule, donc pas d'`exerciseInstruction`. Pourcentages attendus entiers ou au dixième (dit dans la phrase),
effectifs sous 10 000. Cartes, vrai/faux, choix simples : pas d'erreur prévue (cases écrites par l'auteur, outil
n° 124), le piège de chaque option dans la correction. A1, P1, P2 : trois erreurs prévues par case d'écriture,
parcourues sur tous les tirages (aucune ne vaut la réponse, deux erreurs d'une case jamais égales).

| N   | Série                                                | Titre                                                 | Forme                | Point | Nœud                       |
| --- | ---------------------------------------------------- | ----------------------------------------------------- | -------------------- | ----- | -------------------------- |
| C1  | Tableau croisé d'effectifs · Cours                   | Cours : le tableau croisé d'effectifs                 | carte                | 2-383 | tableau croisé d'effectifs |
| M1  | Tableau croisé d'effectifs · Méthodes                | Méthode : compléter un tableau croisé, quel calcul ?  | choix simple, 5 var. | 2-386 | tableau croisé d'effectifs |
| A1  | Tableau croisé d'effectifs · Applications            | Tableau croisé : compter avec ET, OU, NON             | saisie, 3 var.       | 2-383 | tableau croisé d'effectifs |
| C2  | Fréquences marginales et conditionnelles · Cours     | Cours : fréquence marginale, fréquence conditionnelle | carte                | 2-384 | fréquences marg. et cond.  |
| C3  | Fréquences marginales et conditionnelles · Cours     | Cours : fréquences conditionnelles, vrai ou faux      | vrai/faux, 5 var.    | 2-384 | fréquences marg. et cond.  |
| M2  | Fréquences marginales et conditionnelles · Méthodes  | Méthode : une phrase des médias, on divise par qui ?  | choix simple, 5 var. | 2-385 | fréquences marg. et cond.  |
| P1  | Fréquences marginales et conditionnelles · Problèmes | Problème : un tableau croisé à partir d'un texte      | saisie, 3 var.       | 2-487 | tableau croisé d'effectifs |
| P2  | Comparer deux groupes · Problèmes                    | Problème : lire une statistique dans les deux sens    | saisie + choix, 3 v. | 2-385 | fréquences marg. et cond.  |

Contenu : celui de la composition validée. Erreurs prévues (case par case) :

- **A1** (tableau sexe × régime, 2 × 3) — v0 « filles OU internes » : total filles + total internes (case commune
  comptée deux fois) ; filles internes (ET au lieu de OU) ; effectif total moins la réponse (le contraire). v1 « élèves
  NON externes » : externes ; une seule des deux autres colonnes ; effectif total moins les filles externes. v2 « filles
  NON internes » : filles internes ; élèves non internes (sans « filles ») ; une seule des deux autres cases.
- **P1** (lycée, sondage de clients, dépistage sans probabilité) — case 1, effectif de la case : q % de l'effectif
  total ; q (le pourcentage recopié) ; p % de l'effectif total. Case 2, total de la colonne : (q + r) % de l'effectif
  total ; case 1 + r % de l'effectif total ; case 1 + r % des filles. Case 3, part parmi la colonne (en %) : q (lue à
  l'envers : part de la colonne parmi la ligne) ; case 1 ÷ effectif total ; p (part de la ligne dans tout le lycée).
- **P2** (ceinture, vaccin, alarme) — cases 1 et 2, part dans chaque groupe (en %) : effectif ÷ total de la colonne
  (lu dans l'autre sens) ; effectif ÷ effectif total ; l'effectif lui-même. Case 3 (conclusion) : choix, pas d'erreur.

**Erreurs prévues de 2 modèles publiés** (`export-question-templates.ts`, puis `update-published-questions.ts
--publier` lancé par David) : 82101744 v0 (nombre d'élèves qui vérifient le filtre : ET pris pour OU, OU pris pour ET,
NON oublié) ; e5da67bb v0 (fréquence parmi les élèves en bus : divisé par l'effectif total, lu dans l'autre sens
(parmi ceux en club), effectif au lieu de fréquence). Parcourues sur les tirages ; un avertissement gardé seulement
avec sa raison écrite ici.

Lot neuf dans `scripts/questions/2-series-tableaux-croises/`, erreurs des publiés dans
`scripts/questions/2-series-tableaux-croises-publies/` (générateurs Python sous `docs/wip/questions/`), dans le worktree
`ubumaths-wt-series-seconde-tableaux-croises`. Puis : simulation, essai en base locale, brouillons créés en prod par
David, migration de rangement, relecture dans `/dev/modeles`, publication par David.

## Journal

- 2026-12-16 : chapitre retrouvé, 9 points relevés, 20 modèles lus ; découpage et composition publiés sur une seule
  page.
- 2026-12-16 : composition validée par David (« je valide », quatre recommandations) ; phase 0 du lot proposée (8
  neufs, 2 publiés à compléter).
- 2026-12-16 : phase 0 validée par David (« oui ») ; worktree `../ubumaths-wt-series-seconde-tableaux-croises` (branche
  `feat/series-seconde-tableaux-croises`).
- 2026-12-16 : **8 neufs** (agent `pedagogy-expert`, `docs/wip/questions/series-seconde-tableaux-croises.py` →
  `scripts/questions/2-series-tableaux-croises/`) : 8 `question:specs` en code 0, aucun avertissement ; erreurs de A1
  (1 000 000 tirages par variation), P1 et P2 (tous les tirages) : 0 coïncidence avec la réponse ni entre erreurs ;
  simulation prod : 8 à créer, 0 refus. Écarts : coïncidences écartées par des `conditions` plutôt que des `{{if}}` ;
  pourcentages de P1, P2 au dixième (`acceptDecimal`) ; conclusion de P2 toujours « protège » (4 options mélangées).
  Essai local (copie) : 8 brouillons ; aperçus admin de P2, A1 et C1 (`--chrome`) sur petit téléphone, 0 erreur de
  console.
- 2026-12-16 : **2 publiés** (agent `pedagogy-expert`, `series-seconde-tableaux-croises-publies.py` →
  `scripts/questions/2-series-tableaux-croises-publies/`, lot `series-2de-tableaux-croises`) : e5da67bb v0, 3 erreurs
  (6 jeux parcourus, 0 coïncidence) ; 82101744 v0, filtre tiré (`and`, `or`, `and not`) et effectifs trop longs pour
  3 erreurs à branches sous 500 caractères : 9 erreurs (3 par filtre), chacune gardée, valant la réponse quand elle est
  inactive (ignorée par le juge et le QCM) ; 196 608 tirages en Python et 300 000 par le juge de l'appli : 0 erreur
  active égale à la réponse ni à une autre. Contrôle de diff : seuls `expectedErrors` et des specs ajoutées. Specs 23/23
  et 17/17 ; simulation : 2 cibles, aucun refus.
- 2026-12-16 : #4190 mergée (CI verte). Worktree de rangement `ubumaths-wt-series-seconde-tableaux-croises-rangement` ;
  simulations : 8 à créer, 2 cibles. Commandes d'écriture en prod données à David.
- 2026-12-16 : David a lancé `create-questions --publier` : 8 brouillons (6fc7ef68 A1, cb6d8de5 C1, 9d7a9ec8 C2,
  9aef163b C3, 6543f7c7 M1, 493cd55b M2, d4e19afb P1, 89c00d7b P2), vus en prod (draft, grades 2, sans nœud).
  Migration de rangement générée (un appel, 8 rangés) ; `migrations-rangement-tags.test.ts` vert avec (833 passés),
  rouge sans (5 échecs). Question d'accès : personne ne lit rien de neuf (nœud et tag de brouillons).
- 2026-12-16 : David a lancé `update-published-questions --lot series-2de-tableaux-croises --publier` : 82101744 et
  e5da67bb modifiés (relus conformes, toujours publiés, erreurs prévues vues en prod). `security-auditor` : aucun
  finding bloquant ; corps identique à la migration sœur `…_2_series_calcul_…` (sauf le compte 8) ; deux remarques
  faibles déjà connues (rollback sans revérifier les tags manuels, `disable trigger` sous `lock_timeout`).
- 2026-12-16 : #4191 mergée (CI verte). `db push --dry-run` : 2 migrations, la nôtre et
  `20261216162225_questions_1gen_series_second_degre_rangement_tags` (mergée par #4188, attendue par son journal).
  David a lancé `db:migrate` : les deux appliquées. Prod : 4 modèles sous « tableau croisé d'effectifs » (2-383 ×2,
  2-386, 2-487), 4 sous « fréquences marginales et conditionnelles » (2-384 ×2, 2-385 ×2), tous brouillons. Seuls
  brouillons de 2de en prod : les 8 du lot.
- 2026-12-16 : relecture validée par David ; simulation de `publier-lot` : 8 brouillons passent. Worktree du fichier ;
  générateur `questions/series-seconde-tableaux-croises-fichier.py` → 15 séries, 83 items (77 + 6, comme la
  composition). Essai local (chapitre d'essai dans « Seconde Locale » lié au vrai modèle, Préparation `source_id`
  posée, 8 neufs publiés en local, 6 modèles pris par leur titre) : 15 enregistrées, rattachées, publiées ; relance :
  rien d'écrit ; `pnpm voir --compte prof --ordi` : parties, groupes, bilans en fin de partie, Préparation dans sa
  section, tableau du prof, 0 erreur de console.
- 2026-12-16 : David a lancé `publier-lot --publier` (8/8 publiés) puis `creer-series-chapitre --publier` : 15 séries
  enregistrées, 15 rattachées, 0 publication (aucun chapitre de classe lié). Vu en prod : 14 séries typées, toutes
  avec notion et partie, 1 série dans la section « Préparation ». Préparations des années suivantes (1re G, 1re spé) :
  aucune ligne n'attendait ce chapitre. Journal d'année coché, ligne « Préparations à revoir » écrite ; journal archivé.
