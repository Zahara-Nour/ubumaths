# Chantier `travail-libre` — page de travail libre pour l'élève (Automaths)

## Reprendre ici

_Mis à jour le 2026-11-30, phase 0 en cours (aucun code)._

- **État** : phase 0 ; décisions 1 à 2 tranchées (ci-dessous) ; aucun worktree.
- **Prochaine action** : obtenir les réponses aux questions ouvertes, puis écrire les comportements (nominal / limite / erreur).
- **En attente de David** : adresse de la page, roue/nuage (maquettes ?), listes préparées en v1 ou v2, progression sur la roue, notions hors programme.
- **Pièges en cours** : `journal_entry_points` vide en prod au 2026-11-30 (0 ligne) : « Vu en classe » sera vide tant que les séances ne sont pas cochées.
- **Worktree / branche** : aucun.

## Demande de David (2026-11-30)

`/automaths` sert le prof (tester, composer une série), pas l'élève en travail libre. Proposer des
pages selon le profil (visiteur, élève connecté, prof). Travail libre : interface simple et moderne
(roues / couronnes, nuages de notions) pour choisir le thème, en suivant ou simplifiant l'arbre des
notions, adaptée au niveau. Séries d'environ 10 questions sur le thème : tirées au hasard dans le
thème, ou prises d'une liste préparée qui suit l'évolution des modèles publiés.

## Mesures (prod, 2026-11-30)

Modèles publiés par niveau : 4 à 13 branches, 12 à 42 notions, 3,8 à 12,8 modèles par notion
(CP 4/12/9,8 · 6e 8/25/11,2 · 3e 10/33/3,8 · 2de 13/42/9,2 · 1re spé 12/31/12,8 · T spé 9/35/10,6).
Chaîne existante : séance du cahier de texte → `journal_entry_points` (coché à la main `manual`,
ou `auto` par les activités et ressources citées) → `curriculum_points.node_id` → notion de l'arbre.
`profiles.grade` porte le niveau de l'élève.

## Décisions

1. **Élève connecté : son année d'abord, ce qui a été vu en classe en tête** (David, 2026-11-30).
   Ordre : « Vu en classe » (notions des séances passées du cahier de texte, les plus récentes en
   tête) → reste du programme de l'année → années d'avant, discrètes. Sans cahier rempli (élève
   hors classe, début d'année, cahier vide) ou visiteur : le programme de l'année entier.
   David cochera les points du programme dans le cahier de texte.
2. **Notions pas encore vues en classe : accessibles, en retrait** (bulles plus pâles), jamais
   cachées (David : « je te suis », 2026-11-30).

## Questions ouvertes

- Adresse : `/automaths` = travail libre et catalogue prof → `/automaths/catalogue` (reco), ou
  nouvelle adresse pour le travail libre ?
- Choix du thème : roue des branches + nuage de bulles des notions (reco) ; maquettes cliquables ?
- Listes préparées (série rattachée à une notion, modèles dépubliés sautés, tirage complète) : v1
  ou deuxième PR (reco : tirage seul d'abord) ?
- Progression de l'élève colorée sur la roue (données d'élèves) : plus tard (reco) ou v1 ?
- Notions hors programme : montrées (grisées) ou non ?
- Forme par défaut : Saisie, avec Flash-cards et Contrôle blanc à côté (reco).
