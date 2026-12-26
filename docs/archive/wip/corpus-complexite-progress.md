# corpus-complexite — la garde de complexité découpée en morceaux

## Reprendre ici

_Mis à jour le 2026-12-01, après #3583._

- **État** : clos ; #3583 mergée, morceaux à ≈ 70 s chacun sur la CI (limite 300 s) · **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** : 8 morceaux en parallèle chargent le groupe 4 de la CI (un test voisin limité à 5 s, `capital-pairs-typst-empreinte`, a dépassé une fois de 0,4 s) ; s'il récidive, réduire `PARTS` ou relever sa limite · **Worktree / branche** : aucun

---

## Constat (2026-12-01)

`src/lib/questions/__tests__/answer-complexity-corpus.test.ts` contrôlait tout le corpus en un seul test
limité à 300 s. Modèles dans `scripts/questions` : 1 006 le 1er novembre, 3 385 le 1er décembre.
CI : 294 s sur #3577, 225 s sur #3580, puis dépassement trois fois de suite sur #3581.

## Décision (David, 2026-12-01)

Découper (option recommandée), plutôt que relever la limite ou sortir le test de la CI des PR.

## Fait

- Corps commun `answer-complexity-corpus.ts` ; 8 fichiers `answer-complexity-corpus-part<N>.test.ts`
  (un modèle sur 8 chacun, ordre trié par chemin) ; `answer-complexity-corpus.test.ts` garde la taille
  du corpus et la présence des 8 morceaux (vérifiée rouge sans le morceau 8).
- Marge ×3 vérifiée dans chaque morceau, donc sur le maximum de tout le corpus.
