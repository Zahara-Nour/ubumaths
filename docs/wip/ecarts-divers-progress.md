---
title: Lot d'écarts « divers »
date: 2026-12-05
status: en cours
---

# Lot `divers` : V140, L141, L142, L143, E98, T35

## Reprendre ici

_Mis à jour le 2026-12-05, PR 1 (L141 + L142) en préparation._

- **État** : PR 1 (L141 + L142) ouverte, revue `code-reviewer` faite (1 point corrigé : une
  relecture jetée réarme sa minuterie). Après son merge : barrer L141 et L142 au registre.
- **Prochaine action** : merger PR 1, puis PR 2 selon les réponses de David.
- **En attente de David** (questions posées le 2026-12-05) : phase 0 de V140 (clavier rendu à la
  carte VIP) et de E98 (balise `strict-origin` à la place de `no-referrer`) ; question d'accès de
  L143 (le prof qui examine un signalement ouvre les pièces jointes du message signalé, seul ou
  avec le contexte) ; T35 (écrire la purge des comptes inactifs depuis 5 ans, ou ajuster la
  politique).
- **Pièges en cours** : la preuve de L141 est une recherche de texte : ne pas écrire
  `this.BUDDY_TTL) {` dans le cache élève.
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

- 2026-12-05 : journal ouvert, six écarts vérifiés. L142 : `escapeHtml` sur le prénom du HTML.
  L141 : relecture à l'échéance étendue au Palotin (lecture `GET /api/student/buddy` déplacée dans
  `src/lib/utils/student-buddy-fetch.ts`) et au cache prof (élèves, récompenses, avertissements,
  classes par `GET /api/teacher/classes`) ; quatre tests du cache prof qui assertaient la
  disparition à l'échéance réécrits.
- 2026-12-05 : revue `code-reviewer` : une relecture jetée (entrée changée pendant la lecture par
  `updateWarningsOptimistic`, `invalidateClass` ou un gain du Palotin) laissait l'entrée sans
  minuterie → `rearmIfOrphan` dans les deux caches, test rouge puis vert. Laissés : nouvel essai
  toutes les minutes sans limite (comportement de L43) ; réponse des classes non validée par Zod
  (même lecture que `TeacherDashboard`).
