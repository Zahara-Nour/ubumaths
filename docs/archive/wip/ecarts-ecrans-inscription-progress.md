---
title: Écarts, lot ecrans-inscription
date: 2026-12-27
status: clos
---

# Lot d'écarts `ecrans-inscription` (L280, E126)

## Reprendre ici

_Mis à jour le 2026-12-27, lot clos (#4718)._

- **État** : lot clos. L280 et E126 corrigés et mergés ; ils restent ouverts au registre jusqu'au
  prochain `deploy:prod`.
- **Prochaine action** : aucune.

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
