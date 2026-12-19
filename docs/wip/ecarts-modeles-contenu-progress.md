# Lot d'écarts `ecarts-modeles-contenu`

## Reprendre ici

_Mis à jour le 2026-12-19._

- **État** : V307 vérifié en prod (énoncé déjà en `{{Y}}`) → clos sans code. V297 et C70 corrigés dans les instantanés de `scripts/questions/ecarts-modeles-contenu/`, lot `ecarts-modeles-contenu` de `update-published-questions` (simulation : 2 cibles, diff relu).
- **Prochaine action** : V293 (`496f958d`) après la réponse de David à la phase 0 ; puis PR.
- **En attente de David** : phase 0 de V293 (forme −(3x−1)eˣ, erreurs prévues des variations 1 et 2) ; après le merge, l'écriture en prod (`--publier`).
- **Pièges** : écriture en prod = David ; `scripts/update-published-questions.ts` est aussi touché par d'autres lots (conflits de liste possibles) ; ne pas ajouter ffabe2ce (V307) au lot.
- **Worktree** : `../ubumaths-wt-ecarts-modeles-contenu`, branche `fix/ecarts-modeles-contenu`.

## Écarts du lot

| Écart | Modèle                                                       | Constat vérifié le 2026-12-19                                                             | Suite                                               |
| ----- | ------------------------------------------------------------ | ----------------------------------------------------------------------------------------- | --------------------------------------------------- |
| V307  | ffabe2ce « Problème : extrapoler avec un ajustement affine » | export de prod : les trois variations écrivent `${{Y}}$`                                  | clos sans code (corrigé par #4158, écrit par David) |
| V297  | ec2ccb2b « Cours : comparer la dispersion de deux lois »     | `question:specs` : `\textcolor` hors `$`, 100 tirages sur 150 (v2, v3)                    | `$` ouvrant ajouté dans la correction ; garde verte |
| C70   | ee0bb30c « Balayage : la condition d'arrêt de la boucle »    | `checkScratchProgram` : « instruction « <…> » non reconnue » ; `<>` : aucune erreur       | case vide `<>`                                      |
| V293  | 496f958d « Dériver un produit affine × exponentielle »       | spec « signe sorti » rouge (attend bad_form, obtient correct) ; v1, v2 sans erreur prévue | phase 0 posée à David                               |
