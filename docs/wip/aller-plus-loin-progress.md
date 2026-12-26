# Chantier aller-plus-loin — exercices hors programme et fiche « Pour aller plus loin »

## Reprendre ici

_Mis à jour le 2026-12-26, les 52 chapitres sont écrits, tout est en brouillon._

- **État** : les 52 lots de [classiques-lots.md](classiques-lots.md) sont faits. En base (relevé du 2026-12-26) : 91 fiches,
  52 « Grands classiques » et 39 « Pour aller plus loin », toutes en brouillon, dans aucun modèle de chapitre ni aucune classe.
- **Prochaine action** : (a) finir la PR des sources de 1re spé (branche ci-dessous, commitée et poussée, PR pas ouverte) : revue
  `code-reviewer` de `scripts/classiques/corriger.ts` lancée le 2026-12-26, la relancer si son résultat est perdu ; PR, CI,
  `pr:merger`, puis donner à David la commande de report (journal, « Sources des énoncés »). (b) Après le report, refaire les
  images de la page de relecture. (c) Lire ses réponses : artefact `745b0643-34c8-48b0-9f1d-73eec8e2e372`
  (<https://claude.ai/artifact/FNME3eeVyjGm6B4FWMH5gm>), collection `avis` (`etat` ok ou revoir, `note`), corriger, niveau suivant.
- **En attente de David** : (1) relire la page de 1re spé, un niveau à la fois ; (2) lancer le report des lignes « Source » de
  1re spé en base (30 exercices, `scripts/classiques/corriger.ts`, commande au journal) ; (3) « La datation au carbone 14 » :
  la phrase « En réalité, la mesure indique une proportion comprise entre 52 % et 54 % » est fausse (mesure publiée : 4550 ans
  BP, soit environ 57 % ; 53 % correspond à l'âge corrigé), reformulation proposée.
- **Chercher un doublon** : dans `exercise_versions.variations` ; `exercises.search_text` ne contient que le titre et la source.
- **Pièges** : la base refuse la case « Hors programme » et un point du programme ensemble : retirer les points d'abord.
  Défauts du PDF contournés dans les textes : V372 à V374 (`v_nu_n`, `\phantom`, `\varphi`). Un même titre de fiche
  (« Suites · Grands classiques ») est permis à deux niveaux, pas deux fois au même niveau.
- **Worktree / branche** : `../ubumaths-wt-aller-plus-loin-sources`, `fix/aller-plus-loin-sources-1spe`.

## But

Donner aux élèves demandeurs des exercices qui dépassent le programme de leur classe (préparer l'année
suivante, savoir-faire d'anciens programmes, recherche), sans brouiller les fiches au programme.

## Décisions (David, 2026-12-24)

| Sujet                   | Décision                                                                                                                                     |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| Où vont ces exercices   | Une **fiche séparée** « Pour aller plus loin », par chapitre qui s'y prête                                                                   |
| Qui la voit             | **Toute la classe**, en libre accès dans le chapitre                                                                                         |
| Rangement dans la fiche | **Par but** : « Vers la Terminale » (l'année suivante du niveau), « Au-delà du programme »                                                   |
| Grands classiques       | Les outils du programme suffisent → fiche **« Grands classiques »** (à part, trop long pour Applications) ; sinon → « Pour aller plus loin » |

Aller plus loin est un rapport entre l'exercice et la classe, pas une propriété de l'exercice : un
exercice de Terminale donné en 1re reste un exercice de Terminale, marqué « possible aussi en 1re spé »
quand son énoncé suffit à un élève de 1re (règle du 2026-12-24).

## Phase 0 — comportements validés (David, 2026-12-24)

**Exercice**

1. Case **« Hors programme »**, avec une note facultative visible par le prof seul (« programme de 2012 »).
2. Case cochée : niveau choisi à la main par « Possible aussi en… » ; l'avertissement « pas encore relié » disparaît.
3. Case cochée sans niveau : enregistrement refusé, message clair.
4. Un exercice hors programme ne porte aucun point du programme (il ne compte jamais dans le suivi) ; cocher
   la case sur un exercice qui en a demande de les retirer d'abord.
5. Un exercice de l'année suivante **n'est pas** hors programme : il garde son niveau calculé. Dans une fiche du niveau
   d'avant, il porte en plus « possible aussi en… », et son énoncé explique toute la notion nouvelle (David, 2026-12-24).
6. Tag **« grand classique »**, indépendant de la case, avec une mention visible par l'élève sur l'exercice.

**Fiche « Pour aller plus loin »**

7. Nouvelle catégorie de fiche ; mention « Facultatif » ajoutée, puis retirée à la demande de David (2026-12-24).
8. Deux sections : « Vers la Terminale » (ou l'année suivante) et « Au-delà du programme ».
9. Dans le chapitre : rangée après les autres fiches, ouverte à toute la classe ; dans « Mon travail »
   seulement si elle est donnée à des élèves choisis.

**Fiche « Grands classiques »**

10. Les grands classiques faisables avec les outils du programme, d'après une liste validée par David ; fiche à
    part depuis le 2026-12-24 (ils étaient d'abord prévus dans la fiche Applications).

**Évaluation écrite**

11. Y ajouter un exercice hors programme affiche un avertissement, sans bloquer.

## Question d'accès (PR 2, tranchée par David le 2026-12-24)

Qui pourra lire quoi, qu'il ne pouvait pas lire avant ? La case « Hors programme » se lit avec l'exercice (élève
compris) ; la **note**, par l'auteur de l'exercice et l'admin seulement, donc hors de la ligne `exercises`.

## Plan de la PR 2 (relevé du code, 2026-12-24)

- **Base** : `exercises.off_programme` (faux par défaut), refusé sans niveau dans `extra_grades` (comportement 3) ;
  table de la note (une ligne par exercice, RLS auteur et admin) ; refus dans les deux sens entre la case et
  `exercise_curriculum_points` (4), messages sans accent (PostgREST) ; vue `exercise_levels` : hors programme → aucun
  niveau calculé ni nœud signalé, les niveaux viennent de `extra_grades` (2).
- **À relire avant le SQL** : la recherche filtrée (`20261221221812`, `20261222150345`), qui lit le niveau.
- **Code** : `src/lib/exercises/level.ts`, `src/lib/server/exercise-levels.ts`, `ExerciseForm`, `ExerciseLevelField`,
  `ExerciseLevelWarning`, Zod (`validation/exercises.ts`, `validation/backup.ts`, `exercises/validation.ts`), sauvegarde
  (`admin/exercise-backup.ts` et `-placement.ts`), `exercise-import-export.ts`, API `teacher/curriculum/exercise-tags`.
- **Écran** : mention « Grand classique » pour l'élève d'après le tag (6) ; avertissement à l'ajout dans une évaluation (11).
- **Revue** : `code-reviewer` + `security-auditor` (RLS). ADR 0058 à amender, `CONTEXT.md` à compléter.

## Grands classiques de « Suites » en 1re spé (validés par David le 2026-12-24)

Relevé : fiche « Suites · Applications » (13 exercices), énoncés de toute la banque, programme de 1re spé.

- **Déjà dans la fiche** : « La légende de l'échiquier » ; peut-être « Balle qui rebondit » et « Pyramide de gobelets ».
- **À écrire, outils de 1re (Applications)** : flocon de Koch, tours de Hanoï, lapins de Fibonacci, Syracuse, somme des
  carrés et des cubes, emprunt à annuités constantes, Achille et la tortue, Sierpiński, carrés emboîtés, poignées de main.
  Hanoï, Syracuse et Fibonacci existent en modèles de questions, pas en exercices.
- **À écrire, vers la Terminale** : méthode de Héron, série harmonique, Archimède et π, première récurrence.
- **À écrire, au-delà du programme** : formule de Binet, récurrences linéaires d'ordre 2, suites homographiques.
- **Décision de David** : écrire tous ceux de la liste, pas une sélection (remplace « deux ou trois » du comportement 10
  pour ce chapitre). « La légende de l'échiquier » reçoit la mention.

## Industrialisation — phase 0 validée par David le 2026-12-24

Demande de David : un skill, et plusieurs chantiers en parallèle pour tous les chapitres de tous les niveaux du lycée.
Relevé (prod) : 52 modèles de chapitre au lycée (2de 14, 1re gén. 6, 1re spé 8, Tle spé 14, Tle comp. 10), 51 restants ;
aucun en Tle expertes ni en techno (`/chapitres-niveau` d'abord).

1. **Listes par niveau, avant de lancer** : une page par niveau, tous les chapitres, classiques et sujets « Pour aller
   plus loin » ; un classique n'est rangé que dans un chapitre, tous niveaux confondus. David valide la page.
2. **Tableau de répartition** `docs/wip/classiques-lots.md` : un chapitre par ligne, réservé par un commit poussé.
3. **Skill `/classiques-chapitre`** : un chapitre = une session, de la liste validée aux fiches en brouillon.
4. **Script commun** : remplace `create-suites-classiques-1spe.ts` (803 lignes) ; ce qui est propre au chapitre passe
   dans son dossier `data/fiches/…`. Un chapitre n'ajoute alors que des données.
5. **Lanceur** sur le modèle de `pnpm outils lancer` (`scripts/lots/effets.ts` réutilisable) ; trois sessions à la fois.
6. Un chapitre sans matière n'a qu'une fiche, ou aucune. Terminale : « Vers le supérieur » au lieu de « Vers la Terminale ».

## Découpage

- [x] **PR 1** — catégorie de fiche, mention à l'écran et au PDF, rangement dans le chapitre (7, 8, 9)
- [x] **PR 2** (#4539) — case, note, niveau, points, tag « grand classique », avertissement en évaluation (1 à 6, 11)
- [x] **Pilote** — « Suites » en 1re spé : liste des grands classiques, fiche « Pour aller plus loin » (10) ; relecture de David
- [x] **Industrialisation** — script commun, skill, tableau de répartition, lanceur
- [x] Autres chapitres, niveau par niveau (52 lots, 2026-12-26) ; les sections « Pour aller plus loin » existantes restent
      dans leurs fiches
- [ ] Relecture et publication des 91 fiches (David), rangement dans les modèles de chapitre, clôture

## Journal

### PR 1 — catégorie de fiche (#4532, 2026-12-24)

- `going_further` dans `worksheets.category`. Mention par `optionalNotice` : page de l'élève, fiche ouverte par un
  lien (cours, cahier de texte), PDF (tous styles, copie du prof comprise). Rien sur Réponses et Corrigé.
- Tests rouges avant le code et la migration (base : 23514), verts après.
- **Rang dans le chapitre** (comportement 9) : aucun code. Une fiche ajoutée se met déjà en dernier, et l'ordre du plan
  reste celui du prof ; une fiche ajoutée plus tard passe donc après, à déplacer à la main.
- **Sections** (comportement 8) : posées à la rédaction de la fiche (pilote), pas créées d'office.
- Revues : sécurité sans finding bloquant ; code, un oubli corrigé (les deux pages ouvertes par un lien).

### PR 2 — hors programme et grand classique (2026-12-24)

- Migration `20261224070502`. Preuve : 18 tests d'intégration rouges sans elle, verts avec elle et le code.
- L'avertissement (11) est un bandeau permanent sur l'évaluation écrite, pas un message à l'ajout : il reste vrai
  quand on coche la case plus tard. Il ne concerne ni l'examen blanc ni les autres types.
- « Grand classique » : un visiteur sans compte ne lit pas les tags, donc ne voit pas la mention ; accès non élargi.
- La note n'est pas dans l'export d'un exercice (fichier qui se partage), seulement dans la sauvegarde admin.
- Écran vérifié : `e2e/verifs/exercices-hors-programme.spec.ts` (éditeur, évaluation, élève au téléphone).
- Revue sécurité : aucun bloquant ; trois preuves d'accès ajoutées.
- Revue de code : rien d'important. Corrigé : refus en français à l'import. Laissé : une sauvegarde antérieure à la case,
  restaurée sur un exercice devenu hors programme, peut être refusée (signalé au compte rendu, rien n'est perdu).
- CI, premier passage : deux rouges, corrigés. Le déclencheur des points passait avant la garde des règles (ordre
  alphabétique des noms) : renommé. La table des notes n'était pas classée pour la base locale : jamais copiée.

### Industrialisation — outillage (2026-12-24)

- `scripts/classiques/` : `plan.ts` (lecture du dossier, sans base), `creer.ts` (simulation, `--essai-local`, `--publier`),
  lanceur. Le tableau de lots de `pnpm outils` est devenu commun (`scripts/lots/tableau.ts`) ; ses tests n'ont pas changé.
- Contrôles neufs : un point qui dépasse le niveau est refusé dans « Grands classiques », et l'inverse dans « Pour aller
  plus loin » ; doublon de titre cherché dans toute la banque ; titre composé comparé au plan dès la simulation.
- Données du pilote passées au nouveau format (`data/fiches/classiques-1spe-suites/`) ; ses deux scripts sont retirés.
  Essai local : 17 exercices écrits, relus, défaits. Simulation sur la prod : refuse les 17, déjà en base.
- **Trouvé en route** : le pilote n'avait posé ni thème (filtre Thèmes aveugle) ni titre anglais d'exercice.
  Rattrapage : `completer-pilote-suites.ts`.
- Revue de code : un défaut corrigé (un échec pendant le marquage des exercices déjà en base laissait des mentions sans le
  dire) ; `--essai-local` passe désormais par ce chemin.
- **Règle de niveau** (David, 2026-12-24) : une fiche de 1re ne contient que ce qu'un élève de 1re peut faire seul. Posée
  dans l'ADR 0058, la skill et le script (`explique` obligatoire dans `plus-loin/plan.json`).
- Relecture des 13 exercices concernés : les 4 du pilote expliquent tout ; 7 des 9 exercices des sections « Pour aller plus
  loin (terminale) » se font avec les outils de 1re et restent « 1re spé » ; « Dériver une fonction composée avec une
  fonction affine » `4c1eea1a` et « Parité et périodicité » `e4ea47ab` reçoivent une explication et leurs points de Terminale
  (`scripts/classiques/marquer-possible-aussi-1spe.ts`, lancé par David).

### Sources des énoncés de 1re spé (2026-12-26)

- La règle « les sources sont écrites dans l'exercice » date du 2026-12-26, après l'écriture de la 1re spé : 34 lignes
  « Source » ajoutées à 30 exercices, dans chaque version et les deux langues. Un simple nom (formule de Binet, flocon de
  Koch) n'est pas un fait à sourcer.
- Report en base : `pnpm tsx scripts/classiques/corriger.ts --avant a28fbe09fe data/fiches/classiques-1spe-* --publier`.
  Simulation sur la prod : 30 à écrire, aucun retouché depuis sa création. Essai local : écriture, rejeu sans effet, refus
  d'un texte retouché.
- Les fiches de Terminale spé, de 2de et de Terminale comp. ont été écrites en grande partie avant la règle : même passage à
  faire à la relecture de chaque niveau.
- Références confirmées en ligne en partie seulement. De mémoire, à vérifier : Kepler, L'Hôpital, Pappus, Robson, Delambre,
  Al-Khwârizmî, Cardan, Bombelli, Aristote, Archimède, Héron, Plofker.
- Carbone 14, question 5 guidée, reformulation proposée à David (sans réponse) : « Une mesure n'est jamais exacte. On suppose
  maintenant que la proportion est comprise entre 52 % et 54 %. » Calculs et corrigé inchangés ; français et anglais.
- **Page de relecture, recette** : par exercice et variante, `WorksheetGenerator` (énoncé, corrigé), page Typst de 10,5 cm sans
  en-tête, `compile-prod.mjs`, `pdftoppm`, WebP, un JSON d'images par fiche (`w/<id>.json`) ; capacité `db`, accès propriétaire.
  Scripts hors du dépôt, dans le scratchpad de la session du 2026-12-26 (`gen/`), qui peut disparaître.
