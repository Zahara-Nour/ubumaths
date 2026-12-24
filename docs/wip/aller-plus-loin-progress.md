# Chantier aller-plus-loin — exercices hors programme et fiche « Pour aller plus loin »

## Reprendre ici

_Mis à jour le 2026-12-24, ouverture du chantier._

- **État** : phase 0 validée par David (onze comportements ci-dessous). Rien de codé.
- **Prochaine action** : PR 1 (catégorie de fiche « Pour aller plus loin »), puis PR 2 (case « Hors programme », tag).
- **En attente de David** : la question d'accès de la PR 2 (§ Question d'accès), avant son SQL.
- **Pièges** : la ligne `exercises` est lue par les élèves : la note du prof ne peut pas y être une colonne simple.
  « Approfondissement » désigne déjà les points facultatifs du BO, « Classique » un format d'exercice.
- **Worktree / branche** : `ubumaths-wt-aller-plus-loin`, `feat/aller-plus-loin`.

## But

Donner aux élèves demandeurs des exercices qui dépassent le programme de leur classe (préparer l'année
suivante, savoir-faire d'anciens programmes, recherche), sans brouiller les fiches au programme.

## Décisions (David, 2026-12-24)

| Sujet                   | Décision                                                                                                |
| ----------------------- | ------------------------------------------------------------------------------------------------------- |
| Où vont ces exercices   | Une **fiche séparée** « Pour aller plus loin », par chapitre qui s'y prête                              |
| Qui la voit             | **Toute la classe**, en libre accès dans le chapitre, marquée facultative                               |
| Rangement dans la fiche | **Par but** : « Vers la Terminale » (l'année suivante du niveau), « Au-delà du programme »              |
| Grands classiques       | Critère : les outils du programme suffisent → fiche **Applications** ; sinon → « Pour aller plus loin » |

Aller plus loin est un rapport entre l'exercice et la classe, pas une propriété de l'exercice : un
exercice de Terminale donné en 1re reste un exercice de Terminale.

## Phase 0 — comportements validés (David, 2026-12-24)

**Exercice**

1. Case **« Hors programme »**, avec une note facultative visible par le prof seul (« programme de 2012 »).
2. Case cochée : niveau choisi à la main par « Possible aussi en… » ; l'avertissement « pas encore relié » disparaît.
3. Case cochée sans niveau : enregistrement refusé, message clair.
4. Un exercice hors programme ne porte aucun point du programme (il ne compte jamais dans le suivi) ; cocher
   la case sur un exercice qui en a demande de les retirer d'abord.
5. Un exercice de l'année suivante **n'est pas** hors programme : il garde son niveau calculé.
6. Tag **« grand classique »**, indépendant de la case, avec une mention visible par l'élève sur l'exercice.

**Fiche « Pour aller plus loin »**

7. Nouvelle catégorie de fiche ; mention « Facultatif : pas exigible cette année » à l'écran et sur le PDF.
8. Deux sections : « Vers la Terminale » (ou l'année suivante) et « Au-delà du programme ».
9. Dans le chapitre : rangée après les autres fiches, ouverte à toute la classe ; dans « Mon travail »
   seulement si elle est donnée à des élèves choisis.

**Fiche Applications**

10. Deux ou trois grands classiques par chapitre, faisables avec les outils du programme, d'après une liste
    validée par David.

**Évaluation écrite**

11. Y ajouter un exercice hors programme affiche un avertissement, sans bloquer.

## Question d'accès (PR 2, à trancher par David)

Qui pourra lire quoi, qu'il ne pouvait pas lire avant ? Proposé : la case « Hors programme » se lit avec
l'exercice (élève compris) ; la **note**, par l'auteur de l'exercice et l'admin seulement, donc hors de la
ligne `exercises`.

## Découpage

- [ ] **PR 1** — catégorie de fiche, mention à l'écran et au PDF, rangement dans le chapitre (7, 8, 9)
- [ ] **PR 2** — case, note, niveau, points, tag « grand classique », avertissement en évaluation (1 à 6, 11)
- [ ] **Pilote** — « Suites » en 1re spé : liste des grands classiques, fiche « Pour aller plus loin » (10) ; relecture de David
- [ ] Autres chapitres, après la relecture du pilote ; sort des sections « Pour aller plus loin » existantes
