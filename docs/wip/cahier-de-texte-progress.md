# Chantier `cahier-de-texte` — activités écrites dans le texte de la séance

## Reprendre ici

_Mis à jour le 2026-12-08, après #3779._

- **État** : PR 1 mergée (#3779) : liste des types après `[[`, suggestions avant frappe (chapitres, contenu des chapitres cités, cités récemment ; travaux à faire compris), `controle:`, séries au catalogue (type `series`, `serie:`). Migration `20261208180909_resources_series` **appliquée en prod** (vue = 138 séries = table, `security_invoker`, anon sans droit). Code pas encore en prod (aucun `deploy:prod` demandé).
- **Prochaine action** : **PR 1b**, lien « Lancer » d'une série citée (décisions 14-15) : écrire d'abord les comportements (nominal / limite / erreur) et les faire valider par David, puis worktree `ubumaths-wt-cahier-de-texte-lancer`, tests d'abord, `security-auditor` (accès nouveau : série citée dans une séance publiée de la classe, élève et lien public). Ensuite PR 2 (encadrés d'activité).
- **En attente de David** : validation des comportements de la PR 1b (à écrire) ; PR 5 : repli pour une classe sans emploi du temps.
- **Pièges en cours** : `chapter_documents` n'est pas un type de ressource (non suggéré) ; mono-professeur : un test d'intégration ne crée qu'un seul compte prof ; base locale : fiche, exercice et série ajoutés au chapitre « Le modèle quadratique » (1SPE 2) + références dans la séance du 2026-11-20 (essais) ; registre : route élève de `series` = `null` jusqu'à la PR 1b.
- **Worktree / branche** : aucun (PR 1 mergée, worktree retiré).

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
15. ~~Accès : seulement une série citée dans une séance publiée de sa classe.~~ **Remplacée par la décision 17.**
16. Découpage : PR 1 = séries dans la recherche (catalogue) ; **PR 1b** = lien « Lancer » de l'élève (page + règle d'accès, `security-auditor`).
17. **(2026-12-08, remplace 15) Toute série se lance par son lien, d'où qu'elle vienne** : élève, visiteur du lien public, et donc quiconque a l'identifiant. Raisons : la règle par classe se contournait par l'adresse de l'entraînement (`?modeles=…`, liste des modèles) ; une série ne porte aucune donnée d'élève, le catalogue d'Automaths est public ; un contrôle se prépare **toujours avec la même série** (l'élève doit pouvoir s'y entraîner avant). Seule différence avec « toute série montrée » : les séries en préparation, protégées de fait par un identifiant indevinable. Conséquence : une seule page `/automaths/serie/<id>` pour tous, sans jeton ; la page ne montre que des questions (ni notes, ni résultats).

## Questions ouvertes

- **PR 5** : classe **sans emploi du temps** (pas d'heure de fin connue) : quel repli ? (non tranché ; ne pas choisir seul).
- Mesurer la part des 187 séries de chapitre dont les modèles sont tagués (points déduits d'un chapitre) ?
