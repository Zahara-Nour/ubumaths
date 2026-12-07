---
title: Lot d'écarts calc-saisie — journal
date: 2026-12-06
status: phase 0 posée, en attente des réponses de David
---

# Lot `calc-saisie` : journal

## Reprendre ici

_Mis à jour le 2026-12-06, ouverture du lot._

- **État** : les 8 écarts (V230, V231, V232, V233, V234, V235, V244, V245) sont rejoués et vrais ;
  phase 0 posée (Q-S-1 à Q-S-6), V244 et V245 déjà tranchés.
- **Prochaine action** : réponses de David → tests rouges → corrections → une PR.
- **En attente de David** : Q-S-4 (V233) seule ; les autres sont validées.
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-calc-saisie` · `fix/ecarts-calc-saisie`.

## Vérification des écarts (2026-12-06)

Rejoués par `runCalculsLine` (test jetable, retiré) ou lus dans le code :

| Écart | Rejoué                                                                                                                                         |
| ----- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| V230  | lu : `definitionLatex` (`suites.ts`) colle « avec u(0)=… » derrière la relation ; une relation qui porte déjà « avec v(0)=2 » en a deux        |
| V231  | `20\%\text{ de }80` → « « 80 » est écrit après une lettre… »                                                                                   |
| V232  | `1\,000\,000/4` (et espace simple) → « « 000 » est écrit après une lettre… »                                                                   |
| V233  | `binomiale(10;0{,}5;3)` → « Il manque « ) » » ; `\text{binomiale}\left(…\right)` → « Écris la commande ainsi : binomiale X 10 0,3 » (déjà bon) |
| V234  | lu : `solveLineOf` (`resoudre.ts`) ne dit pas laquelle manque ; « + une équation » (`addEquation`) ouvre la deuxième, la première attend       |
| V235  | `helpLines` cite `PRESET_COMMANDS` (7 au lycée) et non `acceptedCommands(preset, apps)` (résoudre, tabuler, seuil, binomiale…)                 |
| V244  | lycée DEG : `arccos(0,5)` → `60`, `arcsin(0,5)` → `30` ; collège : `60`                                                                        |
| V245  | `0^0` → `1` (lycée et collège)                                                                                                                 |

## Phase 0

V244 et V245 : tranchés au registre (° au lycée en mode DEG seulement ; « 0⁰ n'est pas défini. »
dans le calcul tapé, 1 gardé en interne).

Questions posées le 2026-12-06. **Réponses de David (2026-12-07)** : recommandations validées pour
Q-S-1 (a), Q-S-2 (a), Q-S-3 (a), Q-S-5 (b), Q-S-6 (b). Q-S-4 : pas tranchée, David demande ce
que fait `binomiale X 10 0,5` (réponse donnée : elle pose la loi B(10 ; 0,5) de X et affiche E, V,
σ ; ensuite `P(X = 3)` donne 0,1171875) ; question reposée.

- **Q-S-1 (V230)** : dans Suites, l'élève tape « v(n+1) = 2v(n) avec v(0) = 2 » dans la case de
  la relation. (a) lire le « avec » : le premier terme est pris, la suite est rangée sans le
  redemander ; (b) refuser tout de suite : « Tape seulement la relation ; le premier terme se
  demande ensuite. » Recommandation : (a).
- **Q-S-2 (V231)** : « 20 % de 80 ». (a) lire « de » comme × après un pourcentage (16) ; (b)
  refuser : « Écris 20 % × 80. » Recommandation : (a).
- **Q-S-3 (V232)** : « 1 000 000/4 ». (a) lire les espaces de milliers (groupes de 3 chiffres)
  comme un seul nombre (250 000) ; (b) refuser : « Écris les nombres sans espace : 1000000. »
  Recommandation : (a).
- **Q-S-4 (V233)** : « binomiale(10;0,5;3) ». (a) refuser en donnant l'écriture :
  « Écris la commande ainsi : binomiale X 10 0,5 », comme quand le mot est reconnu en commande ;
  (b) lire cette écriture (n ; p ; k) et répondre P(X = 3). Recommandation : (a).
- **Q-S-5 (V234)** : système, première équation vide. (a) le refus nomme la case :
  « Tape la première équation. » et la saisie y revient ; (b) idem, et « + une équation » ouvre
  la première équation quand elle est vide. Recommandation : (b).
- **Q-S-6 (V235)** : « aide » cite les commandes que cette calculatrice accepte vraiment
  (applications comprises : résoudre, tabuler, seuil, binomiale…). (a) toutes sur une ligne ;
  (b) celles de Calculs, puis une ligne « Avec les applications : … ». Recommandation : (b).

## Historique

- 2026-12-06 : lot pris par `pnpm ecarts lancer` ; écarts rejoués ; phase 0 posée.
