# Chantier « blockly-playground » — un environnement de blocs général

## Reprendre ici

_Mis à jour le 2026-12-09, à l'ouverture du chantier._

- **État** : chantier ouvert par David le 2026-12-09 ; phase 0 posée (§ 2), **aucune réponse encore** · **Prochaine action** : recueillir les réponses de David aux questions Q1 à Q5, puis écrire les comportements (nominal / limite / erreur) · **En attente de David** : Q1 à Q5 · **Pièges en cours** : ADR 0039 (jamais de JavaScript généré puis exécuté) ; l'entrée « Blocs » de la barre latérale attend ce chantier (cf. `accueil-infos-flottant-progress.md`) · **Worktree / branche** : aucun (rien de codé)

---

## 1. Origine

Le 2026-12-09, en triant la barre latérale de l'accueil, David garde une entrée « Blockly/Scratch ».
Les deux bacs à sable existants (`/tortue`, `/programmes-de-calcul`) sont des cas particuliers faits
pour les modèles de questions. David veut rouvrir l'environnement général.

**Ce qui a existé** : le « Blockly Playground » (juin 2026, `/blockly/playground` puis `/dev/blockly`) :
blocs génériques de Blockly (Logique, Boucles, Math, Texte, Listes, Variables, Fonctions), code
JavaScript / Python généré, exécuté dans un worker, sortie en console, plein écran. Pas de scène ni de
lutin. **Retiré le 2026-11-16** (#2715, commit `144e47da19`) : le worker s'évadait (revue
`security-auditor` de #2627), d'où l'[ADR 0039](../adr/0039-blocs-interpretes-par-chiphre.md) : les
blocs sont interprétés par Chiphre, jamais évalués en JavaScript.

**Ce qui reste** : `BlocklyWorkspace.svelte`, `toolbox/standard.ts`, les générateurs (aperçu Python),
l'interpréteur des blocs tortue et calcul (`src/lib/shared/blockly/`). La page et la console retirées
sont dans `144e47da19^` (`BlocklyPlayground.svelte`, `BlocklyToolbar.svelte`, `BlocklyOutput.svelte`).
Doc : [blockly.md](../systeme/blockly.md).

## 2. Phase 0 — questions à David (2026-12-09)

- **Q1 — Quel genre d'environnement ?**
  (A) « à la Scratch » : une scène avec un personnage qui bouge, parle, change de costume ;
  événements « quand le drapeau est cliqué » ; (B) « des blocs qui écrivent du code » : boucles,
  variables, listes, texte, le programme affiche dans une console, on voit le Python équivalent ;
  (C) B d'abord, la scène ensuite.
- **Q2 — La tortue comme scène ?** Dans l'environnement, une zone de dessin avec la tortue (les blocs
  tortue existants) en plus des blocs génériques, plutôt qu'un personnage neuf.
- **Q3 — Qui, et garde-t-on les programmes ?** Public sans compte et rien d'enregistré (comme
  `/tortue`), ou programmes enregistrés pour l'élève connecté (données, RGPD) ?
- **Q4 — Partage ?** Un prof donne un programme de départ à ses élèves, un élève montre le sien :
  maintenant, plus tard, jamais ? (Tout programme venu d'un autre exige l'interpréteur, ADR 0039.)
- **Q5 — Exécution** (architecture, à trancher par David) : étendre l'interpréteur de Chiphre aux
  blocs génériques (dans la ligne de l'ADR 0039 ; recommandation), ou autre voie.
