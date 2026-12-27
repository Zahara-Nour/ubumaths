---
name: objectifs-chapitre
description: Donner à un chapitre ses objectifs (« je sais faire… »), chacun avec ses modèles de questions « M'entraîner » et « Me tester », de la liste validée par David à l'écriture dans le modèle de chapitre et au retrait des séries en double, comme pour le second degré de 1re spé. Utiliser quand David tape /objectifs-chapitre, dit « fais les objectifs du chapitre X », « complète le chapitre suivant », « quels chapitres n'ont pas leurs objectifs ». Sans argument, liste les chapitres restants. Exige le niveau et le chapitre.
---

# Les objectifs d'un chapitre

Modèle suivi : le second degré de 1re spé, 32 objectifs et 103 modèles neufs
([journal](../../../docs/wip/objectifs-chapitre-progress.md) : la liste, les paquets et les décisions y servent de
gabarit). Ce que fait le site : [cours-et-chapitres.md](../../../docs/systeme/cours-et-chapitres.md).
Pour écrire des modèles de questions, la démarche est celle de
[couvrir-un-niveau.md](../../../docs/pratiques/couvrir-un-niveau.md) ; ce skill ne la répète pas.

Je fais tout, sauf les **validations** (liste, paquets, relecture, retrait des séries) et les **écritures de
contenu en prod**, que David lance (`!`) après ma simulation verte.

## Règles fixées par David (2026-12-27), à ne pas rediscuter

**Les objectifs**

- Un **savoir-faire**, jamais une question de cours ; un énoncé clair pour un élève. Pas de nombre limité ; ne pas
  calquer les points du programme.
- **Un objectif ne promet que ce que la réponse de l'élève peut montrer** : le résultat, par n'importe quelle
  méthode. Choisir la méthode est un objectif à part. Donc jamais « sans le discriminant ».
- Un **approfondissement** du programme n'est jamais un objectif (`exigence = approfondissement`).

**Les deux paquets**

- « M'entraîner » (avec coup de pouce) et « Me tester » (sans). Un modèle peut être dans les deux. Pas de
  « sur-modèle » : l'objectif rassemble des modèles ordinaires.
- **« Me tester » : un modèle par type de question**, tous à réussir pour valider. Les types suivent les **erreurs
  possibles**, pas les méthodes (factoriser : a = 1, a ≠ 1, racine double, pas de racine). Souvent un seul.
- Même énoncé pour tous les cas d'un objectif (« Factorise, si c'est possible »), mêmes choix partout pour « choisir
  la méthode ». Usage du pilote : le titre non plus ne dit pas le cas (« Factoriser si possible : cas 2 »).
- Une **carte de cours** ne compte jamais dans « Me tester » : seules comptent les réponses que le site corrige.
- **Un modèle partagé** (autre chapitre, autre niveau, autre série) **ne se découpe ni ne se supprime sur place** :
  créer les nouveaux à côté.

**Les séries** : les objectifs remplacent celles qui font double emploi (second degré : les 6 Applications et
« Choisir une forme pour résoudre »). Restent Préparation, Cours, Méthodes, Démonstrations, « Pour aller plus loin » et
Bilans. Le retrait vient **après** les objectifs écrits, avec l'accord de David ; les séries ne sont pas supprimées.

## 0. Prendre le chapitre

1. Faits : `ls scripts/objectifs/chapitres/`. À faire : les chapitres du journal d'année
   (`docs/wip/<niveau>-progress.md`) sans fichier ici. **Sans argument : montrer les restants et demander lequel.**
2. En prod (MCP, lecture seule), **tous** les modèles de chapitre du sujet, avec leurs classes liées
   (`chapter_template_instantiations`, `is_detached = false`), documents, séries, objectifs. ⚠️ **Il peut y en avoir
   deux** : au second degré, les PDF et les classes de David étaient sur l'ancien, les séries sur le nouveau. Plus
   d'un → le montrer à David **avant tout** et demander lequel reçoit les objectifs.
3. Modèle lié à des classes : les objectifs y arriveront **non publiés**. Le dire ; David les publie.
4. Chapitre sans ses séries (`scripts/series/chapitres/`) : demander à David s'il fait d'abord `/series-chapitre`.
5. Sujet = `objectifs-<niveau>-<chapitre court>` : il nomme le journal (`docs/wip/<sujet>-progress.md`, bloc
   « Reprendre ici »), le worktree et la session. Liste et paquets se commitent sur `main` ; le worktree s'ouvre au
   premier fichier hors `docs/`.

## 1. La liste des objectifs (validation 1)

