# 0046 — Le registre des commandes parle la langue interne ; une porte unique traduit

- **Statut** : acceptée — complète l'[ADR 0031](0031-parseur-maison-langue-interne-bipm.md) (mise en
  œuvre : chantier `registre-reference`, `docs/archive/wip/registre-reference-progress.md`)
- **Date** : 2026-11-29 · **Décidée par** : David (« je valide tout »)

## Contexte

L'ADR 0031 fixe la langue interne du parseur (point décimal seul, virgule toujours séparatrice) et
dit que le français est traduit « avant, par qui le reçoit ». Elle ne dit pas de quel côté se trouve
le registre des commandes (`src/lib/mathAST/cli/commands/`), référence commune de l'Atelier, de
`pnpm math` et de la future calculatrice.

Mesuré le 2026-11-29, la traduction s'est donc posée à quatre endroits, sans règle commune :

- `.solve` lit la virgule dans la commande, avec un fichier importé de `atelier/` ; `.simplify`,
  `.diff`, `.integrate`, `.variations`, `.domain` la refusent (`.integrate 0,5x` : refus) ;
- les mots-clés `en`, `dans`, `de … à` la lisent de leur côté (`variable-argument.ts`) ;
- `.stats` et `.linreg` la lisent d'une troisième façon ;
- l'Atelier traduit avant d'appeler le registre, et retraduit toute la réponse après.

En sortie, `.solve` écrit sa réponse à la virgule (`S = {0{,}3}`) et son texte au point ; toutes les
autres commandes écrivent au point.

## Décision

1. **Langue interne** (point décimal, virgule séparatrice) : le parseur **et toutes les commandes du
   registre**, en entrée comme en sortie. Aucune commande ne voit une virgule décimale :
   `.solve 2x = 0.6` répond `S = {0.3}`.
2. **Langue de saisie** (virgule décimale, « ; », `°`, `π`) : ce que tape et lit un humain.
3. **Une porte unique devant le registre** traduit dans les deux sens : la ligne tapée vers la
   langue interne, la réponse vers l'écriture française (`.résoudre 2x = 0,6` → `S = {0,3}`).
4. **Les outils** (Atelier, console, calculatrice) passent par cette porte et ne traduisent rien.

## Écarté

- **Chaque commande lit la virgule elle-même** (l'état d'avant, et la décision Q3 de la PR 2c pour
  `.solve`) : une commande sur deux l'oubliait, et la réponse de `.solve` sortait dans deux langues.
  David, sur le travail à défaire : « Je me moque de revenir sur un autre travail, je veux un code
  propre. »
- **Chaque outil traduit de son côté** (la lecture de l'ADR 0031 par l'Atelier) : trois outils,
  trois traductions à tenir d'accord.

## Conséquences

- La virgule lue dans `.solve` et dans les mots-clés sort des commandes ; la réponse de `.solve`
  repasse au point à l'intérieur (remplace « `answer` à la virgule, `decimal` au point »).
- Les traductions de l'Atelier avant et après l'appel au registre disparaissent ; le fichier de
  traduction quitte `atelier/`.
- Le corpus du registre (`tests/fixtures/mathast/registre-corpus.ts`) est déjà écrit en langue
  interne, lignes et réponses : il reste le contrat du registre, derrière la porte.
- Ne change pas : la saisie et l'affichage des exercices, le DSL de géométrie et les textes déjà
  rangés (`legacyDecimalCommas`), régis par l'ADR 0031.
