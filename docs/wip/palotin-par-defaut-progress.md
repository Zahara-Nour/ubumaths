# Chantier `palotin-par-defaut`

## Reprendre ici

_Mis à jour le 2026-12-08, revues faites, PR ouverte._

- **État** : codé et revu (code Opus + sécurité, sans bloquant ; points corrigés : export RGPD des deux dates, sortie du quiz à chaque étape, 409 relu). Tests verts : intégration complète (667 fichiers), ciblés, `check:incremental`, cliquet, `lint:fast`. Bandeau vu à l'écran (`pnpm voir`, petit téléphone).
- **Prochaine action** : CI verte → `pnpm check:migrations --pr <n>` → merge → `db:migrate` (4 conditions réunies ; `migration list --linked` avant) → dire à David de déployer vite.
- **En attente de David** : `deploy:prod` après le `db:migrate` (sans lui, les élèves neufs ont un Palotin tiré, sans bandeau).
- **Pièges en cours** : la migration AVANT le code (schémas de réponse) ; un prof garde une ligne `student_buddies` inutile (créé élève puis promu), comme `game_players`, assumé.
- **Worktree / branche** : `../ubumaths-wt-palotin-par-defaut`, `feat/palotin-par-defaut`

## But

Ne plus arrêter l'élève qui arrive sur le quiz du Palotin : un Palotin tiré au hasard dès la
création du compte, et un rappel dans le tableau de bord pour le choisir.

## Décisions de David (2026-12-08)

1. Palotin par défaut **tiré au hasard** (Giron, Pile, Cotice).
2. Le rappel **peut être fermé** (×) ; il ne revient plus.
3. La page de choix (quiz) **sera refaite dans un autre chantier** ; le rappel ouvre le quiz actuel.
4. Le choix depuis le rappel est **gratuit et ne compte pas** comme un changement ; derrière, la
   règle actuelle (1er changement gratuit, ensuite 50 gidouilles).
5. Réponse « je te suis » aux deux questions posées avec recommandation :
   - **A (accès)** : l'élève et le prof lisent les deux dates nouvelles (`chosen_at`,
     `choice_reminder_dismissed_at`) comme le reste de la fiche du Palotin ; écriture par le
     serveur seulement.
   - **B** : les 22 élèves de prod sans Palotin en reçoivent un au hasard, avec le bandeau.

## Phase 0 — comportements (validés)

1. Nouvel élève : un Palotin au hasard dès la création du profil ; tableau de bord sans le quiz.
2. Bandeau en haut du tableau de bord : « Ton Palotin, c'est Pile. Choisis celui qui te
   ressemble ! » [Choisir] [×]. « Choisir » ouvre le quiz actuel.
3. × : le bandeau ne revient plus (retenu en base, tous appareils).
4. Choisir depuis le bandeau : gratuit, ne compte pas ; même Palotin que le tiré → bandeau parti.
5. Élèves qui avaient déjà choisi (59 en prod) : `chosen_at` = date de création, pas de bandeau.

## Journal

- 2026-12-08 : phase 0 validée ; worktree créé.
- 2026-12-08 : tests d'intégration vus rouges sans la migration (10 sur 13, les 3 verts = témoins
  de l'existant) ; migration, code, bandeau. Revue code : quiz sans sortie sur un 409 (corrigé),
  ligne Palotin d'un futur prof (assumé, commentaire de migration), décors qui ignoraient l'erreur
  de suppression (corrigé). Revue sécurité : export RGPD sans les deux dates (corrigé). Non faits
  (suivi possible) : test du rattrapage, des courses ; 409 `conflict` non distingué de `already`.
