# Chantier `cahier-de-texte` — activités écrites dans le texte de la séance

## Reprendre ici

_Mis à jour le 2026-12-08, PR 1 en cours (pas encore ouverte)._

- **État** : sur la branche, commités et vérifiés à l'écran (Chrome, serveur 5177, compte prof local) : (a) liste cliquable des types après `[[` (`typeChoiceItems`, `TYPE_CHOICES` dans `prefixes.ts`) ; un clic écrit `[[fiche:` et la popup reste ouverte ; (b) suggestions avant frappe : chapitres de la classe tant qu'aucun n'est cité, puis contenu (fiches, exercices) des chapitres cités, puis « Cités récemment » (10 dernières séances), chargées par la page de séance (`loadJournalResourceSuggestions`, aucune nouvelle API) ; (d) `controle:` et libellé « Contrôle ». `check:incremental` 0 erreur.
- **Prochaine action** : après la réponse de David, (c) séries au catalogue : nouveau type `series` (`kinds.ts`, registre, `KIND_LABELS`, Zod), `serie:` → séries, branche de la vue `resources` (migration, rollback en commentaire, intégration rouge sans elle, `security-auditor`), séries de chapitre (`chapter_series`) dans les suggestions, type « Série » dans `TYPE_CHOICES`. Puis revue (`code-reviewer` + `security-auditor`), doc `cours-et-chapitres.md`, PR.
- **En attente de David** : (1) confirmer « aucun accès nouveau » pour les séries dans la recherche (prof : les siennes, admin : toutes, élève : celles qu'il lit déjà ; recherche réservée prof/admin) ; doublon contrôle/série laissé, chacun étiqueté ; (2) lien d'une série citée pour l'élève : **(a)** titre seul sans lien (recommandé) ou **(b)** lien vers la page du chapitre qui la contient.
- **Pièges en cours** : les documents d'un chapitre (`chapter_documents`) ne sont pas un type de ressource, donc pas suggérés ; base locale : fiche + exercice ajoutés au chapitre « Le modèle quadratique » de la classe 1SPE 2 et une référence dans sa séance du 2026-11-20 (données d'essai locales) ; `pnpm prevenir question` ne prend pas de texte.
- **Worktree / branche** : `/Users/david/Coding/js/ubumaths-wt-cahier-de-texte`, `feat/cahier-de-texte`.

## Constat (2026-12-08)

- Les activités d'une séance s'ajoutent aujourd'hui par trois menus sous l'éditeur (exercice, série, contrôle), libellés avec le vocabulaire du jeu (« Corvée », « Décervelage ») ; `course` et `textbook` sont acceptés par l'API sans aucun bouton. La doc annonce six sortes sans le dire.
- La couverture du programme vient de deux sources : cases cochées à la main (`journal_entry_points` `manual`) et ressources citées / activités (`auto`, `reconcileAutoCoverage`).
- La saisie `[[` existe (préfixes `exo:`, `fiche:`, `chapitre:`…, `#3,5-7` sur une fiche) mais rien ne la signale, rien n'est proposé avant de taper, et **les séries ne sont pas dans le catalogue** de recherche (le préfixe `serie:` cherche les **contrôles**, libellés à tort « Série de questions »).
- Encadrés typés d'ubumark (`> [!rappel]`, `méthode`, `attention`) : base naturelle des encadrés d'activité. Pastilles : extensions `hashtag` / `mention` de l'éditeur (nœud atomique en ligne).
- Un chapitre de Mon cours ne porte **aucun** lien direct vers des points du programme (objectifs = texte libre) ; ses points se déduisent de ses séries et fiches.
- Prod (lecture seule, 2026-12-08) : 2 séances, 0 point coché, 0 activité, 2 travaux → rien à reprendre. 6 chapitres, 60 sections, 187 séries de chapitre, 2 fiches, 0 objectif.
- Défauts d'écran relevés : « homework » affiché (« Ajouter un homework »…), accents manquants (« Nouvelle entree », « Publie »…), sous-titre « Corvées Domestiques ».

## Décisions (David, 2026-12-08)

1. **Les activités s'écrivent dans le texte de la séance**, en encadrés à mise en forme préétablie, insérés au clavier (menu `/`, raccourcis) ou par un bouton de la barre ; complétés par du texte et des références `[[…]]`. Les trois menus « Activités » disparaissent.
2. **Cinq types** : Cours, Exercices, Évaluation, Automatismes, Correction.
   - **Cours** : notions abordées + pastilles de points du programme.
   - **Exercices** : exercice d'un manuel, exercice écrit dans le cahier, lien internet, référence à des exercices de fiches (alimente les points vus) ; pastilles manuelles possibles.
   - **Évaluation** : contenu de l'évaluation ; **sans distribution** ; **plusieurs fiches (sujets)** possibles pour éviter la triche ; après l'évaluation, liens vers énoncé et correction.
   - **Automatismes** : séries de questions travaillées (alimentent les points vus, par les tags des modèles ; pas de pastille manuelle à prévoir).
   - **Correction** : de travaux à la maison ou d'évaluations.
