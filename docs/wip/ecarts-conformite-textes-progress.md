---
title: Lot d'écarts conformite-textes
date: 2026-12-18
status: en cours
---

# Lot d'écarts `conformite-textes`

## Reprendre ici

- **État** : les quatre écarts sont corrigés sur la branche (5 commits), avec typecheck à 0, cliquet
  tenu et Evoland vu à l'écran. La revue de code est passée ; l'audit de sécurité est en cours.
- **Prochaine action** : lire l'audit, puis ouvrir la PR et lancer `pnpm pr:merger <n>`, puis barrer
  V264, D49, L172 et M73 au registre et clore le lot (étape 7 de `/prendre-lot`).
- **En attente de David** : D58 (colonne `parent_email`, sortie de M73 ; rangé dans « Attend
  David »). À lui proposer : mentionner les services du § 3.7 sur la page de confidentialité ;
  héberger Typst (22 Mo) chez nous ou non.
- **Pièges** : les tests serveur expirent quand six sessions tournent (délais, sans rapport) ;
  prettier refuse `.env.example`, qu'il faut ajouter à part.
- **Worktree** : `../ubumaths-wt-ecarts-conformite-textes`, branche `fix/ecarts-conformite-textes`,
  serveur de dev sur le port 5176.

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
