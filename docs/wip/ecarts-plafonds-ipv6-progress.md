---
title: Lot d'écarts plafonds-ipv6 (L152)
date: 2026-12-08
status: phase 0 posée, attend David
---

# Lot `plafonds-ipv6` : L152

## Reprendre ici

_Mis à jour le 2026-12-08, avant toute PR._

- **État** : lot pris, code lu, phase 0 écrite ci-dessous ; aucun code écrit.
- **Prochaine action** : sur la réponse de David à Q1 et Q2, tests rouges puis code (un utilitaire
  commun, tiré de `rateLimitSubject` de `src/lib/server/web-vitals/reception.ts`).
- **En attente de David** : Q1 (plafond de connexion, 5 essais par réseau) et Q2 (périmètre).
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

- **Q1** : un établissement en IPv6 partagera un seul compteur, comme un établissement en IPv4
  aujourd'hui. Le plafond de connexion par adresse et mot de passe (5 essais / 15 min par réseau,
  réussis compris) bloquerait alors le 6e élève d'une classe. Le garder à 5, ou le relever ?
- **Q2** : périmètre. Les six plafonds de `rateLimiter.ts` seulement, ou aussi le carnet et le
  journal des erreurs (même utilitaire partout) ?
