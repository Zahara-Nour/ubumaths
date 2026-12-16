# Chantier `intention-modele` — journal

## Reprendre ici

- **État** : PR 1 (#4183), migration de remplissage (#4194) et PR 2, filtre « Intention » du
  catalogue (#4199), mergées le 2026-12-16. Rien en prod (ni `deploy:prod`, ni `db:migrate`).
- **Prochaine action** : PR 3, retrait de `courseQuestion` (lecture de repli, Zod, filtre admin
  `COURSE_QUESTION_FILTER`), **seulement après** `db:migrate` en prod ; phase 0 à écrire.
- **En attente de David** : `deploy:prod` (livre PR 1 et PR 2), **puis seulement** `db:migrate` depuis
  `main` (l'éditeur JSON du code en prod refuse une clé `intent`).
- **Pièges** : faux PostgREST des tests admin = `eq` seulement. Test K7-N3 de la calculatrice rouge au
  hasard en CI (L206). Les 9 fichiers de tests du catalogue lancés ensemble : vitest plante sur
  Playwright (« route.fulfill… collected »), chacun vert seul.
- **Worktree** : aucun (celui du filtre retiré).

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

## 6. Phase 0 — PR 2 : filtre « Intention » du catalogue

Nominal

- **F1** Un menu « Intention » (`MySelect`) à côté du menu « Niveau » : Toutes · Cours · Méthode ·
  Démonstration · Algorithme · Application. « Toutes » par défaut. « Cours » = l'intention `course`
  seule (la méthode a sa propre entrée).
- **F2** L'intention se lit par `readIntent` (repli sur l'ancien marqueur et la carte de cours) : le
  filtre marche avant comme après `db:migrate` ; avant, les méthodes non marquées tombent en
  Application.
- **F3** Le filtre s'applique avant le rangement, comme le niveau : vue Notions, vue Programme,
  recherche, raccourcis « Aller à » et compteurs de la colonne ne comptent que les questions de
  l'intention.
- **F4** Gardé dans l'adresse (`?intention=cours|methode|demonstration|algorithme|application`, mots
  français comme `niveau`), et dans la mémoire de la visite (retour du panier) ; « Toutes » = pas de
  paramètre.

Limite

- **F5** Notion ou chapitre sans question de l'intention : il reste dans la colonne, à 0 (comme
  aujourd'hui pour un niveau). Recherche sans résultat avec une intention choisie : un bouton
  « Toutes les intentions » à côté de « Chercher dans tous les niveaux ».
- **F6** Vue Programme : un point dont les questions rattachées sont toutes d'une autre intention
  ne se rabat **pas** sur les questions de sa notion (le repli « Questions de « … » » ne vaut que
  pour un point sans aucune question rattachée, intention ignorée).
- **F7** Page de l'élève (`/automaths`) et « Ma série » : rien ne change ; une question déjà dans
  la série y reste quelle que soit l'intention choisie.

Erreur

- **F8** `?intention=` inconnue (`exercice`) : ignorée, « Toutes », comme un niveau inconnu.

**Validé par David le 2026-12-16 (« je te suis ») : F1–F8 tels quels, F9 (a).** F5 précisé au
codage : en vue Notions, une notion sans question de l'intention disparaît (comme pour le niveau) ; en
vue Programme, le chapitre reste dans la colonne à 0.

Question à David (tranchée : a)

- **F9** Vue Programme avec une intention choisie : un point sans question de cette intention
  affiche aujourd'hui « Pas encore de question », ce qui est faux (il en a, d'une autre intention).
  (a) **masquer ces points** (on ne voit que les points qui ont des méthodes, par exemple) ;
  (b) les garder avec « Aucune question « Méthode » ». Reco : (a), le chapitre entier vide dit
  « Aucune question « Méthode » dans ce chapitre ».

Agents : moi (2 fichiers de code, la page et `catalogue-programme.ts`, + un helper de filtre) ;
revue `code-reviewer` (Sonnet). Tests : helper de filtre (unitaire), page (filtre, adresse, F5,
F8, F9) dans `__tests__/catalogue-filtre-intention.svelte.test.ts`.

## 7. PR 2 — fait (2026-12-16)

- `src/lib/questions/catalogue-intent.ts` : valeurs de l'adresse (`cours`…`application`),
  `filterTemplatesByIntent`, `matchesIntentFilter` (par `readIntent`), `intentFilterLabel`.
- `buildProgramme(…, keep?)` : repli sur le nœud décidé avant le filtre (F6), point sans question
  gardée masqué, chapitre gardé (F9). `CatalogueProgrammeSections` : message du chapitre vide.
- Page : menu « Intention » (`MySelect`), `?intention=`, boutons « Toutes les intentions » (liste
  vide, recherche vide).
- Tests : `catalogue-intent.test.ts`, 4 cas dans `catalogue-programme.test.ts`,
  `catalogue-filtre-intention.svelte.test.ts` (9, rouges avant le code). Les 9 fichiers de tests du
  catalogue verts un par un ; lancés ensemble, vitest plante sur Playwright (« route.fulfill… collected »),
  sans test rouge.
- Écran (`pnpm voir`, base locale) : T_SPE + Méthode (ordi, Chrome), T_SPE + Démonstration
  (iPhone : chapitre vide dit), 0 erreur de console. Remarque : avec une intention, la vue Programme
  peut s'ouvrir sur un premier chapitre vide.
- Doc : `systeme/questions.md`.
