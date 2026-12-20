---
title: Lot d'écarts programmes-1gen (D56, D57)
date: 2026-12-20
status: phase 0 posée, en attente de David
---

# Lot d'écarts `programmes-1gen`

## Reprendre ici

- **État** : PR 1 de D56 mergée (#4351, 2026-12-20) : migration `20261220085603`, points 1GEN-065 à 067
  reliés au chapitre 2410d7cc. **`db:migrate` pas encore joué.** Worktree et branche retirés.
- **Prochaine action** : `pnpm db:migrate` depuis le dépôt principal dès que David confirme la question
  d'accès (conditions 2 à 4 réunies : fixture rouge sans la migration, audit sans bloquant, additive).
  Puis PR 2 dans un worktree neuf : rattacher les modèles publiés des séries « Probabilité
  conditionnelle » et « Arbres pondérés » (`migration-rangement.ts`, `pointsAjoutes` + `niveauxAjoutes`,
  relevé en prod APRÈS le `db:migrate`). D57 : à barrer au registre comme « voulu » à la clôture.
- **En attente de David** : « personne ne gagne d'accès » pour la migration des trois points (posée le
  2026-12-20) ; la question d'accès de la PR 2 (modèles qui gagnent le niveau 1_GEN) viendra avant son SQL.
- **Pièges** : MCP Supabase de prod « Unauthorized » (2026-12-20) ; le script de rangement lit la prod par
  `.env`. `later-migrations.ts` : toute migration qui touche les points du lycée s'y ajoute en tête.
  L229 (garde de suppression sans `student_beasts`) inscrit, hors lot.
- **Worktree** : aucun pour l'instant (PR 2 : `../ubumaths-wt-ecarts-programmes-1gen`, branche neuve).

## Vérification des écarts (2026-12-20)

### D56 : probabilités conditionnelles sans point 1_GEN

Toujours vrai, mais **voulu à l'origine** : le seed `20261010160000_seed_curriculum_points_1gen.sql`
(validé par David le 2026-10-08, `docs/archive/wip/arbre-notions/seed-1gen.md` § « Entretien »)
traite « Probabilité conditionnelle » et « Calculer des probabilités conditionnelles à l'aide d'un
tableau croisé ou d'un arbre pondéré » comme **contenus repris mot pour mot de la 2de** : aucun
point, seulement des références vers 2-390, 2-396 et 2-397. La ligne d'Automatismes « probabilités
conditionnelles » vise aussi 2-396 et 2-397.

Le chapitre 5 (`2410d7cc`) est relié par rubrique entière (« Phénomènes aléatoires ») : 1GEN-009 à
1GEN-012.

### D57 : cf4468c3 « Puissance d'une puissance » (3e) sans point

Toujours vrai, et **déjà décidé deux fois** : laissé sans tag au lot 0 de `questions-3` (§ 6.2,
comme 17f3dfcd en 4e), puis écarté des séries de 3e (`series-3e-puissances`, « (aᵐ)ⁿ est de
2de »). Point candidat : **2-260** « Règles de calcul sur les puissances entières relatives ».

## Décisions de David (2026-12-20)

« Je te suis », en réponse à « Valides-tu A pour D56 (deux points de 1re générale) et B pour D57 (clore
comme voulu) ? » :

- **D56 = A** : points `1_GEN` neufs pour la probabilité conditionnelle, reliés au chapitre 5. Exception à
  la règle « entretien » du 2026-10-08, pour ce cas seulement.
- **D57 = B** : cf4468c3 reste sans point ; écart clos comme voulu.

## Phase 0 de détail de D56 (posée le 2026-12-20)

1. Trois points (1GEN-065 notion, 1GEN-066 tableau croisé, 1GEN-067 arbre pondéré, scission comme 2-396 et
   2-397 et comme la règle de scission du seed) plutôt que deux ? Recommandation : trois.
2. Taguer aussi les modèles publiés des séries « Probabilité conditionnelle » et « Arbres pondérés » (une
   trentaine, de 2de et 1re spé, qui gagneraient le niveau `1_GEN`) par `migration-rangement.ts`
   (`pointsAjoutes`, `niveauxAjoutes`) ? Recommandation : oui, sinon les points restent sans modèle.

## Réponse de David (2026-12-20)

« Je valide » : trois points ; modèles publiés des deux séries rattachés.

## PR 1 : les trois points (2026-12-20)

- Migration `20261220085603_points_1gen_probabilites_conditionnelles.sql` : 065 (notion Probabilités
  conditionnelles, place 13), 066 (tableaux croisés, 16), 067 (arbres pondérés, 17) ; 009 et 010 glissent
  de 1, les points à partir de 1GEN-011 de 3 ; liens au chapitre 2410d7cc s'il existe. Gardes et rollback.
- Tests : `points-1gen-probabilites-conditionnelles.test.ts` (copie du modèle de chapitre, rejeu, rollback,
  refus du rejeu) ; fixture `seed-1gen-points.json` à 67 points (rouge sans la migration) ;
  `later-migrations.ts`. 47 fichiers d'intégration liés à la 1re générale : verts (515 tests).

## PR 1 mergée (#4351, 2026-12-20)

Revues : `code-reviewer` (garde à valeur NULL → ordre exact des places 13 à 18 ; rollback qui refuse si un
autre modèle de chapitre relie un point neuf ; tests de refus ajoutés) ; `security-auditor` sans finding
bloquant (`student_beasts` ajouté à la garde du rollback ; trou général de
`curriculum_point_reference_counts` inscrit en **L229**).
