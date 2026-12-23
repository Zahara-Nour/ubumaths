---
title: Outil 124 — erreur prévue sur une case choix écrite par l'auteur
date: 2026-12-23
status: phase 0 proposée, en attente de David
---

# Outil 124 : un message par mauvaise option d'une case choix

## Reprendre ici

_Mis à jour le 2026-12-23, avant toute PR._

- **État** : phase 0 écrite ci-dessous, rien de codé.
- **Prochaine action** : après la réponse de David, tests rouges puis code (générateur, reconnaissance, éditeur).
- **En attente de David** : validation de la phase 0, dont le cas « plusieurs réponses ».
- **Pièges en cours** : `expectedErrorOfChoice` lit `expectedErrors[k-1]` pour le QCM tiré des erreurs prévues
  (`fromExpectedErrors`) ; une case choix d'auteur doit lire l'indice écrit dans `answer`, sans changer ce QCM.
- **Worktree / branche** : `../ubumaths-wt-outil-124`, `feat/outil-124`.

## Constat (2026-12-23)

L'outil manque encore : `instance-generator.ts` refuse `expectedErrors` sur toute case choix. L'éditeur
(`AnswerEditor.svelte`, `strayErrors`) propose seulement de les retirer. La correction (`blankRemarks`) sait déjà
afficher le message d'un choix, et le panneau d'erreurs du prof (`error-kinds.ts`) passe par la même fonction.

## Phase 0 (proposée le 2026-12-23, PAS validée)

Syntaxe d'auteur : `expectedErrors` de la case, `answer` = indice d'origine de l'option (0 = la première écrite),
`message`, `label` facultatif. Rien dans le bloc ` ```choix ` : l'énoncé envoyé à l'élève ne contient pas les messages.

- **Nominal** : l'élève coche une mauvaise option qui a un message → il le lit à la correction. La note ne change pas.
  Vrai/faux compris. L'ordre affiché (mélange) ne compte pas. Le prof retrouve l'erreur dans ses panneaux.
- **Limites** : option sans message → correction ordinaire ; bonne réponse calculée qui tombe sur l'option d'un message
  → message ignoré sur ce tirage ; rien coché → aucun message.
- **Plusieurs réponses (`plusieurs: oui`)** : recommandation = le message de chaque mauvaise option cochée ; bonne option
  oubliée → aucun message.
- **Erreurs de l'auteur (refus à la génération)** : option inexistante ; deux messages pour la même option ; message sur
  la bonne réponse écrite en dur.
- **Éditeur** : un champ « Message si l'élève coche ce choix » sous chaque mauvaise option.
- **Hors lot** : les modèles déjà publiés ne changent pas ; pas d'avertissement pour une case choix sans message.
