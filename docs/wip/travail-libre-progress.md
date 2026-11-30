# Chantier `travail-libre` — page de travail libre pour l'élève (Automaths)

## Reprendre ici

_Mis à jour le 2026-11-30, phase 0 en cours (aucun code)._

- **État** : phase 0 ; décisions 1 à 3 tranchées (ci-dessous), maquettes publiées ; aucun worktree.
- **Prochaine action** : obtenir les réponses aux questions ouvertes, puis écrire les comportements (nominal / limite / erreur).
- **En attente de David** : maquette retenue, notions hors programme, question d'accès, validation des comportements.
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

3. **Recos suivies** (David : « je suis tes recos », 2026-11-30) :
   - `/automaths` devient la page de travail libre ; le catalogue du prof passe à
     `/automaths/catalogue`.
   - Choix du thème : roue des branches, puis nuage de bulles des notions de la branche.
     Maquettes A/B/C publiées pour confirmation : https://claude.ai/artifact/5p4UevNLBJ9UHnt8JDFyNL
   - Tirage au hasard seul en v1 ; listes préparées dans une deuxième PR.
   - Progression de l'élève colorée sur la roue : plus tard.
   - Forme par défaut : Saisie, avec Flash-cards et Contrôle blanc à côté.

## Questions ouvertes

- Notions hors programme : montrées (grisées) ou non ? (pas de reco donnée : à reposer)
- Question d'accès (avant tout SQL) : l'élève ne lit pas `journal_entry_points` (policy prof
  seulement) ; il lit déjà les séances publiées et passées de ses classes actives
  (`class_journal_entries`) et leurs devoirs (`journal_entry_homework`).
- Validation des comportements de phase 0 (message du 2026-11-30).
