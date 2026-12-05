---
title: Lot d'écarts « divers »
date: 2026-12-05
status: en cours
---

# Lot `divers` : V140, L141, L142, L143, E98, T35

## Reprendre ici

_Mis à jour le 2026-12-05, après #3673._

- **État** : L141, L142 (#3664), V140, E98 (#3669), L143 (#3673) corrigés et barrés au registre.
  Reste T35. Aucun worktree ouvert.
- **Prochaine action** : PR 4 = T35, option (a) validée par David le 2026-12-05 : purge réelle des
  comptes inactifs depuis 5 ans (politique §7 : profil supprimé avec ses données pédagogiques).
  D'abord : compter en lecture seule (MCP prod) les comptes concernés ; relire
  `run_cleanup_expired_data()` (dernière version : `20261121205833_mesures_web_vitals.sql`) et
  `delete_user_account`. Migration DESTRUCTIVE : s'arrêter avant `db:migrate` et expliquer à David
  ce qui serait perdu ; ne pas merger sans son go.
- **En attente de David** : rien (L143 : accès laissé ouvert quel que soit le statut du
  signalement, validé le 2026-12-05).
- **Pièges en cours** : aucun.
- **Worktree / branche** : aucun (prochain : `../ubumaths-wt-ecarts-divers-4`, `fix/ecarts-divers-4`).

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
- 2026-12-05 : #3664 mergée (L141, L142), lignes barrées au registre.
- 2026-12-05 : David valide V140 et E98. E98 : `strict-origin` à la place de `no-referrer` sur les
  trois pages à jeton ; `carnet.spec.ts` confirme l'adresse sans JavaScript (rouge 403 avant, vert
  après, ordi-chrome). V140 : `ModalStackRenderer` retient le rang de l'élément focalisé au push et
  le rend au retour ; test navigateur rouge puis vert. Parcours VIP réel non rejoué (il faut un
  élève avec une carte de pioche) : le test navigateur couvre le mécanisme. Audit : jeton possible
  dans le Referer des préchargements de scripts, vers le site seulement, antérieur → L148.
- 2026-12-05 : #3669 mergée (V140, E98), lignes barrées au registre.
- 2026-12-05 : L143 tranché par David (« je te suis » → accès (a), message signalé seul). T35 reste ouvert. Session relancée.
- 2026-12-05 : L143 codé (branche `fix/ecarts-divers-3`), sans migration. L'API de contexte rend
  `reported_attachments` (message signalé seul) ; `GET /api/moderation/messages/[id]/attachments/[attachmentId]`
  (prof/admin) signe par le client service après trois gardes de
  `src/lib/server/moderation-attachments.ts` : signalement existant, pièce jointe du message,
  chemin `<conversation>/<uuid>/<nom>`. Le chemin réel du chat a un uuid TEMPORAIRE en 2ᵉ segment
  (pas l'id du message, cf. `ChatWindow`), d'où la garde sur la conversation. Preuves : test
  navigateur rouge sans le correctif ; intégration rouge par mutation de chacune des deux gardes ;
  rendu vu à l'écran (prof local, lien sous le message signalé seul, 303 puis fichier 200).
- 2026-12-05 : revues. `code-reviewer` : rien de bloquant ; sa suggestion de comparer le 2ᵉ
  segment du chemin à l'id du message est écartée (uuid temporaire de `ChatWindow`, elle
  refuserait toutes les vraies pièces jointes). `security-auditor` : rien de bloquant ; note :
  accès ouvert quel que soit le statut du signalement → question à David.
- 2026-12-05 : #3673 mergée (L143), ligne barrée au registre. Décisions de David (« je valide »,
  sur recommandation) : L143, accès aux pièces jointes quel que soit le statut du signalement
  (le prof doit pouvoir rouvrir un signalement classé) ; T35, option (a), purge réelle.
