# Chantier `intention-modele` — journal

## Reprendre ici

- **État** : PR 1 (#4183) mergée, pas en prod. Migration de remplissage écrite
  (`20261216182641_intention_modele_remplissage.sql`, § 5), test d'intégration vert (rouge sans elle).
- **Prochaine action** : PR de la migration → merge. Puis PR 2 (filtre du catalogue), PR 3 (retrait
  de `courseQuestion`, après la migration en prod).
- **En attente de David** : `deploy:prod` (livre la PR 1), **puis seulement** `db:migrate` : l'éditeur
  JSON du code en prod refuse une clé `intent` (schéma strict).
- **Pièges** : faux PostgREST des tests admin = `eq` seulement. Test K7-N3 de la calculatrice rouge au
  hasard en CI (L206).
- **Worktree** : `../ubumaths-wt-intention-modele-remplissage`, branche `feat/intention-modele-remplissage`.

## 1. Décisions (David, 2026-12-16)

→ [ADR 0057](../adr/0057-intention-d-un-modele.md). Un champ `options.intent` (`course`, `method`,
`proof`, `algorithm` ; absent = application) remplace `options.courseQuestion`. Une méthode est une
question de cours. Filtre « Intention » sur `/automaths/catalogue` seulement. Règle d'arbitrage des
conflits validée telle que proposée.

Relevé de la prod (2026-12-16, MCP lecture seule, 4 280 modèles publiés) : marqueur de cours 811 ;
titre « Cours : » 577 (16 sans marqueur) ; titre « Méthode : » 417 (156 avec marqueur de cours) ;
point `algorithme` 197 (60 sans programme) ; point `demonstration` 61 (3 avec un autre signe) ; cours
\+ algorithme 4. Les 267 méthodes sans marqueur de cours sont **toutes** dans une série de chapitre :
qu'elles sortent du paquet Programme ne les retire d'aucune révision (le paquet du chapitre les a).

Découpage : PR 1 (lecture avec repli, éditeur, Zod, fiche et badges) → migration de remplissage
(conflits montrés à David) → PR 2 (filtre du catalogue) → PR 3 (retrait de `courseQuestion`).

## 2. Phase 0 — PR 1 : lire et écrire l'intention

Nominal

- **C1** `readIntent(modèle)` : `options.intent` s'il est l'une des quatre valeurs ; sinon `course`
  si `courseQuestion` est vrai ou si c'est une carte de cours ; sinon `null` (application).
- **C2** `isCourseQuestion(modèle)` : vrai pour l'intention `course` ou `method`. Une méthode n'entre
  donc plus dans le paquet Programme et n'a plus le lien automatique du dictionnaire, comme un cours.
- **C3** Éditeur : un menu « Intention » (`MySelect`) remplace la case « Question de cours » :
  Application · Cours · Méthode · Démonstration · Algorithme, avec une ligne d'aide par choix.
- **C4** Enregistrer écrit `options.intent` (rien pour Application) et **n'écrit plus**
  `courseQuestion`. Un modèle ouvert avec l'ancien marqueur s'affiche « Cours » ; enregistré, il passe
  au nouveau champ.
- **C5** Badge « Question de cours » (carte de modèle, liste admin) → badge de l'intention : Cours,
  Méthode, Démonstration, Algorithme ; rien pour une application. Fiche du modèle : ligne
  « Intention : Méthode ».
- **C6** Filtre admin « Questions de cours » (`?courseQuestion=1`) : carte de cours OU ancien marqueur
  OU intention `course`/`method`.

Limite

- **C7** Carte de cours : menu réduit à Cours et Méthode, Cours par défaut ; passer un modèle en
  carte de cours avec une autre intention la ramène à Cours.
- **C8** Les fichiers JSON de `scripts/questions/` qui portent `courseQuestion` restent valides
  (Zod accepte encore l'ancien champ) ; les scripts écrivent désormais `intent`.

Erreur

- **C9** Intention inconnue (`"exercice"`) : refusée par Zod à l'enregistrement (400) ; lue en base,
  ignorée (C1 retombe sur l'ancien marqueur ou `null`), jamais d'erreur à l'écran.

Agents : moi pour le code (Svelte + TS, ~10 fichiers) ; revue `code-reviewer` (Sonnet) avant la PR.

## 3. PR 1 — fait (2026-12-16)

- `src/lib/questions/template-intent.ts` : constantes, `readIntent` (repli sur `courseQuestion` et
  la carte de cours), `applyIntentOption` (n'écrit plus `courseQuestion`), `intentLabel`.
- `isCourseQuestion` = intention `course` ou `method`. Zod : `intent` dans les deux schémas
  d'options. `COURSE_QUESTION_FILTER` : + `intent.eq.course`, `intent.eq.method`.
- Éditeur : `IntentSelect` (MySelect) remplace `CourseQuestionToggle`. Badges de la carte de
  modèle et de la liste admin, fiche du modèle : nom de l'intention.
- Tests : `template-intent.test.ts` (C1–C9), `IntentSelect.svelte.test.ts`, badge, fiche ;
  intégration `question-de-cours-filtre.test.ts` (méthode retrouvée, démonstration non) verte.
- Écran : éditeur vu par `pnpm voir` (menu sous son libellé, aide), 0 erreur de console.
- Doc : `systeme/questions.md`, `systeme/dictionnaire.md`, skill `series-chapitre` (écrire
  `"intent"`, plus `"courseQuestion"`).

## 4. Conflits de la migration (relevé prod 2026-12-16, publiés + brouillons)

Seuls 7 modèles ont des signes contradictoires (les 16 « Cours : » sans marqueur sont des cartes de
cours → Cours ; les 156 « Méthode : » marqués cours → Méthode, règle validée).

| Modèle                                                         | Signes                      | Règle         | Reco          |
| -------------------------------------------------------------- | --------------------------- | ------------- | ------------- |
| Balayage : la condition d'arrêt de la boucle                   | cours + point algorithme    | Cours         | Algorithme    |
| Scratch : compléter une simulation de deux dés                 | cours + point algorithme    | Cours         | Algorithme    |
| Scratch : que simule ce programme ?                            | cours + point algorithme    | Cours         | Algorithme    |
| Cours : croissances comparées de l'exponentielle…              | cours + point démonstration | Démonstration | Cours         |
| Démontrer la somme 1 + 2 + ⋯ + n                               | cours + point démonstration | Démonstration | Démonstration |
| Démontrer la somme 1 + q + ⋯ + qⁿ                              | cours + point démonstration | Démonstration | Démonstration |
| Méthode : trouver un seuil, par le calcul ou par un algorithme | méthode + point algorithme  | Méthode       | Méthode       |

**Tranché par David le 2026-12-16 (« je te suis ») : colonne « Reco ».** Les 4 écarts à la règle
sont écrits par identifiant dans la migration.

## 5. Migration de remplissage (2026-12-16)

- Règle de l'ADR, plus : une carte de cours n'a que Cours ou Méthode (étape 3, comme `readIntent`),
  ce qui range « Cours : croissances comparées » en Cours sans cas particulier ; les 3 Scratch/Balayage
  arbitrés par identifiant. Un modèle qui a déjà `intent` n'est pas touché ; `courseQuestion` gardé ;
  `updated_at` préservé ; rejouable.
- Essai à blanc sur la prod (MCP, lecture) : course 685, method 427, algorithm 196, proof 61,
  application 3 043 (publiés + brouillons) ; les 7 conflits tombent comme arbitré.
- Effet élèves vu par la revue : 5 modèles marqués cours deviennent Démonstration/Algorithme (3
  arbitrés + 2 « Démontrer la somme ») et **entrent** dans le paquet Programme (conséquence de
  `isCourseQuestion` = Cours ou Méthode).
- Rollback : retire `intent` des modèles créés avant la PR 1 (14:39 UTC) ; la lecture retombe sur
  `courseQuestion`. Limite écrite dans l'en-tête (intention choisie dans l'éditeur après le
  déploiement sur un ancien modèle). Revues : `code-reviewer` + `security-auditor`, aucun bloquant.
- Ordre : `deploy:prod` (PR 1) **avant** `db:migrate` — `questionTemplateSchema` strict de la prod
  (éditeur JSON) ne connaît pas `intent`. 14 modèles créés depuis la PR 1 le portent déjà en prod.
