# Étude `etude-rust-wasm` — un moteur de calcul Rust/WASM pour l'Atelier ?

## Reprendre ici

_Mis à jour le 2026-12-06, après le premier relevé (aucune PR)._

- **État** : premier relevé fait, rapport écrit ([etude-moteur-rust-wasm.md](etude-moteur-rust-wasm.md)).
  Conclusion provisoire : non. David a répondu à toutes les questions du rapport (§ 10, « je valide
  tes recos »). Rien n'est lancé en Rust.
- **Prochaine action** : aucune avant la clôture du chantier `lois-post-bac`. À ce moment-là, la
  reprise ci-dessous.
- **En attente de David** : le signal « `lois-post-bac` est clos, machine au repos ».
- **Pièges en cours** : ne pas lancer plusieurs séries de mesures en même temps (le premier relevé
  a été pris à une charge de 19 à 40 pour 12 cœurs, médianes pessimistes) ; les fonctions du
  grapheur mémoïsent par contenu, changer une constante à chaque appel pour mesurer à froid ; les
  modules à runes (`atelier.svelte.ts`) ne s'importent pas sous `tsx`.
- **Worktree / branche** : aucun (étude documentaire sur `main`). Un worktree sera à ouvrir pour
  les deux petites PR de la reprise.

## La reprise, dans l'ordre

1. **Refaire toutes les mesures du § 3 du rapport**, une série à la fois, sans autre session
   active : calcul symbolique (corpus de l'Atelier, correction), calcul numérique existant, bancs
   JS contre Rust/WASM. Scripts du premier relevé : `~/Coding/js/ubumaths-etude-rust-wasm/`
   (hors du dépôt). Rust est installé (rustup, cible `wasm32-unknown-unknown`, `wasm-bindgen-cli`,
   `wasm-opt`).
2. **Mesurer ce que `lois-post-bac` a ajouté** (§ 6 du rapport) : quantiles, queues de
   distribution, binomiale au-delà de n = 1000, loi d'une somme, aire coloriée à bornes glissantes,
   nuage déplaçable, simulation du théorème central limite, tests sur 10 000 valeurs.
3. **Mesurer sur iPhone** : petite page de développement qui chronomètre le corpus, ouverte par le
   lien de `pnpm lien` (code, donc worktree et PR).
4. **Relevé nocturne du temps de calcul du corpus** : petite PR, sur la convention de
   `pnpm durees` (référence changée par David seul, alerte au-delà de 1,5 fois).
5. **Appliquer le critère du § 7 du rapport** et mettre à jour la recommandation. Si les trois
   conditions sont réunies : proposer le pilote (simulation seule) et écrire un brouillon d'ADR en
   statut « proposé ». Sinon : classer l'étude et verser le durable dans `docs/systeme/`.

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
