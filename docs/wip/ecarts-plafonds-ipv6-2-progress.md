---
title: Lot d'écarts plafonds-ipv6-2 (L224)
date: 2026-12-19
status: en cours
---

# Lot `plafonds-ipv6-2` : L224

## Reprendre ici

_Mis à jour le 2026-12-19, revues faites, PR ouverte._

- **État** : Q1 et Q2 validées (« oui »). Correctif commité sur la branche : `checkAddressRateLimit`
  dans `rateLimiter.ts`, `wideRateLimitSubject` dans `rate-limit-subject.ts`, doc `serveur.md`.
  Tests verts (144), `check:incremental` 0 erreur, cliquet tenu.
- **Prochaine action** : CI verte → merge (`pnpm pr:merger`), puis clore le lot (étape 7).
- **En attente de David** : avis sur le blocage possible de l'élévation par un /48 (§ Revues).
- **Pièges** : l'adresse gardée comme preuve reste exacte. Pas de migration (clés libres).
  Rien à voir à l'écran (serveur seul).
- **Worktree / branche** : `../ubumaths-wt-ecarts-plafonds-ipv6-2` · `fix/ecarts-plafonds-ipv6-2`.

## L'écart

L224 (bug latent, sécurité), relevé par l'audit de L152 (#4280) : les plafonds par adresse
comptent l'IPv6 par /64. Un attaquant qui obtient un /56 ou un /48 (tunnel IPv6 gratuit) dispose
de 256 à 65 536 blocs /64, donc d'autant de compteurs. Parade proposée par l'audit : un second
compteur par /48, au seuil plus large.

## Ce que dit le code (vérifié le 2026-12-19)

Vrai : `rateLimitSubject` (`src/lib/server/rate-limit-subject.ts`) coupe à 4 groupes (/64), et
chaque `check…ByIP` de `rateLimiter.ts` ne prend qu'un compteur.

| Plafond                         | Fonction                            | Seuil /64    | Panne  |
| ------------------------------- | ----------------------------------- | ------------ | ------ |
| Connexion (mot de passe)        | `checkLoginRateLimitByIP`           | 100 / 15 min | ouvert |
| Connexion Google                | `checkOAuthRateLimitByIP`           | 100 / 15 min | ouvert |
| Élévation admin                 | `checkElevationRateLimitByIP`       | 5 / 15 min   | fermé  |
| Inscription                     | `checkSignupRateLimitByIP`          | 100 / h      | ouvert |
| Lien d'inscription d'une classe | `checkClassSignupLinkRateLimitByIP` | 200 / h      | fermé  |
| Mot de passe oublié             | `checkPasswordResetRateLimitByIP`   | 20 / h       | ouvert |

Hors `rateLimiter.ts`, aussi par adresse : carnet (3 clés), journal des erreurs, « Vérifier » de
Blockly sans compte.

## Phase 0 — comportements (à valider)

**Nominal**

- IPv4 : rien ne change (un seul compteur, l'adresse entière).
- IPv6 : deux compteurs. Celui du /64, inchangé ; un second pour les 3 premiers groupes (/48),
  au seuil plus large. Refus dès que l'un des deux est plein.
- Exemple : `2001:db8:1:2::5` et `2001:db8:1:9::5` ont deux compteurs /64 différents, mais
  le même compteur /48 (`2001:db8:1`).

**Limite**

- Un opérateur mobile peut donner des /64 à beaucoup d'abonnés **différents** dans un même /48 :
  un seuil /48 trop serré bloquerait des inconnus entre eux (un soir de rentrée, des élèves
  qui s'inscrivent tous depuis leur téléphone). D'où un seuil large.
- Le compteur /48 n'est compté qu'une fois que le /64 a laissé passer (ne pas brûler le /48
  avec des essais déjà refusés).

**Erreur**

- Panne du compteur /48 : même conduite que le /64 du même plafond (ouvert ou fermé).

**Questions**

- **Q1 — quels plafonds ?** L'audit cite l'inscription, le lien d'inscription d'une classe et la
  connexion. Proposition : les six `check…ByIP` de `rateLimiter.ts`, pas le carnet, le journal des
  erreurs ni Blockly (petits enjeux).
- **Q2 — seuil /48 ?** Proposition : 10 fois le seuil /64 (connexion 1 000 / 15 min, inscription
  1 000 / h, lien de classe 2 000 / h, mot de passe oublié 200 / h, élévation 50 / 15 min).
  Un attaquant avec un /48 passe ainsi de 6,5 millions d'inscriptions par heure à 1 000.

## Fait (2026-12-19)

- **Q1, Q2** : David, « oui » → les six `check…ByIP`, seuil /48 = 10 × seuil /64.
- Tests rouges vus avant le correctif (15 rouges dans `rateLimiter.test.ts`, bloc L224), verts
  après. Tests L152 ajustés pour ne compter que les clés /64.
- `checkAddressRateLimit` : /64 d'abord ; le /48 (`<préfixe>/48:<a:b:c>`) n'est compté que si
  le /64 laisse passer ; même `failClosed`. IPv4 : clés inchangées, aucun compteur /48.
- Doc : `docs/systeme/serveur.md` § 1.5.

## Revues (2026-12-19)

- **Code (Sonnet)** : aucun bloquant ; clés /64 et IPv4 inchangées, `!ip` et `failClosed`
  préservés. Corrigé : un refus du /48 est journalisé comme tel (`maskKey` ne garde que le
  dernier groupe) ; le test « 1 001e essai » lit `SIGNUP_IP_LIMIT`.
- **Sécurité (Opus)** : aucun bloquant. Point soumis à David : l'élévation admin (50 / 15 min
  par /48, fermée en panne) peut être bloquée 15 min par un voisin du même /48 mobile qui
  obtient au moins 10 /64 ; cible non choisie, coûteux, jugé acceptable. Parade si besoin :
  pas de /48 pour l'élévation. Le reste (plusieurs /48, formes d'adresse rares, journaux)
  raisonnable à laisser.
