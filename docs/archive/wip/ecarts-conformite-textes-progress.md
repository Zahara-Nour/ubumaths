---
title: Lot d'écarts conformite-textes
date: 2026-12-18
status: clos
---

# Lot d'écarts `conformite-textes`

## Reprendre ici

- **État** : lot clos le 2026-12-18 (#4243, #4246). V264, D49, L172 et M73 attendent la prod
  (`deploy:prod`), puis la vérification notée dans `verifications-manuelles.md`.
- **Sorties** : D58 et T46 (« Attend David »), D59 (lot `typst-local`).

## Écarts du lot

- V264 · texte de la politique de confidentialité (cookies, âges) ; tranché le 2026-12-13.
- D49 · services tiers qui reçoivent l'IP des élèves ; tranché le 2026-12-13.
- L172 · `vip-cards/exchange` sans `requireConsent`.
- M73 · code mort (scope `gmail.send`, `parent_email`, `SENTRY_DSN`) et commentaire faux.

## Journal

### 2026-12-18

- Lot ouvert par `pnpm ecarts lancer` ; journal créé.
- L172 : `requireConsent` dans `exchange` (test rouge puis vert).
- M73 : scope `gmail.send`, `gmail.ts` et `SENTRY_DSN` retirés ; commentaires et doc corrigés ;
  `parent_email` laissé à David (D58).
- V264 : « du CP à la Terminale ». Le cookie réécrit par le navigateur n'avait pas `Secure` :
  David a choisi de corriger le code (`browserCookieMethods`) ; phrase validée mise en ligne.
- D49 : police Press Start 2P servie par `@fontsource` ; CSP sans Google Fonts. jsDelivr, Plotly,
  YouTube nocookie et unpkg sont inscrits au § 3.7 du registre des sous-traitants. `/dev/api`
  (unpkg) est réservé à l'admin en prod. Pyodide reste sur jsDelivr (trop lourd) ; Typst pèse
  22 Mo, question posée à David.
- PR #4243 mergée ; PR #4246 (phrase des services tiers dans la politique) mergée. Lot clos.
