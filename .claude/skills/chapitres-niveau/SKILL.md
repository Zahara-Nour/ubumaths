---
name: chapitres-niveau
description: Préparer les modèles de chapitre de toute une année (un niveau) — découpage de l'année en chapitres dans l'ordre, titres, création des modèles en prod, répartition des points du programme entre eux, journal d'année — avant de faire les séries de chaque chapitre avec /series-chapitre, comme pour la Terminale spécialité. Utiliser quand David tape /chapitres-niveau, dit « crée les modèles de chapitre de la 1re spé », « découpe le programme de X en chapitres », « fais comme pour la Terminale spé pour le niveau X ». Exige le niveau.
---

# Les modèles de chapitre d'une année

Modèle suivi : le chantier `terminale-spe` (14 chapitres de Terminale spécialité, 2026-12-12),
[journal](../../../docs/wip/terminale-spe-progress.md). Le lien modèle de chapitre ↔ points du programme :
[ADR 0055](../../../docs/adr/0055-points-du-programme-d-un-modele-de-chapitre.md) ; migration modèle :
`supabase/migrations/20261212122229_chapter_template_points_tspe.sql`.

Ce skill s'arrête là où [`series-chapitre`](../series-chapitre/SKILL.md) commence : il livre des modèles de
chapitre créés, ordonnés, balisés par leurs points, et un journal d'année qui dit à `/series-chapitre` quel
chapitre prendre ensuite.

Je fais tout. Je ne m'arrête que pour les **deux validations** de David (découpage de l'année, répartition des
points) et pour les écritures en prod, qu'il lance lui-même.

## Règles (David, 2026-12-12)

- **Titres** : « à quoi sert la notion : la notion », deux-points, jamais de tiret (« Modéliser un phénomène
  discret : les suites », « Compter sans tout énumérer : le dénombrement »). Le verbe dit ce que l'élève en
  fait, pas le cours. Proposer **deux ou trois titres par chapitre** : David les choisit ou les réécrit (en 1re
  spé, il a refusé la première série de titres).
- **Un chapitre = une rubrique du BO** par défaut. On coupe une rubrique trop longue (géométrie dans l'espace de
  Terminale : trois chapitres espacés) ou on en réunit deux (probabilités conditionnelles et variables aléatoires
  en 1re spé) seulement avec une raison écrite.
- **Parties transversales** (vocabulaire et logique, algorithmique, automatismes, expérimentations) : pas de
  chapitre propre, leurs points sont répartis dans les chapitres où ils servent.
- **Ordre de l'année** : ce qui sert à un autre chapitre passe avant (second degré avant la dérivation,
  primitives avant intégrales…), et les domaines s'intercalent (géométrie et probabilités entre les chapitres
  d'analyse). Chaque choix d'ordre a sa raison dans le journal, pour ne pas refaire le débat.
- **Modèles existants** : on les garde (leurs séries sont rattachées). On peut les renommer (titre au style
  ci-dessus) et les replacer dans l'ordre de l'année ; jamais les recréer.

## 0. Prendre le niveau

1. Sans niveau : demander. Clé du niveau dans `src/lib/types/grades.ts` (`1_SPE`, `T_SPE`…).
2. Journal d'année : `docs/wip/<niveau court>-progress.md` (ex. `terminale-spe-progress.md`,
   `premiere-spe-progress.md`). S'il existe, reprendre là où il s'arrête.
3. Tout se commite dans ce journal, **directement sur `main`** (doc pure), jusqu'à la migration (§ 4).

## 1. Relevé (prod, lecture seule, MCP)

- Les modèles de chapitre du niveau : titre, id, statut, `created_at`, nombre de points reliés, de séries
  rattachées, de chapitres de classe liés :
  ```sql
  select t.id, t.title, t.status, t.created_at,
         (select count(*) from chapter_template_points p where p.template_id = t.id) points,
         (select count(*) from chapter_series s where s.template_id = t.id) series,
         (select count(*) from chapter_template_instantiations i
           where i.template_id = t.id and not i.is_detached) chapitres_lies
    from chapter_templates t where '<NIVEAU>' = any(t.grades) order by t.created_at;
  ```
- Les points du niveau par rubrique (nombre, premier code), dans l'ordre du BO :
  ```sql
  select rubrique, count(*), min(code) from curriculum_points
   where grade = '<NIVEAU>' and archived_at is null group by rubrique order by min(display_order);
  ```
  Puis le détail (code, nom) des rubriques transversales et de celles qui touchent deux chapitres.
- Le BO : `src/lib/server/programmes/transcriptions/<NIVEAU>.md` (et le PDF de `static/programmes/`), pour
  l'ordre suggéré, les liens entre rubriques et les durées.
- Les fichiers de séries déjà faits : `ls scripts/series/chapitres/<NIVEAU>-*.json`, et leurs parties.

