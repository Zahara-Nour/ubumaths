# Chantier « outil-cahier-automatismes » — automatismes d'une classe dans le cahier de texte

> Lot `cahier-automatismes` de [outils-lots.md](../../wip/outils-lots.md) : outil **108** d'[outils-manquants.md](../../wip/outils-manquants.md).
> Origine : chantier `automatismes-lycee-calcul` (archivé, § 1 « Cahier de texte »), décision de David du
> 2026-11-30 : **un seul niveau par modèle**, les niveaux suivants passent par les listes d'automatismes.

## Reprendre ici

_Mis à jour le 2026-12-01, après #3504 — lot clos._

- **État** : outil 108 livré (#3504, mergée), lot `cahier-automatismes` fait, journal archivé · **Prochaine
  action** : aucune dans ce chantier · **En attente de David** : ⚠️ `pnpm db:migrate` (migration
  `20261130225701`, seule en attente en prod, 4 conditions réunies) — refusé à la session par le mode auto ; **à
  jouer AVANT le prochain `deploy:prod`** : le code mergé lit `journal_entry_activities.series_id`, la page de
  séance du cahier de texte casserait en prod sans la colonne · **Pièges en cours** : la base LOCALE de dev porte
  déjà la migration (`db:a-jour`) · **Worktree / branche** : retirés par `pr:merger`.

## 1. Ce qui manque (lu dans le code, 2026-11-30)

- Page `dashboard/teacher/cahier-texte/[classId]/[date]` : la carte « Programme travaillé » montre l'arbre des
  points **du niveau de la classe** seulement (`getProgrammeTreeKeeping`, `.eq('grade', grade)`).
- La liste « Question du système… » ne propose que les modèles dont `grades` contient le niveau de la classe.
- La table `curriculum_point_automatismes` (point → liste d'automatismes d'un niveau) existe ; lisible par tout
  compte connecté (policy `using (true)`) : **aucune migration, personne ne lit rien de neuf**.
- La couverture automatique (une question ajoutée coche ses points) marche déjà pour un modèle de 2de travaillé en
  1re : `keepLinksOfGrade` garde tous les points d'un modèle qui n'en a aucun du niveau de la classe.

## 3. Phase 0 corrigée (David, 2026-11-30)

David : « dans le cahier de texte, ce que je veux pouvoir ajouter, c'est une série de questions existante, voire
une évaluation de questions qui sera gérée différemment. Pas de question une par une. » La phase 0 du § 2 est
remplacée (Q2 et Q3 tombent).

Validé par David le 2026-11-30 (« je valide »), question d'accès comprise :

- Activités d'une séance : exercice, cours, manuel, **série** (neuf), évaluation (inchangée). Le menu « question
  seule » disparaît ; les séances déjà enregistrées gardent leurs lignes (montrées, supprimables).
- Le menu des séries propose les séries du niveau de la classe. Ajouter une série coche seule les points de ses
  modèles, comme une évaluation aujourd'hui — y compris des points de 2de pour une série de 1re.
- La liste des automatismes de la classe (fermée au départ, sous l'arbre) montre ces points de 2de cochés, et
  permet d'en cocher à la main (travail sans série).
- Migration additive : une colonne « série » sur les activités d'une séance. Question d'accès à David : les élèves
  ne lisent pas les activités d'une séance ; seul le prof voit quelle série a été travaillée.
- Série supprimée : sa ligne disparaît du cahier (comme une question supprimée aujourd'hui).

## 2. Phase 0 (2026-11-30) — remplacée par le § 3

Exemple : classe de **1re spé**, séance du 3 décembre. Le prof fait 10 minutes d'automatismes sur les puissances.

**Nominal**

- Dans « Programme travaillé », sous l'arbre de 1re spé, une **seconde partie repliée : « Automatismes de 1re
  spé (159) »**, rangée comme l'arbre (branche → notion → points). Chaque point porte son niveau d'origine :
  « Règles de calcul sur les puissances · 2de ». Le prof le coche comme un point ordinaire.
- La liste « Question du système… » propose, **en plus** des modèles de 1re spé, les modèles attachés aux points
  de la liste d'automatismes, marqués : « Puissance d'une puissance (automatisme · 2de) ». En l'ajoutant, son
  point de 2de se coche tout seul (couverture automatique, déjà en place).

**Limite**

- Un point qui est à la fois dans l'arbre de 1re spé et dans la liste (auto-référence, ex. un point ⚙ de 1re) :
  il apparaît aux deux endroits, et le cocher d'un côté le coche de l'autre (c'est le même point).
- Un modèle déjà proposé comme modèle de 1re spé n'apparaît qu'une fois.
- Classe d'un niveau sans liste (école, collège) : la partie « Automatismes » n'apparaît pas, rien ne change.
- Point archivé : masqué, sauf s'il est déjà coché (même règle que l'arbre).

**Erreur**

- Liste d'automatismes illisible : la page s'ouvre quand même, sans la partie « Automatismes », avec une trace dans
  les journaux (comme les listes d'exercices aujourd'hui) — ou page en erreur ? (Q4)

**Questions**

- **Q1** : la liste d'automatismes dans la même carte, en partie repliée sous l'arbre (proposé), ou une carte à
  part « Automatismes » ?
- **Q2** : les modèles d'automatismes dans la même liste « Question du système… » avec la mention
  « automatisme · 2de » (proposé), ou une seconde liste « Automatisme… » à côté ?
- **Q3** : brouillons compris, comme pour les modèles du niveau aujourd'hui (proposé), ou publiés seulement ?
- **Q4** : liste illisible → page ouverte sans elle avec une trace (proposé), ou page en erreur ?

## 4. Réalisation (2026-12-01)

- Preuve rouge : les 6 tests « série » d'intégration rouges sans la migration (le refus en base passait déjà,
  par l'ancienne contrainte `valid_kind`) ; verts avec (91/91 sur 4 fichiers).
- Trou trouvé par les tests : la route `DELETE` d'une activité avait sa propre liste des types qui portent des
  points, sans `series` → liste unique `TAGGED_ACTIVITY_KINDS` dans `curriculum-coverage.ts`.
- Seuls les modèles **publiés** d'une série comptent, comme pour une évaluation.
- L'ajout de question seule reste possible par l'API (séances anciennes, tests), seule la page ne le propose
  plus.
- Rendu vérifié (Playwright, base locale, classe « 1SPE 1 ») : menu des séries, série ajoutée puis séance
  enregistrée → 8 points auto, liste « Automatismes de 1ère Spé (172) » avec badge « 1 », badges « 2nde » /
  « 3e ». Sur téléphone, les étiquettes débordaient (badges sans retour à la ligne) : libellé passé en
  `flex-wrap`, aussi dans l'arbre du niveau.

## 5. Revues (2026-12-01)

- `code-reviewer` (Sonnet) : aucun bloquant. Corrigé : lectures de la couverture par lots de 200 et par pages
  (la revue disait « 150 à 300 modèles par série » : faux, une série en porte au plus 50, `MAX_SERIES_ITEMS` ; le
  risque reste pour une séance de plusieurs séries) ; un point de la liste d'automatismes de la classe est gardé
  par la couverture même d'un autre niveau (`keepLinksOfGrade` l'écartait sur un modèle à deux niveaux) ;
  libellés des séries déjà notées lus par identifiant ; garde de plafond sur la liste d'automatismes. Non retenu :
  séries filtrées sur le niveau de la classe (validé par David), couverture périmée après suppression d'une série
  (comme les évaluations).
- `security-auditor` (Opus) : aucun bloquant, personne ne gagne ni ne perd d'accès. Corrigé : tests sous la RLS
  (prof réel propriétaire → points ; série illisible → 400 ; élève → 42501) ; l'API relit la série sous RLS
  avant d'écrire. À vérifier avant `db:migrate` : `pg_policies` de `journal_entry_activities` et `series` en prod
  (MCP sans jeton pendant l'audit).
