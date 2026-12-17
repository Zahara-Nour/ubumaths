# Révision en QCM — journal

## Reprendre ici

- **État** : phase 0 validée (2026-12-17). Code écrit et commité sur la branche (tirage QCM serveur,
  `?mode=qcm`, `answeredAsChoice`, bouton « Lancer en QCM »), tests verts, check 0 erreur. Pas de PR.
- **Bloquant** : le CHECK `chk_trace_answered_as_choice_place` (migration 20261121234509) refuse
  `answered_as_choice = true` hors `source = 'auto'` + lieux typing/mock_test/number_race/evaluation :
  une trace de révision (`student_self`, `review`) en QCM serait REFUSÉE (trace perdue, carte non
  ajoutée au Programme). Les tests unitaires (faux Supabase) ne le voient pas.
- **En attente de David** : Q6 (§ Phase 0) : élargir le CHECK à la révision (migration), ou ne pas
  écrire « répondu en QCM » dans la trace de révision.
- **Prochaine action** : selon Q6 ; puis doc (`srs.md`, `questions.md`), revue `code-reviewer` +
  `security-auditor`, vérification à l'écran, PR.
- **Worktree** : `../ubumaths-wt-revision-qcm`, branche `feat/revision-qcm`.

## Origine

Demande de David (2026-12-17) après le chantier `revision-saisie` (#4196, mergé le 2026-12-16), qui
a ajouté « Lancer en flash-cards » / « Lancer en mode saisie » aux révisions. L'ancien futur
chantier s'intitulait « Révision espacée en saisie (ou en QCM) » : reste le QCM.
Journal du chantier précédent : [revision-saisie](../archive/wip/revision-saisie-progress.md).

## Ce qui est déjà décidé (pour les séries, idée 4 d'`idees-format`)

Journal : [idees-format § Idée 4](../archive/wip/idees-format/idees-format-progress.md).

- Une case à **erreurs prévues** peut se répondre en QCM : la bonne réponse et jusqu'à 3 erreurs
  prévues, mélangées, sans doublon de valeur ; cliquer une erreur prévue affiche son message.
- QCM seulement pour une question à **une seule case** `math` ; **une** erreur prévue utilisable
  sur le tirage suffit (2 choix), aucune → la question reste en saisie ; l'auteur peut interdire
  (« Jamais en QCM », `neverChoice`). (Le journal disait « 2 au moins » : faux, cf. `asChoiceInstance`.)
- Réussite en QCM = **demi-réussite** pour la mémoire de révision (`answered_as_choice`).
- Code et doc : `mayBeChoice(variation)`, `docs/systeme/questions.md` (vers les lignes 2498-2560),
  `docs/systeme/srs.md` (« Une réponse en QCM… est une demi-réussite », note ⁴).

## Ce que fait la révision aujourd'hui

- `ReviewLaunchButtons.svelte` (deux liens), `?mode=saisie` lu par `reviewModeOf`
  (`src/lib/navigation/return-links.ts`), `ReviewSession.svelte` (`answerMode` `flash` / `typing`).
- La note part de `/api/srs/review/submit` (ou du chapitre), avec `withHelp` pour la
  demi-réussite ; rien encore pour « répondu en QCM ».

## Relevé (2026-12-17)

**Code.** Tout l'outil existe : `asChoiceInstance(instance, seed)` change une question tirée en QCM
(ou rend `null` : elle reste en saisie) ; `answerGrade(success, halfSuccess)` donne « Difficile » à
une réussite en QCM. En révision, `/api/srs/review/due` tire **une variation au hasard** à chaque
carte (`generateSRSInstance`) ; le `submit` (révision et chapitre) ne connaît que `withHelp` ; la
trace `skill_attempts` a déjà la colonne `answered_as_choice` (séries), jamais écrite en révision.

**Prod (MCP lecture, 2026-12-17).**

|                                                                  | Nombre                                    |
| ---------------------------------------------------------------- | ----------------------------------------- |
| Modèles publiés                                                  | 4 334 (13 193 variations)                 |
| Variations à une case avec erreur prévue, sans veto              | 2 749 (≈ 21 %)                            |
| Modèles publiés dont au moins une variation peut se poser en QCM | ≈ 1 020                                   |
| Modèles présents dans des paquets de révision                    | 63 (126 cartes, aucune carte personnelle) |
| … dont aucune variation en QCM possible                          | 40                                        |
| … dont certaines variations seulement                            | 12                                        |
| … dont toutes les variations                                     | 11                                        |

Conséquence : dans une séance « en QCM » aujourd'hui, **environ deux cartes sur trois ne
pourraient pas** se poser en QCM. Ce qu'elles deviennent est la vraie question (Q2).

## Phase 0 — questions à David (2026-12-17)

- **Q1 — Comment l'élève lance un QCM.** (a) un troisième bouton « Lancer en QCM » à côté de
  « flash-cards » et « saisie » ; (b) pas de bouton : en mode saisie, une question qui s'y prête
  arrive d'office en QCM. Exemple : « Calcule 3 × (−4) » avec l'erreur prévue « 12 ».
  Recommandation : (a).
- **Q2 — Carte qui ne peut pas être en QCM dans une séance en QCM** (2 sur 3 aujourd'hui).
  (a) en saisie ; (b) en flash-card. Exemple : « Développe (x+2)² » sans erreur prévue.
  Recommandation : (a), comme les séries.
- **Q3 — Modèle dont certaines variations seulement peuvent être en QCM.** (a) en séance QCM, on tire
  de préférence une de ces variations ; (b) tirage au hasard, comme aujourd'hui, QCM seulement si
  la variation tirée le permet. Recommandation : (a).
- **Q4 — La note.** Juste en QCM → « Difficile » (demi-réussite, revient plus tôt), faux → « Pas
  réussi », comme en série ; la trace dit « répondu en QCM ». Coup de pouce gardé (même règle).
  Recommandation : oui.
- **Q5 — Mauvais choix coché.** Le message de l'erreur prévue s'affiche sous la carte retournée,
  comme en série. Recommandation : oui.

**Décision de David (2026-12-17)** : les cinq recommandations, (a) partout et oui à Q4, Q5.

- **Q6 (posée le 2026-12-17, après le code)** : le CHECK de la trace interdit « répondu en QCM » en
  révision (la migration de l'idée 4 l'avait exclue : « révision auto-évaluée »). (a) migration qui
  l'autorise aussi pour `student_self` + `review` (aucune policy touchée) ; (b) la note devient
  « Difficile » mais la trace ne dit pas « QCM ». Recommandation : (a).

### Comportements (validés)

- **Nominal** : « Lancer en QCM » → chaque carte qui le peut montre 2 à 4 choix ; un clic,
  « Valider » corrige et retourne la carte, « Suivante » envoie la note (Q4).
- **Limite** : carte de cours ou carte personnelle → flash-card, comme en saisie ; carte sans
  QCM possible → Q2 ; tirage où toutes les erreurs prévues valent la bonne réponse → Q2.
- **Erreur** : envoi de la note en échec → message, la carte reste (comme aujourd'hui) ; le
  serveur refuse un « répondu en QCM » qui n'est pas un booléen (400).

## Plan (une PR ; « sans migration » remis en cause par Q6)

1. `generateSRSInstance(template, { asChoice })` (`src/lib/srs/generator.ts`) : en QCM, tire une
   variation où `mayBeChoice` (graine par `seedForVariation`), puis `asChoiceInstance` ; aucune ou
   tirage impossible → la question en saisie.
2. `/api/srs/review/due` et `/api/srs/chapters/[id]/due` : `?mode=qcm` (Zod).
3. Les deux `submit` : `answeredAsChoice` (booléen, optionnel) → réussite ramenée à « Difficile »,
   trace `answered_as_choice` (`recordSrsReviewAttempt`).
4. `ReviewAnswerMode` `'choice'` (`?mode=qcm`), `ReviewLaunchButtons` « Lancer en QCM » aux trois
   endroits, `ReviewSession` : en QCM, la carte se répond comme en saisie.
