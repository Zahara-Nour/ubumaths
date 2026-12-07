---
title: Lot d'écarts calc-saisie — journal
date: 2026-12-06
status: corrections faites, PR à ouvrir
---

# Lot `calc-saisie` : journal

## Reprendre ici

_Mis à jour le 2026-12-07, avant la PR._

- **État** : les 8 écarts corrigés sur la branche, tests verts (rouges vérifiés sans la correction
  pour Suites et Résoudre), vus à l'écran dans Chrome par le lien du tailnet ; doc
  `docs/systeme/calculatrice.md` à jour.
- **Prochaine action** : PR, CI, merge ; puis barrer V230 à V235, V244, V245 au registre et clore
  le lot.
- **En attente de David** : rien.
- **Pièges en cours** : au clavier, MathLive écrit `\,avec\,`, `20\,\%\,de\,80` et
  `1\,000\,\frac{000}{4}` (la touche / ne prend que le dernier groupe) : tester avec ces formes.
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
σ ; ensuite `P(X = 3)` donne 0,1171875) ; question reposée, puis tranchée (Q-S-4a à Q-S-4c
ci-dessous).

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

- **Q-S-4a à Q-S-4c (V233), tranchées le 2026-12-07** (recommandations validées) : déclarer une
  loi par `X ~ binomiale(10 ; 0,5)` / `X ~ B(10 ; 0,5)` (pas `X = …`) ; une probabilité sans
  déclarer X par deux noms, `binomiale(10 ; 0,5 ; 3)` → P(X = 3) et `binomialecumul(…)` →
  P(X ⩽ 3) ; ces deux écritures sont les outils 117 et 118 (`outils-manquants.md`, lot
  `lois-ecriture`), ce lot ne fait que le refus « Écris d'abord binomiale X 10 0,5, puis
  P(X = 3). ».

## Vu à l'écran (2026-12-07, Chrome, lien du tailnet, calculatrice du lycée)

- Calculs : `20 % de 80` (avec et sans espaces) → 16 ; `1 000 000/4` → 250000 (d'abord **0** :
  le champ écrit `1\,000\,\frac{000}{4}`, corrigé par `THOUSANDS_BEFORE_FRACTION`) ;
  `binomiale(10;0,5;3)` → le refus en deux lignes ; `0^0` → « 0⁰ n'est pas défini. » ; `aide` →
  la ligne « Avec les applications » ; DEG, `arccos(0,5)` → 60°.
- Suites : `2u(n) avec u(0)=2` tapé au clavier → d'abord u(0) redemandé (le champ écrit
  `\,avec\,`), corrigé ; ensuite la suite est rangée, tableau 2, 4, 8, 16…
- Résoudre : « + une équation » avec la première vide → la saisie reste sur « Première
  équation » ; ↵ sur la deuxième → « Tape la première équation. », la deuxième attend.

## Revue (2026-12-07, `code-reviewer` Sonnet)

Rien de bloquant. Corrigés : pas de « ° » derrière une réponse qui n'est pas un nombre
(`arctan(x)`) ; la fraction ne reprend le nombre que s'il est écrit en milliers (deux groupes, ou
`000` au numérateur : `2 \frac{360}{4}` reste 180) ; espaces de milliers ôtés des paramètres
cités par le refus de V233. Laissés (exotiques, sans cas réel) : `f(0)^0` refusé comme 0⁰ ;
`… avec v(0)=2 et v(1)=3` part en refus ; `binomiale(10,0.5)` cite l'exemple par défaut. Déjà là
avant : `\arccos(0,5)^2` en DEG donne 3600.

## Historique

- 2026-12-06 : lot pris par `pnpm ecarts lancer` ; écarts rejoués ; phase 0 posée.
- 2026-12-07 : phase 0 tranchée (Q-S-4 en trois questions) ; outils 117 et 118 rangés sur `main` ;
  corrections, tests, vérification à l'écran, doc système.
