---
rubrique: eleves
couvre:
  - 'src/lib/srs/**'
  - 'src/lib/server/srs/**'
  - 'src/lib/server/anti-fraud/**'
  - src/lib/server/course-card-attempts.ts
  - src/lib/server/skill-attempts/record-attempt.ts
  - 'src/lib/server/validation/{srs,skill-attempts,anti-fraud}.ts'
  - 'src/lib/components/srs/**'
  - 'src/lib/components/teacher/anti-fraud/**'
  - 'src/routes/(protected)/dashboard/revisions/**'
  - 'src/routes/(protected)/dashboard/teacher/srs/**'
  - 'src/routes/(protected)/dashboard/student/objectifs/**'
  - 'src/routes/api/srs/**'
  - 'src/routes/api/skill-attempts/**'
  - 'src/routes/api/admin/anti-fraud/**'
  - 'src/routes/api/teacher/classes/*/anti-fraud/**'
  - 'scripts/srs/**'
verifie: 2026-12-08
---

# Les révisions espacées

> Remplace les sept fichiers de [`srs/`](../archive/systeme-2026-06/srs/README.md) (juin 2026, archivés), écrits au temps de la
> « famille A » du référentiel, abandonnée ([ADR 0008](../adr/0008-referentiel-famille-a-abandonne.md)).
> Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Les révisions font revenir une question **au moment où l'élève est sur le point de l'oublier**. Pour
chaque modèle de question auquel un élève a répondu, l'appli tient une **mémoire** : depuis quand il
la connaît, si elle lui est facile, et quand la lui reposer. Une réussite repousse la prochaine fois
(à peu près 2 jours, puis 11, 46, 163, 497 jours si l'élève réussit à chaque fois) ; un échec la fait
revenir vite. Le calcul est celui de FSRS, une méthode publiée, utilisée par les logiciels de
cartes de révision.

Cette mémoire se nourrit de **presque tout ce que l'élève fait** : séries en Flash-cards, Saisie,
Contrôle blanc ou Course aux nombres, contrôles en ligne, combats de la Descente, Grand Prix,
Bataille contre le Czar, et bien sûr les révisions elles-mêmes. Elle est **une seule par question et par élève** : réviser une
question dans un paquet la repousse partout. Les nombres changent à chaque fois : l'élève revoit
la même sorte de question, pas la même question.

Les questions à revoir sont rangées en **paquets** :

| Paquet                   | D'où viennent les cartes                                                                                                    | Où l'élève le trouve                                                      |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Programme**            | Toute seule : chaque question rattachée à un point du programme, dès que l'élève y répond une fois.                         | Par « Réveiller » sur un Mathou de la Chatterie qui a une carte à revoir. |
| **Paquet d'un chapitre** | Les questions des séries et des objectifs publiés dans les chapitres visibles de sa classe, recalculées à chaque ouverture. | Bouton « Réviser ce chapitre (N à revoir) » sur la page du chapitre.      |
| **Paquet du prof**       | Le prof le compose (questions de la banque, cartes écrites à la main) et l'attribue ; l'élève en a une copie.               | Page « Mes Révisions », ouverte depuis « Mon travail ».                   |
| **Paquet personnel**     | L'élève l'écrit lui-même, carte par carte (recto, verso).                                                                   | Même page.                                                                |

Les **questions de cours** (cartes de cours) n'entrent jamais au Programme. Elles reviennent par le
paquet de leur chapitre, si une série ou un objectif publié du chapitre les contient.

Le **Programme** range ses cartes en quatre groupes : **À remédier** (ratée la dernière fois, à
revoir aujourd'hui), **À renforcer** (réussie, mais l'échéance est passée), **En apprentissage**
(jamais révisée, ou vue une seule fois et pas encore à revoir), **Acquise en mémoire** (réussie
plusieurs fois, pas encore à revoir). Chaque carte dit sa notion et la date de sa prochaine
révision. Le même signal s'affiche, point par point, sur la page d'une notion de l'élève, **à
côté** du verdict d'acquisition : les deux peuvent différer sans se contredire (un point acquis en
septembre peut être en train de s'oublier en décembre).

<!-- capture: /dashboard/revisions/decks/programme compte=eleve -->

![Le paquet Programme de l'élève : « À remédier », « À renforcer », chaque carte avec sa notion](images/srs-programme.webp)

**Une séance** montre les cartes une à une. L'élève cherche, retourne la carte pour voir la
correction, puis dit lui-même s'il avait trouvé : **« Pas réussi »** ou **« Réussi »** (touches 1
et 2 du clavier). Le « Coup de pouce », quand la question en a un, reste permis, mais une réussite
avec l'aide compte moins (la question revient plus tôt). En fin de séance : cartes révisées,
réussies, ratées, le taux de réussite, puis ce que la séance a rapporté et les nouvelles de la
Chatterie.

<!-- capture: /dashboard/revisions/decks/5eed5c01-09f6-48bd-8138-4a17c2cacba5/study?states=relearning&from=programme compte=eleve -->

![Une séance de révision sur téléphone : « Carte 1 sur 5 », la question, la carte à retourner](images/srs-seance.webp)

**Ce que la révision rapporte** (séances d'un paquet, pas d'un chapitre) : une fois par jour, la
séance qui passe le cap donne **2 gidouilles** et 20 points d'expérience au Palotin, dans la
limite de son plafond du jour. Le cap : 10 questions travaillées dans la journée, toutes activités
comprises, ou un paquet vidé après au moins 3. C'est l'effort qui est récompensé, pas la réussite.
Pendant la séance, le Palotin peut réagir une fois (5 réussites d'affilée, ou 3 erreurs sur une
même notion), jamais sur la dernière carte.

**Une surveillance des révisions** (anti-triche) existe côté prof : elle repérerait un élève qui
clique « Réussi » trop vite, en rafale, sans jamais se tromper sur une longue suite, ou bien plus
souvent qu'il ne réussit les mêmes questions ailleurs. Elle est **éteinte en prod**, et ne marcherait pas rallumée telle quelle.

### Comment s'en servir

**L'élève — le Programme.** Rien à préparer : il se remplit tout seul à mesure que l'élève
s'entraîne. Sur la page « Programme », à côté de « À remédier » ou de « À renforcer », trois
boutons révisent ce groupe seulement : « Lancer en flash-cards », « Lancer en mode saisie » ou
« Lancer en QCM ».
« Quitter » ramène au Programme.

**L'élève — un chapitre.** Sur la page d'un chapitre de son cours, « Réviser ce chapitre : N à
revoir », puis les mêmes trois boutons, lancent une séance : toutes les questions du chapitre
arrivées à échéance, plus au plus 10 qu'il n'a jamais vues. « Rien à revoir aujourd'hui » quand
tout est à jour. La page d'un paquet a aussi les trois boutons.

**Flash-cards ou saisie** (chantier `revision-saisie`, décisions de David du 2026-12-16 : le choix
partout où une révision se lance, deux boutons, aucun choix retenu d'une fois sur l'autre). En
flash-cards, l'élève retourne la carte puis se note (« Pas réussi / Réussi »). En saisie, il tape
sa réponse, « Valider » la corrige et retourne la carte, « Suivante » (« Terminer » à la
dernière) envoie la note : juste → Réussi, fausse ou vide → Pas réussi, sans « faute de frappe »
à rattraper ; coup de pouce ouvert → demi-réussite, comme en flash-cards. Une carte de cours ou
une carte personnelle n'a rien à taper : elle reste en flash-card au milieu d'une séance en
saisie. La note part toujours de `/api/srs/review/submit` (ou du chapitre), déclarée par le
navigateur comme avant. Depuis le 2026-12-27, la trace d'une réponse en saisie ou en QCM est d'origine
« corrigé » (`corrected` dans l'envoi) : elle compte dans le suivi du prof et pour les objectifs d'un
chapitre comme une réponse de série. Flash-cards et cartes de cours restent « déclaré » ; le serveur
refuse « corrigé » à une carte de cours. Les révisions d'avant ne sont pas réécrites.

**En QCM** (chantier `revision-qcm`, décisions de David du 2026-12-17). Troisième bouton, « Lancer
en QCM ». Chaque question qui le peut arrive en QCM : la bonne réponse et jusqu'à trois erreurs
prévues, mélangées, comme une série « en QCM » ([questions.md](questions.md)). Le serveur tire de
préférence une variation qui peut se poser en QCM ; aucune, ou aucun tirage utilisable → la
question en saisie. Elle se répond comme en saisie (cocher, « Valider », « Suivante ») ; une erreur
prévue cochée affiche son message. Juste en QCM → demi-réussite (« Difficile », la carte revient
plus tôt), faux → Pas réussi ; la trace dit « répondu en QCM » (⁴). Carte de cours ou personnelle :
flash-card, comme en saisie.

**L'élève — ses paquets.** La page « Mes Révisions », ouverte par le bouton « Mes révisions » de
« Mon travail » (un simple lien, sans nombre de cartes : un nombre peut faire peur à l'élève ;
D54, 2026-12-15), liste ses paquets (onglets « Tous », « Attribués », « Personnels ») avec,
pour chacun, le nombre de cartes à réviser, et ses chapitres. « Nouveau deck » crée un paquet personnel : un nom, puis « Ajouter une carte » (recto et
verso, avec un aperçu). Dans un paquet personnel, « Nouvelle section » range les cartes par thème.
Un paquet attribué par le prof se lit, se révise, mais ne se modifie pas.

**Le prof — un paquet pour ses élèves.** Depuis son tableau de bord, « Gérer les decks » ouvre
« Gestion des decks SRS ». « Nouveau deck » : un nom, le type « Officiel » ou « Personnel », puis
des cartes « Depuis la banque » (cocher des questions publiées) ou « Carte personnalisée ». À la
création, l'appli ouvre « Attribuer un deck » : cocher des élèves (onglet « Galopins ») ou des
classes entières (onglet « Bataillons »), puis « Attribuer le deck ». Chaque élève reçoit **sa
copie** ; ce qu'il savait déjà d'une question y est repris, puisque la mémoire est partagée. Une
page des attributions dit qui l'a reçu (« Reçu » / « Non reçu », avec « Renvoyer »), combien de
cartes et combien à réviser ; « Voir les attributions », dans le menu du paquet, y mène. Un paquet
attribué porte le badge « Attribué » (au moins une ligne de `srs_deck_assignments`, L200 ; jamais
`is_assigned`, qui marque les copies). Il reste modifiable et supprimable : les élèves gardent leur
copie, ce que disent la page de modification et la confirmation de suppression.

<!-- capture: /dashboard/teacher/srs/decks compte=prof -->

![« Gestion des decks SRS » côté prof : deux paquets attribués, chacun avec son badge « Attribué »](images/srs-paquets-prof.webp)

**Le prof — suivre la mémoire de ses élèves.** Dans le suivi d'un élève, chaque point travaillé
porte une petite icône du signal (son nom au survol : « À remédier », « À renforcer », « En
apprentissage », « Acquise », « Non commencée »), à côté du nombre de réussites corrigées et
déclarées. Le prof voit la mémoire de tous ses élèves, pas seulement celle des paquets qu'il leur a
donnés.

**Le prof — la surveillance.** Bouton « Acquisition » d'une classe, onglet « Surveillance » :
les élèves signalés, le motif en mots de l'élève (« Presque toujours « Réussi » », « Rafale de
révisions »…), le point du programme ; « Détails » et « Marquer comme vu ». Vide
aujourd'hui, puisque la détection est éteinte.

### Les décisions et pourquoi

- **Une seule mémoire par question et par élève** (décision Q165) : la même question dans le
  Programme, un paquet du prof et un chapitre n'est pas trois souvenirs différents. Conséquence :
  un taux de mémorisation par paquet n'aurait pas de sens, il est **fixé à 90 %** (2026-06-10), et
  le réglage a disparu de l'écran (2026-10-12) ; « Rétention : 90% » reste affiché, pour rien, sur
  « Attribuer un deck ».
- **Deux boutons, « Pas réussi » / « Réussi »** (2026-11-11) : avant, quatre notes, de « Échec » à
  « Facile ». « Aller au plus simple pour les élèves. » Les mêmes boutons servent aux Flash-cards et
  aux cartes de cours. Le serveur n'accepte que ces deux notes (1 et 3) et pose lui-même « Difficile »
  après un coup de pouce ou un QCM.
- **Chaque réponse compte, partout** (David, 2026-12-23, ADR 0060), même plusieurs fois le même
  jour, même quand l'élève se juge lui-même. Avant, les Flash-cards, les cartes de cours et la
  révision d'un chapitre ne gardaient que le meilleur résultat du jour : une question oubliée, refaite
  juste après avoir lu la correction, ne revenait que des mois plus tard. Exemple, pour une question
  revue après 46 jours : ratée puis juste le même jour, elle revient dans 3 jours ; juste une fois ou
  dix fois, dans 163 jours.
- **Une réponse en QCM ou avec le coup de pouce est une demi-réussite** : la question revient plus
  tôt, mais le suivi des points du programme la compte réussie (QCM le 2026-11-21, coup de pouce le
  2026-11-22).
- **La mémoire n'est écrite que par le serveur** (décision Q171) : un élève ne peut pas repousser
  lui-même ses échéances, ni créer un Programme ou une copie de paquet du prof.
- **Le Programme se remplit tout seul et sans les questions de cours** (Q113) : une question de
  cours se révise avec son chapitre, pas loin de lui.
- **Le paquet d'un chapitre est calculé, pas copié** (Q112) : une série publiée dans le chapitre y
  entre aussitôt pour toute la classe ; **10 nouvelles questions au plus par séance** (Q166), pour
  qu'une séance reste courte.
- **L'algorithme corrigé le 2026-11-15** : l'ancien calcul gardait une difficulté bloquée et
  effaçait tout après un premier échec ; les mémoires écrites avant ont été recalculées depuis leur
  historique, en prod, le 2026-11-16.
- **La récompense va à l'effort** (2026-10-18 pour le Palotin, 2026-10-24 pour les gidouilles) :
  10 questions travaillées rapportent autant qu'on les réussisse ou non.
- **La surveillance ne dit jamais rien à l'élève** : un faux signal accuserait un enfant de 10-12
  ans ; c'est au prof d'en parler en classe s'il le juge utile.
- **Paquet du prof rattaché à un chapitre, et « tout réviser la veille d'un contrôle »** : prêts
  côté serveur, sans écran ; en sommeil, pas abandonnés (2026-10-12).

### Ce qu'on pourrait améliorer

- La **surveillance** ne marcherait pas rallumée telle quelle (L126). Et un de ses motifs, « Trop de
  Easy », ne peut plus se déclencher depuis qu'il n'y a plus que deux boutons.
- **Vocabulaire de l'écran** : « deck » partout au lieu de « paquet » (« Nouveau deck », « Total
  Decks », « Retour aux decks », « Gestion des decks SRS »), « templates » et « Template ID » suivi
  d'un identifiant brut, « Prochaine review : il y a 24 jours », « Easy », « Again » ; erreurs « Failed to load decks » en anglais ; « attribué » ici,
  « assigné » là ; « Ratées » en fin de séance pour « Pas réussi ». Majuscules en trop
  (« Mes Révisions », « À Réviser »).
