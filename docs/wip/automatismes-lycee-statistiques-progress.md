# Chantier « automatismes-lycee-statistiques » — automatismes officiels du lycée, bloc « statistiques »

> Sixième bloc de la couverture des automatismes officiels de 2de, 1re et Tle, sur le modèle du bloc du calcul
> ([journal archivé](../archive/wip/automatismes-lycee-calcul/automatismes-lycee-calcul-progress.md)) et du bloc
> de la géométrie ([journal archivé](../archive/wip/automatismes-lycee-geometrie/automatismes-lycee-geometrie-progress.md)).
> Skill `automatismes` ; idées reprises d'ailleurs : rubrique « Statistiques » des automatismes de 1re (codes
> `1A-S`, 36 exercices), réservée le 2026-12-01 dans [idees-ailleurs-repartition.md](idees-ailleurs-repartition.md).

## Reprendre ici

_Mis à jour le 2026-12-01, après #3579._

- **État** : renvois en prod (§ 5), gros lot en cours d'écriture (§ 6) · **Prochaine action** : rejouer les
  quatre scripts, revue `code-reviewer` (Opus), essai en base locale, PR des fichiers · **En attente de David** :
  rien · **Pièges en cours** : journal tenu sur `main` (doc pure) · **Worktree / branche** :
  `../ubumaths-wt-automatismes-lycee-statistiques-lot`, `feat/automatismes-lycee-statistiques-lot` ; l'ancien
  `../ubumaths-wt-automatismes-lycee-statistiques` (`docs/…`, rien à pousser) est à retirer.

## 1. Cadrage

Celui des automatismes du lycée, déjà tranché : [couvrir-un-niveau.md § 3, « Automatismes du
lycée »](../pratiques/couvrir-un-niveau.md) (2de, 1re et Tle d'un coup ; ligne du BO par ligne ; verdicts ✅
renvoi / ⚙ point neuf / hors programme / rien ; un seul niveau par modèle ; un seul gros lot ; fiche
d'automatismes hors chantier). Rien n'est recopié ici.

## 2. Relevé

Fait le 2026-12-01 : [automatismes-lycee-statistiques-releve.md](automatismes-lycee-statistiques-releve.md).
Six lignes (trois en 2de, trois en 1re), toutes renvoyées et couvertes ; 13 exercices couverts, 19 cas en plus
(variations de 13 publiés), 2 modèles neufs (S02-6, S01-11), S01-6 hors programme possible, 2 exercices qui
attendent un outil (barres empilées, second axe vertical). Aucun point ⚙. Six points voisins hors des listes
du lycée : 2-371, 2-479, 2-480, 4-041, 5-080, 5-079.

## 3. Structure tranchée (David, 2026-12-01)

- **S1 — renvois** : 2-371 (moyenne après ajout ou retrait d'une valeur) et 2-479 (médiane, même chose) ajoutés
  aux six listes (2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP). Refusés : 4-041, 5-080, 2-480, 5-079 (restent hors
  des listes du lycée).
- **S2 — hors programme** : un modèle neuf de 2de, sans point : histogramme à classes inégales (S01-6).
- **S3 — outils** : barres empilées et second axe vertical vont dans `outils-manquants.md` (n° 82 et 83) ; S01-10
  et S01-12 restent hors du lot.
- **S4 — modèles neufs** : A (deux séries brutes, même moyenne, même médiane ; S02-6) et B (taux d'évolution lu
  sur une courbe ; S01-11). ⚠️ A annoncé « de 2de » : seul 4-040 le porte, il sera de 4e (dit dans la fiche N1).

## 4. Phase 0 (2026-12-01)

Page à cocher : <https://claude.ai/artifact/EzChdPNM1NCV4F7q1W45A6> (base `verdicts`, une entrée par fiche) ;
copie : [automatismes-lycee-statistiques-fiches.md](automatismes-lycee-statistiques-fiches.md), générée avec la
page par `questions/automatismes-lycee-statistiques-fiches.py` (gabarit : page de la phase 0 de la géométrie).
N1 deux séries brutes (4e, 4-040, 3 var.) · N2 taux d'évolution lu sur une courbe (2de, 2-367, 3 var.) · N3
histogramme à classes inégales (2de, hors programme, 2 var.) · P1 à P12 : 18 variations de 12 modèles publiés ·
R rien. Question d'accès : personne ne gagne d'accès (listes = contenu du BO, déjà lisibles par tous).

Verdict de David (2026-12-01) : « je valide », les 16 fiches telles quelles, question d'accès comprise (personne
ne gagne d'accès).

## 5. PR de référentiel (2026-12-01)

Worktree `../ubumaths-wt-automatismes-lycee-statistiques-ref`, branche `feat/automatismes-lycee-statistiques`.
Migration `20261201191229_automatismes_lycee_statistiques_renvois.sql` : 2-371 et 2-479 dans les six listes (12
lignes), gardes « présents, non archivés, sans référence », rollback en commentaire. Prod relue par MCP avant :
les deux points actifs, dans aucune liste. Test `automatismes-lycee-statistiques-renvois.test.ts` vu rouge sans
l'`insert` (2 échecs), vert avec ; fixtures des six seeds, compteur 1gen 163 → 165. Intégration ciblée : 17
fichiers, 103 tests verts.
Revues : `security-auditor` (0 bloquant, 0 moyen ; mineurs laissés comme pour la géométrie : `lock_timeout` sans
effet sous `db push`, rollback qui efface toutes les références des deux points) et `code-reviewer` (aucun
finding bloquant).

#3579 mergée le 2026-12-01 ; `db:migrate` joué (seule migration en attente, relevé par `migration list
--linked`), 12 renvois vérifiés en prod par MCP (2-371 et 2-479 dans les six listes).

## 6. Gros lot (commencé le 2026-12-01)

- Worktree `../ubumaths-wt-automatismes-lycee-statistiques-lot`, branche `feat/automatismes-lycee-statistiques-lot`.
- Douze publiés réservés dans `idees-ailleurs-repartition.md` (2befc568f4) et exportés de prod (lecture seule,
  nombres de variations identiques à la prod) : `scripts/questions/automatismes-lycee-statistiques-publies/`
  (commit 1533d159c5, non poussé).
- Quatre agents `pedagogy-expert` (Sonnet), un script chacun : `-neufs` (N1 à N3), `-publies-a` (P1 à P4),
  `-publies-b` (P5 à P8), `-publies-c` (P9 à P12). `-publies-c` rendu : 4 fichiers importables (49, 28, 43, 23
  specs), 5 variations ; rendu à l'écran pas encore vu.
