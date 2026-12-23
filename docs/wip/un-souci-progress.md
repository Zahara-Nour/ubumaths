# un-souci — signaler un problème en deux gestes

## Reprendre ici

_Mis à jour le 2026-12-23, au démarrage._

- **État** : phase 0 validée par David le 2026-12-23 ; partie 1 en cours
- **Prochaine action** : finir la partie 1 (bouton, panneau, envoi fiable), PR
- **En attente de David** : rien
- **Pièges** : la migration doit être en prod AVANT le code (phrase vide refusée sinon)
- **Worktree / branche** : `../ubumaths-wt-un-souci`, `feat/un-souci`

## Pourquoi

Ouverture prochaine du site à tous les élèves. Constat du 2026-12-23 : formulaire trop long
(titre, description de 20 caractères), bouton absent hors du tableau de bord, et envoi peu fiable.
En un an, 6 signalements écrits à la main en prod, aucune capture.

Défauts relevés : l'adresse de la page restait celle du premier signalement (`$derived` sans
dépendance réactive) ; les erreurs des 10 dernières secondes, encore en file dans le navigateur,
arrivaient au journal après le signalement et n'y étaient pas jointes ; une adresse de plus de
500 caractères faisait refuser l'envoi ; les actions disaient `.flex` au lieu du bouton.

## Phase 0 (validée par David le 2026-12-23)

1. **Bouton « Un souci ? »** dans la barre du haut, partout, pour tout compte connecté, page
   d'erreur comprise ; dans la ligne « Quitter » en séance. L'insecte flottant disparaît. Les
   « Signaler » des fiches, du Grand Prix, du Czar et des messages ne changent pas.
2. **Envoi** : phrase facultative et trois boutons (« Ça ne marche pas », « Erreur dans
   l'exercice », « Autre ») ; chacun envoie aussitôt. Titre composé tout seul.
3. **Part tout seul** : page réellement affichée sans code secret, version du site, navigateur,
   écran, erreurs des dernières secondes comprises, dernières actions lisibles sans texte saisi ni
   nom d'élève ; dans un exercice, lequel et la réponse en cours. Une ligne l'annonce.
4. **Limites** : image ratée → envoi sans elle ; messagerie et chat → jamais d'image ; connexion
   coupée → panneau ouvert, phrase gardée ; double appui → un envoi ; plafond → message clair.
5. **Accès** : personne ne gagne de lecture. L'admin reçoit deux données de plus (image, réponse en
   cours), effacées avec le signalement.

## Découpage

1. Bouton, panneau, envoi fiable (+ migration : phrase courte ou vide acceptée).
2. Exercice et réponse en cours.
3. Image de la page, retirable, après essai sur de vraies pages avec formules.

## Journal