- **Paquets personnels** : on ne peut ni en supprimer un, ni lui ajouter une carte après sa
  création.
- La page « Modifier » d'un paquet du prof annonce des cartes « depuis la banque de questions »
  mais ne propose que la carte personnalisée.
- Supprimer une section, un paquet, une carte, ou « Marquer comme vu » (signalement) se confirme par la fenêtre
  du navigateur, pas par une fenêtre de l'appli.
- Une séance lancée depuis le Programme finit sur « Retour aux decks », qui mène à « Mes Révisions » et pas au Programme.

## À quoi ça sert

Faire revenir une question au moment où l'élève est sur le point de l'oublier. Chaque
**modèle de question** répondu par un élève a une **mémoire de révision** (difficulté,
stabilité, prochaine échéance) calculée par l'algorithme **FSRS-6**. Les révisions se font par
**paquets** (decks) de cartes. L'élève retourne la carte et répond par deux boutons, « Pas réussi » /
« Réussi » (raccourcis 1 / 2), que FSRS reçoit comme Again (1) / Good (3) ; les mêmes boutons
(`SelfAssessButtons.svelte`) servent en Flash-cards et sur les cartes de cours (chantier
`formes-de-serie`, 2026-11-11 ; avant : quatre notes Again / Hard / Good / Easy).

