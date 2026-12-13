# Chantier `erreurs-expressions` — reconnaître par mathAST l'erreur d'une réponse en expression

## Reprendre ici

_Mis à jour le 2026-12-13, ouverture (état des lieux, aucun code)._

- **État** : chantier ouvert, **phase 0 pas commencée** · **Prochaine action** : créer le worktree `../ubumaths-wt-erreurs-expressions` (branche `feat/erreurs-expressions`), puis la phase 0 du § 3 (lot 1 : l'outil de lecture des traces ; puis le relevé des erreurs prévues) · **En attente de David** : rien avant la phase 0 · **Pièges en cours** : les traces d'élèves sont trop minces (§ 3.1) : partir des **erreurs prévues** déjà écrites dans les modèles, pas d'une liste d'erreurs imaginées ; ne pas refaire ce qui existe (§ 1) ; règle de `type-erreur` : on ne devine jamais entre deux · **Worktree / branche** : aucun pour l'instant

## Origine

Suite notée « plus tard, si utile » à la clôture de `type-erreur` (2026-11-15) et dans
`erreurs-frequentes` § Suites : types d'erreur sur les **expressions** par mathAST — `(a+b)² → a²+b²`,
développement faux, dérivée fausse. Ouvert par David le 2026-12-13.

## 1. Ce qui existe (vérifié le 2026-12-13)

- **Types devinés sur les nombres** (`type-erreur`, #2682, #2686, #2695) : `guessErrorKind`
  (`src/lib/mathAST/error-kind.ts`) compare la réponse fausse à l'attendu du même tirage : signe,
  puissance de 10, inverse, double, moitié, carré oublié / en trop. Réponse = écriture finale de nombre
  seulement. Branché par `src/lib/questions/error-kinds.ts` : compte par type côté prof
  (`answerErrorKinds`, `QuestionErrorsPanel`), phrase sous la case fausse côté élève
  (`blankErrorGuess`, `errorGuessSentence`). Calculé à la lecture, jamais stocké ; la note ne change pas.
- **Erreurs prévues par l'auteur** (`idees-format`, idée 3 : `expectedErrors`, `expected-errors.ts`) :
  l'ancien « réponses pièges » de `type-erreur` est **fait**. Elles priment sur le type deviné et comptent
  sous leur nom côté prof.
- Durable : `docs/systeme/questions.md` (résultat attendu, type d'erreur, erreurs prévues) et
  `docs/systeme/evaluations.md` (types d'erreur).

## 2. Décisions déjà prises (`type-erreur`, 2026-11-15) — valent a priori ici

- Ambiguïté (deux erreurs possibles) → **rien** ; on ne devine jamais entre deux.
- Phrase côté élève : la relation + une invitation à vérifier ; une remarque existante (forme, unité,
  arrondi, erreur prévue) prime.
- Calculé à la lecture, sans migration ; la note ne change jamais.
- Exclusions : `rulesSuffice`, `orderIndependent`, cases hors écriture mathématique.

## 3. Phase 0 (à faire)

1. **Relevé des erreurs prévues** (MCP Supabase en lecture seule) : les traces d'élèves sont trop
   minces pour servir de source (mesuré le 2026-12-13 : `skill_attempts.answer_parts`, gardées depuis
   le 2026-12-02, 89 cases dont 12 fausses et **1** avec une lettre ; `test_answers`, 101 réponses
   dont 46 fausses et **0** en expression). La source est le corpus des **erreurs prévues**
   (`expectedErrors` dans `question_templates.variations`) : **592 modèles** en portent, dont
   **~171** semblent porter sur une expression (regex grossière, à affiner). Pour chacune : la
   consigne (développer, factoriser, réduire, dériver, résoudre), l'attendu, l'erreur écrite, la
   relation entre les deux. Compter ce qui se répète d'un modèle à l'autre : une relation qui revient
   dans beaucoup de modèles est une famille que le moteur peut reconnaître **sans que l'auteur
   l'écrive**. Les traces d'élèves serviront plus tard à vérifier, quand il y en aura.
2. Classer les erreurs trouvées en familles qu'un moteur peut reconnaître sans deviner (ex. carré d'une
   somme sans double produit, signe perdu en distribuant un −, `(uv)′ = u′v′`, terme oublié),
   et noter celles qui restent ambiguës.
3. Comportements en français (nominal / limite / erreur) avec un exemple d'élève par famille, puis
   questions à David en mots simples : quelles familles en v1, quelles consignes, phrase côté élève.
4. Rien n'est codé avant la réponse de David.

### Lot 1 proposé : un outil qui lit les erreurs des élèves dans les traces (accord de principe de David, 2026-12-13)

Idée de David : un « journal des erreurs des élèves », alimenté en continu. Constat : la collecte
existe déjà (ADR 0038 : trace par question, réponse case par case `answer_parts`, verdict
`part_verdicts`, graine ; Saisie, Contrôle blanc, Course aux nombres, révision ; contrôles dans
`test_answers`). Ce qui manque, c'est de la **lire**. Le lot 1 ne collecte rien de plus.

- **Quoi** : un outil réservé à l'admin (script `pnpm …`, puis peut-être une page sous `/dev`) qui
  parcourt les traces, garde les cases **fausses**, rejoue l'énoncé depuis la graine
  (`generateInstance`) pour retrouver l'attendu du tirage, et liste par modèle et par consigne :
  attendu, réponse fausse, niveau, mois, et le type déjà deviné (`guessErrorKind`, erreur prévue).
  Sans nom ni identifiant d'élève dans la sortie. Sert au chantier pour vérifier les familles
  d'erreurs, en plus du corpus des erreurs prévues ; grandit tout seul avec l'usage.
- **Accès** : personne ne lit rien de plus qu'aujourd'hui (l'admin lit déjà les traces) ; aucune
  migration. Question d'accès à reposer à David si l'outil devient une page.
- **À trancher en phase 0** : script seul ou page `/dev` ; contrôles (`test_answers`) compris ou non ;
  regroupement (par modèle, par consigne, par niveau).
- **Plus tard, seulement si David le veut** : garder une copie **sans élève** des erreurs au-delà de
  la purge de fin d'année (ADR 0038). Nouvelle collecte de données de mineurs : question d'accès
  avant tout SQL (qui lit, combien de temps, case où un prénom serait tapé).

Agents : Haiku pour le relevé ; `mathast-expert` pour le moteur ; `pedagogy-expert` pour les phrases ;
revue `code-reviewer` en `model: opus` (correction des réponses).

## Historique

- **2026-12-13** — Lot 1 ajouté : outil de lecture des erreurs dans les traces (idée de David, « oui »).
- **2026-12-13** — Ouverture : état des lieux depuis `type-erreur` et `idees-format` (session d'analyse,
  aucun code).
