# Chantier `intention-modele` — journal

## Reprendre ici

- **État** : PR 1 à 3 en prod (v0.155.0). PR 4 (#4213, retrait de la clé `courseQuestion`) mergée,
  migration `20261217094931` jouée en prod le 2026-12-17 (go de David) : 0 clé restante,
  intentions inchangées. Le code de #4213 (Zod strict refuse la clé) attend un `deploy:prod`.
- **Prochaine action** : versement du chantier (doc durable dans `docs/systeme/`, journal archivé).
- **En attente de David** : `deploy:prod` quand il le voudra (sans urgence : la base est propre).
- **Pièges** : un JSON de lot qui porte encore `courseQuestion` est refusé par `checkTemplate`.
  Le rollback de 20261217094931 ne se joue qu'avec le code d'avant #4213 en prod.
- **Worktree** : aucun.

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

## 8. Phase 0 — PR 3 : retrait de `courseQuestion` (à valider)

Préalable : `deploy:prod` (PR 1 + PR 2) puis `db:migrate` du remplissage. Avant, rien de cette PR
n'est mergé : un modèle sans `intent` qui porte encore `courseQuestion` deviendrait Application.

Constat (2026-12-16) : `courseQuestion` est lu par `readIntent` (repli), accepté par les deux Zod
d'options, cherché par `COURSE_QUESTION_FILTER` (filtre admin `?courseQuestion=1`), et porté par
**840 fichiers JSON** de `scripts/questions/` (tous avec un `id`). `update-published-questions.ts`
réécrit `options` depuis le fichier : relancer un ancien lot **effacerait l'intention** du modèle.

Nominal

- **R1** `readIntent` ne lit plus que `options.intent` et la carte de cours (carte sans intention →
  Cours). `courseQuestion: true` seul → Application.
- **R2** `COURSE_QUESTION_FILTER` = carte de cours OU intention `course`/`method` (plus de
  `courseQuestion`). Filtre admin « Questions de cours » inchangé à l'écran.
- **R3** Fichiers JSON : chaque fichier qui porte `courseQuestion` reçoit l'`intent` **lu en prod**
  pour son `id` (après `db:migrate`), et perd `courseQuestion`. Fichier dont l'`id` n'est pas en
  base : `intent` déduit comme la migration (titre « Méthode : » → method, sinon course), listé.
- **R4** Doc : `systeme/questions.md`, `systeme/dictionnaire.md` (plus d'« ancien marqueur »), ADR
  0057 (statut : transition finie).

Limite

- **R5** Modèle en base qui garde la clé `courseQuestion` à côté de `intent` : voir Q1.
- **R6** Ancien lien admin `?courseQuestion=1` : voir Q2.

Erreur

- **R7** Après la PR, un JSON ou un enregistrement qui porte `courseQuestion` : voir Q1 (refusé 400
  par le schéma strict, ou ignoré).

Questions à David

- **Q1** La clé `courseQuestion` reste dans `options` de ~800 modèles en base. (a) Une migration la
  retire (perte d'une donnée devenue inutile, rollback : la remettre où `intent` = course) ; Zod la
  refuse ensuite. (b) On la laisse dormir en base ; Zod l'accepte encore mais le code l'ignore et
  l'éditeur l'efface à l'enregistrement. Reco : (a), dans une PR à part après le `deploy:prod` de
  la PR 3 (destructive → après le déploiement du code qui ne la lit plus).
- **Q2** Paramètre `?courseQuestion=1` du filtre admin : (a) le garder tel quel ; (b) le renommer
  `?cours=1`. Reco : (a), rien à gagner.
- **Q3** R3 (réécrire les 840 JSON depuis la prod) : d'accord ? Alternative : ne pas y toucher et
  faire refuser `courseQuestion` par `update-published-questions.ts`. Reco : R3.

Agents : moi pour le code (~8 fichiers + script de réécriture des JSON) ; revue `code-reviewer`
(Sonnet). Diff de 840 JSON : vérifier `pr:merger` (> 20 000 lignes ?).

Validé par David le 2026-12-17 (« oui ») : Q1 (a) migration à part après le `deploy:prod` de la
PR 3 ; Q2 (a) `?courseQuestion=1` gardé ; Q3 R3, étendu à **tout** fichier dont l'intention
diffère de la base (une méthode posée par la migration sans ancien marqueur court le même risque).

## 9. PR 3 — en cours (2026-12-17)

- `readIntent` : plus de repli sur `courseQuestion` ; `COURSE_QUESTION_FILTER` sans lui. Zod
  l'accepte encore (Q1). Tests rouges d'abord (8 unitaires ; intégration du filtre rouge avec
  l'ancien filtre, verte avec le nouveau), décors passés à `intent: 'course'`.
- `scripts/lib/intention-fichier.ts` (pur, 11 tests) + `scripts/intention-des-fichiers.ts`
  (simulation par défaut, `--ecrire`). Essai sur la base locale : 6 076 fichiers, 3 909 ids,
  1 433 à recaler, 0 erreur (5 fichiers à `"options": null` traités comme vides).
- Doc : `systeme/questions.md`, `systeme/dictionnaire.md`, ADR 0057.
- Revue `code-reviewer` (Sonnet) : aucun bloquant ; corrigé : garde (refus d'écrire si aucun modèle
  lu n'a d'intention = base non migrée), compte des anciens « cours » tombés en application,
  paquets de 100 ids, 2 tests (bloc options en première / dernière clé), seed riche sans
  `courseQuestion`. Écran : filtre admin `?courseQuestion=1` (base locale), méthodes comprises,
  0 erreur de console.
- PR ouverte en **brouillon** : pas de merge avant `db:migrate` + JSON recalés dans la PR.

## 10. PR 4 — retrait de la clé en base (2026-12-17)

Relevé de la prod (lecture seule, 2026-12-17) : `courseQuestion` dans `options` de **834**
modèles, toujours `true`, toujours à côté d'une `intent` (669 course dont 308 cartes, 160 method,
3 algorithm, 2 proof). Aucune autre colonne ni table ne la porte (variations, shared, séries,
séances, évaluations, réponses, paquets : zéro). Aucun modèle n'aurait des `options` vides après.

- Migration `20261217094931_intention_modele_retrait_course_question.sql` : `options -
'courseQuestion'`, `updated_at` préservé, rejouable. Rollback approché (Q1) : clé remise sur
  toutes les intentions `course` ; sans effet, aucun code depuis la PR 1 ne la lit.
- Test d'intégration `intention-modele-retrait-cle.test.ts` : rouge sans le corps (6 échecs), vert
  avec (16) ; voisins (remplissage, filtre, rangement 1spe) verts.
- Zod : clé ôtée des deux schémas. Strict (fichiers de lot, `checkTemplate`, publication) → refus ;
  routes → ôtée sans erreur. Type `courseQuestion` retiré ; `applyIntentOption` ne l'efface plus.
- JSON `1gen-series-geometriques-erreurs/5394f049.json` (#4210) : clé retirée.
- Ordre : merge → `db:migrate` aussitôt → `deploy:prod` plus tard (le code en prod ne lit pas la clé).
- Mergée (#4213) ; `db:migrate` le 2026-12-17 (seule migration en attente) ; vérifié en prod :
  0 clé, 701 course, 437 method, 196 algorithm, 61 proof, aucun `updated_at` modifié.
