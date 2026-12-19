# Étude `etude-rust-wasm` — un moteur de calcul Rust/WASM pour l'Atelier ?

## Reprendre ici

_Mis à jour le 2026-12-18, après la clôture de `lois-post-bac` (aucune PR de l'étude)._

- **État** : premier relevé fait, rapport écrit ([etude-moteur-rust-wasm.md](etude-moteur-rust-wasm.md)).
  Conclusion provisoire : non. David a répondu à toutes les questions du rapport (§ 10, « je valide
  tes recos »). Rien n'est lancé en Rust. Le chantier `lois-post-bac` est **clos depuis le
  2026-12-09** (#3801, journal archivé) : la reprise peut commencer.
- **Prochaine action** : étape 1 de la reprise ci-dessous, poser le relevé du corpus dans la tâche de
  nuit (petite PR, worktree `ubumaths-wt-etude-rust-wasm`).
- **En attente de David** : rien. Il relance par `/reprendre etude-rust-wasm` quand il veut.
- **Pièges en cours** : les mesures se prennent de nuit, par la tâche de nuit, jamais à la main en
  journée ni plusieurs séries à la fois (le premier relevé a été pris de jour, à une charge de 19 à
  40 pour 12 cœurs, médianes pessimistes) ; les fonctions du
  grapheur mémoïsent par contenu, changer une constante à chaque appel pour mesurer à froid ; les
  modules à runes (`atelier.svelte.ts`) ne s'importent pas sous `tsx`.
- **Worktree / branche** : aucun (étude documentaire sur `main`). Un worktree sera à ouvrir pour
  les deux petites PR de la reprise.

## La reprise, dans l'ordre

**Les mesures se prennent de nuit** (David, 2026-12-06) : c'est la tâche de nuit qui les lance,
machine au repos, en dernière étape, après ses suites de tests (les étapes de la nuit se suivent,
elles ne tournent pas ensemble). Aucune série n'est relancée à la main en journée.

1. **Poser d'abord le relevé nocturne** (petite PR, worktree) : une étape de plus dans la tâche de
   nuit, qui chronomètre le corpus de l'Atelier et la correction, sur la convention de
   `pnpm durees` (référence changée par David seul, alerte au-delà de 1,5 fois). Elle reste en
   place après l'étude : c'est le suivi durable du temps de calcul.
2. **Faire jouer par la même étape, quelques nuits seulement, les autres séries du § 3 du
   rapport** : calcul numérique existant, bancs JS contre Rust/WASM, et ce que `lois-post-bac` a
   ajouté (§ 6 du rapport : quantiles, queues de distribution, binomiale au-delà de n = 1000, loi
   d'une somme, aire coloriée à bornes glissantes, nuage déplaçable, simulation du théorème central
   limite, tests sur 10 000 valeurs). Une série après l'autre. Scripts du premier relevé, à
   reprendre : `~/Coding/js/ubumaths-etude-rust-wasm/` (hors du dépôt). Rust est installé (rustup,
   cible `wasm32-unknown-unknown`, `wasm-bindgen-cli`, `wasm-opt`) ; launchd ne lit pas `.zshrc`,
   le script doit charger `~/.cargo/env` lui-même.
3. **Mesurer sur iPhone**, de jour : petite page de développement qui chronomètre le corpus,
   ouverte par le lien de `pnpm lien`. C'est le téléphone qui calcule, la charge du Mac ne compte
   pas.
4. **Lire les relevés de plusieurs nuits**, appliquer le critère du § 7 du rapport et mettre à jour
   la recommandation. Si les trois conditions sont réunies : proposer le pilote (simulation seule)
   et écrire un brouillon d'ADR en statut « proposé ». Sinon : classer l'étude, retirer les séries
   ponctuelles de la nuit (le relevé du corpus reste) et verser le durable dans `docs/systeme/`.

## Restes hors reprise

- **`bitLength`** (`src/lib/mathAST/normal/rational.ts`) : à corriger à la première occasion où ce
  fichier est touché, par la session qui le touche.
- **Dérivation** (217 mises au propre pour un arbre de 9 nœuds, § 4.3 du rapport) : à signaler au
  chantier `fusion-moteurs` quand il rouvrira ; il n'a pas de session ouverte le 2026-12-06.
- **Trois lenteurs des statistiques** : signalées à la session `lois-post-bac` le 2026-12-06, avec
  la ligne de rappel à mettre dans la liste de clôture de son journal.

## Historique

- **2026-12-06** — Inventaire (4 agents), mesures (3 agents en parallèle, d'où la charge), rapport,
  décisions de David. Aucune PR, aucun code de production.
