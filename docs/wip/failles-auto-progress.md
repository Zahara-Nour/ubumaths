# Chantier `failles-auto` — gestion automatique des failles signalées par GitHub

## Reprendre ici

_Mis à jour le 2026-12-05, phase 0 écrite._

- **État** : relevé fait, phase 0 écrite, rien codé · **Prochaine action** : validation de la phase 0 par David
  (§ Questions), puis tests d'abord · **En attente de David** : les 4 questions de la phase 0 · **Pièges en
  cours** : le workflow d'auto-merge de Dependabot échoue au démarrage depuis le 2026-12-02 (cause inconnue) ·
  **Worktree / branche** : `ubumaths-wt-failles-auto`, `ci/failles-auto`.

## Relevé (2026-12-05, après la mise en prod v0.132.0)

- GitHub : 23 alertes ouvertes (19 graves, 4 moyennes), **toutes des dépendances de dépendances** : tar (17),
  minimatch (3), dompurify (2), cross-spawn (1). `pnpm audit` : 28 failles (23 graves) ; `--prod` : 6 (3 graves).
- Déjà en place : Dependabot mensuel (groupe patch + mineures, 3 jours d'attente), auto-merge des patch et
  mineures (`dependabot-auto-merge.yml`), audit en CI (critique = bloquant, grave = avertissement), planchers
  `overrides` dans `pnpm-workspace.yaml`.
- Pourquoi elles restent :
  - planchers posés une fois, jamais relevés : `tar: '>=7.5.21'` (correctifs : 7.5.24, 8.0.0, 8.0.2),
    `dompurify@3: ^3.4.12` (3.4.18, 3.5.0) ;
  - **`dependabot-auto-merge.yml` en `startup_failure` sur toutes les PR depuis le 2026-12-02 22 h 52** (dernier
    succès le 2026-12-01) : la PR de sécurité #3668 (cross-spawn) n'a donc pas d'auto-merge ; le fichier n'a pas
    changé, les réglages Actions du dépôt sont « tout permis » ; cause à trouver ;
  - PR groupée #3591 (59 montées) rouge depuis le 2026-12-01 : Lint et types des tests (un type Supabase
    `minesweeper_player_stats.difficulty`) : une seule casse bloque les 58 autres.
- `tar` vient de `@sveltejs/adapter-vercel` → `@vercel/nft` → `@mapbox/node-pre-gyp` : il sert au **build**.
- pnpm 12.6 : `pnpm audit --fix` écrit lui-même les planchers dans `pnpm-workspace.yaml` (`--fix update` :
  réécrit le lockfile sans plancher) ; `--ignore <GHSA>` écarte une faille.

## Phase 0 : comportements (proposée le 2026-12-05)

**A. Tâche hebdomadaire « failles »** (GitHub Actions, le lundi matin, et à la demande)

- Nominal : `pnpm audit --fix`, puis `pnpm install` ; s'il y a un changement, elle ouvre (ou met à jour) **une
  seule** PR `chore(deps): failles du <date>`, dont le texte liste chaque faille corrigée (paquet, gravité,
  version). La CI complète tourne ; verte → merge automatique. Exemple : tar 7.5.22 → plancher `>=7.5.24`.
- Limite : rien à corriger → aucune PR, rien d'écrit. Une PR de la semaine passée encore ouverte → mise à jour,
  pas une deuxième.
- Limite : faille sans version corrigée → pas de plancher possible ; elle reste listée dans la PR (ou dans le
  bilan de nuit, cf. D), sans rien bloquer.
- Erreur : CI rouge → la PR reste ouverte, sans merge ; le bilan de nuit le dit. Le serveur d'audit ne répond
  pas → la tâche échoue sans rien écrire.

**B. Auto-merge de Dependabot réparé et étendu**

- Trouver et corriger la cause du `startup_failure` (essai sur une PR de Dependabot).
- Les PR de **sécurité** de Dependabot (comme #3668) suivent la même règle que les montées : patch ou mineure →
  merge automatique au vert ; majeure → à relire.

**C. PR groupée coupée en deux** : dépendances de l'appli (`dependencies`) d'un côté, outils de dev
(`devDependencies`) de l'autre. #3591 : fermée, Dependabot la refait coupée.

**D. Bilan de nuit** (`pnpm nuit`) : une ligne « failles : N ouvertes (dont G graves), PR failles : verte /
rouge / aucune ».

Rien ne part en prod sans `pnpm deploy:prod` : un merge ne déploie rien.

## Questions à David (phase 0)

1. **Montée majeure forcée par un plancher.** 14 alertes de tar ne sont corrigées qu'en tar 8 (tar 7 → 8 =
   version majeure, qui peut changer son fonctionnement). tar sert au build Vercel. Exemple : la tâche pose
   `tar: '>=8.0.2'` ; si le build de la CI passe, merge automatique ? Recommandation : **non**, un plancher
   majeur ouvre la PR mais attend ta relecture ; patch et mineures seules en automatique.
2. **Failles des outils de dev seulement** (eslint, vitest…, jamais livrés aux élèves) : les corriger aussi ?
   Recommandation : **oui**, même PR (GitHub les compte dans ses 23 alertes).
3. **Fréquence** : chaque lundi ? Recommandation : **oui** (Dependabot reste mensuel pour les montées ordinaires).
4. **#3591** : la fermer pour qu'elle revienne coupée en deux (C) ? Recommandation : **oui**.
