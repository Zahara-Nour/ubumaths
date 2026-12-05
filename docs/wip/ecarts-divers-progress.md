---
title: Lot d'écarts « divers »
date: 2026-12-05
status: en cours
---

# Lot `divers` : V140, L141, L142, L143, E98, T35

## Reprendre ici

_Mis à jour le 2026-12-05, à l'ouverture (aucune PR encore)._

- **État** : les six écarts vérifiés dans le code, tous encore vrais. L141 et L142 en cours (sans
  question : comportement de L43 déjà suivi par David ; échappement comme les autres courriels).
- **Prochaine action** : PR 1 = L141 + L142 ; puis E98, V140, L143 selon les réponses de David.
- **En attente de David** : phase 0 de V140 et E98 ; question d'accès de L143 ; décision de T35
  (purge à 5 ans ou politique ajustée).
- **Pièges en cours** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-divers`, `fix/ecarts-divers`.

## Vérification des écarts (2026-12-05)

- **V140** (clavier après une fenêtre empilée) : vrai. `coquille-et-caches.md` l'écrit en « limite
  connue » : `ModalStackRenderer` recrée la fenêtre d'en dessous et met le clavier sur son premier
  bouton.
- **L141** (caches sans relecture à l'échéance) : vrai, preuve rouge. Le cache élève relit
  récompenses et avertissements à l'échéance (L43, #3280) mais pas le Palotin (`getBuddySync`) ;
  le cache prof ne relit rien (élèves, récompenses, avertissements, classes).
- **L142** (prénom brut dans le HTML du mail de bienvenue) : vrai. `welcome.ts` n'échappe pas,
  alors que les autres gabarits passent par `escapeHtml` (`#lib/utils/html-escape.ts`).
- **L143** (pièces jointes absentes du signalement) : vrai. `ReportedMessageContent` ne rend que
  le document du message ; l'API de contexte ne rend pas les pièces jointes ; le seau
  `chat-attachments` est privé (adresse signée).
- **E98** (403 « origine illisible » sans JavaScript) : vrai. `no-referrer` fait partir
  `Origin: null` sur un POST ; `csrfHandle` le refuse. Trois pages portent la balise :
  `/carnet/confirmer/[token]`, `/carnet/[token]`, `/auth/register/invitation/[token]`, toutes
  avec des formulaires POST.
- **T35** (purge pédagogique) : vrai. `run_cleanup_expired_data()` (dernière version :
  `20261121205833_mesures_web_vitals.sql`) n'efface aucun profil ni aucune donnée pédagogique ; la
  politique §7 promet « profil supprimé après 5 ans sans activité, données pédagogiques avec ».

## Historique
