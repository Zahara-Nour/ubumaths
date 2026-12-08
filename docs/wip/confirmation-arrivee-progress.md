# Chantier `confirmation-arrivee`

## Reprendre ici

_Mis à jour le 2026-12-08, PR 1 revue, PR ouverte._

- **État** : PR 1 (arrivée après confirmation) codée et vue à l'écran : lien du courriel → `/dashboard?bienvenue=1`, message « Ton adresse est confirmée. Bienvenue dans la classe … ! » une fois ; lien expiré → connexion avec un message clair. Tests verts, `check:incremental` 0 erreur.
- **Prochaine action** : PR 1 en cours de merge (revues code + sécurité sans bloquant). Puis PR 2 (palotin par défaut + rappel) après les réponses de David.
- **En attente de David** : questions Q1 à Q4 de la PR 2 (ci-dessous).
- **Pièges en cours** : la redirection n'ajoute la bienvenue que sans `next` explicite et pour `signup`/`email`.
- **Worktree / branche** : `../ubumaths-wt-confirmation-arrivee`, `feat/confirmation-arrivee`

## But

Après la confirmation de son adresse (lien du courriel), l'élève arrive connecté sur son tableau
de bord avec un mot de bienvenue, au lieu de l'accueil du site sans un mot. Ensuite, ne plus
l'arrêter sur le choix du Palotin.

## Décisions de David (2026-12-08)

1. **(validé)** Rester connecté après la confirmation, arriver sur `/dashboard` avec « Ton adresse
   est confirmée. Bienvenue dans la classe 1SPE 1 ! », une fois (pas au rechargement).
2. **(validé)** Lien déjà utilisé ou expiré → connexion, « Ce lien a déjà servi ou a expiré. Si tu
   as déjà confirmé ton adresse, connecte-toi. »
3. **(validé)** Lien ouvert sur un autre appareil : connecté sur cet appareil (inchangé).
4. **(validé)** Mot de passe oublié : inchangé.
5. **PR 2** : plus de page de choix du Palotin à l'arrivée ; un Palotin attribué par défaut, et un
   rappel dans le tableau de bord pour le choisir. David trouve la page du choix à refaire.

## Questions ouvertes (PR 2)

- **Q1** : Palotin par défaut tiré au hasard, ou toujours le même (Cotice, « le pote
  encourageant ») ?
- **Q2** : le rappel reste-t-il jusqu'au choix, ou peut-on le fermer ?
- **Q3** : choisir depuis le rappel par le quiz actuel ou par trois cartes ? La page à refaire :
  dans ce chantier ou plus tard ?
- **Q4** : ce premier choix reste gratuit, la règle actuelle derrière (premier changement gratuit,
  ensuite 50 gidouilles) ?

## Journal

- 2026-12-08 : constat en prod (inscription test 1SPE 1) : clé SMTP Brevo désactivée → signUp en
  500 masqué à l'élève ; David l'a réactivée, courriel reçu. Arrivée après confirmation sur `/`,
  quiz du Palotin par-dessus. PR 1 codée.
- 2026-12-08 : revues PR 1 sans bloquant ; `replaceState` dans `onMount` signalé à risque en dev,
  démenti par `pnpm voir` (0 erreur, paramètre retiré) ; constante `WELCOME_PARAM` partagée
  (`#lib/utils/welcome-param.ts`). Info sécurité hors périmètre : la connexion affiche tout texte de
  `?error=` (texte seul, échappé).
