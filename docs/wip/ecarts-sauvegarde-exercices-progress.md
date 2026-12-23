---
title: Écarts — sauvegarde des exercices (L238)
date: 2026-12-23
status: phase 0 écrite, attend la réponse de David
---

# Écarts : sauvegarde des exercices

## Reprendre ici

_Mis à jour le 2026-12-23, avant toute PR._

- **État** : L238 rejoué et confirmé en local ; la restauration est cassée aussi. Rien de corrigé.
- **Prochaine action** : après la réponse de David, coder la phase 0 ci-dessous.
- **En attente de David** : la question d'accès (« Phase 0 »).
- **Pièges en cours** : `versions-exercices-sauvegarde.test.ts` passe par le client service et ne voit pas les refus de la RLS ; seul `sauvegarde-exercices-admin.test.ts` (vraie session admin, 4 rouges sur 5 voulus) les montre. Pas de PR tant qu'il est rouge.
- **Worktree / branche** : `../ubumaths-wt-ecarts-sauvegarde-exercices`, `fix/ecarts-sauvegarde-exercices`.

## Constats (rejoués le 2026-12-23, pile de test, compte admin)

`pnpm test:integration tests/integration/sauvegarde-exercices-admin.test.ts` :

1. **Export** : l'exercice public y est, le privé non, sans erreur. Le nombre affiché sur la page est faux de la même façon.
2. **Restauration d'un exercice supprimé** : refusée (« new row violates row-level security policy »). Seul un prof peut créer un exercice, et l'admin n'en est pas un.
3. **Restauration « remplacer »** : la ligne n'est pas modifiée, mais elle est comptée « remplacée » (l'`update` ne compte pas ses lignes). L'écriture de la version, elle, sort en erreur.

Lus dans le code, pas rejoués :

- modèles d'exercices non système, favoris et liens de partage : mêmes règles, donc absents aussi ;
- l'export lit `exercises` sans pagination : au-delà de 1000 lignes (`max_rows`), la suite manquerait sans erreur. Nombre total en prod non vérifié (connexion Supabase refusée dans cette session).

## Phase 0 (à valider)

**Question d'accès** : qui pourra lire quoi, qu'il ne pouvait pas lire avant ? L'admin, par le fichier de sauvegarde seulement : les exercices privés du prof, ses modèles, ses favoris et ses liens de partage. Personne d'autre.

- **Chemin A (recommandé)** : après `requireAdmin`, les deux routes et la page passent par le client service. Aucune règle de la base ne change, pas de migration.
- **Chemin B** : des policies « l'admin lit et écrit tous les exercices ». Migration, et l'admin verrait les exercices privés dans toutes les pages du site.

Comportements :

- **Nominal** : le fichier contient tous les exercices, privés compris, avec toutes leurs versions ; la page affiche le vrai nombre ; un exercice supprimé revient à la restauration, privé s'il l'était, au nom de son auteur.
- **Limite** : plus de 1000 exercices → tous dans le fichier.
- **Erreur** : une ligne que la base n'a pas modifiée est comptée en échec, jamais « remplacée » ; un compte non admin reçoit toujours un refus, avant toute lecture.
