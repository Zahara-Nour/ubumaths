# corpus-complexite — la garde de complexité découpée en morceaux

## Reprendre ici

_Mis à jour le 2026-12-01, avant l'ouverture de la PR._

- **État** : test découpé en 8 morceaux, verts en local (21 s au lieu de 77 s) · **Prochaine action** : revue, PR, merge ; puis relancer la CI de #3581 (bloquée par ce test) · **En attente de David** : rien (découpage validé le 2026-12-01) · **Pièges en cours** : chaque morceau doit écrire `scripts/questions` en clair (CI des PR de contenu) · **Worktree / branche** : `ubumaths-wt-corpus-complexite` · `test/corpus-complexite-decoupe`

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
