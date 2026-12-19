# Chantier `palotin-par-defaut`

## Reprendre ici

_Mis à jour le 2026-12-08 : chantier CLOS, journal archivé._

- **État** : clos. #3771 mergée, migration jouée, livrée dans la v0.134.0 ; vérifié en prod par David : un élève neuf arrive sur le tableau de bord sans quiz, avec le bandeau pour choisir son Palotin. Compte de test supprimé, aucune ligne orpheline (vérifié en lecture seule).
- **Prochaine action** : aucune. Chantier à venir (David) : refaire la page de choix du Palotin.
- **Versement** : `docs/systeme/buddy-palotins.md`.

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
