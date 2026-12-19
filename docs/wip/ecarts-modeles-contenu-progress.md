# Lot d'écarts `ecarts-modeles-contenu`

## Reprendre ici

_Mis à jour le 2026-12-19._

- **État** : V307 vérifié en prod (énoncé déjà en `{{Y}}`) → clos sans code. V297 et C70 corrigés dans les instantanés de `scripts/questions/ecarts-modeles-contenu/`, lot `ecarts-modeles-contenu` de `update-published-questions` (simulation : 3 cibles, diff relu). V293 fait après la phase 0 (David : « oui » aux deux points).
- **Prochaine action** : PR, merge ; puis registre (V307 barré ; V293, V297, C70 en attente de l'écriture en prod) et geste de David dans `verifications-manuelles.md`.
- **En attente de David** : après le merge, l'écriture en prod : `pnpm tsx scripts/update-published-questions.ts --lot ecarts-modeles-contenu --publier`.
- **Pièges** : écriture en prod = David ; `scripts/update-published-questions.ts` est aussi touché par d'autres lots (conflits de liste possibles) ; ne pas ajouter ffabe2ce (V307) au lot.
- **Worktree** : `../ubumaths-wt-ecarts-modeles-contenu`, branche `fix/ecarts-modeles-contenu`.

## Écarts du lot

| Écart | Modèle                                                       | Constat vérifié le 2026-12-19                                                             | Suite                                                            |
| ----- | ------------------------------------------------------------ | ----------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| V307  | ffabe2ce « Problème : extrapoler avec un ajustement affine » | export de prod : les trois variations écrivent `${{Y}}$`                                  | clos sans code (corrigé par #4158, écrit par David)              |
| V297  | ec2ccb2b « Cours : comparer la dispersion de deux lois »     | `question:specs` : `\textcolor` hors `$`, 100 tirages sur 150 (v2, v3)                    | `$` ouvrant ajouté dans la correction ; garde verte              |
| C70   | ee0bb30c « Balayage : la condition d'arrêt de la boucle »    | `checkScratchProgram` : « instruction « <…> » non reconnue » ; `<>` : aucune erreur       | case vide `<>`                                                   |
| V293  | 496f958d « Dériver un produit affine × exponentielle »       | spec « signe sorti » rouge (attend bad_form, obtient correct) ; v1, v2 sans erreur prévue | motif `(u)*e^$x` + 3 erreurs prévues par variation ; 27/27 specs |

## Phase 0 de V293 (validée par David le 2026-12-19)

1. −(3x−1)eˣ, signe sorti : « juste, mais pas sous la forme demandée ». eˣ(2x+5), (5+2x)eˣ, (2−x)eˣ restent justes.
2. Trois erreurs prévues pour les variations 1 et 2 : u′v′ seulement ; terme u′v oublié ; formule du quotient (u′v − uv′).

Moyen : `requiredForm: { pattern: '(u)*e^$x', message }` sur chaque variation. La parenthèse du motif est un vrai délimiteur : −(3x−1)eˣ (opposé devant) ne passe pas ; `(u*$x+v)*e^$x` refusait (x+5)eˣ (coefficient 1 implicite), essayé et écarté. Les messages d'erreur prévue sont normalisés au tirage (`$u'v'$` → `$u' v'$`) : les specs citent la forme normalisée.

Rendu : vérifié par `question:specs` (texte des tirages) ; pas de vérification à l'écran (modèles seulement en prod, base locale sans ces modèles).
