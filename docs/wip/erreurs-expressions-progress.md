# Chantier `erreurs-expressions` — reconnaître par mathAST l'erreur d'une réponse en expression

## Reprendre ici

_Mis à jour le 2026-12-13, ouverture (état des lieux, aucun code)._

- **État** : chantier ouvert, **phase 0 pas commencée** · **Prochaine action** : créer le worktree `../ubumaths-wt-erreurs-expressions` (branche `feat/erreurs-expressions`), puis le relevé du § 3 · **En attente de David** : rien avant la phase 0 · **Pièges en cours** : partir des **réponses fausses réelles** des élèves, pas d'une liste d'erreurs imaginées ; ne pas refaire ce qui existe (§ 1) ; règle de `type-erreur` : on ne devine jamais entre deux · **Worktree / branche** : aucun pour l'instant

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

1. **Relevé des cas réels** (MCP Supabase en lecture seule ; ni nom ni identifiant d'élève dans le
   journal) : réponses fausses **en expression** gardées dans `test_answers` et
   `skill_attempts.answer_parts` (énoncé rejoué par `generateInstance` + `seed`), par modèle et par
   consigne (développer, factoriser, réduire, dériver, résoudre). Compter ce qui se répète.
2. Classer les erreurs trouvées en familles qu'un moteur peut reconnaître sans deviner (ex. carré d'une
   somme sans double produit, signe perdu en distribuant un −, `(uv)′ = u′v′`, terme oublié),
   et noter celles qui restent ambiguës.
3. Comportements en français (nominal / limite / erreur) avec un exemple d'élève par famille, puis
   questions à David en mots simples : quelles familles en v1, quelles consignes, phrase côté élève.
4. Rien n'est codé avant la réponse de David.

Agents : Haiku pour le relevé ; `mathast-expert` pour le moteur ; `pedagogy-expert` pour les phrases ;
revue `code-reviewer` en `model: opus` (correction des réponses).

## Historique

- **2026-12-13** — Ouverture : état des lieux depuis `type-erreur` et `idees-format` (session d'analyse,
  aucun code).