Termes ([CONTEXT.md](../../CONTEXT.md)) : **SRS / révision**, **Deck** (paquet), **Auto-évaluation**,
**Question de cours**, **Carte de cours**, **Flash-cards**, **Tentative**, **Point du programme**.
⚠️ « Mode Révision » d'une série = _en classe_, rien à voir avec le SRS.

Quatre sortes de paquets :

| Paquet                   | Où il vit                                                         | Qui le remplit                                                |
| ------------------------ | ----------------------------------------------------------------- | ------------------------------------------------------------- |
| **Personnel**            | `srs_decks` (`is_assigned = false`, `is_auto_managed = false`)    | l'élève (ou le prof pour ses paquets sources)                 |
| **Assigné**              | `srs_decks.is_assigned = true`, `source_deck_id` = paquet du prof | le serveur, en COPIANT le paquet du prof pour chaque élève    |
| **Programme**            | `srs_decks.is_auto_managed = true`, un seul par élève             | le serveur seul, à chaque réponse sur un modèle tagué         |
| **Paquet d'un chapitre** | rien en base : **calculé** à chaque usage                         | personne — dérivé des séries et objectifs publiés du chapitre |

## Carte du code

### Cœur algorithmique — `src/lib/srs/`

| Fichier            | Rôle                                                                                                                                      |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `fsrs.ts`          | Classe `FSRS` (21 paramètres `w`, `initCard`, `reviewCard`, `calculateRetrievability`, `calculateInterval`). Pur, sans base.              |
| `config.ts`        | `DEFAULT_FSRS_PARAMS`, `RETENTION_PROFILES`, `DEFAULT_DESIRED_RETENTION` (0,9), `DEFAULT_MAXIMUM_INTERVAL` (36 500 j), `GRADE_LABELS`.    |
| `types.ts`         | `Grade` (enum 1-4), `CardState` (`new`/`learning`/`review`/`relearning`), `CardStats`, `ReviewHistoryEntry`, `ReviewSnapshot`, `Deck`…    |
| `generator.ts`     | `generateSRSInstance(template)` : une nouvelle graine à chaque révision (la question varie).                                              |
| `review-source.ts` | `ReviewSource` (`deck` ou `chapter`) → `dueUrl`, `submitRequest`, `toSessionPayload` : l'écran de séance ignore d'où viennent les cartes. |

### Serveur — `src/lib/server/srs/`

| Fichier                               | Rôle                                                                                                                                                                                                                                                                  |
| ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `fsrs-actions.ts`                     | **Seul écrivain de la mémoire** : `applyFsrsReview` (lit → `reviewCard` → écrit), `loadOrInitCardStats`, `upsertCardStats` (client service).                                                                                                                          |
| `srs-attempt.ts`                      | `recordSrsReviewAttempt` : la trace `skill_attempts` (`auto` ou `student_self`, lieu `review`) d'une révision de modèle.                                                                                                                                              |
| `../skill-attempts/record-attempt.ts` | `recordStudentAttempt` : cœur de `api/skill-attempts` et des réponses en combat de la Descente — modèle lu au client service, FSRS **puis** trace, puis Programme ; `insertClient` = client qui écrit la trace (service pour le lieu `descente`).                     |
| `record-series-reviews.ts`            | `recordSeriesReviews` : FSRS + traces + Programme pour l'envoi d'une évaluation (`evaluation-attempts.ts`) et chaque réponse d'un Grand Prix (`grand-prix/race.ts`) ; une série libre passe par `api/skill-attempts`, question par question.                          |
| `programme-deck.ts`                   | `ensureProgrammeDeck`, `ensureProgrammeDeckCard` : crée le paquet Programme et y ajoute une carte, au client service, idempotent : la carte passe par la fonction en base `srs_ensure_programme_card` (serveur seul), qui ne la pose que si elle manque.              |
| `programme-deck-rule.ts`              | `entersProgrammeDeck` : la règle unique d'entrée au Programme (modèle publié, jamais une question de cours — intention Cours ou Méthode, ADR 0057 ; décision Q113).                                                                                                   |
| `chapter-deck.ts`                     | Paquet calculé d'un chapitre : `loadChapterDeck`, `loadChapterDecks`, `selectChapterSession`, `summarizeChapterDecks`, `CHAPTER_SESSION_NEW_LIMIT` (10). Séries, modèles et fiches lus par lots (`fetchInChunks`, V296).                                              |
| `deck-assignments.ts`                 | Paquets du prof attribués : `countDeckAssignments` lit `srs_deck_assignments` (L200).                                                                                                                                                                                 |
| `deck-copy.ts`                        | Copie d'un paquet assigné : `planDeckCopies`, `planSectionCopies`, `resolveCardSection`, `findAssignedDeckCopy` (par `source_deck_id`, jamais par le nom).                                                                                                            |
| `curriculum-point-badge.ts`           | Badge de mémoire d'un point du programme : `templateToBadge`, `worstBadge`, `aggregateBadge` (purs), `computePointBadges` (l'élève connecté : une demande, `my_point_badges`), `computeStudentPointBadges` (un autre élève, vue du prof : tags puis cartes, en lots). |

Hors du dossier, `src/lib/server/course-card-attempts.ts` dit si une tentative porte sur une carte
de cours, en lisant la base (`question_templates.options`), jamais l'instance envoyée par le
client : `attemptSourceForTemplate` (source `student_self` ou `auto`, `api/skill-attempts`) ;
`fetchCourseCardTemplateIds` (`api/tests/save`, pour l'XP de fin de série, au client service : la RLS cacherait à l'élève une
carte repassée en brouillon) réessaie deux fois (150 puis 400 ms), puis lève
`CourseCardLookupError` et la route répond 503 avant toute écriture ; `schoolDay` donne le jour
civil à Paris.

Validation Zod : `src/lib/server/validation/srs.ts` (paquets, cartes, sections, `submitReviewSchema`,
`dueCardsQuerySchema`, `chapterReviewSubmitSchema`…) et `src/lib/server/validation/skill-attempts.ts`.

### Composants — `src/lib/components/srs/`

