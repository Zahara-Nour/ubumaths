---
title: Écarts, lot ecrans-inscription
date: 2026-12-27
status: en cours
---

# Lot d'écarts `ecrans-inscription` (L280, E126)

## Reprendre ici

_Mis à jour le 2026-12-27._

- **État** : les deux écarts vérifiés dans le code, vrais tous les deux ; corrigés, revues
  `code-reviewer` et `security-auditor` sans finding bloquant, écrans vus au format iPhone ; une PR.
- **Prochaine action** : CI verte → merger, puis clore le lot (registre, `ecarts-lots.md`, archive).
- **En attente de David** : rien.
- **Pièges** : le chantier `parcours-inscription` (PR 2, branche `feat/parcours-inscription-accord`)
  modifie aussi `docs/systeme/auth.md` et l'écran d'invitation ; il ne touche ni
  `analytics-redact.ts` ni les deux écrans de ce lot.
- **Worktree / branche** : `ubumaths-wt-ecarts-ecrans-inscription`, `fix/ecarts-ecrans-inscription`.

## Les écarts

- **L280** : `redactSecretUrl` remplace la valeur de `code` par `[code]` dans l'adresse de
  `/auth/register` et `/auth/register/parent`, et nulle part ailleurs (`/python?code=` porte un
  programme, `/czar?code=` et `/grand-prix?code=` ne sont pas dans l'écart). Le lien d'inscription
  lui-même ne change pas.
  Second chemin trouvé par l'audit : le `catch` de `hooks.server.ts` écrivait les paramètres de
  l'adresse en clair dans `error_logs` ; il passe par la liste blanche des signalements
  (`maskedSearchParams`). Laissés, sans effet réel : adresses tapées à la main (`?%63ode=`),
  en-tête `Referer` vers Vercel (déjà hébergeur de la page).
- **E126** : le `<label>` de `MyCheckbox` est en `flex` : chaque morceau de texte et chaque lien
  devient une colonne. La phrase est mise dans un seul `<span>`, comme sur l'écran d'invitation.
