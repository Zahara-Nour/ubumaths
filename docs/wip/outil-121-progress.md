---
title: Lot d'outils 121 — ranger une série en Préparation d'un modèle de chapitre
date: 2026-12-12
status: phase 0 proposée, en attente de David
---

# Lot `121` : ranger une série en Préparation

## Reprendre ici

_Mis à jour le 2026-12-12, avant la PR._

- **État** : phase 0 version 2 validée (Saisie par défaut, forme écrite dans le fichier) ; outil codé, tests
  verts, essai local en écriture fait (série rangée en Préparation du modèle et du chapitre lié, visible à
  l'écran côté prof) · **Prochaine action** : revue, PR, merge, puis ligne 121 au § 4 « Livré » ·
  **En attente de David** : rien · **Pièges en cours** : les modèles d'essai locaux n'ont pas de section
  « Préparation » (ceux de la prod en ont six, skill `chapitres-niveau`) ; la liste de Préparation du ch. 1
  de Tle spé est à recomposer en séries neuves (`/series-chapitre`) · **Worktree / branche** :
  `../ubumaths-wt-outil-121`, `feat/outil-121`.

## Réalisation (2026-12-12)

- `scripts/lib/series-chapitre.ts` : `section: "Préparation"` (série sans type, notion, groupe ni partie),
  `form` facultative pour elle seule (`formeDe` → Saisie), `niveauxPreparation` (`niveauxAcceptesDe`),
  `sectionPreparation` (zéro ou deux sections → refus).
- `creer-series-chapitre.ts` : rattachement avec `section_id` de la Préparation du modèle et `section_order`
  suivant (max des cinq tables de contenu) ; relance : déjà rattachée → sautée, rangée ailleurs → signalée.
- Essai local (copie du fichier, modèle « Récurrence et limites de suites (essai) », section Préparation
  ajoutée à la main) : refus sans section, puis écriture, relance sans effet ; la diffusion range la série
  dans la Préparation du chapitre de classe lié ; capture prof : série en Préparation, Saisie, hors du bloc.
- Skill `series-chapitre` § Préparation réécrite (séries neuves, syntaxe du fichier).

## Outil

N° 121 d'`outils-manquants.md` : `scripts/series/creer-series-chapitre.ts` ne range une série qu'au bloc
« Je vérifie que j'ai compris » ; il faut pouvoir rattacher au modèle de chapitre, dans sa section
**Préparation**, des séries **déjà publiées d'un autre niveau** (prérequis). Premier usage : chapitre 1 de
Tle spé (récurrence et limites de suites), cinq séries de 1re spé validées le 2026-12-12
(`terminale-spe-progress.md` § « Préparations à revoir »).

## Ce que dit le code (2026-12-12)

- Les séries de 1re spé visées sont **typées** (`applications`, `course`, `algorithms`) : rattachées telles
  quelles, elles seraient sorties de la Préparation et mises dans le bloc « Je vérifie que j'ai compris » du
  chapitre de Tle, dans le tableau élèves × séries du prof, mêlées aux parties de Tle.
- La section du modèle suit déjà dans les chapitres liés (trigger de diffusion : `section_id` du modèle →
  section liée du chapitre). Rien à faire de ce côté.
- Le script n'écrit aujourd'hui aucune section (`section_id` nul = « Non classé », sans effet pour une série
  typée, qui part au bloc).

## Phase 0, version 2 (proposée le 2026-12-12)

David (2026-12-12) : « pourquoi reprendre des séries faites pour le niveau antérieur ? pourquoi ne pas en
refaire de nouvelles, non exhaustives, mais adaptées au nouveau chapitre ? » → validé (« oui »). La
Préparation = **séries neuves du chapitre, sans type**, composées de modèles du niveau antérieur. La
version 1 (rattacher les séries de 1re, règle « autre niveau → hors du bloc », migration du lien sans
compte) est **abandonnée** ; la liste de Préparation validée le matin pour le ch. 1 de Tle spé est à
recomposer.

**Nominal.** Dans le fichier du chapitre, une série porte `"section": "Préparation"`, sans type, sans
notion, groupe ni partie :

```json
"niveauxPreparation": ["1_SPE"],
"series": [
  { "title": "Term Spé · Préparation · Ce qu'il faut savoir de 1re", "section": "Préparation",
    "form": "typing", "items": [ … modèles de 1re spé … ] },
  …
]
```

Le script l'enregistre (niveau du chapitre), la rattache au modèle de chapitre **rangée dans sa section
« Préparation »**, après ce qui y est déjà, puis la publie dans les chapitres liés, comme les autres. Ses
modèles peuvent être du niveau du chapitre ou d'un niveau de `niveauxPreparation` (ce champ ne vaut que pour
les séries de Préparation ; les séries du bloc gardent `niveauxAcceptes`).