`ReviewSession.svelte` (la séance, pour toute `ReviewSource` ; `answerMode` `flash`, `typing` ou `choice` ;
boutons « Pas réussi / Réussi » de `src/lib/components/questions/SelfAssessButtons.svelte`) ·
`ReviewLaunchButtons.svelte` (« Lancer en flash-cards » / « Lancer en mode saisie » / « Lancer en QCM ») ·
`CustomFlashCard.svelte` / `CustomCardEditor.svelte` (cartes libres recto/verso) ·
`TemplateSelector.svelte` (ajouter un modèle à un paquet) · `DeckCard.svelte` (liste des paquets) ·
`CurriculumPointFsrsBadge.svelte` (badge de mémoire, utilisé par `NotionsPanel.svelte` et
`dashboard/student/notions/[id]`). Sur le deck « Programme », la notion d'une carte mène à sa page
(`?depuis=programme`) quand le point est actif et du niveau de l'élève (`notionLinkable`) ;
sinon son nom reste sans lien.

### Routes API

| Route                                          | Méthodes                     | Rôle                                                                                                                                                                                                                                    |
| ---------------------------------------------- | ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `api/skill-attempts`                           | POST                         | Trace d'une question de série libre (Flash-cards, Saisie, Contrôle blanc, Course), envoyée dès la réponse (`series-trace.ts`, seule voie : `FlashCard` n'envoie rien) : FSRS **puis** trace (`auto` ou `student_self`), puis Programme. |
| `api/srs/review/due`                           | GET                          | Cartes dues d'un paquet (RPC `get_due_cards_for_deck`), filtres `states` et `all` (révision forcée).                                                                                                                                    |
| `api/srs/review/submit`                        | POST                         | Révision d'une carte de paquet : FSRS, trace « corrigé » ou « déclaré » (lieu `review`), Programme, statistiques `srs_review_sessions`, forfait du Palotin.                                                                             |
| `api/srs/chapters/[chapterId]/due`             | GET                          | Séance du paquet calculé d'un chapitre (élève seul).                                                                                                                                                                                    |
| `api/srs/chapters/[chapterId]/submit`          | POST                         | Réponse dans ce paquet : recalcul du paquet (modèle hors paquet → 403), FSRS à chaque réponse, trace.                                                                                                                                   |
| `api/srs/decks`, `api/srs/decks/[id]`          | GET, POST / GET, PUT, DELETE | Paquets ; un paquet assigné ne se modifie ni ne se supprime. Statistiques par RPC `get_deck_stats` (« En cours » = `learning` + `relearning`).                                                                                          |
| `api/srs/decks/[id]/assign`                    | POST                         | Prof : copie le paquet pour chaque élève (cartes, sections, mémoire), au client service.                                                                                                                                                |
| `api/srs/decks/[id]/sections`, `…/[sectionId]` | GET, POST / PATCH, DELETE    | Sections manuelles d'un paquet personnel.                                                                                                                                                                                               |
| `api/srs/cards`, `api/srs/cards/[id]`          | GET, POST / GET, PUT, DELETE | Cartes ; 403 sur un paquet assigné (création et modification : aussi sur le Programme).                                                                                                                                                 |

### Pages

- Élève, `src/routes/(protected)/dashboard/revisions/` : liste des paquets + une entrée par chapitre
  visible (`+page.server.ts`), `create/`, `decks/[id]/` (sections et cartes), `decks/[id]/study/`
  (séance, `?states=`, `?depuis=programme`), `decks/programme/` (Programme en 4 sections), `chapitres/[chapterId]/`.
  Une carte de modèle s'y nomme par le **titre** du modèle (`question_templates.title`, « Variation
  sans nom » s'il est vide) : l'ancien `subdomain` part avec le quadruplet (ADR 0035).
- Prof, `src/routes/(protected)/dashboard/teacher/srs/decks/` : `create/`, `[id]/edit/`,
  `[id]/assign/`, `[id]/assignments/` (copie de chaque élève par `findAssignedDeckCopy`).

### Anti-triche — `src/lib/server/anti-fraud/`

`detectors.ts` (5 détecteurs purs + `composeSignals`) · `runner.ts` (`runAntiFraudJob`) · `types.ts` ·
`index.ts`. Validation : `src/lib/server/validation/anti-fraud.ts`. Routes :
`api/admin/anti-fraud/run` (POST, admin), `api/teacher/classes/[classId]/anti-fraud/flags`
(GET), `…/flags/[flagId]` (PATCH, « Marquer comme vu »), `…/anti-fraud/count` (GET), gardées
par `requireTeacherOfClass` (rôle `teacher` seul : le compte admin est refusé depuis le 2026-10-11). UI : `src/lib/components/teacher/anti-fraud/`
(`AntiFraudFlagsList`, `FlagDetailsDialog`, `AntiFraudFilters`), onglet « Surveillance » de
`dashboard/teacher/classes/[classId]/analytics`. La liste `GET …/flags` rend pour chaque drapeau son
`point` (`{ id, name }`, lu par `curriculum_points(id, name)`, `null` hors point) et se filtre par
`?point=<uuid>`.

## Le modèle

### FSRS et la mémoire

- Une mémoire par (élève, type, référence) : `srs_card_stats`, unique sur
  `(user_id, card_reference_type, card_reference_id)`. Type `template` → la référence est l'id du
  **modèle** ; type `custom` → l'id de la carte libre. **La mémoire d'un modèle est partagée
  entre tous les paquets** (Programme, paquet assigné, paquet du chapitre — décision Q165) :
  réviser une question dans un paquet avance son échéance partout.
- Première révision : `loadOrInitCardStats` part de `FSRS.initCard()` (stabilité 0).
- **Algorithme** (`fsrs.ts`) : FSRS-6 tel que publié, avec ses 21 paramètres par défaut, vérifié contre
  l'implémentation de référence `ts-fsrs` (devDependency, **tests seulement** :
  `src/lib/srs/__tests__/fsrs-reference.test.ts`). Fiche neuve : stabilité `w[note − 1]`, difficulté
  `w[4] − e^(w[5]·(note − 1)) + 1`. Courbe d'oubli `R = (1 + f·t/S)^(−w[20])`, `f` choisi pour que R = 0,9
  quand t = S : à la rétention 0,9, **l'intervalle vaut la stabilité** (arrondie, entre 1 et 36 500 j).
  L'écart `t` se compte en **jours civils à Paris** ; `t = 0` (même jour) → formule court terme
  (`w[17..19]`). Bien ×5 à chaque échéance : 2 · 11 · 46 · 163 · 497 j. `reviewCard` prend un `now`
  facultatif (tests).
- **États** : échec → `relearning` ; fiche neuve réussie → `learning` ; toute autre réussite → `review`.
  `learning` et `relearning` ne durent donc qu'une révision (avant le 2026-11-15, `learning` restait
  `learning` à chaque réussite). Le badge ne lit que `relearning` comme « à remédier » : une fiche
  réussie une fois (`learning`), due, est « à renforcer » (chantier `fsrs`, Q6).
- **Fiches écrites par l'ancien algorithme** (avant le 2026-11-15 : difficulté bloquée à 10, stabilité
  0 après un premier échec) : `pnpm srs:rejouer-fiches --cible prod` (simulation) puis `--publier` (sur demande de
  David), puis à nouveau la simulation, qui doit dire « 0 à rejouer » (l'appli écrit sans condition :
  une révision pendant l'écriture peut réécraser une fiche rejouée). Chaque lancement écrit une
  sauvegarde neuve des lignes lues dans `~/Downloads/chiphre-sauvegardes/` (hors du dépôt, mode 600,
  jamais réécrite) : **la supprimer après vérification, sous 30 jours** ; ne pas coller la sortie dans
  le dépôt. Fiches `template` seulement. Chaque fiche repart de
  zéro et rejoue son `review_history` (mêmes dates, notes, temps) ; écriture sous condition
  `updated_at` inchangé ; une fiche sans historique, ou à l'historique illisible (note hors 1-4,
  désordre, `before`), n'est pas touchée ; relancer ne change rien. Calcul pur et testé :
  `scripts/srs/rejouer-fiches-calcul.ts`. `difficulty` et `stability` sont des colonnes `real`
  (32 bits) que PostgREST rend à 6 chiffres significatifs : on compare à 1e-5 près (relatif).
