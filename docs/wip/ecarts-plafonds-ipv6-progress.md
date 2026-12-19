---
title: Lot d'écarts plafonds-ipv6 (L152)
date: 2026-12-08
status: PR ouverte
---

# Lot `plafonds-ipv6` : L152

## Reprendre ici

_Mis à jour le 2026-12-19, avant toute PR._

- **État** : code, tests, doc et revues faits (aucun bloquant) ; PR ouverte, CI en cours.
- **Prochaine action** : merge ; puis L152 « en attente de David (deploy:prod) » au registre et
  dans « Attend David » de `ecarts-lots.md` ; inscrire au registre le compteur par /48 (revue).
- **En attente de David** : `deploy:prod` après le merge.
- **Pièges en cours** : l'adresse gardée comme preuve (consentement parental, suppression de
  compte) reste l'adresse exacte, ne pas y brancher l'utilitaire. Pas de migration.
- **Worktree / branche** : `../ubumaths-wt-ecarts-plafonds-ipv6` · `fix/ecarts-plafonds-ipv6`.

## L'écart

L152 (bug latent, sécurité) : les plafonds par IP comptent par adresse exacte. En IPv6, un abonné
dispose de tout un /64 et change d'adresse à volonté : il contourne le plafond. Décision de David
du 2026-12-08 : regrouper l'IPv6 par /64, chantier à part.

## Ce que dit le code (vérifié le 2026-12-08)

L'écart est vrai. Clés construites avec l'adresse exacte :

| Plafond                                    | Où                                   | Seuil                          |
| ------------------------------------------ | ------------------------------------ | ------------------------------ |
| Connexion (adresse + mot de passe)         | `checkLoginRateLimitByIP`            | 5 / 15 min                     |
| Connexion Google                           | `checkOAuthRateLimitByIP`            | 100 / 15 min                   |
| Élévation admin                            | `checkElevationRateLimitByIP`        | 5 / 15 min                     |
| Inscription                                | `checkSignupRateLimitByIP`           | 40 / h                         |
| Lien d'inscription d'une classe            | `checkClassSignupLinkRateLimitByIP`  | 200 / h                        |
| Mot de passe oublié                        | `checkPasswordResetRateLimitByIP`    | 20 / h                         |
| Carnet (lecture, confirmation, lien perdu) | trois `rateLimit(\`carnet…:${ip}\`)` | 30 / min, 10 / min, 5 / 10 min |
| Journal des erreurs du navigateur          | `rateLimit(\`error-log:${ip}\`)`     | 20 / min                       |

Déjà regroupé par /64 : les mesures web-vitals (`rateLimitSubject`, `reception.ts`).

Le plafond de connexion compte **tous** les essais, réussis ou non (pas de remise à zéro après une
connexion réussie).

### Relu le 2026-12-19 (code changé par d'autres sessions)

L'écart reste vrai : toutes les clés par IP prennent encore l'adresse exacte, seul web-vitals
regroupe par /64. Ce qui a changé :

- connexion par IP : 5 → **100 / 15 min** (`LOGIN_IP_LIMIT`, e9861ca43d) ;
- inscription par IP : 40 → **100 / h** (`SIGNUP_IP_LIMIT`, 5252212949) ;
- connexion réussie : remet à zéro le compteur **par adresse e-mail** (`clearLoginRateLimitByEmail`,
  df70bd33b5), pas celui par IP ;
- nouveau plafond par IP : vérification d'un exercice Blockly par un visiteur non connecté
  (`blocs-verifier:ip:${ip}`, 20 / min, `api/blockly-exercises/[id]/verifier`).

Conséquence : Q1 est sans objet (avec 100 essais par réseau, une classe en IPv6 regroupée par /64
n'est plus bloquée au 6e élève). Q2 compte un plafond de plus (Blockly).

## Phase 0 — comportements (à valider)

**Nominal**

- IPv4 : rien ne change, compté par adresse entière.
- IPv6 : compté par les 4 premiers groupes. `2001:db8:1:2:aaaa::1` et `2001:db8:1:2:bbbb::9`
  partagent le même compteur ; `2001:db8:1:3::1` en a un autre.
- Même adresse écrite autrement (majuscules, zéros, `::`) : même compteur.

**Limite**

- IPv4 écrite en IPv6 (`::ffff:203.0.113.7`) : comptée comme l'IPv4 `203.0.113.7`.
- À la mise en prod, les compteurs IPv6 en cours repartent de zéro une fois (fenêtre d'une heure
  au plus).
- L'adresse gardée comme preuve (consentement parental, suppression de compte) reste exacte.

**Erreur**

- Adresse absente : comme aujourd'hui (chaque plafond garde sa conduite, ouvert ou fermé).
- Adresse illisible : prise telle quelle, comme aujourd'hui.

**Questions**

- ~~**Q1**~~ : sans objet depuis le 2026-12-11 (connexion par IP portée à 100 / 15 min).
- **Q2** : périmètre. Les six plafonds de `rateLimiter.ts` seulement, ou aussi le carnet, le
  journal des erreurs et la vérification Blockly (même utilitaire partout) ?

## Fait (2026-12-19)

- **Q2** : David, « Je te suis » → tous les plafonds par adresse.
- Outil commun `rateLimitSubject` (`src/lib/server/rate-limit-subject.ts`), sorti de
  `web-vitals/reception.ts` (tests déplacés). Branché sur les six `…ByIP` de `rateLimiter.ts`, les
  trois clés du carnet, `api/errors/log` et « Vérifier » de Blockly sans compte.
- Tests rouges vus avant le correctif (18 rouges, chacun sur la clé ou le compteur), verts après.
  Test neuf : `api/blockly-exercises/[id]/verifier/__tests__/plafond.test.ts`.
- Doc : `docs/systeme/serveur.md` § 1.5 (règle et `couvre:`), ligne L152 retirée de `auth.md`.

## Revues (2026-12-19)

- **Code (Sonnet)** : aucun bloquant, aucun plafond oublié. Corrigé : l'IPv4 écrite en hexadécimal
  (`::ffff:cb00:7107`) tombait dans le préfixe `0:0:0:0` (un compteur pour tous) → reconvertie en
  IPv4, test rouge vu avant. L'adresse passée à `redeemInvitation` est une preuve d'acceptation
  des CGU : exacte, voulu.
- **Sécurité (Opus)** : aucun bloquant. Laissé hors PR, à inscrire au registre : un attaquant avec
  un /56 ou un /48 (tunnel IPv6 gratuit) tourne encore sur 256 à 65 536 compteurs ; parade
  proposée, un second compteur par /48 au seuil plus large. Les plafonds par e-mail bornent
  toujours le forçage d'un compte. Info : un établissement en IPv6 partage désormais un compteur,
  comme sous NAT IPv4 (connexion 100 / 15 min) ; formes rares (`::a.b.c.d`, mappée non
  compressée, NAT64, Teredo) regroupent trop sans fuite, Vercel ne les émet pas.