3. **Plus aucune case à cocher** dans « Programme travaillé » : seules les pastilles du texte et les ressources citées font foi ; « Programme travaillé » devient un **bilan en lecture seule** (origine de chaque point).
4. Pastilles **partout** dans le texte (pas seulement Cours / Exercices).
5. Bilan mis à jour **après une pause de frappe**.
6. Le **chapitre** se cite en tête de séance ; il sert de contexte pour proposer d'abord ses points (déduits de son contenu).
7. Bien distinguer **pastilles manuelles** (écrites dans le texte) et **pastilles automatiques** (apportées par une ressource citée).

## Propositions de Claude en attente de validation

- Pastille manuelle : `[[point:…` (même saisie que les ressources), intitulé court, intitulé complet au survol ; invisible pour l'élève, le lien public et les aperçus.
- Pastille automatique : **non écrite dans le texte**, affichée par l'éditeur après la référence (style pointillé), recalculée (une séance de septembre s'allume quand son contenu est tagué en juin) ; on la retire en retirant la référence. Doublon manuel/auto : signalé dans la liste, compté une fois.
- Évaluation : énoncés visibles après la date de la séance, corrections par un bouton « Montrer la correction » unique pour l'encadré ; avant la date, ni lien ni nom de sujet ; points = union des sujets.
- `[[point:` : points des chapitres cités en tête, puis tout le programme du niveau et la liste d'automatismes ; pas de section de chapitre.
- Séries ajoutées au catalogue de `[[` ; suggestions avant toute frappe (contenu des chapitres de Mon cours, ressources citées récemment) ; plus tard, panneau « Ressource » (parcours par Mon cours et par le programme).
- Travail à faire : reste hors du texte (échéances).

## Décisions du 2026-12-08 (suite)

8. **On n'écarte jamais un point automatique** : un point traité dans un exercice est vu.
9. **Pas de type « Activité »** : une activité de découverte s'écrit dans un encadré Cours ou Exercices.
10. **Corrections d'évaluation visibles aussi sur le lien public** (élèves sans compte).
11. **Manuel en texte libre.**
12. **Copier une séance vers une autre classe du même niveau** : important, **plus tard** (hors de ce chantier).

## Phase 0 validée (David, 2026-12-08)

Les comportements A à F et le découpage en 6 PR, proposés le 2026-12-08, sont **validés**, avec ces corrections :

- **Encadré d'activité** : une **étiquette seule, sans icône** (une couleur d'accent). `/` en début de ligne, bouton « Activité ▾ », Ctrl+Alt+1 à 5 ; `/` au milieu d'une phrase reste un `/`.
- **Évaluation** : énoncé **et** correction apparaissent **automatiquement** (pas de bouton) après la **dernière** séance, toutes classes du prof confondues, dont l'encadré Évaluation cite ce sujet (calcul **par fiche**). Une séance ajoutée plus tard re-masque le sujet jusqu'à sa date. Calcul côté serveur, lien public compris (corrections visibles sans compte). Avant : texte seul, ni lien ni nom de sujet.
- **Évaluation, moment exact** (David, 2026-12-08) : **dès la fin de l'heure de cours** de la dernière séance (toutes classes) qui utilise le sujet. Heure de fin lue dans l'emploi du temps de la classe ce jour-là ; plusieurs créneaux le même jour → le dernier (à confirmer en PR 5).
- **Recherche `[[`** : **validé** — liste cliquable des **types** (Point, Fiche, Exercice, Série, Contrôle, Chapitre, Document…) qui écrit le préfixe, puis suggestions (contenu des chapitres cités, ressources citées récemment) ; aujourd'hui seule une ligne d'aide s'affiche.

Découpage : (1) recherche `[[` ; (2) encadrés d'activité ; (3) pastilles manuelles + bilan en lecture seule, cases retirées ; (4) pastilles automatiques ; (5) évaluation (migration, RLS, lien public → `security-auditor`) ; (6) ménage (menus, libellés, doc).

## Décisions du 2026-12-08 (séries citées)

13. **Séries dans la recherche `[[`** : aucun accès nouveau (le prof voit les siennes, l'admin toutes, l'élève celles qu'il lit déjà ; recherche réservée prof/admin). Un contrôle et sa série apparaissent tous deux, chacun étiqueté.
14. **Lien d'une série citée pour l'élève** : un lien qui la fait retravailler. La référence reste `[[series:<id>|…]]` ; une page `/automaths/serie/<id>` lit la série **en base** au clic (version à jour) et lance l'entraînement en **Saisie**.
15. **Accès nouveau validé** : l'élève d'une classe, et le visiteur du lien public de son cahier, peuvent lancer une série **citée dans une séance publiée de cette classe**, et seulement celle-là.
16. Découpage : PR 1 = séries dans la recherche (catalogue) ; **PR 1b** = lien « Lancer » de l'élève (page + règle d'accès, `security-auditor`).

## Questions ouvertes

- **PR 5** : classe **sans emploi du temps** (pas d'heure de fin connue) : quel repli ? (non tranché ; ne pas choisir seul).
- Mesurer la part des 187 séries de chapitre dont les modèles sont tagués (points déduits d'un chapitre) ?
