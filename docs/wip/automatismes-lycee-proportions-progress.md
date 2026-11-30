# Chantier « automatismes-lycee-proportions » — automatismes officiels du lycée, bloc « proportions et pourcentages »

> Deuxième bloc de la couverture des automatismes officiels de 2de, 1re et Tle, sur le modèle du bloc du calcul
> ([journal archivé](../archive/wip/automatismes-lycee-calcul/automatismes-lycee-calcul-progress.md)). Skill
> `automatismes` ; idées reprises d'ailleurs : rubrique « Proportions et pourcentages » des automatismes de 1re
> (codes `1A-R`, 19 exercices), réservée le 2026-11-30 dans [idees-ailleurs-repartition.md](idees-ailleurs-repartition.md).

## Reprendre ici

_Mis à jour le 2026-11-30, chantier ouvert._

- **État** : fiches validées (§ 4), PR de référentiel en cours (§ 5) · **Prochaine action** : revues, PR,
  merge, `db:migrate`, puis gros lot (étape 5) · **En attente de David** : rien · **Pièges en cours** :
  aucun · **Worktree / branche** : `../ubumaths-wt-automatismes-lycee-proportions`,
  `feat/automatismes-lycee-proportions-renvoi`.

## 1. Cadrage

Celui des automatismes du lycée, déjà tranché : [couvrir-un-niveau.md § 3, « Automatismes du
lycée »](../pratiques/couvrir-un-niveau.md) (2de, 1re et Tle d'un coup ; ligne du BO par ligne ; verdicts ✅
renvoi / ⚙ point neuf / hors programme / rien ; un seul niveau par modèle ; un seul gros lot ; fiche
d'automatismes hors chantier). Rien n'est recopié ici.

## 2. Relevé

Fait le 2026-11-30 : [automatismes-lycee-proportions-releve.md](automatismes-lycee-proportions-releve.md) (2 lignes
de 2de, reprises par toutes les listes ; 19 exercices de l'autre plateforme lus par 2 agents, verdicts décisifs
relus dans le code). Un seul point d'automatisme dans le bloc (2-490) ; 2-375 (2de, `5b3bef9f`) porte le bloc
mais n'est dans aucune liste.

Questions de structure posées à David (S1 renvoi 2-375, S2 aucun point ⚙, S3 taille du lot).

## 3. Structure tranchée (David, 2026-11-30)

- **S1 — renvoi** : 2-375 ajouté aux sept listes (2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP, T_TECHNO).
  Question d'accès : personne ne lit rien de neuf.
- **S2 — aucun point ⚙**. Conséquence de la règle du tag, dite à David dans la page de phase 0 : 2-375 est sous
  « Statistiques > effectifs et fréquences », donc seuls les modèles rangés là le portent ; les deux modèles
  neufs de calcul de pourcentages vont sur 4-056 (4e, déjà dans les sept listes).
- **S3 — lot plus large** : les idées de collège écartées sont reprises. Relevé fait : R02-6 (croissants) est
  déjà `3cfccd63` v0, R02-5 (tableau) n'apporte que le coefficient décimal → une variation de `44a3062b` (4e).

## 4. Phase 0 (2026-11-30)

Page à cocher : <https://claude.ai/artifact/QnEJGyAfcVMVUvnHWcRfQB> (base `verdicts`, une entrée par fiche) ;
copie : [automatismes-lycee-proportions-fiches.md](automatismes-lycee-proportions-fiches.md). N1 comparer des
proportions (2-375, niveau 2) · N2 reconnaître les calculs de p % de N et N3 comparer des p % de N (4-056,
niveau 4) · P1 `39b4823d` (3 var.) · P2 `5b3bef9f` (3) · P3 `11f91d46` (2) · P4 `44a3062b` (1) · R rien.
**Verdict (David, 2026-11-30, « je valide »)** : les 8 fiches telles qu'écrites.

## 5. PR de référentiel (2026-11-30)

- Migration `20261130192051_automatismes_lycee_proportions_renvoi` : 2-375 dans les sept listes (2, 1_SPE,
  1_GEN, 1_TECHNO, T_SPE, T_COMP, T_TECHNO) ; gardes (2-375 présent, sans référence avant) ; rollback écrit.
- Test `automatismes-lycee-proportions-renvoi.test.ts` (6 cas) ; vu rouge en retirant T_TECHNO de la migration.
  Migration inscrite dans `later-migrations.ts` ; fixtures des sept seeds de lycée complétées (une référence
  chacune), comptes de 1gen (152) et ttechno (127). Aucun point neuf : bornes inchangées.
- Revues : `security-auditor` sans bloquant ni moyen (policies de la table inchangées, lecture publique voulue :
  contenu du BO) ; mineur repris : le commentaire du rollback dit qu'il efface aussi une référence ajoutée à la
  main plus tard. `code-reviewer` sans défaut (LATER, fixtures, anciens tests grepés : aucun ne compte 2-375).