**Limite.** Relance : série déjà rattachée → sautée. Série déjà rattachée mais rangée ailleurs (le prof l'a
déplacée dans l'appli) → signalée, laissée où elle est.

**Erreurs (rien n'est écrit).** Série de Préparation avec un type, une notion, un groupe ou une partie ;
modèle d'un niveau ni du chapitre ni de `niveauxPreparation` ; modèle de chapitre sans section
« Préparation », ou avec deux ; `section` autre que « Préparation ».

**Question** : forme de lancement des séries de Préparation — écrite dans le fichier, série par série,
recommandation **Saisie** (comme les Applications) ?

## Phase 0, version 1 (abandonnée)

**Nominal.** Dans le fichier du chapitre (`scripts/series/chapitres/T_SPE-suites.json`), une liste à part :

```json
"preparation": [
  { "id": "<id de la série>", "titre": "1ère Spé · Sens de variation · Applications" },
  …
]
```

`creer-series-chapitre.ts` (simulation puis `--publier`) : chaque série de la liste est **rattachée au modèle
de chapitre, rangée dans sa section « Préparation »**, dans l'ordre du fichier, après le reste ; puis publiée
dans les chapitres liés, comme les autres. La série n'est **ni copiée ni modifiée** : c'est la même que celle
de 1re (un élève qui l'a faite en 1re la retrouve telle quelle). Exemple d'élève : en Tle, en ouvrant le
chapitre « Récurrence et limites de suites », Léa voit en haut, sous « Préparation », « 1ère Spé · Seuil ·
Algorithmes » et peut la lancer ; elle ne la voit pas dans « Je vérifie que j'ai compris ».

**Limite.** Relance : une série déjà rattachée est sautée (comme aujourd'hui). Une série de la liste déjà
rattachée au modèle **hors** Préparation : signalée, pas déplacée. Le prof a renommé la section
« Préparation » du modèle : le script la trouve quand même ? → non, il refuse (voir erreurs) ; on renomme
dans le fichier ou dans l'appli.

**Erreurs (rien n'est écrit).** Id inconnu ; titre du fichier différent de celui de la base ; série non
publiée par le professeur ; modèle de chapitre sans section « Préparation » (ou deux) ; série présente à la
fois dans `series` et dans `preparation`.

**Question 1 — que fait l'appli d'une série typée rangée en Préparation ?**

- **(a) recommandé** : une série typée **d'un autre niveau que le chapitre** reste dans sa section (pas de
  bloc « Je vérifie », pas de colonne dans le tableau élèves × séries). Aucune migration ; la règle se lit
  dans les données (niveau de la série ≠ niveaux du modèle / de la classe).
- (b) une série typée rangée **dans une section** reste dans sa section, quel que soit son niveau. Aucune
  migration, mais change le sens d'un rangement que le prof a peut-être déjà fait (à mesurer en prod).
- (c) une case par rattachement (« hors du bloc »), écrite par le script : migration additive, la plus
  explicite.

**Question 2 — forme de lancement** : flash-cards (forme par défaut des séries de chapitre), ou celle écrite
dans le fichier pour chaque série ? Recommandation : flash-cards par défaut, `form` facultatif par ligne.

### Réponse de David (2026-12-12)

Question 1 : **(a)**, reformulée en mots simples et validée (« oui ») : « une série de 1re dans un chapitre de
Tle reste là où on l'a rangée (donc en Préparation) et ne va pas dans « Je vérifie » : dans le bloc d'un
chapitre ne vont que les séries du niveau de ce chapitre. » Question 2 : sans réponse, reposée.

### Où la règle s'applique (relevé du 2026-12-12)

Quatre lectures décident « bloc ou section » par `seriesType !== null` : `listChapterSeries`
(élève, prof, tableau élèves × séries), `loadTemplatePreview` (aperçu du modèle), page
`contenu/templates/[templateId]` (éditeur du plan du modèle), lien de consultation sans compte
(`course-share-tokens.ts`, fonction SQL de `20261201152640_lien_cours_bloc_du_chapitre.sql`). Niveau du
chapitre : `classes.grade` (nullable) ou `chapter_templates.grades`. Niveau absent → règle d'aujourd'hui.
⚠️ La fonction SQL du lien sans compte ne rend pas le niveau de la série : y appliquer la règle demande une
migration (question 3 posée à David).

Question d'accès : personne ne lit rien de neuf — les séries de 1re sont déjà publiées, le rattachement les
montre aux élèves des classes liées au modèle de Tle (aujourd'hui aucune).
