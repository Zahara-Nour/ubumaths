---
title: Un identifiant pour l'élève déjà inscrit qui passe en cours particulier
date: 2026-12-28
status: en cours
---

# Chantier `identifiant-cours-particulier`

## Reprendre ici

_Mis à jour le 2026-12-28, après la mise en ligne._

- **État** : #4768 mergée, en ligne (v0.187.0) ; la route du bouton répond en prod. Aucune migration.
- **Fait depuis** : l'élève déjà passé en cours particulier a son identifiant, connexion vérifiée par David.
  Photos Google plus affichées (#4774, en ligne, v0.188.0) ; leurs liens effacés en prod pour les 70 élèves
  (#4779, migration `20261228130154` jouée le 2026-12-28).
- **Prochaine action** : après la mise en ligne de #4792 (au prochain `deploy:prod`, sur demande de David),
  clore et archiver ce journal ; tout le durable est déjà dans `docs/systeme/`.
- **Fait aussi** : liens de 3 lignes d'audit de comptes supprimés effacés (#4791, migration `20261228163946`
  jouée le 2026-12-28, accord de David).
  Une ligne de création (2026-12-08) garde l'adresse et le nom d'un compte supprimé avant la règle D50 :
  rien à faire, la purge hebdomadaire l'efface à 60 jours (février 2027). Le « 730 jours » noté avant était faux.
- **Mergée** : #4792, « mot de passe oublié » reste au parent qui a inscrit l'élève (décision de David,
  2026-12-28) ; aucune migration ; pas encore en ligne.
- **En attente de David** : rien, sinon la mise en ligne.
- **Pièges en cours** : ne jamais dire l'identifiant au parent d'un compte sans adresse d'élève confirmée (voir plus bas).
- **Worktree / branche** : retirés.

## Le défaut

`parcours-inscription`, D3 : l'élève se connecte **au choix** avec son identifiant ou son adresse. Le passage d'un
compte existant (S3) laissait l'élève sans identifiant : la phase 0 avait ajouté « s'il y en a un ».

## Phase 0 (validée par David le 2026-12-28)

1. **À la conversion** : dès l'accord du parent, l'élève reçoit un identifiant (`zoe042`). Mot de passe et travail
   inchangés.
2. **Connexion** : identifiant ou adresse actuelle, même mot de passe. « Mot de passe oublié » accepte les deux et
   écrit à l'adresse de l'élève.
3. **Affichage** : « Identifiant : zoe042 » sur la fiche, dans la liste des utilisateurs et dans « Mon profil ».
4. **Prévenus** : le **parent** toujours (décision de David : « le parent d'un cours particulier doit toujours être
   informé »), et l'élève.
5. **Élève déjà converti** : bouton « Créer un identifiant » sur la fiche, sans redemander l'accord.
6. **Échec** : la conversion reste valable, la connexion par adresse aussi ; la fiche propose le bouton.

Les élèves en classe ne sont pas concernés.

## Choix techniques

- Le compte devient un compte à identifiant comme les autres : adresse fictive dans `auth.users` et `profiles`,
  adresse réelle rangée, déjà confirmée, dans `student_emails`. Connexion et mot de passe oublié resservent tels quels.
- Ordre : adresse rangée d'abord (sans effet tant que le compte la porte), puis le compte, puis le profil. Un échec
  défait ; l'élève peut se connecter à chaque étape.
- **Marque `reset_to_student_only`** (revue de sécurité, point bloquant) : sans elle, retirer plus tard l'adresse de
  l'élève aurait renvoyé « Mot de passe oublié » vers le parent, qui connaît l'identifiant.
- Appels simultanés : le profil suit le compte relu ; rien n'est défait sans relire le compte.
- Adresse confirmée remplacée : l'ancienne est prévenue, aussi pour un compte à identifiant.
- `/auth/register` : l'adresse rangée d'un élève n'ouvre plus de second compte (réponse neutre inchangée).
- **71 élèves sur 92 viennent de Google, sans mot de passe** (mesuré en prod le 2026-12-28) : les courriels disent d'en
  choisir un par « Mot de passe oublié ».
- Adresse du compte jamais confirmée : pas d'identifiant (elle deviendrait « confirmée » sans preuve).
- Compte qui avait **déjà** un identifiant et **aucune** adresse d'élève confirmée : le courriel au parent dit que
  l'identifiant ne change pas, sans l'écrire. « Mot de passe oublié » écrirait à ce parent : si son adresse est mal
  tapée, un inconnu entrerait dans le compte.