- Lire les points reliés au modèle de chapitre (`chapter_template_points`), le BO
  (`src/lib/server/programmes/transcriptions/`) et les séries du chapitre.
- Proposer la liste **numérotée, en groupes** (4 à 7 objectifs chacun : ce sont les titres repliables de l'élève).
- Vérifier que chaque point **exigible** est couvert, et dire lesquels ne le sont pas et pourquoi.
- Attendre la validation : une question sans réponse n'est pas tranchée.

## 2. Les paquets, groupe par groupe (validation 2)

- Inventaire en prod : modèles **publiés** du chapitre et des mêmes notions, **variations lues** (pas seulement les
  titres), et où chacun sert déjà (séries, autres chapitres, `grades`).
- Pour chaque objectif : « M'entraîner » et « Me tester », id court, ce qui est **à créer** ou à découper.
- Un modèle dont les `grades` n'ont pas le niveau du chapitre ne se prend pas sans le dire.
- Une validation par groupe ; l'écrire dans le journal avec sa date.

## 3. Les modèles à créer (validation 3 : relecture)

- Un dossier par groupe : `scripts/questions/<niveau>-objectifs-<chapitre>-<groupe>/`. Fichiers nommés par
  objectif, `O<n><lettre>-<sujet>.json` : l'étape 4 en dépend.
- Démarche, erreurs prévues, coups de pouce, sondes, essai local : couvrir-un-niveau.md § 5 à 8 et
  [enonces-redaction.md](../../../docs/pratiques/enonces-redaction.md). `pool` n'est jamais montré à l'élève : un
  choix de mots s'écrit en bloc `choix`.
- Brouillons créés par David, migration de rangement, puis relecture dans `/dev/modeles` : donner les adresses.
  Voir **moi-même** à l'écran le plus de modèles possible, et dire combien ne l'ont pas été.
- David publie, lot par lot (`publier-lot.ts --publier`), après ma simulation de chacun.

## 4. Le fichier et l'écriture des objectifs

`scripts/objectifs/chapitres/<GRADE>-<chapitre>.json`, forme dans `scripts/lib/objectifs-chapitre.ts`, exemple
[`1_SPE-second-degre.json`](../../../scripts/objectifs/chapitres/1_SPE-second-degre.json).

- Le **générer** (script jetable, dans le scratchpad) depuis les paquets validés, les ids des fichiers `O…` et ceux
  lus en prod ; jamais à la main. Contrôler que **chaque modèle neuf est utilisé** au moins une fois.
- `content` s'affiche en **texte brut** : ni `$`, ni LaTeX (« le signe de a »).
- `section` : « Les exercices » (David, second degré) ; la proposer. Tous les objectifs dans **une seule** section,
  sinon un groupe s'ouvre dans chacune et compte à part.
- `seriesRemplacees` : id et titre des séries à retirer à l'étape 5. Les ôter **aussi** de
  `scripts/series/chapitres/<…>.json`, sinon une relance de `creer-series-chapitre.ts` les rattacherait.
- `pnpm tsx scripts/objectifs/creer-objectifs-chapitre.ts --fichier <f>` : 0 refus. PR (données seules : pas de
  revue), merge ; puis David lance la même commande avec `--publier`, depuis le dépôt principal à jour.
- Vérifier en base : nombre, groupes, ordre, section, 0 modèle non publié. Relancer sans `--publier` : « conformes ».
- Le modèle a **déjà** des objectifs → le script n'écrit rien et liste les écarts : ils se corrigent dans l'appli.

## 5. Le retrait des séries en double (validation 4)

- Avant : pour chaque série, rattachements ailleurs, copies dans des classes, évaluations.
- `pnpm tsx scripts/objectifs/retirer-series-remplacees.ts --fichier <f>` : lire « À retirer » **et** « Restent ».
- Accord de David, puis il lance `--publier`. Une série déjà publiée dans une classe y **reste** : le script le dit.

## 6. Finir

- Donner l'aperçu : `https://www.chiph.re/dashboard/teacher/contenu/templates/<id>/apercu`, et dire franchement ce que
  je n'ai pas vu à l'écran.
- Journal d'année : cocher « objectifs » pour le chapitre. Journal du chapitre archivé.
- Un piège neuf : le fondre **ici**, à son étape, en une ligne, sans récit.
- Code touché dans `scripts/` : `check:incremental` **ne le vérifie pas** (hors de `tsconfig.json`) ; vérifier ses
  types par un `tsgo` ciblé.
- Puis écrire à David : « Bon moment pour `/clear`. Chapitre suivant : **`/objectifs-chapitre <niveau>`** ».