- `review_history` (JSONB) garde chaque révision ; pour une auto-évaluation, l'entrée porte
  aussi `before`, l'état de la fiche juste avant (ce qui permet de la remplacer dans la journée).
- Tous les chemins instancient `new FSRS()` : paramètres et rétention **par défaut**
  (0,9). `deck.config` n'est plus lu à la révision (décision du 2026-06-10) : la mémoire d'une
  question étant partagée entre paquets, une rétention par paquet n'aurait pas de sens. Aucun écran
  ne propose donc de la régler (sélecteur retiré le 2026-10-12), et les schémas de création et de
  modification d'un paquet ne déclarent pas `config`.

### Note ↔ réussite

| Chemin                                          | Note FSRS                                            | Trace `skill_attempts`                                    |
| ----------------------------------------------- | ---------------------------------------------------- | --------------------------------------------------------- |
| Question interactive (`api/skill-attempts`)     | juste → Good (3), faux → Again (1) (⁴) (⁵)           | `success`, source `auto`                                  |
| Carte de cours, lieu `flash_cards` (même route) | idem                                                 | source `student_self` (toutes gardées)                    |
| Révision d'un paquet / d'un chapitre            | Réussi → Good (3), Pas réussi → Again (1) (⁵)        | `auto` (saisie, QCM) ou `student_self`, lieu `review` (¹) |
| Évaluation (`recordSeriesReviews`)              | juste → Good, faux → Again (⁴)                       | `auto`, lieu `evaluation` (²)                             |
| Combat de la Descente (`recordCombatAnswer`)    | juste → Good (3), faux → Again (1)                   | `auto`, lieu `descente` (³)                               |
| Grand Prix (`recordSeriesReviews`)              | juste → Good, faux → Again (verdict du serveur)      | `auto`, lieu `grand_prix` (⁶)                             |
| Comptes de Mère Ubu (`rendreGrille`)            | juste → Good (3), faux → Again (1)                   | `auto`, lieu `recreation` (⁷)                             |
| Épures d'Achras (`rendreEpure`)                 | juste, même trop longue → Good (3), faux → Again (1) | `auto`, lieu `recreation` (⁷)                             |
| Péages d'Empoche-les-Bains (`rendrePeage`)      | juste → Good (3), faux → Again (1)                   | `auto`, lieu `recreation` (⁷)                             |

(¹) `success = note ≥ 2`, note gardée dans `grade` (`recordSrsReviewAttempt`). Avant l'ADR 0038, la
révision écrivait la source `srs` ; ces anciennes traces se lisent « déclaré », sans réécriture.
L'écran n'envoie que 1 ou 3, et l'API refuse les autres notes (400). La heatmap d'activité et l'anti-triche (`srs_vs_quiz_gap`) traitent `student_self` au lieu
`review` comme une ancienne trace `srs` ; une révision `auto` compte du côté « corrigé ».

