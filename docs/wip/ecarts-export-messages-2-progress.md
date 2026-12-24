# Lot d'écarts `export-messages-2`

## Reprendre ici

_Mis à jour le 2026-12-24._

- **État** : phase 0 validée (4 points), T61 et L256 corrigés, tests et doc écrits.
- **Prochaine action** : PR ouverte, merge à la CI verte, puis clore le lot (registre, `ecarts-lots.md`, archive).
- **En attente de David** : rien.
- **Pièges** : `max_rows` de PostgREST vaut 1 000 : `.limit(5000)` coupe en réalité à 1 000. Le mock de `export.test.ts` ne coupe rien de lui-même (`pagesByTable`).
- **Worktree / branche** : `../ubumaths-wt-ecarts-export-messages-2`, `fix/ecarts-export-messages-2`.

## Vérification (2026-12-24)

- **T61** : `private_messages` lu avec `.limit(500)`, erreur jamais regardée (`|| []`). La policy laisse l'expéditeur lire tous ses messages, y compris ceux qu'il a retirés de ses envoyés (`deleted_by_sender`) : ils sont déjà exportés, sans le dire. Le client de l'élève suffit, aucun accès nouveau.
- **L256** : `rateLimit` compte l'essai avant la lecture ; rien ne le rend en cas d'échec.
- **Même défaut dans la même route** : récompenses, traces, exercices, sessions, notifications coupés sans le dire ; plusieurs lectures en panne rendues vides.
- Comptages en prod (maximum par personne) : messages privés 3, traces 150, sessions 12, notifications 4, exercices 0, **récompenses 1 075** (une personne au-delà de 1 000 : export coupé aujourd'hui).

## Phase 0 (validée par David le 2026-12-24 : « je te suis », les quatre points)

- **Nominal** : l'export contient tous les messages privés envoyés, sans plafond ; ceux retirés des envoyés y restent, marqués comme tels.
- **Erreur** : lecture en panne → l'export échoue, au lieu d'annoncer une liste vide.
- **Quota** : un export réussi par heure ; un export en échec ne compte pas, la personne réessaie aussitôt, dans la limite de 5 essais par heure.
- **Extension proposée** : même règle (tout lire, échouer sur une panne) pour toutes les listes de l'export.
- **Limite gardée** : les listes imbriquées (réponses d'une session, messages d'une conversation avec le tuteur) restent sous le plafond de 1 000 lignes par parent.
- **Preuve** : `tests/integration/export-messages-chat.test.ts`, 1 001 messages privés : 500 sans le correctif, 1 001 avec.

## Revues (2026-12-24)

- `code-reviewer` : aucun défaut ; test des clés de tri ajouté, table par table.
- `security-auditor` : aucun bloquant, personne ne lit de données d'autrui. Laissés tels quels : après une panne, les autres lectures finissent pendant que le quota est déjà rendu (borné par les 5 essais) ; limiteur en panne, un second export dans l'heure reste possible (il échouait déjà ouvert).
- Listes imbriquées, maximums en prod : 11 réponses par session, 30 messages par conversation.