Écrire le relevé dans le journal (section « Existant »).

## 2. Découpage de l'année (validation 1)

Un tableau : `#` · période · titre (deux ou trois propositions) · contenu du BO · durée en semaines, plus
« existe » / « neuf » pour chaque chapitre. Puis :

- les **raisons de l'ordre** (une ligne chacune) ;
- les **choix de structure** (rubrique coupée, rubriques réunies) ;
- les **renommages** de modèles existants proposés ;
- la somme des durées (environ 33 semaines ; juin : révisions et épreuves).

Attendre la validation. Ordre et titres se valident séparément : un « oui » sur l'ordre ne vaut pas pour les
titres. Une question sans réponse n'est pas tranchée. Noter dans le journal les raisons des titres retenus
(« vitesse de variation », pas « variations » : confusion avec le sens de variation…).

## 3. Création en prod (David)

J'écris un script SQL, **une transaction**, que David passe dans l'éditeur SQL de Supabase (écriture en prod :
jamais moi) :

- les modèles neufs dans `chapter_templates` : `title`, `status = 'draft'`, `grades = '{<NIVEAU>}'`,
  `created_by` = celui des modèles existants du niveau (lu au relevé, **jamais écrit dans le dépôt** : le
  script vit dans le scratchpad et se colle dans la conversation) ;
- l'**ordre de l'année** porté par `created_at` : un instant de base, plus une seconde par rang ; les modèles
  existants reçoivent aussi le `created_at` de leur rang ;
- les renommages validés (`update … set title = …, updated_at = now()`) ;
- les **six sections** de chaque modèle neuf dans `chapter_sections` (`template_id`, `chapter_id` null,
  `title`, `display_order` ; pas de `created_by` dans cette table) : 1 Préparation · 2 Le cours · 3 Les exercices · 4 Méthodes ·
  5 Résumé · 6 Bilan.

Ensuite, relire en lecture seule : N modèles, dans l'ordre, six sections chacun, titres exacts. Noter les ids
dans le journal (section « Création en prod »).

## 4. Répartition des points (validation 2), puis migration

- **Règle par défaut : la rubrique du BO donne le chapitre.** Un tableau des **exceptions** seulement :
  point · rubrique · chapitre · raison (points transversaux, point d'une rubrique qui sert surtout un autre
  chapitre). Puis la liste des points **laissés** dans leur rubrique malgré un lien avec un autre chapitre, à
  citer sans les recompter.
- Attendre la validation.
- Migration de données, sur le modèle de la migration T_SPE : modèles visés par leur id (absents en local et
  sur la pile de test → la migration ne fait rien), table `rubriques` → numéro, table `exceptions`, garde
  « chaque point non archivé du niveau relié à exactement un modèle, sinon échec entier », rollback en
  commentaire. Additive.
- Démarche de `CLAUDE.md` § Migrations : question d'accès posée à David **avant** le SQL (« qui pourra lire
  quoi, qu'il ne pouvait pas lire avant ? »), horodatage `pnpm migration:horodatage`, worktree + branche + PR,
  `security-auditor` (données de modèles, pas d'élèves : finding bloquant improbable, mais la règle ne
  s'en dispense pas), `pnpm check:migrations --pr <n>`, merge, puis `db:migrate` **par David** si une
  autre migration est en attente (`migration list --linked`), sinon selon les 4 conditions.
- Vérifier en prod : nombre de points reliés par modèle, 0 point du niveau sans modèle.

## 5. Journal d'année, puis `/series-chapitre`

Le journal garde, comme `terminale-spe-progress.md` :

- « Reprendre ici » ;
- Existant · Choix de structure · Découpage validé (avec raisons de l'ordre et des titres) · Création en prod ;
- **Chapitres de l'année** : `#` · titre court · séries (« ✅ N séries (`scripts/series/chapitres/…`) » ou
  « à faire ») · chantier (`series-<niveau court>-<chapitre court>`). `/series-chapitre` prend le premier non
  coché. Les chapitres déjà faits sont cochés dès le départ ;
- Répartition des points (validée) ;
- **Préparations à revoir** (tableau vide, rempli par `/series-chapitre`).

Puis écrire à David : « Bon moment pour `/clear`. Premier chapitre : **`/series-chapitre <niveau>`** ».

## Pièges

- Un modèle de chapitre neuf est en `draft` et n'a aucun chapitre de classe lié : ses séries ne seront
  publiées nulle part tant qu'une classe n'est pas liée. Le dire, ne pas le « corriger ».
- Un chapitre fait **avant** ce skill a ses séries rangées sans point relié : la migration de répartition les
  balise après coup, rien d'autre ne change pour lui.
- Des modèles de questions d'un chapitre peuvent être rangés sous un chapitre antérieur (Exponentielle,
  2026-12-12) : c'est `/series-chapitre` qui les relève et les déplace, pas ce skill.