(²) Écrite au client service (`attemptsClient`) : la policy élève refuse le lieu `evaluation`. Durées
et fin calculées par `evaluationTraceOf` ([evaluations.md](evaluations.md), envoi d'une copie).

(³) Même cœur que `api/skill-attempts` (`recordStudentAttempt`), trace écrite au client service
(la policy élève refuse `descente`) ; graine, réponse et verdict par case, sans durée
([descente.md](descente.md), combat).

(⁶) Une réponse à la fois, après la correction par le serveur (`src/lib/server/grand-prix/race.ts`,
ADR 0052), trace écrite au client service (la policy élève refuse `grand_prix`) ; ni durée, ni fin,
ni réponse (aucune durée allouée, CHECK de `skill_attempts`).

(⁷) Même cœur que `api/skill-attempts` (`recordStudentAttempt`), après rejugement de la grille ou de l'épure par le
serveur (`src/lib/server/games/comptes.ts`, `epures.ts`, `peages.ts`, ADR 0060), trace écrite au client service (la policy élève
refuse `recreation`) ; ni graine, ni durée, ni réponse ([jeux-et-economie.md](jeux-et-economie.md)).

(⁴) Question posée **en QCM** depuis ses erreurs prévues (chantier `idees-format`, idée 4,
[questions.md](questions.md)) : juste → **Hard (2)**, demi-réussite, la question revient plus tôt ;
faux → Again (1). `answerGrade` (`src/lib/server/srs/answer-grade.ts`), commun aux deux chemins ; la
trace porte `answered_as_choice` (CHECK : source `auto`, lieux `typing`, `mock_test`, `number_race`,
`evaluation`, et depuis le 2026-12-17 la révision : lieu `review`, source `student_self`, migration
`20261217094730_trace_qcm_en_revision.sql`, puis aussi `auto`, `20261227150032_revision_corrigee_en_qcm.sql`). En révision (« Lancer en QCM »), la note est
ramenée par `helpedGrade` et la trace écrite par `recordSrsReviewAttempt`. En série libre, le navigateur le déclare (même limite que « Réussi » en Flash-cards) ;
en contrôle, le serveur le lit sur la copie figée. `success` reste vrai : le suivi des points du
programme compte la réussite (décision Q1 du 2026-11-22).

(⁵) **Coup de pouce** ouvert (chantier `idees-format`, idée 5, [questions.md](questions.md)) : la
trace porte `with_help` (colonne prévue en juin, jamais écrite à vrai avant ; décision 58 : marqueur
sans effet sur l'acquisition). En série (`api/skill-attempts`, Saisie et Flash-cards seulement : le
Zod refuse `with_help` en `mock_test` et `number_race`, qui n'ont pas de bouton), réussite → **Hard
(2)** (`answerGrade(success, enQcm || avecIndice)`), Flash-cards comprises (« Réussi » après
l'indice). En révision (`api/srs/review/submit`, `api/srs/chapters/[id]/submit`, champ `withHelp`,
défaut faux), la note choisie passe par `helpedGrade` : 3 → 2, 1 reste 1 ; trace `with_help`
(`recordSrsReviewAttempt`). Les statistiques de séance de révision comptent la note choisie par
l'élève (« Réussi » reste réussi). Le navigateur le déclare, même limite que « Réussi ».

**Contenu d'une trace posée par `api/skill-attempts`** (ADR 0038) : le **lieu** est exigé
(`flash_cards`, `typing` = Saisie, `mock_test` = Contrôle blanc, `number_race` = Course aux nombres ;
jamais `evaluation`, `review`, `descente` — combat de la Descente de la Vistule — ni `recreation`,
écrits par le serveur ; la policy d'insertion de l'élève les refuse, `review` excepté), la **graine** est facultative ; durée de
réponse, durée allouée et fin (`validated` / `timeout`) seulement en formes chronométrées
(`mock_test`, `number_race`) ; réponse case par case (`answer_parts`) et verdict par case
(`part_verdicts`) seulement là où l'on tape (`typing`, `mock_test`, `number_race` ; et `descente`, par sa
propre route), autant de verdicts
que de cases, aucune case → NULL ; « répondu en QCM » (`answered_as_choice`, défaut faux) aux mêmes lieux
seulement ; « avec indice » (`with_help`, défaut faux) en `typing` et `flash_cards` seulement (⁵). Le Zod (`skillAttemptInputSchema`) reprend les CHECK de la base
(50 cases, 2 000 caractères par case, 10 000 en tout) : un corps hors règle rend 400, pas 500.
`answer_parts` est du texte libre de mineur, toujours affiché échappé.

Le trigger `skill_attempts_after_insert` recalcule ensuite `student_point_state` pour chaque
point tagué du modèle (`question_template_points`) via `update_student_point_state`
(dernière réponse du jour par modèle, réussites sur deux jours, ADR 0060). Il ne
touche jamais `srs_card_stats` : **FSRS n'existe qu'en TypeScript**.

### Paquet Programme

Créé à la première réponse sur un modèle tagué à un point du programme ; nom « Programme » ;
un par élève (index unique `uq_srs_decks_one_programme_per_owner`). Une carte y entre si le modèle
est tagué **et** `entersProgrammeDeck` (publié, pas une question de cours : ni carte de cours, ni
intention Cours ou Méthode, [ADR 0057](../adr/0057-intention-d-un-modele.md)). Trois portes
d'entrée, une seule règle : `recordStudentAttempt` (`api/skill-attempts`, combats de la Descente, Comptes de Mère Ubu, Épures d'Achras, Péages d'Empoche-les-Bains),
`api/srs/review/submit`, `recordSeriesReviews`.
Le paquet d'un chapitre n'ajoute **rien** au Programme.

La page `decks/programme` range les cartes en 4 sections calculées à la lecture
(`templateToBadge`) et affiche sous chaque carte la **notion** de l'arbre où se range son point
(niveau de l'élève d'abord, `keepLinksOfGrade` ; points lisibles seuls, le plus petit code s'il y en a
plusieurs) ; « À remédier » et « À renforcer » lancent une séance filtrée
(`?states=relearning`, `?states=learning,review`) :

| Badge                | Règle (par carte)                                |
| -------------------- | ------------------------------------------------ |
| `a_remedier`         | échue, état `relearning` (un échec)              |
| `a_renforcer`        | échue, état `learning` ou `review`               |
| `en_apprentissage`   | état `new`, ou `learning`/`relearning` non échue |
| `acquise_en_memoire` | état `review` non échue                          |

Sur un point du programme (`computePointBadges`), le badge est le **pire** de ses modèles
(`worstBadge`, ordre ci-dessus), `non_commencee` s'il n'en a aucune mémoire. Pour l'élève
connecté (tuile « Ma progression », page d'une notion, Chatterie, Descente), le calcul se fait en
base en **une demande** : `my_point_badges(p_point_ids)`, `security invoker`, ne lit que les cartes
de `auth.uid()` (chantier `badges-legers`, 2026-12-18 : les paquets de 100 faisaient tomber la base
quand une classe revenait à l'accueil). Cette copie SQL de la règle est prouvée identique à
`templateToBadge` + `worstBadge` par `tests/integration/badges-en-une-demande.test.ts` : changer
la règle, c'est changer les deux. La vue du prof lit les badges d'un élève par
`computeStudentPointBadges` (ancien calcul, sous la RLS du prof), sur les modèles **publiés**
seulement : l'élève ne lit que leurs liens, et le prof doit voir le même badge que lui (lot
`rls-lecture`, 2026-12-19). Il s'affiche **à
côté** du verdict d'acquisition du référentiel (`student_point_state`) : les deux peuvent
diverger sans se contredire (acquis, mais en train d'être oublié). Lecture en échec : par défaut
`non_commencee` partout (la page reste affichée) ; `onError: 'throw'` lève à la place (la Chatterie,
où une panne effacerait les siestes en silence).

### Paquets personnels, sections

Sections manuelles dans `srs_deck_sections` (nom 1-50 caractères, unique par paquet) ;
`srs_cards.section_id` NULL = « non rangée ». Pas de section sur un paquet assigné ni sur le
Programme (RLS). Supprimer une section libère ses cartes (`ON DELETE SET NULL`).

### Paquets assignés

`api/srs/decks/[id]/assign` crée une copie par élève (`planDeckCopies`, `source_deck_id` posé),
recopie les sections (`display_order` renuméroté : c'est la clé qui retrouve la copie d'une
section, `srs_cards` n'ayant pas de clé étrangère `(section_id, deck_id)`), les cartes, puis
`srs_deck_assignments` (seule trace de l'assignation, obligatoire) et enfin la mémoire.
Un chapitre peut désigner un paquet SOURCE (`chapter_decks`, modes algorithme / toutes les
cartes) ; chaque élève y résout sa copie par `source_deck_id`.

### Paquet d'un chapitre (questions de cours)

Calculé à chaque appel (`loadChapterDeck`), pas de copie par élève (Q112) : chapitres visibles
de l'élève → séries publiées → leurs modèles, s'ils sont publiés (composition relue par
`readStoredSeriesMany`, ADR 0035), puis les modèles « m'entraîner » et « me tester » des objectifs
publiés (2026-12-27). Un chapitre sans série mais avec de tels objectifs a son entrée. Séance = toutes les questions dues + au plus 10 jamais vues (Q166).
Toutes les lectures passent par le client de l'élève, sous RLS, et reposent aussi les filtres
dans la requête.

### Séances

`ReviewSession.svelte` lit `dueUrl(source, asChoice)`, présente chaque carte (instance neuve pour un
modèle), envoie la note par `submitRequest` (`answeredAsChoice` quand la carte a été posée en QCM,
`isAnsweredAsChoice`). Le mode se lit dans l'adresse de la séance :
`?mode=saisie` donne la saisie, `?mode=qcm` le QCM, toute autre valeur les flash-cards (`reviewModeOf`,
`studySessionHref`, `chapterRevisionHref` dans `src/lib/navigation/return-links.ts`). En QCM, les
deux adresses des cartes dues reçoivent `mode=qcm` (Zod : `qcm` seul, sinon 400) et tirent par
`generateSRSInstance(template, { asChoice: true })` (`src/lib/srs/generator.ts` : variation où
`mayBeChoice` — jamais une case choix écrite par l'auteur, énoncé partagé compris —, graine par `seedForVariation`, puis `asChoiceInstance`, cinq tirages au plus avant de
garder la question en saisie). Les deux `submit` lisent `answeredAsChoice` (booléen, défaut faux ;
ignoré pour une carte personnelle) : `helpedGrade(grade, withHelp || answeredAsChoice)`. Côté paquet, `srs_review_sessions` cumule par jour
cartes revues, bonnes réponses (note ≥ 3) et temps ; une panne de ces statistiques n'annule pas
la révision. Écriture au client service (`recordReviewSessionCard`,
`src/lib/server/srs/review-session-stats.ts`), `userId` de la session, après vérification du paquet
par la RLS de l'élève ; 0 ligne écrite est journalisé. La lecture de la séance du jour reste au client
de l'élève.

**Forfait du Palotin** (décision de David, 2026-10-18 : l'effort, pas la réussite) :
`rewardFinishedReviewSession` (`src/lib/server/srs/review-session-reward.ts`), appelé après chaque
carte notée. Le Palotin reçoit `XP_SOURCES.review_session` (20, sous le plafond du jour), au plus une
fois par jour, si (a) l'élève a révisé au moins 10 cartes aujourd'hui, tous paquets confondus, ou (b)
le paquet n'a plus aucune carte due (`get_due_cards_for_deck`, échéance respectée) et il a révisé au
moins 3 cartes aujourd'hui (`REVIEW_REWARD_CARDS_ANY_DECK`, `REVIEW_REWARD_CARDS_EMPTIED_DECK`). Le
compte du jour = cartes distinctes dont `srs_card_stats.last_review` tombe aujourd'hui (table écrite
par le serveur seul, Q171 ; elle inclut aussi les réponses de Contrôle blanc, de Course et de flash, qui passent par
FSRS). Une révision forcée d'un paquet sans carte due rapporte donc le forfait dès la 3e carte.

**Gidouilles de la séance** (décision de David, 2026-10-24) : la même séance terminée rapporte **+2
gidouilles** (`REVIEW_DAY_GIDOUILLES`, `creditStudentGidouilles`), **avec ou sans Palotin**, plafond
d'XP atteint ou non ; élèves seulement (la route ne demande la récompense que pour le rôle
`student`).

« Une fois par jour » : `srs_review_sessions.completed_at` marque la séance récompensée. Une séance
déjà marquée aujourd'hui → rien, sans autre lecture. Réclamation conditionnelle (`completed_at is
null`, vérifiée par `.select()`), puis l'XP (s'il y a un Palotin sous le plafond) et les gidouilles ;
au plafond, le Palotin rendu a une XP nulle et `daily_cap_reached`, pour que la fin de séance dise
« Sa panse est pleine » comme après un test (V269, 2026-12-19) ; relâchée seulement si **rien**
n'a été donné (une panse pleine n'est pas un don) (relâcher après les gidouilles les ferait verser deux
fois : un forfait d'XP en échec est alors perdu pour la journée, journalisé). Réclamation et relâche
au client service, filtrées sur le `userId` de la session. Deux paquets réclamés au même instant :
chacun voit l'autre, rien ce jour-là (côté sûr). `api/srs/review/submit` rend le gain sous
`buddy_xp`, même forme que `api/tests/save`, et les gidouilles sous `review_gidouilles` (affichées
en fin de séance par `ReviewSession`) ; toute panne rend `null` / 0 sans toucher la révision.
RLS (migration `20261017090100_palotin_constance_et_ecritures_serveur.sql`) : l'élève n'a plus de
policy INSERT ni UPDATE sur `srs_review_sessions` (seule reste « Users can view their own review
sessions ») ; il ne peut donc plus remettre `completed_at` à vide pour toucher deux fois le forfait.
Une écriture faite à son client rend 42501 (INSERT) ou 0 ligne sans erreur (UPDATE). Preuve :
`tests/integration/palotin-ecritures-eleve.test.ts`. Le paquet de chapitre
(`api/srs/chapters/[id]/submit`) ne donne pas de forfait.

En fin de séance, une fois la dernière carte enregistrée, `ReviewSession` demande les nouveautés de
la Chatterie (`fetchMathouNews`) et les affiche sous le gain du Palotin (`MathouNewsCard`) : voir
[mathoux.md](mathoux.md#annonce-des-nouveautés-en-fin-de-séance-v12).

Pendant la séance, le Palotin peut réagir une fois (5 réussites d'affilée, note ≥ 3 ; 3 erreurs sur
une même notion) : la carte suivante attend son départ. Pour cela, les deux `due` joignent à chaque
carte de modèle la notion du modèle (`notionId`, `classification_node_id`), lue par
`toSessionPayload` (absente ou mal formée : `null`). Voir
[buddy-palotins.md § Réactions en séance](buddy-palotins.md#reactions-en-seance-2026-11-11).

Au téléphone, l'écusson du Palotin est à côté de « Quitter » (`PalotinSeanceBadge`, écart E122 :
[buddy-palotins.md § Maison et passages](buddy-palotins.md#maison-et-passages-2026-11-11)).
Le bouton « Un souci ? » l'y rejoint (`ReportProblemButton`, `place="page"`, écart E123, décidé par
David le 2026-12-22 ; sur ordinateur aussi depuis le 2026-12-23) : en bas à droite, il couvrait « Voir la correction ». Garde :
`e2e/verifs/signaler-revision-ecran.spec.ts`.

« Quitter », en tête de séance (`BackLink kind="quit"`, [composants-ui.md § BackLink](../pratiques/composants-ui.md#backlink--bouton-retour-obligatoire)), ramène là
où elle a commencé : la page du paquet, ou le Programme si elle en part (`?depuis=programme`, posé par
`studySessionHref` et relu par `studySessionReturnHref`, `src/lib/navigation/return-links.ts`). Une
révision de chapitre quitte vers le chapitre du cours. Le bouton de fin de séance de `ReviewSession`
(`onBack`) mène à la liste des paquets (séance d'un paquet) ou au chapitre.

## Anti-triche

**Éteint en production** (`app_config.anti_fraud_enabled = 'false'`), et **ne fonctionnerait
pas rallumé tel quel** : `listScanPairs` (`runner.ts`) interroge encore
`question_template_points.skill_id` et `skills(family)`, supprimés par la fusion du
référentiel (`20260829100000`). La correction à faire est décrite en tête de `runner.ts`
(sélectionner `point_id`, retirer le filtre `family`, regrouper par élève × point).

Ce qu'il détecte (passif : un drapeau pour le prof, aucun effet côté élève) :

| Signal            | Déclenche si                                    | Gravité | Score | Échantillon min.  |
| ----------------- | ----------------------------------------------- | ------- | ----- | ----------------- |
| `high_easy_ratio` | > 90 % de Easy (muet : plus de bouton Easy)     | 2       | 0,5   | 20 révisions      |
| `no_again`        | ≥ 30 révisions consécutives sans Again          | 3       | 0,7   | 30                |
| `fast_timeSpent`  | médiane du temps < 2 s                          | 3       | 0,7   | 10 avec temps     |
| `burst`           | > 15 révisions en 60 s                          | 4       | 0,85  | 16                |
| `srs_vs_quiz_gap` | réussite SRS − réussite interactive > 50 points | 5       | 0,9   | 10 de chaque côté |

`composeSignals` : ≥ 2 signaux, moyenne des scores pondérée (1, 2, 2, 3, 3) ; drapeau
`composite` (gravité 5) si > 0,7. Le runner lit les révisions dans `review_history` sur 7 jours,
saute un drapeau identique non résolu de moins de 7 jours, écrit dans `srs_anti_fraud_flags`
(par élève × `capacity_point_id`, pas par classe : le résoudre le masque partout). Pas de
« dé-résolution », pas de message à l'élève (décision : un faux positif accuse un enfant de
10-12 ans ; le bon canal est la discussion en classe).

## Invariants

1. **Mémoire écrite par le serveur seul** (Q171, `20261003233000_srs_memoire_serveur`) : INSERT /
   UPDATE / DELETE de `srs_card_stats` révoqués aux comptes connectés. Écrivains :
   `upsertCardStats` (client service) et `api/srs/decks/[id]/assign`. Le `userId` vient
   **toujours** de la session, jamais du corps de la requête.
   Lecture : l'élève lit sa mémoire ; le professeur lit celle de **tous ses élèves**
   (`is_my_student(user_id)`, `20261021173000_srs_card_stats_lecture_prof`), pas seulement les
   cartes des paquets qu'il leur a assignés.
2. **Paquets Programme et assignés créés par le serveur seul** (`20261004213000_carnets_srs_acces`) :
   aucun compte connecté ne pose `is_assigned`, `is_auto_managed` ni `source_deck_id`.
   Les cartes du Programme aussi (`20261003100000_srs_cards_insert_policy_service_role`).
   La carte est posée par `srs_ensure_programme_card` (`20261213110924_srs_carte_programme_sans_doublon`),
   réservée à `service_role` : `on conflict do nothing` sur l'index partiel `uq_srs_cards_deck_template`,
   que l'upsert de l'API ne sait pas viser (42P10). Une réponse sur un modèle déjà vu ne coûte plus une
   insertion en échec.
3. **FSRS avant la trace** sur `api/skill-attempts` : si la mémoire échoue → 500, pas de
   `skill_attempts` (fail-loud). Sur les révisions, l'ordre est le même, mais une trace ratée
   n'annule pas la révision (et la carte n'entre alors pas au Programme).
4. **Chaque réponse replanifie la question**, auto-évaluation comprise ; les traces gardent tout
   ([ADR 0060](../adr/0060-reponses-comptees-partout-acquis-sur-deux-jours.md)).
5. **Une seule règle d'entrée au Programme** : `entersProgrammeDeck`, jamais recopiée.
6. **RLS silencieuse** : toute écriture vérifie ses lignes (`.select()`, `verifyWrite`,
   `inserted.length === 1`) — cf. [rls-echecs-silencieux](../pratiques/rls-echecs-silencieux.md).
7. **`get_deck_stats` exige un paquet lisible** par l'appelant (le sien, ou une copie qu'il a
   assignée), sinon 42501 (`20261004230000_srs_stats_echanges_delai`).
8. Une copie assignée se retrouve par `source_deck_id`, **jamais par le nom**.

## Comment étendre

- **Nouveau chemin qui fait réviser** : passer par `applyFsrsReview`, puis une trace ; pour le Programme, `entersProgrammeDeck` +
  `ensureProgrammeDeckCard`. Ne jamais écrire `srs_card_stats` à la main.
- **Nouvelle source de séance** : un cas de `ReviewSource` dans `review-source.ts` (URL des dues,
  corps de réponse, schéma de la réponse) ; `ReviewSession.svelte` ne change pas.
- **Nouveau badge** : `CurriculumPointBadge`, `BADGE_PRIORITY`, `BADGE_LABEL`, `BADGE_VISUAL`,
  `templateToBadge` (`curriculum-point-badge.ts`), puis `CurriculumPointFsrsBadge.svelte` et `ProgrammeBadge`
  (`decks/programme/+page.server.ts`).
- **Nouvelle route** : Zod dans `validation/srs.ts`, vérification de propriété explicite (la RLS
  rend 0 ligne, pas une erreur), 403 explicite sur paquet assigné / Programme.
- **Toucher à la RLS des `srs_*`** : question d'accès d'abord, tests d'intégration rouges sans la
  migration (CLAUDE.md, §Migrations).

## Tests

| Où                                                                                                                                                         | Quoi                                                                                                                                                                                                                                                                                                                       |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/srs/__tests__/` (`fsrs`, `config`, `generator`, `review-source`)                                                                                  | algorithme FSRS-6, constantes, instances, traduction des réponses de séance                                                                                                                                                                                                                                                |
| `src/lib/server/srs/__tests__/`                                                                                                                            | `curriculum-point-badge`, `chapter-deck`, `deck-copy`, `fsrs-actions`, `programme-deck`, `programme-deck-rule`                                                                                                                                                                                                             |
| `src/lib/server/anti-fraud/__tests__/` (`detectors`, `runner`)                                                                                             | seuils des 5 signaux, composite, runner (base simulée)                                                                                                                                                                                                                                                                     |
| `src/lib/server/validation/__tests__/` (`srs`, `srs-chantier`, `anti-fraud`)                                                                               | schémas Zod                                                                                                                                                                                                                                                                                                                |
| `src/lib/components/srs/__tests__/`, `src/lib/components/teacher/anti-fraud/__tests__/`                                                                    | `ReviewSession`, `CurriculumPointFsrsBadge`, liste / filtres / détail des drapeaux                                                                                                                                                                                                                                         |
| `src/routes/api/srs/__tests__/api-routes.test.ts`, `…/review/submit/__tests__/questions-de-cours.test.ts`                                                  | routes SRS ; question de cours hors Programme                                                                                                                                                                                                                                                                              |
| `src/routes/api/skill-attempts/__tests__/`, `src/lib/questions/__tests__/series-trace.test.ts`, `src/lib/server/__tests__/evaluation-attempts-srs.test.ts` | FSRS depuis les réponses, séries et évaluations                                                                                                                                                                                                                                                                            |
| `src/routes/(protected)/dashboard/revisions/decks/programme/__tests__/`                                                                                    | sections du Programme                                                                                                                                                                                                                                                                                                      |
| `tests/integration/` (Supabase local, `pnpm test:integration`)                                                                                             | `skill-attempts-endpoint`, `srs-memoire-serveur`, `srs-paquets-crees-par-le-serveur`, `paquet-programme-rempli-par-le-serveur`, `paquet-revision-chapitre`, `chapter-decks`, `copie-sections-deck-assigne`, `revision-forcee-deck`, `srs-stats-echanges-delai`, `carnets-srs-acces`, `archived-member-exercise-srs-access` |

## Tables

`srs_decks`, `srs_cards`, `srs_card_stats`, `srs_deck_sections`, `srs_deck_assignments`,
`srs_review_sessions`, `chapter_decks`, `srs_anti_fraud_flags`, `app_config` ; vue
`deck_stats_view` ; RPC `get_due_cards_for_deck(p_user_id, p_deck_id, p_all)` et
`get_deck_stats`. Côté référentiel : `skill_attempts`, `question_template_points`,
`curriculum_points`, `student_point_state` (+ `student_point_state_v`).
Colonnes et policies : [base-de-donnees-tables.md](base-de-donnees-tables.md) et
[base-de-donnees.md](base-de-donnees.md#srs--fsrs--spaced-repetition-system-refonte-2026-06-10).

## Décisions

- [ADR 0001](../adr/0001-correction-cote-client.md) — correction côté navigateur : le verdict
  envoyé à `api/skill-attempts` n'est pas revérifié ;
  [ADR 0014](../adr/0014-acquisition-sur-verdict-client-a-reetudier.md) le remet en question.
- [ADR 0008](../adr/0008-referentiel-famille-a-abandonne.md) — plus de « capacités » famille A :
  le Programme et les badges s'accrochent aux points du programme.
- [ADR 0009](../adr/0009-carte-de-cours-type-explicite.md) — carte de cours (auto-évaluée).
- [ADR 0015](../adr/0015-evaluation-notee-correction-serveur.md) — évaluation notée corrigée
  par le serveur, qui alimente FSRS par `recordSeriesReviews`.
- [ADR 0060](../adr/0060-reponses-comptees-partout-acquis-sur-deux-jours.md) — chaque réponse compte ; un acquis se prouve sur deux jours.
- Décisions sans ADR, citées dans le code : Q112 (paquet de chapitre calculé), Q113 (règle
  d'entrée au Programme), Q165 (mémoire unique), Q166 (10 nouvelles par séance), Q171 (mémoire
  écrite par le serveur). Historique : `docs/archive/wip/srs-fsrs-spec-tdd.md`,
  `docs/archive/wip/srs-anti-fraud-spec-tdd.md` (rédigées pour la famille A : le pourquoi, pas
  le code actuel).

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### À savoir (voulu)

- **Paquets de chapitre et révision forcée : en sommeil, pas morts** (décision de David,
  2026-10-12). Construits exprès le 2026-09-14 : `chapter_decks` rattache un paquet SOURCE à un
  chapitre (modes `algorithme` / `force`, publié comme le reste du contenu), et `all=true` sur
  `api/srs/review/due` rend toutes les cartes d'un paquet, échéance ignorée (« la veille d'un
  contrôle »). Serveur, policies et tests d'intégration sont en place ; manquent les écrans
  (rattacher un paquet côté prof, bouton « Tout réviser » côté élève). À construire le jour où un
  contrôle se prépare avec un paquet de chapitre ; ne pas les supprimer comme code mort.
