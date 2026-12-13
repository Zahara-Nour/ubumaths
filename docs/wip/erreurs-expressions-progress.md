# Chantier `erreurs-expressions` — reconnaître par mathAST l'erreur d'une réponse en expression

## Reprendre ici

_Mis à jour le 2026-12-13, après #3983._

- **État** : PR 1 (#3947), lot 1 (#3954), familles 1 à 5 (#3965), « facteur simple et phrases » (#3976) et familles 6 et 7 (#3983 : `exponent`, `inverted-quotient`) mergés : les 7 familles validées sont dans `src/lib/mathAST/expression-error-kind.ts`, branchées par `src/lib/questions/error-kinds.ts`. **Rien n'est en prod** (mise en prod à la demande de David) · **Prochaine action** : demander à David la suite : mise en prod, puis clôture du chantier (versement, journal archivé) ou nouvelles familles tirées des traces quand il y en aura assez (`lire-erreurs-des-traces.ts`) · **En attente de David** : (1) mise en prod ; (2) marquer dans la sortie du script du lot 1 si la copie de contrôle comptait : il faudrait lire l'identifiant de l'élève (meilleure copie par élève), ce que le script s'interdit ; non fait, à décider · **Pièges en cours** : les familles se lisent sur la relation attendu ↔ réponse, sans lire la consigne ; deux familles possibles → rien, sauf exposant + quotient renversé → quotient renversé ; une erreur prévue ou une remarque de forme prime ; la phrase de l'élève ne nomme ni ce qui manque ni où ; « nombre en facteur » = entier ou inverse seulement ; une puissance ou un quotient sans lettre est un nombre (ni exposant ni quotient renversé) ; quotient dans un exposant hors famille ; rendu à l'écran des phrases des familles 6 et 7 pas revu (même affichage que les familles 1 à 5) ; limites connues : `|x − 20|` → `x − 20` passe pour l'opposé, `16cm^2` sans `\unit` pris pour des lettres, signe dans un exposant de base entière silencieux, `5x` pour `2x² + 3x` dit « exposant », exposant de la réponse au-delà de ±9 muet · **Worktree / branche** : aucun (retirés au merge de #3983)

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

## 4. Relevé des erreurs prévues (2026-12-13)

Outil : `pnpm tsx scripts/erreurs-expressions/releve-erreurs-prevues.ts --out <fichier.json>` (lecture
seule, base de prod). Il tire une instance par variation et écrit l'attendu **résolu** et chaque erreur
prévue résolue : la plupart des modèles écrivent `{{r}}` comme attendu, une regex sur le gabarit ne
voit donc pas les expressions (c'est ce qui donnait « ~171 » à l'ouverture).

- 3517 modèles lus ; **597** portent des erreurs prévues (1952 cases).
- Environ **300 modèles publiés** attendent une expression dans une case (322 avec la détection
  « une lettre dans l'attendu », qui compte à tort une vingtaine de modèles à unité).
- Parmi eux, **102 modèles** portent des erreurs prévues sur une vraie expression : 256 cases,
  **705 erreurs prévues**. Écartés : 19 modèles à unité (`16 cm²`), 8 à ensemble, vecteur ou
  inégalité (`ℝ \ {3 ; 5}`). 8 modèles attendent une équation (`y = −2x + 6`).
- Les deux tiers des modèles en expression n'ont **aucune** erreur prévue : c'est là qu'un moteur
  apporte quelque chose sans travail d'auteur.

Par nom d'erreur (comptage grossier, par mots du nom donné par l'auteur ; une erreur = une ligne) :

| Mot du nom                                                              | Erreurs | Modèles |
| ----------------------------------------------------------------------- | ------- | ------- |
| « oublié » (terme, facteur, constante)                                  | 145     | 54      |
| « signe », « opposé »                                                   | 105     | 43      |
| « facteur », « coefficient », « divisé », « multiplié »                 | 63      | 29      |
| « exposant », « carré », « puissance »                                  | 62      | 26      |
| « inversé », « renversé », « échangé »                                  | 51      | 19      |
| autre (propre au modèle : « u′/v′ », « Formule de u₁ », « Périmètre »…) | 279     | 84      |

24 erreurs prévues tombent sur la bonne réponse du tirage lu (ignorées par construction).

## 5. Familles proposées (relation entre l'attendu et la réponse, sans lire la consigne)

Même principe que les nombres (`guessErrorKind`) : on compare la réponse fausse à l'attendu du tirage.
Le moteur ne sait pas que la consigne était « développer » ou « dériver » ; il voit seulement ce qui
sépare les deux écritures. Exemples pris dans le relevé.

1. **Un terme oublié** : attendu `64 + 48x + 9x²`, réponse `64 + 9x²` (double produit) ; attendu
   `6x + 22`, réponse `6x` (partie fixe) ; attendu `7x + 4`, réponse `7x` (f(0)).
2. **Signe d'un seul terme** : attendu `64 + 48x + 9x²`, réponse `64 − 48x + 9x²` ; attendu
   `−2(x − 5)² + 18`, réponse `−2(x − 5)² − 18`.
3. **Tout de signe opposé** : attendu `−48x²`, réponse `48x²` ; dérivée d'un quotient avec `uv′ − u′v`.
4. **Signe dans une parenthèse** : attendu `3(x − 4)²`, réponse `3(x + 4)²` (signe de la racine, de α).
5. **Nombre en facteur oublié ou en trop** : attendu `3(x + 4)(x − 1)`, réponse `(x + 4)(x − 1)` ;
   attendu `−10e^{5x}`, réponse `−2e^{5x}` (réponse = attendu × un nombre).
6. **Un exposant différent** : attendu `−4x⁵`, réponse `−4x⁶` (exposant pas baissé) ; dénominateur
   `(x + 4)²` écrit `x + 4`.
7. **Quotient renversé** : attendu `fb/(b − f)`, réponse `(b − f)/(fb)`.
   **Famille écartée par David le 2026-12-13 : « deux nombres échangés »** (`22x + 6` pour `6x + 22`).
   6 modèles sur 102, toujours une formule `ax + b` tirée d'un énoncé ou d'un graphique : erreur de
   lecture, que l'erreur prévue de l'auteur dit mieux (« forfait et prix au km échangés ») ; ailleurs la
   ressemblance serait un hasard. Elle reste une erreur prévue.

Ce que ces familles ne voient pas : les erreurs propres à une règle (`u′/v′`, `x × x = 2x`, « formule
de u₁ », exposants multipliés au lieu d'additionnés). Elles restent des **erreurs prévues** écrites par
l'auteur, qui priment de toute façon.

Comportements communs proposés (reprise des décisions du § 2) :

- **Nominal** : case fausse, réponse lisible, une seule famille reconnue → phrase sous la case de
  l'élève, compte par famille côté prof.
- **Limite** : deux familles possibles → rien (attendu `x + 2`, réponse `x − 2` : signe d'un terme
  ou signe dans une parenthèse, c'est la même chose ici, donc une seule phrase ; attendu `2x`, réponse
  `−2x` : « tout de signe opposé » seul, jamais « signe d'un terme » en plus) ; une erreur prévue ou
  une remarque de forme, d'unité, d'arrondi prime ; réponse de bonne valeur mais de mauvaise forme →
  ce n'est pas une erreur, rien.
- **Erreur** : réponse illisible, trop longue (plus de 300 caractères), case exclue (`rulesSuffice`,
  `orderIndependent`, hors écriture mathématique) → rien, sans bruit.
- Hors v1 : équations (`y = …`), ensembles, vecteurs, inégalités, réponses à unité (déjà couvertes
  par les nombres).

## 6. Phase 0 : réponses de David (2026-12-13, « je valide tes propositions »)

1. **Quelles familles d'abord** : les familles 1 à 5 dans une première PR (terme oublié, signe d'un
   seul terme, tout de signe opposé, signe dans une parenthèse, nombre en facteur oublié ou en trop) ;
   6 (un exposant différent) et 7 (quotient renversé) dans une seconde.
2. **Phrase de l'élève** : elle ne nomme pas ce qui manque. Pour `64 + 9x²` au lieu de
   `64 + 48x + 9x²` : « Il te manque un terme. Vérifie ton calcul. »
3. **Où** : toute case qui attend une expression (environ 300 modèles publiés), sans réglage par
   modèle ; exclusions du § 5 (équations, ensembles, vecteurs, inégalités, cases exclues de `type-erreur`).
4. **Lot 1, outil de lecture des traces** : un script seul pour commencer, contrôles
   (`test_answers`) compris, groupé par modèle ; la page `/dev` plus tard, quand il y aura assez de
   traces (12 cases fausses le 2026-12-13).

## Historique

- **2026-12-13** — #3983 mergée (familles 6 et 7).
- **2026-12-13** — David valide (« je valide ») : (1) noms et phrases des familles 6 et 7 : « Exposant » /
  « Un exposant n'est pas le bon. Vérifie ton calcul. », « Quotient renversé » / « Un quotient est à
  l'envers. Vérifie ton calcul. » ; (2) `x²` pour `1/x²` : exposant et quotient renversé collent tous les
  deux → « quotient renversé », seule exception à « deux familles → rien » ; (3) lot 1 : le script lit
  toute réponse tapée, copie refaite ou non comptée comprise (question close). La précision « la copie
  comptait ou non » dans la sortie n'est pas faite : elle demande l'identifiant de l'élève.
- **2026-12-13** — Familles 6 et 7 (`exponent`, `inverted-quotient`), 105 tests sur le moteur et son
  branchement. Exposant : un seul exposant entier écrit dans l'attendu remplacé par un entier de [−9 ; 9]
  (1 = exposant oublié) ; quotient renversé : un seul quotient de l'attendu retourné. Mesure sur le
  corpus (825 erreurs prévues en expression) : 26 exposant, 13 quotient renversé, les cinq premières
  familles inchangées (52, 38, 29, 27, 20). Faux positif corrigé : `x²` pour `x^{1/2}` (quotient dans un
  exposant, hors famille). Revue Opus : les deux familles faisaient taire « nombre en facteur » sur
  `2x` pour `½x` et `16x` pour `2³x` → une puissance ou un quotient sans lettre n'est plus touché (choix
  qui ne change rien à l'existant ; `4/3 x` pour `3/4 x` reste muet, comme avant). À connaître : `x²` pour
  `1/x²` → rien (deux familles) ; `5x` pour `2x² + 3x` → exposant ; `ln x` pour `ln(x²)` → rien (était
  nombre en facteur) ; 32 ms au pire sur un attendu de 294 caractères à 48 puissances (4 ms avant).
- **2026-12-13** — #3976 mergée (facteur simple, phrases de signe et de facteur).
- **2026-12-13** — #3965 mergée (moteur, familles 1 à 5). Revue Opus du diff « facteur simple » : rien de
  bloquant ; borne technique ajoutée (rapport au-delà de 10⁶ → pas un facteur simple). À connaître : signe
  changé dans un exposant reconnu en base e, silencieux en base entière (`2^{x−1}` pour `2^{x+1}` :
  rapport 1/4, facteur simple, deux familles → rien).
- **2026-12-13** — David valide trois recommandations (« je valide ») : (1) « nombre en facteur » seulement
  pour un entier ou son inverse, signe libre, sans plafond (`5x` pour `6x` ne dit plus rien) ; (2) signe
  changé dans un exposant reconnu (`3e^{2x−1}` pour `3e^{2x+1}` → signe dans une parenthèse, n'est plus
  ambigu) ; (3) phrases : « Un signe n'est pas le bon. Vérifie ton calcul. » pour les deux signes
  partiels, « Il manque un nombre en facteur, ou il y en a un en trop. Vérifie ton calcul. », l'opposé
  garde la phrase des nombres. Mesure refaite sur le corpus : nombre en facteur 59 → 52, le reste inchangé.
- **2026-12-13** — Mesure sur le corpus des erreurs prévues de prod (825 erreurs en expression, lecture
  seule) : 173 reconnues (59 nombre en facteur, 38 terme oublié, 29 réponse opposée, 27 signe d'un
  terme, 20 signe dans une parenthèse), 2 ms au plus par réponse. Faux positif trouvé et corrigé :
  `x − 4` pour `|x − 4|` passait pour la réponse opposée (points d'évaluation trop serrés, élargis).
  Revue `code-reviewer` Opus : `30°` lu comme `30 × °` → « nombre en facteur » sur tout angle faux,
  corrigé (un nom de variable qui n'est pas une lettre → rien) ; facteur vérifié nul là où l'attendu
  s'annule ; reste connu : `|x − 20|` → `x − 20` au-delà des points (rare), attendu à unité écrite
  sans `\unit` (`16cm^2`) indiscernable de lettres.
- **2026-12-13** — Moteur des familles 1 à 5 (`guessExpressionErrorKind`, 39 tests) et branchement
  (`error-kinds.ts`, 9 tests de plus). Méthode : évaluation numérique en 10 points fixes, candidats
  fabriqués depuis l'arbre de l'attendu, toutes les familles vraies collectées (une seule → elle, sinon
  rien). `opposite` porte le même nom que `sign` côté prof (« Erreur de signe ») : les comptes s'ajoutent.
  Tranché par le moteur, à connaître : `2x+3x` → `2x` rien (terme oublié et facteur 2/5) ; `fb/(f−b)` pour
  `fb/(b−f)` = réponse opposée ; signe changé dans un exposant = rien (question à David) ; `e^{−x}` →
  `e^{x}` non reconnu (pas une somme) ; indices `u_n` et `f(x)` non calculés → rien.
- **2026-12-13** — #3954 mergée (lot 1).
- **2026-12-13** — Lot 1 codé : `erreurs-des-traces.ts` (calcul pur, 19 tests) et
  `lire-erreurs-des-traces.ts`. Passé sur la prod en lecture seule : 12 traces de série ratées → 12 cases
  fausses dans 6 modèles, 2 en expression, aucune avec un type déjà reconnu ; les 46 réponses fausses de
  `test_answers` sont d'anciennes séries libres (statut vide, énoncé stocké sans ses cases) : toutes
  illisibles. Aucune copie de contrôle noté en prod pour l'instant : ce chemin n'est couvert que par les
  tests. Revues `code-reviewer` et `security-auditor` sans bloquant ; retenu : refus d'un `--out` dans le
  dépôt, dates comparées en instants, lecture paginée jusqu'au compte exact.
- **2026-12-13** — #3947 mergée. David valide les quatre propositions de phase 0 (§ 6).
- **2026-12-13** — Demande de David, à côté de la phase 0 : (1) `/series-chapitre` dit en toutes lettres de
  mettre des erreurs prévues sur les modèles neufs et de compléter les modèles publiés repris ; (2)
  `checkTemplate` avertit d'une case qui pourrait porter une erreur prévue et n'en a aucune (une ligne par
  modèle, verdict inchangé). Constat : 597 modèles sur 3517 en portent. Livré avec le script du relevé.
- **2026-12-13** — David écarte la famille « deux nombres échangés » : 7 familles. Les 4 questions du § 6 restent sans réponse.
- **2026-12-13** — Worktree créé ; relevé des erreurs prévues (§ 4), familles (§ 5), questions (§ 6).
- **2026-12-13** — Lot 1 ajouté : outil de lecture des erreurs dans les traces (idée de David, « oui »).
- **2026-12-13** — Ouverture : état des lieux depuis `type-erreur` et `idees-format` (session d'analyse,
  aucun code).
