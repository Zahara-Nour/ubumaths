---
title: Lot d'écarts carnet-notifications-2
date: 2026-12-05
status: phase 0 posée, attend les réponses de David
---

# Lot d'écarts `carnet-notifications-2`

## Reprendre ici

_Mis à jour le 2026-12-05, avant l'ouverture de la PR._

- **État** : D37, D38, D39 codés, tests verts (intégration : ecarts-messagerie, carnet-courriels-exception, carnet-passage-quotidien, anon-preparation), revues faites (code-reviewer, security-auditor : aucun bloquant). Rendu de la page d'envoi vérifié (Chromium, rubrique « Non assignés »).
- **Prochaine action** : PR → CI verte → merge → `db:migrate` (2 migrations additives : `20261205144955`, `20261205145217` ; `migration list --linked` avant) → barrer D37, D38, D39 au registre, clore le lot.
- **En attente de David** : rien. À lui signaler : le « Se désabonner » de la messagerie n'arrête que le premier enfant d'un courriel groupé (limite écrite dans la doc du carnet).
- **Pièges en cours** : D37 retourne L83 (un élève sorti de toutes ses classes redevient joignable, voulu).
- **Worktree / branche** : `../ubumaths-wt-ecarts-carnet-notifications-2` · `fix/ecarts-carnet-notifications-2`.

## Écarts du lot

| Écart | Constat                                                                       | État    |
| ----- | ----------------------------------------------------------------------------- | ------- |
| D37   | le prof ne peut pas envoyer une notification à son nom à un élève hors-classe | corrigé |
| D38   | un parent de deux enfants reçoit deux courriels d'alerte le même jour         | corrigé |
| D39   | le carnet d'un élève qui change de classe repart de zéro                      | corrigé |

## Vérification (2026-12-05)

- **D37 vrai** : `createNotification` (`src/lib/server/notifications.ts`) et la policy « Teachers can create notifications for their classes » (migration `20261128163026`) n'acceptent qu'un élève d'adhésion **active** ; la page `/dashboard/teacher/notifications` ne liste que les élèves des classes actives. La lecture, elle, marche déjà (policy « Users can view notifications targeting them » : `auth.uid() = any(target_user_ids)`).
- **D38 vrai** : `sendExceptions` (`src/lib/server/carnet/courriels.ts`) envoie un courriel par ligne du plan, une ligne = une adresse d'**un** élève ; un parent inscrit pour deux enfants a deux lignes, donc deux courriels. Idem pour le message trimestriel.
- **D39 vrai** : changer de classe = adhésion à A archivée + adhésion neuve à B (`remove-from-class`, `add-to-class`). Le carnet compte depuis « la plus ancienne adhésion **active** » (`carnet_payload`, `carnet_current_exceptions`, Q43) : la date d'arrivée dans B. Les semaines d'avant disparaissent.

## Phase 0 (2026-12-05)

### D37 — notification à un élève hors-classe

- **Nominal** : Lou n'est dans aucune classe (rubrique « Non assignés »). Sur la page d'envoi des notifications, le prof voit une rubrique « Non assignés » sous ses classes, coche Lou, envoie. Lou la voit dans sa cloche comme les autres.
- **Limite** : un élève qui a quitté toutes ses classes est hors-classe : il redevient joignable (aujourd'hui refusé depuis L83).
- **Erreur** : viser un compte qui n'est pas un élève (prof, admin, identifiant inconnu) → refus, comme aujourd'hui.
- **Q1 (question d'accès)** — qui pourra lire quoi qu'il ne pouvait pas lire avant ? **Un élève hors-classe pourra lire une notification que le prof lui adresse à son nom.** Rien d'autre : ni les notifications de classe, ni celles d'un autre élève. D'accord ?

### D38 — un seul courriel pour deux enfants

- **Nominal** : le même jour, Léa a une évaluation non faite et Tom des révisions en retard ; leur parent a la même adresse pour les deux. Il reçoit **un** courriel : « Carnet de liaison de Léa et Tom », une partie par enfant (le motif, le lien de son carnet, « ne plus recevoir » pour cet enfant).
- **Limite** : seul Tom a une alerte ce jour-là → un courriel qui ne parle que de Tom (comme aujourd'hui). Alertes de Léa lundi et de Tom jeudi → deux courriels, à deux jours différents (on ne retient pas une alerte pour attendre l'autre).
- **Erreur** : Brevo refuse le courriel → les deux enfants sont marqués « échec » et réessayés le lendemain, comme aujourd'hui.
- **Q2** — même regroupement pour le **message trimestriel** (les deux enfants le reçoivent en général le même jour) ? Reco : oui.
- **Q3** — deux parents différents, chacun inscrit pour les deux enfants → un courriel chacun (on regroupe par adresse, jamais entre deux adresses). Reco : oui.

### D39 — le carnet garde l'année après un changement de classe

- **Nominal** : Sam était en 6e A depuis la rentrée ; le 10 janvier il passe en 6e B. Son parent voit toujours les cases depuis la semaine de la rentrée, avec les jours de travail de Sam en 6e A.
- **Limite** : un élève arrivé de l'extérieur le 10 janvier (première classe de l'année) → le carnet part du 10 janvier, comme aujourd'hui (Q43). Le point de départ devient : **la première adhésion de l'élève, active ou archivée**, jamais avant la rentrée.
- **Limite** : les évaluations de l'ancienne classe ne reviennent pas (le carnet ne montre que celles des classes actuelles).
- **Q4 (question d'accès)** — qui pourra lire quoi qu'il ne pouvait pas lire avant ? **Le parent (et l'élève, même carnet) relit les cases de régularité des semaines passées dans l'ancienne classe**, qu'il voyait déjà avant le changement et qui disparaissaient après. Rien d'autre (ni notes, ni jours, ni l'ancienne classe). D'accord ?
- **Q5** — même point de départ pour l'**alerte d'inactivité** (pas de jour de travail pendant N jours de classe) ? Aujourd'hui un changement de classe la remet à zéro : Sam inactif depuis 10 jours, changé de classe, n'a pas d'alerte avant 15 jours de plus. Reco : oui, même point de départ partout (un seul « depuis quand »).

**Réponse de David (2026-12-05)** : « je suis tes recos » → Q1 et Q4 acceptées (accès tels qu'écrits), Q2 oui, Q3 oui, Q5 oui.

## Historique

- 2026-12-05 : D37, D38, D39 codés ; revues (liste vide refusée par la policy, `userIds` borné, limite du désabonnement écrite) ; empreinte de la policy mise à jour.
- 2026-12-05 : phase 0 validée (« je suis tes recos »).
- 2026-12-05 : lot réservé et worktree créé par `pnpm ecarts lancer` ; écarts vérifiés ; phase 0 posée.
