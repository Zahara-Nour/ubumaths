# Chantier `intention-modele` — journal

## Reprendre ici

- **État** : PR 1 (#4183) mergée le 2026-12-16 : `options.intent` lu (repli sur `courseQuestion`),
  menu « Intention » dans l'éditeur, badges. Pas en prod (pas de `deploy:prod`).
- **Prochaine action** : migration de remplissage (données seules, `options.intent` sur les modèles
  existants, règle § 1 + arbitrage des 7 conflits § 4), dans un worktree neuf
  `feat/intention-modele-remplissage`. Puis PR 2 (filtre du catalogue), PR 3 (retrait de
  `courseQuestion`, après la migration en prod).
- **En attente de David** : arbitrage des 7 conflits (§ 4, ma reco : 3 Scratch/Balayage →
  Algorithme, « Cours : croissances comparées » → Cours).
- **Pièges** : faux PostgREST des tests admin = `eq` seulement ; la migration doit passer APRÈS le
  `deploy:prod` de la PR 1 ? Non : le code en prod lit `courseQuestion`, que la migration garde
  (elle n'ajoute que `intent`) → additive, sans ordre imposé. Test K7-N3 de la calculatrice rouge au
  hasard en CI (L206).
- **Worktree** : aucun (celui de la PR 1 retiré).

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

Question posée à David le 2026-12-16, sans réponse à ce jour.
