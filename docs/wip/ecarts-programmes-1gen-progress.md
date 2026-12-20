---
title: Lot d'écarts programmes-1gen (D56, D57)
date: 2026-12-20
status: phase 0 posée, en attente de David
---

# Lot d'écarts `programmes-1gen`

## Reprendre ici

- **État** : David a validé « D56 = A, D57 = B » (« je te suis », 2026-12-20, en réponse à la question A/B).
  Phase 0 de détail de D56 posée (nombre de points, tags des modèles publiés) ; rien codé.
- **Prochaine action** : selon ses réponses, migration additive (points et liens) ou clôture des
  écarts au registre comme « voulu ».
- **En attente de David** : D56, trois points ou deux ; tags des modèles publiés des séries.
- **Pièges** : le MCP Supabase de prod répond « Unauthorized » (2026-12-20) : on travaille depuis
  les migrations. Toute migration qui relie des modèles de chapitre est un no-op en local (modèles
  créés à la main en prod) : voir `20261215113912_chapter_template_points_1gen.sql`.
- **Worktree** : `../ubumaths-wt-ecarts-programmes-1gen`, branche `fix/ecarts-programmes-1gen`.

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
