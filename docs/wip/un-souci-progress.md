# un-souci — signaler un problème en deux gestes

## Reprendre ici

_Mis à jour le 2026-12-23, PR #4479 ouverte._

- **État** : partie 1 codée ; revues `code-reviewer` et `security-auditor` rendues, constats corrigés ;
  **migration : aucun constat bloquant** (`security-auditor`)
- **Prochaine action** : `pnpm pr:merger 4479` (sauf si déjà mergée), puis `db:migrate` (lister avant), puis partie 2
- **En attente de David** : rien
- **Pièges** : rejouer aussi les tests des **pages** qui contiennent le bouton (`automaths/test`) ; la migration doit être en prod AVANT le code (phrase vide refusée sinon) ; base locale
  de dev sans la migration : y écrire une phrase d'au moins 20 caractères
- **Worktree / branche** : `../ubumaths-wt-un-souci`, `feat/un-souci` ; serveur sur 5180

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

### 2026-12-23 — partie 1

- Tests d'abord : 10 rouges côté serveur ; 4 rouges en intégration **sans la migration**
  (`23514`), verts avec. Écran vérifié sur petit téléphone (barre du haut, séance, page d'erreur) :
  `e2e/verifs/un-souci-ecran.spec.ts`, `signaler-revision-ecran.spec.ts`.
- **Séances sur ordinateur aussi** : une série couvre l'en-tête du site, le bouton est donc dans la
  ligne « Quitter » sur tous les écrans, plus seulement au téléphone.
- **Capture choisie à la main retirée** du panneau (jamais utilisée) ; la route reste, pour la partie 3.
- Clics : le texte d'un bouton n'est repris que s'il est dans une liste fermée, car il peut porter
  le nom d'un camarade.

### 2026-12-23 — revues

- **Sécurité** : `page_url` laissait passer le lien « nouveau mot de passe de l'enfant » (`?u=…&t=…`),
  l'objet d'un message privé et la recherche du prof → **liste blanche** de paramètres. Le titre d'une
  page à paramètre pouvait nommer un élève → adresse générique à la place. Export : texte de l'auteur
  cité, pour qu'il ne passe pas pour une consigne donnée à Claude Code.
- **Code** : chaque partie du contexte est écartée seule ; vieux message d'échec effacé à la fermeture.
- **Assumé** : chargement à froid d'une révision, le bouton de la barre est visible un instant en plus
  de celui de « Quitter » (le serveur ne sait pas ce que la page contient) ; si le chargement du site
  lui-même échoue (compte inconnu), la page d'erreur n'a pas de bouton ; vues plein écran choisies
  (Python, tableau blanc, présentation d'un notebook) : en sortir pour signaler.
