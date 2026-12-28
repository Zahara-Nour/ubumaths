# Chantier `corrections-modeles` : correction concise / détaillée et corrections générées

## Reprendre ici

_Mis à jour le 2026-12-28, 0113c53d recopié après V430 (#4749) ; banc pas encore parcouru._

- **État** : étapes 1, 2, 3a, 3b, 3c et retouches de la carte (#4166, #4169, #4175) mergées. **Banc** `/dev/carte-question` (#4197, #4603, puis #4749 le 2026-12-28 : 0113c53d recopié de la prod après V430, devenu « Cases et choix mêlés ») : 38 vrais modèles publiés (instantanés `modeles-reels/`, graine fixe, `cas-reels.ts`), dont **épure** (815ffa21, juste = 4 gestes pour 3) et **grille à rayer** (f3f832f3), + **1 modèle inventé** (`modeles-inventes/choix-messages.json`, marqué sur la page : case choix à message par mauvaise option, outil 124, qu'aucun modèle publié n'a encore → à remplacer par un vrai dès qu'il y en a un) ; verdicts et message prouvés par `cas-reels.test.ts`
- **Prochaine action** : **David parcourt le banc** (`/dev/carte-question`, lien :8444), famille par famille, et retouches au fil de ses remarques ; PUIS **3d** (phase 0 par situation)
- **Défauts pour 3d** : (1) **figure à compléter, contrôle juste affiché ✗** (revu le 2026-12-25 : aussi l'épure, dont le « Construite en 4 gestes » n'apparaît pas) : le juge ne connaît pas les points tant que `FigureBlock.svelte` n'a pas chargé `construction/positions-setup.ts` → à charger par la carte (ou le juge) ; (2) verso d'une opération posée très haut et vide en dessous ; ~~(3) « Ta réponse : …… » sans réponse~~ **réglé par #4277** (E113, 2026-12-19 : « Tu n'as rien répondu. », « Ta réponse : incomplète ») ; (5) **recto de flash-card de 0113c53d : « α = ? » rendu « α »**, la case disparaît (vu le 2026-12-28, composant du site, donc en prod aussi) ; (6) verso « Ta réponse : 2 ; 0 » omet les choix et numérote « case 1 · case 4 » ; (4) à voir : texte de la correction **en miroir** dans « Component Preview » (bas de la page, capture iPhone Safari), ancien ou non
- **Changements du site depuis le banc qui touchent la carte** (revus le 2026-12-25) : « Un souci ? » dans `FlashCard` (#4484, #4495 : `reportSource`, `ownAnswer`, `provideWorkInProgress`) à garder intact ; épures (#4459, #4536) ; bloc rayer (#4304) ; messages par option (#4513) ; ADR 0060 sans effet sur la carte ; V431 (2026-12-27, cadre vert et pastille d'un choix corrigé, `ChoiceList.svelte`)
- **En attente de David** : corriger (5) tout de suite ou non (question du 2026-12-28) ; son tour du banc ; Q2, Q4, Q5 plus tard
- **Pièges en cours** : `answer` arrivée APRÈS le montage non testée (revue 3c, point 3) ; ne pas refaire l'ADR 0017 ni Q91–Q101 ; vocabulaire R9 ; parler à David **par situation** ; tests du juge des figures : importer `positions-setup.ts` ; le test du banc est un test **serveur** (`pnpm test:server`) ; le journal vit sur `main` ; **ne pas `pnpm pr:merger`** une PR de ce worktree : il retirerait le worktree du serveur de test → `gh pr merge --merge` à la main, puis branche neuve
- **Worktrees** : `ubumaths-wt-corrections-modeles-3d` (branche `feat/corrections-3d-suite-5`, neuve depuis `origin/main` le 2026-12-28, sans commit) porte le **serveur de test de David, port 5178** (`pnpm lien` :8444) ; s'il ne répond plus : `env -u PUBLIC_SUPABASE_URL -u SUPABASE_URL -u SUPABASE_SERVICE_ROLE_KEY -u PUBLIC_SUPABASE_ANON_KEY pnpm dev --port 5178 --strictPort --host 0.0.0.0` ; `ubumaths-wt-corrections-modeles` (`feat/corrections-demo`, périmé) ; dossier résiduel `ubumaths-wt-corrections-modeles-3c` à effacer par David

## Origine

Demande de David du 2026-11-16, à la suite du retour A1 (2) du chantier [`cours-suites`](cours-suites-progress.md).
Aucune des 30 cartes « Cours : … » n'a de marqueur de détail, donc leur correction concise est identique à la
détaillée. Ce chantier ne se contente pas de marquer les 30 cartes : il reprend la question en entier.

1. **Prise en compte** : comment les modèles portent une correction concise et une correction détaillée.
2. **Affichage** : ce qu'on montre selon la situation (flash-cards, révision, Entraînement, En classe,
   évaluation, aperçu prof, fiches PDF).
3. **Corrections générées par mathAST** : peuvent-elles remplacer les corrections écrites à la main dans
   les modèles ? Pour quels modèles, et à quelles conditions ?

## Déjà tranché (à ne pas re-proposer sans le dire)

- [ADR 0017](../adr/0017-correction-concise-et-detaillee.md) : un seul champ de correction, détails marqués dans
  le texte (`\detail{…}`, `> [!méthode|rappel|attention]`, `[…]{.rappel}`…), transformation avant le rendu,
  ouverture en concis, un seul interrupteur.
- Journal [`correction-concise-detaillee`](correction-concise-detaillee-progress.md) (D1–D12, Q88–Q90) :
  - lot 1 (transformation, composant, flash-cards et cartes de cours) livré par #636 ;
  - lot 3 (fiches PDF) fait le 2026-10-11 ;
  - **lot 2** (autres affichages et aperçu prof) **et lot 4** (mode B : concise = `summarized`,
    détaillée = `detailed`) restent à faire.
- [Q91–Q101](correction-trois-niveaux-et-questions-de-cours.md) : trois niveaux (résultat attendu → concise →
  détaillée), places selon la situation (Q91), présentation des réponses fausses (Q92–Q93), résultat attendu
  construit automatiquement (Q94), correction d'une carte de cours (Q96).

## Étude (faite le 2026-11-16)

- [x] **Prod** (MCP lecture seule, 2026-11-16) : 2 442 modèles (2 297 publiés, 145 brouillons ; types
      `fill_in_blanks` et `course_card`, 10 cartes de cours dont 6 brouillons « Cours : … »).
  - Mode A : 2 220 publiés et 145 brouillons ont des étapes écrites (2,5 étapes en moyenne).
  - **Mode B : 0** modèle avec `generatedSteps`.
  - **Marqueurs de détail : 0** (`\detail{`, `[!…]`, `]{.…}` cherchés dans tout le JSON) → l'interrupteur
    n'est jamais apparu à un élève en prod.
  - 51 publiés n'ont **aucune** correction (seulement la réponse attendue, ex. « Calcule $4a$ »).
  - Les 30 « Cours : … » de `cours-suites` = 6 `course_card` + 24 `fill_in_blanks`, tous brouillons.
- [x] **Code** (relevé dans `src/`, vérifié par sondage) :
  - **Concise + interrupteur** (`CorrectionView`) : flash-cards (`FlashCard`), révision SRS, grille En classe,
    `CorrectionCard` (résultats d'Entraînement, résultats d'évaluation élève et prof), cartes de cours
    (`CourseCardBack`). → La partie « autres affichages » du lot 2 est **déjà faite**.
  - **Détaillée seule** : aperçu de l'éditeur (`QuestionPreview.svelte:60`), `/dev/apercu-question`
    (`QuestionPreviewBaseCard`) → **reste du lot 2 = D10** (le prof voit les deux vues dans l'aperçu).
    `QuestionCompareView` n'existe plus.
  - PDF : corrigés d'exercices toujours en détaillée (`render-exercise.ts:457`) ; `serie-automatismes.ts`
    garde les marqueurs bruts mais n'a aucun appelant hors tests.
  - **Mode B** : affiché seulement par `CorrectionCard:404` et `CourseCardBack:31`. `FlashCard`, SRS et
    l'aperçu ignorent `_renderedSteps` → un modèle en mode B sans étapes écrites y apparaîtrait **sans
    correction**. `verbosity: 'summarized'` n'est passé nulle part (défaut `detailed`) ; le `feedback` qui
    suit les étapes générées est rendu sans transformation des marqueurs.
- [x] **mathAST** (`generator/correction-generator.ts:106`, 12 `kind`) : calcul (opérations, fractions,
      puissances, racines, notation scientifique), équations 1er et 2nd degré, inéquations (1er, 2nd degré,
      rationnelles, tableaux de signes), dérivée, primitive/intégrale, simplifier (factoriser, développer,
      réduire), limite, ensemble de définition.
  - `summarized` ≠ `detailed` : en général les mêmes étapes **sans le texte d'explication** ; seul
    « développer » fusionne des lignes. Aucun test ne montre une sortie `summarized` hors développement.
  - Échec du moteur → repli silencieux sur le mode A (`console.warn`) ; le mode A l'emporte toujours.
  - **Périmètre en prod, estimé d'après le verbe de l'énoncé** (grossier) : calculer 317, équation 65,
    inéquation 36, limite 26, réduire 25, développer 24, dériver 23, intégrer 22, factoriser 14 → **≈ 550 des
    2 297 publiés (~24 %)** ; ≈ 1 740 autres (numération, géométrie, problèmes, fonctions, cours…).
  - Échantillon de corrections écrites : figures (` ```courbe `, ` ```trig `), raisonnement (« la fonction cube
    est strictement croissante… »), conditions `{{if:…}}` selon les valeurs. Le moteur ne produit rien de cela.
- [x] **Ancien site TinyMath** (`extern/new-tinymath/apps/ubumaths/src`, lu le 2026-11-16) : **deux niveaux,
      séparés par le retournement de la carte**.
  - Recto en mode correction (`ui/Question.svelte`, `questions/correctionItem.ts` `createCorrection`) :
    la **correction simple, construite automatiquement** selon le type (calcul : `expr ≠ réponse` en rouge
    puis `= solution` encadrée verte ; trous : solutions en vert ; QCM : bordure verte + pastille ✓/✗),
    surchargeable par modèle (`correctionFormat`, gabarits `&exp`, `&sol`, `&ans`). Remarques (`coms` :
    « Ta réponse : … », zéros ou parenthèses inutiles, fraction non simplifiée…) à côté, en écriture
    manuscrite ; pastille numérotée verte / ambre / rouge dans la liste (`CorrectionListItems.svelte`).
  - Verso « Détails » (`ui/BackCard.svelte`, `createDetailedCorrection`) : les lignes écrites par l'auteur
    (`correctionDetails` : texte à gabarits ou image). **Pas de bouton de retournement sans détails**
    (`QuestionCard.svelte`, `isFlashCard`).
  - Flash-card : verso = « Réponse : » en grand + image de correction + détails.
  - Dans Chiphre : le recto existe déjà (`ExpectedResultView`, Q92–Q94 livrés) ; le verso porte la correction
    écrite **et** l'interrupteur concise / détaillée → trois niveaux là où TinyMath en avait deux.
  - Vérifié le 2026-11-16 : (1) **pas de surcharge par modèle** du résultat attendu (`buildExpectedResult`
    ne lit que `statement`, `blanks`, `expressions`) ; (2) **le bouton de retournement de `CorrectionCard`
    est toujours là**, verso « Aucune correction disponible. » sans correction écrite (51 modèles publiés) ;
    `FlashCard` : `flippable` vaut `true` par défaut, son verso a toujours le résultat attendu.
- [x] **Par situation** (termes de `CONTEXT.md`, relevé du 2026-11-16) :
  - `FlashCard` (recto = question ; verso = « Réponse », résultat attendu, « Correction », correction écrite) :
    **Flash-cards**, **révision SRS**, **Saisie** (retournée après « Valider », `TypingSeries.svelte:286`),
    grilles **En classe** (`startFlipped`, sans retournement).
  - `CorrectionCard` (recto = statut + résultat attendu ; verso = « Correction ») : fin de **Contrôle blanc**
    et de **Course aux nombres** (`TestResults`), résultats d'un **contrôle** (`EvaluationResults`,
    `QuestionErrorsPanel`).
  - **Carte de cours** (`course_card`) : pas de résultat attendu (`expected-result.ts:974`) ; verso =
    `CourseCardBack`. **Question de cours** = marqueur (carte, QCM, vrai/faux) ; un QCM de cours se
    corrige comme toute case choix.
- [x] **Par case** (rapport d'agent sur `expected-result.ts`, `ExpectedResultView`) : rendu dédié pour
      chaque sorte (formule R1 `≠`/`=`, énoncé rempli + « Ta réponse », choix, figure à compléter, figure
      de travail, tableaux, placer, ranger/associer/trous, construire, programmer). Repli texte seul
      (`expected-only`) pour un bloc mal formé. **Non vérifié** : `BuildAnswer` ne rend rien pour un bloc
      ranger/associer/trous/cubes/patron/solide en erreur (pas de `{:else}`).
  - Prod (publiés) : choix 749, courbe 124 (affichage compris), ranger 85, espace 32, figure à compléter
    21, trig 20, diagramme 18, monnaie 18, horloge 13, partage 9, collection 7, tortue 4, robot 2 ; le reste
    = cases MathLive.
- [x] **Cartes de cours** : déjà tranché par **Q96** (concise = la réponse de cours ; détail = explication,
      exemple, contre-exemple, lien avec la méthode). Reste à **marquer** les cartes, rien à décider.

## Retours de David sur `/dev/corrections`

- **RC1 (2026-11-16)** : les mots soulignés alourdissent la lecture → chantier
  [`mots-cliquables`](../archive/wip/mots-cliquables-progress.md) (mots récents seulement, rien dans la correction).

## Reprise du 2026-12-14 : trois sortes de correction

**Cadre posé par David** : distinguer (1) la **correction simple** (les bonnes réponses sans détail, dans une
phrase venue ou non de l'énoncé), (2) les **réponses seules** (ex. dos d'une flash-card, vérifier vite sans
bruit), (3) la **correction plus ou moins détaillée** (`correction.steps`) ; décider quand et où chacune s'affiche.

Constats (prod lue le 2026-12-14, code de `main`) :

- **Anciennes corrections faites à la main** = `correctionDetails` de TinyMath → `correction.steps` à l'import.
  Modèles importés = créés en septembre 2026 (624 publiés : 552 avec étapes, 72 sans, 11 avec image). Depuis
  octobre, ~3 100 modèles ont des étapes écrites par Claude, dans le même champ.
- **`correctionFormats` de TinyMath** = phrase qui remplaçait la correction simple automatique (`correct`,
  `uncorrect`, `answer`, gabarits `&exp`, `&sol`, `&ans`). 161 dans `ubumaths-old2` (2022-23), 11 dans
  TinyMath (dont 4 commentés) : remplacés par `answerFields` (phrase à trous, 78 → 159). Les 7 restes →
  `correction.feedback.correct` (7 modèles en prod), **ajouté à la fin des étapes** et non à la place de la
  correction simple. 5 sur 7 ont déjà leur phrase en case dans l'énoncé (doublon) ; les 2 de durées ont une
  case seule, leur dernière étape dit la même chose.
- **TinyMath** : correction simple seulement après une réponse (recto, remarques manuscrites à côté) ;
  « Détails » au verso, sans bouton de retournement s'il n'y en a pas. Flash-card : verso « Réponse : » en
  très grand = **réponses seules** (une case : la valeur seule ; plusieurs : la phrase complétée ; QCM : bons
  choix encadrés), puis les détails. Jamais la correction simple sur une flash-card.
- **Chiphre** : correction simple = **résultat attendu** (`expected-result.ts`, spécification R1-R10 dans
  `docs/archive/wip/resultat-attendu-progress.md`), affiché au recto de `CorrectionCard` **et** au verso de
  `FlashCard`. **Pas de « réponses seules » pour les modèles** (seulement « Réponses » des fiches, `answers_md`).
- R3 recopie **l'énoncé entier** rempli (et « Ta réponse » = l'énoncé entier encore) ; la spécification notait
  « long énoncé → répétition : à juger à l'écran », jamais jugé.
- Énoncés publiés (relevé grossier par expressions régulières) : calcul `… = ?` seul sur sa ligne (`$$`) 113,
  dans la phrase (`$`) 242 ; consigne puis phrase à trou (« Calcule… Le terme suivant est ? ») ≈ 73 ; question
  puis case seule sur sa ligne ≈ 151. Aucune règle écrite de rédaction des énoncés (seulement
  `docs/pratiques/corrections-redaction.md` pour les corrections).

Remarques de David (2026-12-14), à traiter :

- **Énoncés au plus court** : pas de consigne redondante avec la phrase à trou (« L'un de ses termes vaut 5.
  Le terme suivant est ?. ») ; question + case seule → phrase à trou (« La durée de cet épisode est ?
  (n'oublie pas l'unité). »). Problème jugé récurrent.
- **Calcul seul sur sa ligne** : « Calcule : $$3+5=?$$ » plutôt qu'en ligne ; vérifier le rendu dans les
  fiches imprimées.
- **R3** : pourquoi l'énoncé entier, et pas seulement les phrases qui portent des cases ?
- **Cases particulières (cas 3)** : chercher l'affichage le plus léger possible.

## Décisions du 2026-12-15 (David valide les recommandations)

- **R1 (QA)** : correction simple **toujours automatique** (résultat attendu). Les 7 `feedback` sont supprimés
  des modèles (tous redondants) ; les 2 de durées passent en phrase à trou (« La durée de cet épisode est ?
  (n'oublie pas l'unité). »). Le champ `feedback` reste dans le code tant qu'on n'a pas besoin de le retirer.
- **R2 (rédaction)** : règle écrite, lue par les skills qui créent des modèles : la phrase à trou remplace la
  question ; pas de consigne qui la répète ; pas de question suivie d'une case seule ; un calcul à faire seul
  sur sa ligne (« Calcule : $$3+5=?$$ », rendu des fiches imprimées à vérifier). Nouveaux modèles tout de suite ;
  existant par un lot de reprise relu sur page à cocher (≈ 73 + 151 énoncés repérés).
- **R3 (correction simple)** : seulement les **lignes** de l'énoncé qui portent une case, plus l'énoncé entier ;
  avec réponse fausse, « Ta réponse » ne montre que les valeurs de l'élève (pas l'énoncé une seconde fois).
- **R4 (QB, réponses seules)** : une case → la valeur seule en grand ; plusieurs cases → les lignes à cases
  complétées ; QCM → le ou les bons choix seuls ; figure → la figure avec la bonne réponse. Puis la correction
  (concise ↔ détaillée) dessous.
- **R5 (QC)** : correction simple **seulement quand l'élève a tapé une réponse** ; jamais sur une flash-card
  retournée sans réponse. La Saisie a la correction simple.
- **R6 (QD)** : flash-cards, révision → réponses seules puis correction ; Saisie, Entraînement, Contrôle blanc,
  Course aux nombres, résultats d'un contrôle → correction simple, correction au dos, **pas de bouton de
  retournement sans correction écrite** ; grille En classe → réponses seules, correction sur demande ; fiches
  PDF → « Réponses » / « Corrigé » (inchangé) ; aperçu du prof → les trois, et les deux vues de la correction.
- **R7 (cas 3)** : cases particulières traitées en dernier, sorte par sorte, image de l'actuel + proposition
  plus légère ; d'abord choix (749), courbe (124), ranger (85).
- **R8 (ordre)** : 1) règle de rédaction (doc, skills) ; 2) R1 ; 3) R3 ; 4) R4 + R6 branchés partout ; 5) R7 ; 6) lot de reprise des énoncés. Une PR par étape ; marquage concise / détaillée (Q4) après.
- **R10 (consignes, 2026-12-15, remarques de David sur le PDF)** : consigne courte à l'**impératif** au
  tutoiement, avec un point (`Calcule.`), jamais l'infinitif (voix de Chiphre, du CP à la Terminale, 882
  modèles publiés déjà à l'impératif contre 7 à l'infinitif) ; une consigne qui peut être commune va dans
  `exerciseInstruction` (déjà factorisée dans les séries imprimées, 19 modèles publiés l'utilisent), l'énoncé
  ne garde que le calcul. **Validés ensuite** : Q2-PDF (calcul sur la ligne du numéro au PDF) ; Q3-cases
  (« = …… » gardé sur la fiche imprimée et en Saisie, enlevé au recto d'une flash-card ; équation seule au
  recto, sans champ) ; liste fermée des consignes communes (`enonces-redaction.md`) ; reprise de l'existant
  **automatisée au maximum** (David ne veut quasiment rien faire à la main). Équations : `Résous.`, ℝ implicite ; case
  `x = ?` au collège, `S = ?` (une case, `intervalles`) dès la Seconde. **À faire (David)** : que les scripts
  qui créent les modèles et les skills appliquent ces choix (skills faites le 2026-12-15 ; garde dans
  `create-questions` / `checkTemplate` : PR à ouvrir).
- **R9 (vocabulaire, `CONTEXT.md`)** : **résultat attendu** = les réponses seules (même notion que le PDF
  « Réponses » d'une fiche) ; **correction simple** (terme nouveau) = lignes de l'énoncé à cases complétées, face
  à la réponse de l'élève ; **correction** concise ↔ détaillée inchangée. Dans ce journal, « réponses seules »
  (R4, R6) se lit désormais « résultat attendu ».

## Décision du 2026-12-15 : une seule carte (remplace R3 lignes 1-2, R5-R6 en partie)

David, après une longue discussion (la correction était affichée par deux cartes différentes, l'énoncé
tantôt devant, tantôt nulle part) : **harmoniser**.

- **Toute carte se retourne** : **recto = l'énoncé**, **verso = la correction**. La face montrée d'abord
  dépend de la situation (tableau ci-dessous).
- **Verso, d'abord** : la **correction simple** si l'élève a donné une réponse (lignes de l'énoncé qui portent
  une case, complétées ; réponse fausse → « Ta réponse : 30 », valeurs seules, séparées par « ; », chacune
  colorée selon son statut, case vide « …… ») ; sinon le **résultat attendu** (R4 : une case → la valeur seule
  en grand ; plusieurs → les lignes à case complétées ; QCM → les bons choix ; figure → la figure juste).
- **L'énoncé n'est jamais répété au verso** : on le retrouve en retournant la carte. Calcul R1 : la consigne
  n'est plus au verso non plus (à confirmer à l'écran).
- **Bouton « Correction »** au verso : remplace la correction simple / le résultat attendu par la correction
  écrite (concise ↔ détaillée, interrupteur de l'ADR 0017 inchangé), **sans retourner** ; il devient
  « Réponse » pour revenir. Absent s'il n'y a pas de correction écrite.
- **Recto après une réponse** : l'énoncé avec la réponse de l'élève dans ses cases, grisées (comme en Saisie
  après « Valider »).
- **Carte des listes de résultats** (`CorrectionCard`) : disparaît ; les listes montrent la même carte, côté
  verso.

| Situation                                                                                              | Face au départ                                   | Verso d'abord     |
| ------------------------------------------------------------------------------------------------------ | ------------------------------------------------ | ----------------- |
| Flash-cards, révisions                                                                                 | recto                                            | résultat attendu  |
| Saisie, Descente                                                                                       | recto, verso après « Valider »                   | correction simple |
| En classe : diapositive de correction, grille de fin                                                   | verso (grille de fin : chaque carte retournable) | résultat attendu  |
| Grand Prix, Czar : élève après une erreur                                                              | verso                                            | correction simple |
| Grand Prix, Czar : bilan du prof                                                                       | recto                                            | résultat attendu  |
| Fin de Contrôle blanc, de Course aux nombres ; résultats d'un contrôle ; erreurs d'une question (prof) | verso                                            | correction simple |

Étapes 3 et 4 réunies, découpage proposé (une PR chacune) :

- **3a** : renommage R9 (`expected-result.ts` → `simple-correction.ts`, `buildSimpleCorrection`) ; correction
  simple réduite aux lignes à case ; « Ta réponse » = valeurs seules.
- **3b** : résultat attendu (R4), construit à part (`expected-result.ts` rendu à son sens).
  **Phase 0 de 3b validée (2026-12-15)** : QCM → le ou les bons choix avec leur lettre affichée (« B. 12 ») ;
  collection à construire, point à placer, tableau de signes → l'objet rempli juste (comme une figure) ;
  énoncé mêlant QCM et cases → lignes à case complétées, et dans le bloc du QCM seulement le ou les bons choix
  (lettres d'origine) ; figure de travail → absente du résultat attendu.
- **3c** : la carte : verso (correction simple ou résultat attendu, bouton « Correction » / « Réponse »),
  recto avec la réponse de l'élève.
- **3d** : branchement : listes de résultats sur la carte (fin de `CorrectionCard`), faces de départ, grille de
  fin d'En classe retournable ; ADR de la carte unique.

### Phase 0 de 3c : la carte (validée le 2026-12-15, point 2 corrigé par David ; Q3c-1 à Q3c-4 : (a))

Worktree `ubumaths-wt-corrections-modeles-3c`, branche `feat/correction-carte-unique`. 3c change la carte des
flash-cards, de la Saisie, d'En classe, du Grand Prix et du Czar ; les listes de résultats (fin de Contrôle
blanc, etc.) la prennent en 3d. Banc de démonstration : `/dev/carte-question`, une ligne par situation.

Comportements (situation par situation) :

1. **Flash-card retournée sans répondre** (`3 × 4 = ?`) : verso = « 12 » en grand, rien d'autre (ni consigne,
   ni énoncé). En bas, bouton « Correction » : la correction écrite (concise, interrupteur « Voir le détail »)
   **remplace** le « 12 », sans retourner ; le bouton devient « Réponse » et ramène le « 12 ».
2. **Saisie, l'élève a tapé 13** : la carte se retourne ; verso = statut « Faux », puis, pour un calcul ou une
   transformation (`… = ?` en fin d'énoncé), **la mise en forme actuelle, inchangée** : `3 × 4 ≠ 13` en rouge,
   `= 12` en vert aligné dessous (correction de David) ; pour une phrase à trou ou plusieurs cases : les lignes à
   case complétées puis « Ta réponse : … » (3a). Bouton « Correction » comme en 1.
3. **Saisie, l'élève retourne la carte vers le recto** : l'énoncé avec son « 13 » dans la case, grisée et
   colorée comme aujourd'hui après « Valider » ; rien à retaper.
4. **Modèle sans correction écrite** (51 publiés) : pas de bouton « Correction » ; plus jamais « Aucune
   correction disponible. ».
5. **Correction générée** (étapes calculées, sans correction écrite) : c'est elle que montre « Correction ».
6. **Plusieurs cases, QCM, figure** : verso = le résultat attendu de 3b (lignes à case, bons choix avec
   lettre, figure juste) sans réponse ; la correction simple de 3a avec réponse.
7. **Carte de cours** : inchangée (verso = sa réponse de cours, pas de bouton).
8. **Carte donnée avec une réponse déjà enregistrée** (préparé pour 3d : résultats d'un contrôle) : même
   carte qu'en 2-3, sans « Valider ».

Questions (recommandation en premier) :

- **Q3c-1 : retour au verso.** L'élève lit la correction, retourne vers l'énoncé, puis revient : le verso
  montre (a) **ce qu'il regardait en dernier** (recommandé) ou (b) toujours la réponse d'abord ?
- **Q3c-2 : statut « Juste / Faux » quand la correction est affichée.** (a) **gardé en haut dans les deux
  vues** (recommandé : on sait toujours où on en est) ou (b) seulement avec la réponse ?
- **Q3c-3 : titre du verso.** Aujourd'hui « Réponse » en vert. (a) **il suit la vue : « Réponse » puis
  « Correction »** (recommandé) ou (b) aucun titre, le bouton suffit ?
- **Q3c-4 : « Temps : 12 s · Tentatives : 1 »** (carte des résultats actuelle, pour 3d). (a) **supprimé**
  (recommandé : la carte ne parle que de la question) ou (b) gardé sous le statut ?

## Questions de phase 0 (en attente de David)

- **Q1 : sort du journal `correction-concise-detaillee`.** Ce chantier reprend-il ses lots 2 et 4, son journal
  étant archivé après versement ? Ou les deux restent-ils séparés ?
- **Q2 : rôle de la correction générée.** Si mathAST sait corriger un modèle, la correction générée
  remplace-t-elle la correction écrite (qu'on supprime), ou sert-elle seulement quand rien n'est écrit ?
  Le prof peut-il choisir modèle par modèle ?
- **Q3 : les 30 cartes de `cours-suites`.** Leur publication attend-elle la fin de ce chantier, ou peuvent-elles
  sortir avec une correction concise identique à la détaillée (cas D4 de l'ADR, prévu) ?
- **Q4 : marquer l'existant.** 0 des 2 365 corrections écrites n'a de marqueur. Les marque-t-on par lots
  (proposition de marquage relue par David sur une page à cocher, niveau par niveau), ou seulement au fil
  des nouveaux modèles et des retouches ?
- **Q5 : les 51 modèles publiés sans correction.** Leur écrit-on une correction (ou une correction générée,
  ce sont des calculs), ou la réponse attendue suffit-elle ?

## Journal

- 2026-12-16 : #4197 mergée (banc), après #4198 (vite 8.3.8, faille critique GHSA-p4f5-76q4-ffq7 qui rougissait Security Audit) ; node_modules du worktree 3d déjà en vite 8.3.8, serveur 5178 à redémarrer quand David le permet.
- 2026-12-16 : phase 0 du banc étendu validée par David (vrais modèles recopiés de la prod, réponses fausses typiques, en partie juste ; recommandations Q1 (a), Q2 + tableau et énoncé long, Q3) ; 36 modèles exportés, banc et test (PR #4197) ; défaut vu : verdict d’une figure au verso sans `positions-setup`.
- 2026-12-15 : David suit mes recos : formule seule sur sa ligne centrée **sur la carte seulement** (pas dans tout le site) → #4175 ; choix 3c **validés** : question sans case → correction directe sans bouton ; consigne de la case « figure » absente du verso.
- 2026-12-15 : #4169 mergée (recto : bandeau et tentatives retirés, plus estompé, couleurs du verso, case texte ajustée ; verso du résultat attendu centré ; revue `code-reviewer` : aperçu du prof retourné, message d'arrondi au verso testé).
- 2026-12-15 : #4166 mergée (retouches de la carte au banc : pastille de statut dans le coin, palette TinyMath adaptée au thème, réponse seule encadrée, titre noir ; revue `code-reviewer` : 2 mineurs corrigés).
- 2026-12-15 : 3c mergée (#4155) ; vérifs à l'écran mises à jour (13 fichiers verts en ordi-chrome) ; rouges sans rapport au registre : E110, E111.
- 2026-12-15 : 3c, phase 0 validée (point 2 corrigé : calcul = comparaison alignée `≠` / `=` gardée ; Q3c-1 à Q3c-4 : (a)).
- 2026-12-15 : 3c, phase 0 écrite (8 comportements, Q3c-1 à Q3c-4) ; worktree `ubumaths-wt-corrections-modeles-3c`.
- 2026-12-15 : 3b — #4146 mergée (résultat attendu, `ExpectedResultView`, banc `/dev/resultat-attendu` vérifié à l'écran ; revue : aucun problème).
- 2026-12-15 : 3b, phase 0 validée (QCM avec lettre, objets remplis justes, mélange → bons choix seuls, pas de figure de travail) ; worktree `ubumaths-wt-corrections-modeles-3b`, branche `feat/correction-resultat-attendu`.
- 2026-12-15 : 3a — #4139 mergée (renommage R9, lignes à case, « Ta réponse » = valeurs ; revues : 2 points corrigés, aucun finding de sécurité bloquant).
- 2026-12-15 : décision « une seule carte » (David) ; étapes 3 et 4 réunies, découpage 3a-3d.
- 2026-12-15 : étape 3 (R3), phase 0 écrite ; worktree `ubumaths-wt-corrections-modeles-r3`.
- 2026-12-15 : étape 2 (R1) — #4128 mergée (7 `feedback` retirés, 2 durées en phrase à trou ; migration générée, test contenu-publie vert, `security-auditor` sans finding bloquant) ; `db:migrate` joué (autorisé par David), vérifié en prod.
- 2026-12-15 : #4123 mergée (garde `statementStyleIssues` dans `create-questions`, gabarit `lot-c.py` avec `instruction`) ; mesure prod : 528 modèles à reprendre.
- 2026-12-15 : équations validées (`Résous.`, ℝ implicite, `x = ?` collège, `S = ?` lycée) ; skills `series-chapitre`, `idees-rubrique`, `automatismes`, `couvrir-niveau` (par `couvrir-un-niveau.md`) à jour.
- 2026-12-15 : Q2-PDF, Q3-cases, liste des consignes communes validées ; reprise automatisée au maximum ; `enonces-redaction.md` complétée.
- 2026-12-15 : R10 validée (consignes à l'impératif avec un point, mises en commun par `exerciseInstruction`) ; `enonces-redaction.md` réécrite ; Q2-PDF et Q3-cases en attente.
- 2026-12-15 : étape 1 (R2) — `docs/pratiques/enonces-redaction.md` écrite et citée ; série imprimée d'essai (`buildSerie` + `pnpm fiche:verifier`) : `$$3+5=?$$` centré, case « …… », réponse en gras au corrigé, 0 débord.
- 2026-12-15 : R9, vocabulaire changé dans `CONTEXT.md` (résultat attendu / correction simple).
- 2026-12-15 : David valide R1–R8 (trois sortes de correction, rédaction des énoncés, ordre des étapes).
- 2026-12-14 : reprise ; trois sortes de correction (David), TinyMath relu, prod relevée ; questions QA–QD une par une.

- 2026-11-16 : situations et cases relevées ; page `/dev/corrections` ; RC1 → chantier `mots-cliquables`.
- 2026-11-16 : état des lieux (prod, code, mathAST) ; lot 2 réduit à l'aperçu prof (D10) ; Q4–Q5 ajoutées.
- 2026-11-16 : lecture de l'affichage des corrections de TinyMath (§ Étude).
- 2026-11-16 : chantier ouvert à la demande de David ; renvoi depuis `cours-suites` (retour A1 (2)).
