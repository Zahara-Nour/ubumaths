---
couvre:
  - 'src/lib/competences/**'
  - 'src/lib/server/competences/**'
  - 'src/routes/(protected)/dashboard/teacher/competences/export/**'
  - 'src/routes/api/teacher/competences/export/**'
verifie: 2026-12-08
---

# Export des compétences vers l'ENT

> Revérifiée en entier le 2026-12-08 (`verifie:`), sauf les marches à suivre côté Pronote / EcoleDirecte /
> Sacoche : elles décrivent des logiciels tiers, relevées en juin 2026, non vérifiables dans ce
> dépôt. Étude et journal : [export-competences-study.md](../archive/wip/export-competences-study.md),
> [export-competences-progress.md](../archive/wip/export-competences-progress.md) (archivés).

## En clair

### Ce que ça fait

La page « Export des compétences » montre, pour une classe (un « Bataillon » à l'écran), le niveau
de chaque élève dans les six **compétences mathématiques** : chercher, modéliser, représenter,
raisonner, calculer, communiquer. Ces niveaux viennent des **observations** : le prof coche en
séance ce qu'il a vu chaque élève réussir, et Chiphre en tire un niveau sur l'échelle officielle du
socle commun (Maîtrise insuffisante, Maîtrise fragile, Maîtrise satisfaisante, Très bonne maîtrise).

La page sert à deux choses :

- **voir d'un coup d'œil** toute la classe : un tableau élèves × compétences ; dans chaque case,
  un symbole (cercle vide pour « insuffisante », orange pour « fragile », vert pour
  « satisfaisante », étincelles pour « très bonne ») et le niveau dessous, ou « — » quand l'élève
  n'a pas encore été évalué dans cette compétence ;
- **télécharger ce même tableau** dans un fichier (CSV) qui s'ouvre dans un tableur, pour
  reporter les niveaux dans l'ENT de l'établissement (Pronote, EcoleDirecte, Sacoche).

<!-- capture: /dashboard/teacher/competences/export?class=44444444-4444-4444-8444-444444444444 compte=prof -->

![La page d'export : les options à gauche, l'aperçu élèves × compétences à droite](images/export-competences.webp)

Le fichier **ne s'importe tout seul dans aucun ENT** : aucun n'accepte un import automatique depuis
un outil extérieur. Il évite de tout ressaisir à la main, mais ne supprime pas la saisie : dans
Pronote, on colle la grille ; dans EcoleDirecte, on recopie en lisant le tableau ; dans Sacoche, on
saisit les six compétences à la main.

Les niveaux sont ceux **d'aujourd'hui**. Le choix de la période (trimestre) ne sert qu'à nommer le
fichier : il ne retrouve pas les niveaux qu'avait l'élève à la fin d'un trimestre passé. Seuls les
élèves présents dans la classe y figurent, pas ceux qui l'ont quittée.

### Comment s'en servir

**Le prof** — entrée « Export des compétences » du menu, ou bouton « Exporter les compétences » de
la page d'analyse d'une classe :

1. Choisir le **Bataillon** (la page s'ouvre sur le premier de la liste) : l'aperçu se met à jour.
2. **Période (étiquette)** : la période en cours est choisie d'office ; elle n'apparaît que dans le
   nom du fichier.
3. **Disposition** :
   - « Large » (choix d'office) : une ligne par élève, une colonne par compétence. C'est la forme
     que Pronote attend pour le collage.
   - « Longue » : une ligne par élève et par compétence, pour archiver ou trier dans un tableur.
     Trois colonnes peuvent s'y ajouter : « Code socle » (les domaines du socle commun auxquels
     la compétence se rattache), « Nombre de tâches » (combien d'observations comptent),
     « Dernière observation ».
4. **Format des niveaux** : « Chiffre LSU (1-4) » (choix d'office, celui du livret scolaire),
   « Libellé » (« Maîtrise satisfaisante ») ou « Sigle » (MI / MF / MS / TBM). L'aperçu suit ce
   choix.
5. « **Télécharger CSV** » (grisé si la classe n'a aucun élève).

Ensuite, selon l'ENT :

- **Pronote** : ouvrir le fichier dans un tableur, copier la grille élèves × compétences, puis,
  dans l'évaluation Pronote, « Récupérer les évaluations depuis le presse-papier ». L'évaluation
  Pronote doit avoir exactement autant de compétences que le fichier a de colonnes de niveaux. Le
  collage est réputé capricieux sur Mac (défaut de Pronote).
- **EcoleDirecte** : recopier les niveaux en lisant le tableau ; il n'y a pas d'import.
- **Sacoche** : créer une fois six items d'évaluation, puis saisir les niveaux à la main.

Une fois la saisie faite, **supprimer le fichier** de son ordinateur : il contient les noms et les
résultats d'élèves mineurs.

**L'élève et le parent** : rien ; ils ne voient pas cette page. L'élève voit son propre niveau sur
sa page de compétence.

**L'admin** : la page lui est refusée, comme le téléchargement.

### Les décisions et pourquoi

Décidé le 2026-06-11, après une étude des trois ENT :

- **Une aide à la saisie, pas une « intégration ENT »** : Pronote et EcoleDirecte n'ont pas d'accès
  ouvert, celui de Sacoche ne fait que lire, et EcoleDirecte a durci ses accès en 2025. Promettre
  un import automatique décevrait.
- **Un seul fichier pour tous les ENT**, pas un format par ENT : aucun n'a de format d'import de
  résultats à viser ; c'est au prof d'adapter, pas au code de suivre chaque version de chaque ENT.
- **« Large » d'office** : la première étude proposait « longue », mais le cas le plus courant est
  le collage dans Pronote, qui veut la grille ; partir de « longue » aurait obligé le prof à
  réorganiser le tableau avant de coller.
- **Le tableau à l'écran est le cœur** : avant lui, ces niveaux ne sortaient pas du tout de
  Chiphre. Le fichier reprend les mêmes niveaux que l'écran, lus de la même façon.
- **La période ne filtre rien** : Chiphre ne garde que le niveau actuel de chaque élève, pas son
  niveau trimestre par trimestre.
- **Les élèves sont reconnus par nom, prénom et classe** : Chiphre n'a pas l'identifiant national
  de l'élève (INE), et le collage Pronote se fait dans la fenêtre de l'évaluation, sans
  identifiant.
- **Le rattachement aux domaines du socle** a été vérifié sur le programme officiel de 2015
  (cycle 4) ; une première version rattachait tout au domaine 1, à tort.
- **Rien n'est gardé sur le serveur** : le fichier est fabriqué au moment du clic et n'est conservé
  nulle part ; un journal note seulement qu'un export a eu lieu (quel prof, quelle classe, combien
  d'élèves), sans aucun nom.
- **Le prof seul** : le compte admin est refusé, page comme fichier (2026-10-11), car ce sont des
  données nominatives d'élèves mineurs.
- **Écartés pour de bon** : le format XML du livret scolaire (LSU), l'envoi direct vers un ENT, la
  correspondance automatique avec les items de Sacoche (propres à chaque établissement).

### Ce qu'on pourrait améliorer

- Le bouton « Exporter les compétences » de la page d'analyse **ne garde pas la classe** : la page
  d'export s'ouvre sur la première classe de la liste, à rechoisir.
- **Pas de niveaux par trimestre** : impossible de retrouver le bilan de fin du premier trimestre
  une fois le deuxième commencé. Il faudrait garder une photo des niveaux à chaque fin de période.
- Prévus à la demande, jamais faits : un **récapitulatif PDF** par élève (utile surtout aux profs
  sous EcoleDirecte, qui recopient de toute façon), un **identifiant par élève** saisi par le prof
  si des homonymes gênent.
- L'aperçu **ne range pas les élèves par ordre alphabétique**, alors que le fichier le fait : les
  deux ne sont pas dans le même ordre. Et un niveau « insuffisante » a le même cercle vide qu'une
  compétence pas encore évaluée ; seul le chiffre dessous (1 ou —) les distingue.
- **Aucun test** ne vérifie la page ni le téléchargement lui-même, seulement la fabrication du
  fichier.
- Les marches à suivre dans les ENT datent de juin 2026 : elles peuvent avoir changé.

## À quoi ça sert

Le prof télécharge en **CSV** les niveaux des six **compétences mathématiques** (chercher, modéliser,
représenter, raisonner, calculer, communiquer — [CONTEXT.md](../../CONTEXT.md)) d'une classe, pour les
reporter dans son ENT. Aucun ENT n'accepte un import automatisé fiable depuis un outil tiers :
l'export **réduit la ressaisie**, il ne la supprime pas.

Page : `/dashboard/teacher/competences/export`, atteinte par l'entrée « Export des compétences » du
menu prof (`src/lib/config/dashboard-nav.ts`) ou par le bouton « Exporter les compétences » de la page
analytique d'une classe ([analytique-prof.md](analytique-prof.md)) ; ce bouton ne transmet pas la classe,
la page s'ouvre sur la première classe de la liste (`?class=<uuid>` la change).
La page montre un **aperçu** (le même tableau que le CSV) et des options ; le lien de téléchargement
appelle `GET /api/teacher/competences/export`.

## Ce que contient le fichier

Niveaux lus dans `student_competence_level` (élèves **actifs** de la classe, colonnes = lignes de
`math_competences`), échelle du socle commun (décret 2015-1929) :

| Interne (`niveau`) | `numeric` (LSU) | `label`                | `short` |
| ------------------ | --------------- | ---------------------- | ------- |
| `insuffisante`     | 1               | Maîtrise insuffisante  | MI      |
| `fragile`          | 2               | Maîtrise fragile       | MF      |
| `satisfaisante`    | 3               | Maîtrise satisfaisante | MS      |
| `tres_bonne`       | 4               | Très bonne maîtrise    | TBM     |

Cellule vide = pas encore évalué. L'export reflète l'**état actuel** : la **période** choisie ne sert
que d'étiquette dans le nom du fichier (`competences-<classe>[-<periode>]-<AAAA-MM-JJ>.csv`).

- **Disposition `large`** (défaut) : une ligne par élève — `nom ; prenom ; classe ; <compétences…>`.
  Format du collage dans Pronote.
- **Disposition `longue`** : une ligne par élève × compétence —
  `nom ; prenom ; classe ; competence_code ; competence_nom ; niveau`, plus en option `socle_code`,
  `task_count`, `derniere_observation` (ignorées en `large`).
- Élèves triés par « Nom Prénom » (collation française). UTF-8 **avec BOM**, séparateur `;`, fins de
  ligne CRLF, échappement RFC 4180.
- `socle_code` : domaines du socle par compétence, table figée `COMPETENCE_SOCLE_MAPPING` (BO 2015,
  cycle 4 ; domaine 1 rendu `D1.3`). Colonne de confort : aucun ENT ne l'exige.

## Carte du code

- `src/routes/api/teacher/competences/export/+server.ts` — Zod sur la query (`class_id` UUID,
  `disposition`, `niveau_format`, `socle` / `task_count` / `last_obs`, `period_label` ≤ 100), garde
  `requireTeacherOfClass`, réponse `text/csv` en pièce jointe, `Cache-Control: no-store`. Journal :
  `competences exported` (id du prof, de la classe, nombre d'élèves — pas de noms).
- `src/lib/server/competences/load-export-data.ts` — `loadClassCompetenceExport`, partagé par
  l'endpoint et la page : l'aperçu et le CSV ne peuvent pas diverger. Échoue bruyamment si une
  lecture échoue (un export tronqué ressemblerait à un export complet).
- `src/lib/server/competences/export-csv.ts` — `buildCompetencesCsv`, pur (aucun accès base).
- `src/lib/competences/niveau-format.ts` — `formatNiveau` (les trois formats).
- `src/lib/server/competences/socle-mapping.ts` — `COMPETENCE_SOCLE_MAPPING`, `formatSocleCell`.
- Page : `src/routes/(protected)/dashboard/teacher/competences/export/+page.server.ts` (classes et
  périodes viennent du layout prof ; `?class=<uuid>` choisit la classe) et `+page.svelte`
  (`MySelect`, `MyCheckbox`).

## Invariants

- Rien n'est stocké côté serveur : le fichier est produit à la volée.
- Données nominatives d'élèves mineurs (nom, prénom, classe, niveaux) : accès prof seulement (le compte
  admin est refusé, page comme endpoint, décision du 2026-10-11) ;
  la RLS de `student_competence_level` s'applique (client `locals.supabase` de l'appelant).

## Tests

`src/lib/server/competences/__tests__/export-csv.test.ts` (13) et `load-export-data.test.ts` (3),
unitaires avec base simulée. Pas de test de l'endpoint ni de la page.

## Marche à suivre côté ENT (guide prof)

- **Pronote** : pas d'API d'import. Disposition `large`, format 1-4 ; ouvrir le CSV dans un tableur,
  copier la grille élèves × compétences, puis dans l'évaluation Pronote « Récupérer les évaluations
  depuis le presse-papier ». Le nombre de colonnes doit égaler exactement celui des compétences de
  l'évaluation. Collage réputé peu fiable sur macOS (côté Pronote).
- **EcoleDirecte** : pas d'import de compétences par fichier ; l'export sert de feuille de saisie à
  recopier.
- **Sacoche** : l'import attend un fichier produit par Sacoche, l'API est en lecture seule. Créer une
  fois six items d'évaluation, exporter en `longue` / 1-4, saisir les niveaux à la main.

Rappeler au prof de supprimer le fichier de son poste une fois la saisie faite.

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.
