---
title: Le registre des commandes, référence commune (pnpm math, Atelier, calculatrice) — journal
date: 2026-11-01
status: ADR 0048 et 0049 acceptées ; étape A close (A1 à A6), étape B mergée (#3587, #3589) ; étape C découpée en neuf PR, C1 (#3600) et C2 (#3604), C3 (#3607 : valeurs et fonctions sur une ligne de calcul) et C4 (#3610 : valeurs et fonctions dans les commandes) mergées, C5 (#3613 : suites lues d'après le contexte de calcul) mergées ; C6a (#3619 : « sur » et morceaux), C6b (#3622 : réciproque) C7a (#3627 : listes) et C7b (#3629 : la figure) mergées ; C8a (#3633 : statistiques) et C8b (#3634 : lois) mergées ; phase 0 de C10 validée (ADR 0049 complétée) ; C10a (#3635 : V189, V190) mergée ; C10c (#3657) mergée ; C8c (#3662) mergée ; C9a (#3670) et C9b (#3674) mergées ; étape C recomptée et close ; étape D : D1 mergée (#3678), prochaine D2 ; étape D : D1 (#3678) et D2 mergées ; CHANTIER CLOS le 2026-12-05
---

## Reprendre ici

_Mis à jour le 2026-12-05, PR D2 : CHANTIER CLOS (journal archivé avec cette PR)._

- **État** : étapes A, B, C, D mergées ; D2 = commandes de `pnpm math` par la conduite, écran
  seul refusé, `.aide` de l'Atelier, phrases sans lieu, écriture des grandeurs et des points.
- **Suite** : futur chantier « retirer l'arrondi du registre » (Q5), noté dans la mémoire
  (archives, § Futurs chantiers) ; V216 au registre des écarts.
- **En attente de David** : rien. Pas de `deploy:prod` demandé.
- **Worktree / branche** : `ubumaths-wt-registre-reference-d2` (retiré par `pr:merger`).

- **Bloc précédent (D2 codée, revue faite)** : six corrections de revue et quatre questions.

- **Bloc précédent (après #3678)** : D1 mergée ; prochaine : D2.

- **Bloc précédent (après #3674)** : C9b mergée ; prochaine : recompter l'étape C.

- **Bloc précédent (après #3670)** : C9a mergée ; prochaine : C9b.

- **Bloc précédent (C9a codée)** : revue corrigée, pas encore poussée.

- **Bloc précédent (phase 0 de C9 écrite)** : en attente des réponses de David.

- **Bloc précédent (après #3662)** : C8c mergée ; prochaine : phase 0 de C9.

- **Bloc précédent (C8c codée et revue)** : PR ouverte, session « calc » prévenue.

- **Bloc précédent (après #3657)** : C10c mergée ; prochaine : phase 0 de C8c.

- **Bloc précédent (après C10c codée)** : C10c revue et corrigée, PR ouverte.

- **Bloc précédent (après #3653)** : C10b-4 mergée (`.asymptotes` au registre, vue Graphe) ;
  C10b close.

- **Bloc précédent (après #3651)** : V207 mergée (`.tangente` en un point exact, intégrale
  numérique en Gauss-Kronrod).

- **Bloc précédent (après #3643)** :

_Mis à jour le 2026-12-04, après #3643 (C10b-2)._

- **C10b-2 (#3643) mergée** : extremums de `.variations` en `points`, réponse approchée, repli,
  bornes fermées, refus `dense`, ordonnées réduites (sections « PR C10b-2 — fait » et « — revue »).
  Pas en prod. **Dit à David** au merge : « Changé sans demande », l'écart à Q-C10b2-3, les « Vus,
  non touchés » de la revue. **« calc » prévenue** (journal de la calculatrice, § « Message de
  `registre-reference` : C10b-2 mergée »).
- **Tranché le 2026-12-04 (« je te suis ») — NE PAS reposer** : `∛(1/2) ≡ 1/∛2` faux est
  ANTÉRIEUR à C10b-2 (sonde avant / après : aucune paire passée de vrai à faux, sept rendues
  justes) → écart **V199** ; inscrits aussi **V200** (`x³ − 3x dans [-2 ; 3]`, f(−2) pas dit
  minimum global) et **V201** (`x^x`, f'(x) = 0 non résolue). À faire AU DÉBUT de C10b-3 : le
  bouton « Variations » d'une carte par le registre (il passe encore par `variationsRendering` :
  tableau faux pour sin(x²)) et un code d'erreur au lieu du texte `Cannot compute derivative`
  pour reconnaître le repli.
- **Prochaine action** : **C10b-3** (ces deux retouches, puis tangente, intégrale ; phase 0
  courte), nouveau worktree `ubumaths-wt-registre-reference-c10b-3`. Puis C10b-4 (asymptotes),
  C10c, C8c, C9. V188 : K11b.
- **En attente de David** : rien.
- **Worktree / branche** : aucun.

- **Bloc précédent (C10b-2, questions tranchées)** : trois (a) — NE PAS reposer.

- **Ancien bloc (après #3640)** :

_Mis à jour le 2026-12-04, après #3640 (C10b-1)._

- **C10b-1 (#3640) mergée** (zéros, antécédents, intersections au registre ; méthode approchée de
  `.résoudre … dans` ; champ `points` ; vue Graphe au registre ; section « PR C10b-1 — fait »).
  Pas en prod. **Dit à David** : ses listes « Changé sans demande » et « Vus, non touchés ».
  **« calc » prévenue** (journal de la calculatrice, § « Message de `registre-reference` :
  C10b-1 mergée »).
- **Phase 0 de C10b validée le 2026-12-04 (« je te suis », cinq (a)) — NE PAS reposer**.
- **Prochaine action** : **C10b-2** (extremums : `.variations f dans ]a ; b[` rangé en points,
  ordonnée réduite, repli approché, DSL de géométrie), nouveau worktree
  `ubumaths-wt-registre-reference-c10b-2`. Puis C10b-3 (tangente, intégrale), C10b-4
  (asymptotes), C10c, C8c, C9. V188 : K11b.
- **Worktree / branche** : aucun.

- **Ancien bloc (après #3637)** :

_Mis à jour le 2026-12-03, après #3637 (C8a bis)._

- **C8a bis (#3637) mergée** : `.stats` range la `fraction` de chaque grandeur rationnelle
  (`83/7`) et le tableau `frequencyRows` (section « PR C8a bis — fait »). Pas en prod.
  **Dit à David** : « Changé sans demande » (`1/3 ; 1` : valeur 2/3 au lieu de
  0.6666666666665) et les trois points de la revue corrigés. **« calc » prévenue** (journal de
  la calculatrice, § « Message de `registre-reference` : C8a bis mergée »).
- **Prochaine action** : **C10b** (questions du dessin : zéros, extremums, antécédents,
  intersections, nombre dérivé, intégrale, points rangés — K8 l'attend) : DÉCOUPAGE À PROPOSER à
  David en phase 0 (sonde par `executeTyped`, jamais `pnpm math`), nouveau worktree
  `ubumaths-wt-registre-reference-c10b`. Puis C10c (grille), C8c, C9. V188 : K11b.
- **Worktree / branche** : aucun.

- **Ancien bloc (après #3635)** :

- **C10a (#3635) mergée** : V189 et V190 réglés, `S ≈ {…}`, bicarrées exactes, solutions rangées
  `quantities` de `.résoudre` (section « PR C10a » en fin de journal). Pas en prod. **Dit à David**
  les listes « Changé sans demande » et « Vus, non touchés » ; **« calc » prévenue** de la forme
  finale (elle retire « S ≈ » ou lit `quantities`).
- **Tranché le 2026-12-03 (« je te suis ») — NE PAS reposer** : **V197** inscrit (valeur interdite
  approchée à 16 chiffres) ; `√(√2)` de `x^4-sqrt(2)x^2=0` laissé ; solutions rangées avec
  `dans` et pour une inéquation : en C10b.
- **Prochaine action** : **PR C8a bis** (validée, Q-C10a-2 (a)), pour K11a de « calc » :
  `.stats` dit par grandeur si elle est exacte et sa valeur pleine (`fraction` `83/7`, ou
  équivalent) ; tableau rangé valeur / effectif / fréquence (exacte si possible) / effectif
  cumulé (`.stats 1 ; 2 ; 3 : 4 ; 5 ; 1` → 1 : 4, 40 %, 4 ; 2 : 5, 50 %, 9 ; 3 : 1, 10 %, 10).
  Nouveau worktree `ubumaths-wt-registre-reference-c8a-bis` ; phase 0 courte à faire valider.
  Puis C10b (questions du dessin, découpage à proposer), C10c (grille), C8c, C9. V188 : K11b.
- **Worktree / branche** : aucun.

- **C8b (#3634) mergée** : lois au registre, loi retenue dans la mémoire, paramètres valués
  (section « PR C8b »). Pas en prod. **Dit à David** au merge : les listes « Écarts à la phase
  0 » et « Vus, non touchés » de la section « PR C8b ». **Dit à « calc »** : champs `law`,
  `chart`, `quantities` des lois ; `calculs.ts` doit retenir `result.law` (`memory.rememberLaw`).
- **Tranché le 2026-12-03 (« je te suis ») — NE PAS reposer** : un paramètre de loi seulement
  approché (`ln(2)/5`, `sqrt(2)`) reste REFUSÉ avec la valeur approchée à taper (le « ≈ » partout
  seulement si un élève y tombe) ; écart **V191** inscrit (`P(X ⩽ 3) ; P(X ⩽ 4)` tapé seul) ;
  V187 et V191 forment le lot `lois` de `docs/wip/ecarts-lots.md`, à prendre en premier.
- **Phase 0 de C10 validée le 2026-12-03 (« je valide », (a) partout) — NE PAS reposer** :
  une seule RÉPONSE par question (pas une seule porte) ; la vue Graphe demande au registre
  (points rangés), garde tracé, fenêtre, longueur d'arc, courbure ; la grille demande la valeur
  au registre et garde ses fonctions de tableur ; C10 AVANT C8c puis C9. Écrit dans l'ADR 0049
  (§ « Complément du 2026-12-03 »). Écarts **V192** à **V196** inscrits, V190 élargi
  (x⁴ − 2x²). « calc » prévenue (journal de la calculatrice, § « Message de
  `registre-reference` : C10 »).
- **Prochaine action** : **PR C10a — V189 et V190** (avec x⁴ − 2x² et x³ − 3x + 1 = x) au
  registre. Nouveau worktree depuis `origin/main` (`ubumaths-wt-registre-reference-c10a`) :
  phase 0 courte (comportements nominal / limite / erreur de `.résoudre`, à faire valider),
  tests rouges, code, revue `code-reviewer` Opus. Puis C10b (questions du dessin, découpage à
  proposer), C10c (grille), C8c, C9.
- **C8a (#3633) mergée** : une série lit ce qui a une valeur (`.stats a ; 3`, `.stats AC ; 3`,
  `en x = a`), réponse rangée `quantities` pour `.stats` et `.ajustement` (section « PR C8a »).
  Pas en prod. Écarts inscrits le 2026-12-03 (« je te suis ») : **V185** (`C(10 ; 3)`, `3 parmi
10`), **V186** (effectif décimal, `.stats 1, 2, 3`), **V187** (`E(X)` → `EX`, `.binomiale L`),
  **V188** (réponse rangée de `.ajustement` : prévisions, variables — avec « calc », K11).
- **Prochaine action** : **PR C8b — les lois au registre** (phase 0 DÉJÀ validée, section « PR
  C8 — phase 0 » : C8-N3, C8-L3, C8-E2, Q-C8-2 (a) texte = lignes du dessin, Q-C8-3 (a) loi
  retenue à côté des objets et dans le contexte, Q-C8-1 (a) `n` et `p` valués, Q-C8-6 (a)
  réponse rangée). Nouveau worktree depuis `origin/main` (`ubumaths-wt-registre-reference-c8b`) :
  sonde du décor des lois rejouée, tests rouges, code, revue `code-reviewer` Opus. **À faire
  dans C8b (« je te suis », 2026-12-03)** : `.stats v` (v récurrence) et `.stats f ; 3` (f
  fonction) disent quoi taper (« v est une suite : écris un terme, comme v(5) ») au lieu de
  « n'a pas de valeur ». Puis **C8c** (`.tabuler`, suite comprise, et commandes de données).
  **À dire à « calc » à chaque merge** : la forme des champs rangés (fait pour C8a).
- **C7b bis (#3630) mergée** : retouches de la mesure dans une commande (valeur sans parenthèses
  inutiles, `(AB)` seule refusée ; section « PR C7b bis » en fin de journal). **Inscrits hors de
  ce chantier, dits à David** : **V183** (`A(1 ; 2)` dans le champ de maths), **V184** (un angle
  ajouté à un nombre dans une commande).
- **Phase 0 de C8 validée le 2026-12-03 (« je suis tes recos ») — NE PAS reposer** : Q-C8-1 (a)
  dans une série, tout ce qui a une valeur compte (`a`, `AC`, `1/2`, `sqrt(2)`, `2a`, `f(2)`,
  `n` et `p` de `.binomiale X n p`) ; Q-C8-2 (a) une loi répond en texte les lignes du dessin ;
  Q-C8-3 (a) la loi retenue vaut aussi dans `pnpm math` et la calculatrice, gardée à côté des
  objets, sans carte ; Q-C8-4 (a) le registre tabule une suite, l'Atelier continue de refuser ;
  Q-C8-5 (a) TROIS PR : **C8a** statistiques, **C8b** lois, **C8c** `.tabuler` et commandes de
  données ; Q-C8-6 (a) réponse rangée à côté du texte inchangé. **C8a mergée (#3633)**. Ancienne ligne :
- **Prochaine action** : **PR C8 — statistiques, lois, `.tabuler` au registre** : PHASE 0 À
  ÉCRIRE (sonde d'abord, par `runInput` / `executeTyped`, jamais `pnpm math`), puis attendre la
  validation de David. Nouveau worktree depuis `origin/main` (`ubumaths-wt-registre-reference-c8`).
  Déjà dit pour C8 : `.stats a ; 3 ; 4` et `.stats L ; a` (a une valeur), `.stats AC ; 3` (une
  mesure) y sont encore refusées ; la calculatrice a besoin des valeurs + effectifs et des deux
  variables (section « Message de la session calc »). **C7b (#3629) et C7b bis (#3630) sont mergées. C4, C5, C6a,
  C6b, C7a, C7b, C7b bis ne sont pas en prod** ; `deploy:prod` : sur demande de David.
- **État après C7b** : `object-memory/figure-line.ts` conduit la figure dans une ligne
  (`FigureDesk`) ; `calcul.ts` garde l'ordre des contrôles et l'habillage ; une mesure vaut sa
  valeur dans une commande (`measuredArgument`). **Dit à David le 2026-12-03 (au merge de #3629), pas des questions** :
  les listes « Écarts à la phase 0 » et « Vus, non touchés » de la section « PR C7b ».
- **État après C7a** : le contexte porte `lists()` (relu à chaque demande) ; le registre lit
  `.stats L`, `L ; M`, apparie `L : M` par ligne et refuse une liste citée comme un nombre
  (`mathAST/cli/core/context-lists.ts`). **Dit à David le 2026-12-03 (au merge de #3627), pas des questions** :
  les listes « Écarts à la phase 0 » et « Vus, non touchés » de la section « PR C7a ».
- **Inscrits le 2026-12-03 (demande de David), hors de ce chantier (lots d'écarts)** : **V181**
  (liste contenant `1/3` ou `1e-7` : `.stats L` échoue) ; **V182** (`.stats L + 1` : dire « Dans
  .stats, écris L seule : .stats L », phrase tranchée).
- **Phase 0 de C7 validée le 2026-12-03 (« Oui, les quatre (a) ») — NE PAS reposer** : Q-C7-1
  (a) une mesure vaut sa valeur dans une commande (`.résoudre AC x = 10` → `S = {2}`), angle
  approché refusé ; Q-C7-2 (a) une liste hors de `.stats` / `.ajustement`, ou prise dans un
  calcul (`.stats 2L`), est refusée : « L est une liste : utilise .stats L » ; Q-C7-3 (a)
  `pnpm math` inchangé jusqu'à l'étape D ; Q-C7-4 (a) DEUX PR : **C7a** la grille, **C7b** la
  figure.
- **État après C6b (#3622)** : le contexte porte `reciprocals(base, on?)` (accès servi par la
  mémoire quand une ligne cite `f⁻¹`) ; le registre écrit `f^{-1}`, remplace, refuse, étudie
  sur l'ensemble de départ, répond à `.reciprocal f` (`context-reciprocals.ts`). Transitoire :
  `calcul.ts` appelle encore `reciprocalsWrittenIn` et `citedReciprocalRefusal` à sa porte.
  À une PR suivante : deux caches de la même réciproque dans `engine.ts`.
- **Dit à David le 2026-12-03 (au merge de #3622), pas des questions** : les listes « Écarts à
  la phase 0 » et « Vus, non touchés » de la section « PR C6b ». **À dire à la session
  « calc »** : l'écriture des réponses de `.résoudre` n'a pas changé (non fait si aucune
  session « calc » n'est ouverte).
- **État** : **étape A close** (A1 à A6 mergées). A6 = #3582 : les six calculateurs voisins
  (`engine`, `construction`, `measures`, `reciprocal`, `formula`, `figure-sync`) prennent
  `ObjectMemory`, plus l'`Atelier` ; `new ObjectMemory()` vit seule, avec son propre rangement ;
  garde de fin d'étape A en place (`directStoreWrites`, `sans-atelier.test.ts`). **En prod :
  v0.127.0** (`deploy:prod` demandé par David le 2026-12-01, toute l'étape A livrée, 55 chemins
  répondent).
- **Tranché le 2026-12-01 (« je te suis sur les points ») — NE PAS reposer** : V164 puis V161 en
  lots d'écarts, hors de ce chantier (V164 en premier ; à défaut de vraie correction, un refus
  plutôt que `∅`) ; V165, V166, `avec` étendu et le retrait du remplacement de l'Atelier attendent
  l'étape C ; laissés sans cas d'élève : `.variations` en 8 s, `3^n/n` non « homogène », Q-R6, le
  « ; » serré. À faire dès qu'un serveur de dev existe (worktree de l'étape B) : revoir à l'écran
  la carte de `1/n` « à partir du rang 0 » (l'inscrire si confirmé) et rejouer dans Chrome le
  reste `\text{our}x=1` (l'oublier s'il ne se reproduit pas).
- **Prochaine action** : **PR C6b — réciproque** : nouveau worktree depuis `origin/main`
  (`ubumaths-wt-registre-reference-c6b`). La phase 0 est DÉJÀ validée (section « PR C6 — phase
  0 », lignes « réciproque » : C6-N5, C6-N6, C6-E3) : rejouer la sonde du décor réciproque, puis
  tests rouges, code, revue `code-reviewer` Opus. À sortir de `calcul.ts` : `expandReciprocals`
  (et `prepared` pour `f⁻¹`), `reciprocalRefusalIn`, `reciprocalDefinitionRefusal`,
  `withReciprocalNotation`, `reciprocalCommand`, `citedReciprocalInterval` (option `cited` de
  `withContextArgument`, transitoire). **C4, C5 et C6a ne sont pas en prod** (aucun
  `deploy:prod` demandé).
- **État après C6a (#3619)** : le contexte porte `sets` (ensemble des fonctions « sur », hérité
  compris) et `piecewise` (morceaux) ; le registre refuse l'image hors ensemble à sa porte,
  étudie sur l'ensemble (`study`), garde `.limite`, dit `.domaine f`, refuse et résout les
  morceaux (`context-sets.ts`, `context-pieces.ts`, `piecewise-solve.ts`) ; `readDefinitionLine`
  rend `line.set`. Restent à l'Atelier : les étapes par morceaux (`solvePiecewiseEquation`).
- **Dit à David le 2026-12-02 (au merge de #3619), pas des questions** : les listes « Écarts à
  la phase 0 » et « Vus, non touchés » de la section « PR C6a ». **Dit à la session « calc »** :
  la résolution d'une fonction par morceaux s'écrit `S = {2}` en texte.
- **Tranché le 2026-12-02 (« je te suis », après #3619) — NE PAS reposer** : inscrits hors de
  ce chantier, **V179** (image hors ensemble non refusée avec parenthèses ou champ de maths)
  et **V180** (`.domaine k`, k citant des morceaux) ; **à faire dans C6b** : le bouton
  « Résoudre » d'une carte par morceaux écrit `S = {2}` en texte, comme la commande ; laissés :
  suites de Q-C6-2 (`.domaine f'`, `.domaine f(x^2)`), « si » refusé dans une fonction seulement,
  ordre des refus (`f(3) + L`, `y = 2 sur …`), nom anglais d'une commande au registre seul
  (jusqu'à l'étape D) ; **`deploy:prod` : attendre C6b**, sauf demande de David.
- **Phase 0 de C6 validée le 2026-12-02 (« je valide ») — NE PAS reposer** : Q-C6-1 (a)
  `.évaluer g en x=3` répond 9 ; Q-C6-2 (a) `.domaine f(x+1)` tient compte de l'ensemble choisi ;
  Q-C6-3 (a) `si` refusé d'une phrase (« Écris « pour » ») ; Q-C6-4 (a) DEUX PR : **C6a** « sur »
  et morceaux, puis **C6b** réciproque. **En attente de David** : rien.
- **Dit à David le 2026-12-02 (après #3613), pas des questions** : les listes « Écarts à la
  phase 0 » et « Vus, non touchés » de la section « PR C5 — suites ». **Dit à la session
  « calc » le même jour** (message entre sessions) : une ligne `u(n+1) = …` est rendue par la
  porte du registre comme une définition, `u(0) = 3` comme `firstTerm` ; l'écriture des réponses
  de `.résoudre` n'a pas changé.
- **Inscrits le 2026-12-02 (« je te suis »), hors de ce chantier (lots d'écarts)** : **V176**
  (suite explicite réglée au rang 3, `u(1)` répond 3) ; **V177** (`u = 3` sur une récurrence
  change sa relation sans rien dire). **À sonder à l'ouverture du worktree de C6** :
  `.résoudre u(n) > π` répond « tous les rangs » — faux si `u(n) = 2n+1` ; l'inscrire si c'est
  faux. Laissés, dits à David : le reste des deux listes de la section « PR C5 — suites ».
- **État après C5** : le contexte porte `recurrences` et `firstRanks` ; le registre itère les
  termes, refuse une récurrence dans une commande (`recurrenceRefusalIn`), lit le premier rang ;
  UNE lecture d'une récurrence (`readDefinitionLine`, `storeFirstTerm`). Reste dans `calcul.ts` :
  l'habillage de `sequenceCommand` (étapes sur ℝ), les lectures par motif de « sur » (C6).
- **Tranché le 2026-12-02 (C5) — NE PAS reposer** : premier terme d'une récurrence = TOUTE
  expression qui a une valeur (`3/2`, `sqrt(2)`, `a + 1`), une lettre sans valeur reste refusée ;
  `.évaluer u en n=3` d'une récurrence répond le terme (31), comme `u(3)`.
- **État après C4** : le registre remplace lui-même les noms dans l'argument d'une COMMANDE
  (`withContextArgument`, `mathAST/cli/core/context-arguments.ts`) ; le contexte porte `letters`
  et `refused` ; `substituteNames` et ses voisines ont quitté `calcul.ts`, `unreadyCitedIn` a
  quitté `pnpm math`. Transitoire : `argumentRead` (l'Atelier lit l'argument puis le dit au
  registre), `prepared` dans `calcul.ts` (`f⁻¹` jusqu'à C6, listes jusqu'à C7).
- **Dit à David le 2026-12-02 (après #3610), sans réponse de sa part — pas des questions** :
  les trois écarts à la phase 0 de C4 (critère exact de Q-C4-1 : `q(x)` avec la lettre seule ;
  boutons sur la formule de la mémoire ; `2f` avec f en attente relu comme une lettre dans
  `pnpm math`), le message moins précis de `.simplifier [a ; 5]`, et la liste « Vus, non
  touchés » de la section PR C4.
- **État après C3** : le registre remplace lui-même les appels d'une LIGNE DE CALCUL d'après le
  contexte (`withContextCalls`, `mathAST/cli/core/context-calls.ts`) : dérivées, objets en
  attente d'une valeur (`context.pending`), appel à lettre libre, `u_3` lu `u(3)` ;
  `parameterizedLine` retirée de `calcul.ts`. Les commandes ne passent pas par là (C4).
- **État après C2** : UNE lecture d'une ligne qui définit (`readDefinitionLine`,
  `mathAST/cli/core/definition-line.ts`) et UN rangement en deux temps (`planDefinition`,
  `storeDefinition`, `object-memory/definition.ts`) pour valeur, fonction, suite explicite ;
  `defineObject` et `define` n'existent plus. Récurrences (C5), « sur » et morceaux (C6),
  points, courbes, listes tapées, grandeurs (C7) gardent leur lecture dans `calcul.ts`.
- **Répondu par David le 2026-12-02 — NE PAS reposer** : `f(1,5) = 2,25` → « faux » inscrit,
  écart **V174** (« oui ») ; `a => 2` (refusée, plus de carte en erreur), `f’(x) = …` avec
  apostrophe courbe (refus de la dérivée) et `f(x;y) = …` (phrase des plusieurs variables) :
  « valide les réponses de maintenant ».
- **Tranché le 2026-12-02 — NE PAS reposer** : « = » définit selon la FORME du membre de gauche
  (nom seul ou `f(lettre libre)`), la redéfinition reste ; « == » demande toujours ; `f(a) = 4`
  avec a et f existants = question ; `f(x,y) = …` refusé d'une phrase.
- **À dire à David (vus en C2, non touchés)** : `f(1,5) = 2,25` répond « faux » ; `f(a) = 4 avec
a > 0` rend du charabia ; `a + 1 = 3` avec a en attente répond « faux » ; `f(x) == x^2`
  recopie l'égalité ; `a => 2` et `f’(x) = …` ont changé sans demande (en mieux). « calc » : le
  retrait de l'arrondi du registre (Q5) revient à ce chantier, plus tard.
- **État après C1** : le registre reçoit le contexte de calcul (`calculationContextOf`,
  `execute(ligne, contexte)`) et ne retient rien ; `syncEngine` retirée ; `b <- 5`, `a := 2`
  refusés d'une phrase dans l'Atelier (V166 réglé). Pas en prod (aucun `deploy:prod` demandé).
  Restent au registre jusqu'à C9 : mode exact / décimal, dernière expression, dernière grandeur,
  et le sac pour les appels sans contexte.
- **À dire à David** : une comparaison tapée seule répond `false` / `true` en anglais dans Calcul
  (`f(2)<-1` → `false`), antérieur, non touché.
- **Fait le 2026-12-02** : étape B (#3587) et ses retouches (#3589) mergées ; les deux
  vérifications à l'écran (carte de `1/n` → écart **V167** inscrit ; reste `\text{our}x=1` non
  reproduit, oublié). **Tranché par David (« je te suis pour D30 ») — NE PAS reposer** : l'écart
  D30 reste ouvert jusqu'à l'étape D, preuve changée (`pnpm math "u(n+1) = 2u(n)"` répond encore
  « pas encore »).
- **En attente de David** : rien. **Phase 0 de C3 validée le 2026-12-02 — NE PAS reposer** : Q-C3-1 (a), Q-C3-2 (a).
  Les listes « Changé sans demande » et « Vus, non touchés » de la section PR C3 lui ont été
  dites le 2026-12-02, après le merge.
- **Tranché le 2026-12-02 (« je te suis », après l'explication de l'étape C en mots simples) —
  NE PAS reposer** : neuf PR C1 à C9 dans l'ordre écrit ; `b <- 5` et `a := 2` tapés dans
  l'Atelier sont refusés d'une phrase (« écris b = 5 »), comme dans `pnpm math` ; statistiques,
  lois et `.tabuler` sont la famille C8 de l'étape C.
- **Tranché le 2026-12-02 (« je valide », sur les six questions de la phase 0 de B) — NE PAS
  reposer** : `a = 2` crée la valeur dans `pnpm math` ; genres lus à l'étape B = valeur,
  fonction, suite explicite ; mots `.objets`, `.supprimer f` (emporte ce qui en dépend et le
  dit), `.renommer f g` ; l'ancien terminal est remplacé en entier ; `.def`, `.let`, `.undef`,
  `.unset`, `.clear`, `.fns`, `.vars` refusées dans `pnpm math` ; l'outil vit dans
  `src/lib/math-terminal/`, hors de `mathAST`.
- **Tranché le 2026-12-01 (« je te suis ») — NE PAS reposer** : l'unité d'angle est dans le
  rangement prêté (écrit dans l'ADR 0048) ; le mot « pochette » entre dans `CONTEXT.md` (fait).
  Dit à David, sans objection : `calcul.ts` garde l'`Atelier` (étape C) ; trois écritures
  directes et non une ; l'`Atelier` avance encore le compteur.
- **Tranché le 2026-12-01 (« ok pour A et A ») — NE PAS reposer** : une VRAIE pochette (pas des
  champs à plat) ; les bornes du curseur DANS la pochette, la mémoire dit seulement « pilotable ».
  Section « PR A5 » en fin de journal.
- **Dit à David, sans demande de sa part** : `plottedWith` ne suit pas un renommage et ne se
  range pas ; pas de test du changement de genre `(AB)` avec une pochette réglée ;
  `capital-pairs-typst-empreinte.test.ts` dépasse ses 5 s en CI chargée (lot relancé).
- **Répondu par David le 2026-12-01 — NE PAS reposer** : attendu de la vérif « sur » mis à jour
  (« 1 oui ») ; le rangement prêté porte `listEntries` (« 3 oui », écrit dans l'ADR 0048) ;
  worktree `ubumaths-wt-registre-reference` supprimé (« 4 supprime »).
- **Tranché le 2026-12-01 (« je valide ») — NE PAS reposer** : dans l'Atelier, **« ; » sépare les
  morceaux** d'une fonction par morceaux ; la virgule reste lue hors de deux chiffres ; une virgule
  entre deux chiffres reste décimale, sans réessai, et le refus dit « ; » ; le champ de la carte
  réaffiche « ; ». « Composées » voulait dire « par morceaux ». Section « Le séparateur des
  morceaux » en fin de journal. C'est l'Atelier seul : le registre ne lit pas de morceaux.
- **Calculatrice — confirmé par David À LA SESSION « calc » (2026-12-01, second message ; pas
  entendu ici)** : section « Message de la session calc » en fin de journal. Étapes à l'Atelier
  seul ; statistiques, probabilités et `.tabuler` indispensables à la calculatrice (à descendre au
  registre — à garder en tête en découpant l'étape C) ; DEUX modèles, collège et lycée, sur un
  seul moteur avec deux préréglages (élargit « calculatrice graphique de niveau lycée ») ;
  **l'écriture des `answer` de `.résoudre` (`S = {…}`, intervalles, ∪, ∅) est un CONTRAT lu par
  la calculatrice : prévenir la session « calc » avant de la changer**.
- **Tranché le 2026-12-01 — NE PAS reposer** : ADR 0048, trois étages — le registre calcule
  sans mémoire, à partir de la ligne et d'un **contexte de calcul** ; UNE **mémoire des
  objets** (module commun, sans écran), une instance par outil ; les deux mots validés ;
  critère : « le plus propre et le plus maintenable, quelle que soit la quantité de travail ».
  ADR 0049 : six genres dans la mémoire, sans mécanique d'ajout ; le calcul = registre +
  géométrie + formules de la grille ; affichage dans une pochette que la mémoire ne lit pas.
  Découpage validé : étapes A (sortir la mémoire, identique, 6 PR), B (`pnpm math` minimal),
  C (contexte de calcul, divergences une par une, l'Atelier fait foi), D ; textes des cellules
  de la grille dans la mémoire, formats et diagrammes dans l'Atelier.
- (Déjà réglés, la ligne était en retard : la mémoire ne prévient
  plus l'outil d'un renommage ni d'une suppression, « je te suis » ; `atelier-cartes.spec.ts:66`
  périmée, corrigée par #3568 ; `atelier-fonctions-par-morceaux.spec.ts:84` verte avec le « ; ».)
  Vu, non étudié, à lui dire : dans une carte REFUSÉE à deux « pour », Ctrl+A puis Retour arrière
  laisse un reste (`\text{our}x=1`, vu sous Playwright seulement) ; le « ; » du champ est serré
  (`x<2;x^2`), lisible.
- **Vus, non touchés, à dire à David (2026-12-01)** : `.résoudre (x-50)*e^(-x) > 0` répond
  `S = ∅` (faux, déjà sur `main` : en deçà de 100, une valeur minuscule est lue « nulle ») — inscrit, V164 ; `.variations` de `1,1^n/n^100` met 8 s (étude de fonction lente, pas un
  gel) ; une suite géométrique sur n (`3^n/n`) n'est jamais reconnue « homogène » par
  `geometricDifference` (elle passe par la fonction) ; la carte de `1/n` affiche « à partir du
  rang 0 ».
- **Laissés tant qu'aucun élève n'y tombe (dits à David le 2026-12-01)** : fonction recopiée
  telle que tapée dans la note (`x*ln(x)`) ; pas de limite dite pour `3^n/n`, `arctan(n)` ;
  `sqrt(n) - n` refusée (monotone dès le rang 1) ; `(1+1/n)^n`, `n sin(1/n)` refusées ;
  `2^n/n^100` refusée (décroît puis croît).
- **Inscrits, non pris** : V161 ; V164 ; V165 ; V166. **Vus, non touchés, dits à David** : `.fns` ne liste pas les
  récurrences ; `a(n) = 3` remplace une valeur `a` sans rien dire ; `f'` seule refusée en
  anglais ; `f'(x) = 2x` → `faux` ; `a = 2` ne pose pas de valeur ; V157 ; `.réciproque f+1` ;
  aucun cache des termes exacts ; division par zéro dans une récurrence dite « trop grand pour
  être calculé » ; Atelier : premier terme en fraction refusé (règle S1).
- **Tranché le 2026-12-01 (« oui ») — NE PAS reposer** : le rangement PRÊTÉ (`ObjectStore`) est
  validé et écrit dans l'ADR 0048 (Conséquences, « Le rangement ») : seule la mémoire y écrit ;
  prêt facultatif (par défaut la mémoire a son tableau — à coder en A6 ou B, pour `pnpm math`) ;
  test de garde à écrire en fin d'étape A (plus aucune écriture directe de la liste dans
  `atelier.svelte.ts`). La calculatrice = calculatrice GRAPHIQUE de niveau lycée : elle prêtera
  un tableau suivi par son écran, comme l'Atelier.
- **Tranché — NE PAS reposer** : suite avec un trou (`1/(n-3)`) étudiée APRÈS le trou, avec
  la note (2026-12-01) ; premier rang 0 sauf terme inexistant ; inéquations écrites
  `n ≥ 50`, `1 ≤ n ≤ 3` ; limite en +∞ sous la conclusion ; « trop grand pour être calculé » ;
  seuil `2^n > 100` → `n > … ≈ 6,64` ; décimal exact pour une suite écrite en décimaux ; « ≈ »
  devant une valeur exacte par hasard laissé ; `u(0) = a` sans valeur refusé ; calculatrice de
  niveau lycée ; l'Atelier garde ses objets et ses cartes. Plus anciens : sections du journal.
- **Non tranché** : Q-R6 ; étendre `avec` à `.intégrer`, `.taylor`, `.variations`, `.domaine` ;
  retirer un jour le remplacement de l'Atelier.
- **Pièges** : lancer TOUTE la suite serveur avant de pousser sur une PR ouverte (machine chargée : des tests chronométrés tombent, les rejouer seuls) ; commitlint :
  en-tête ≤ 100, lignes du corps ≤ 100 ; docs système : garder les listes de `main` ; `pnpm
pr:merger` lancé juste après un push lit la CI de l'ancien commit ; sonder par
  `executeTyped` / `runInput`, jamais `pnpm math` ; un écart s'inscrit sur `main`, APRÈS s'être
  mis à jour ; l'Atelier du lien de test garde des objets u, v, w, t de mes essais ; un test
  vitest qui gèle ne s'interrompt pas (pas de `console.log` visible : écrire dans un fichier).
- **Worktree / branche** : aucun (worktree de sonde retiré, rien n'y était commité).

---

## Décisions de David (2026-11-01)

- **D1** Le **registre des commandes** (`src/lib/mathAST/cli/commands/`, servi par
  `WebReplEngine`) est **la référence commune** de trois outils : l'Atelier, `pnpm math`, et la
  **calculatrice** d'un futur chantier. Il rend la **réponse brute**, la même pour tous. Un outil
  habille la réponse, il ne la remplace jamais.
- **D2** La forme de la réponse = **la forme propre** du travail `tidy` / `simplify` :
  [ADR 0032](../../adr/0032-la-forme-affichee-se-choisit-par-le-but.md) (forme cible selon le but de la
  commande, puis `tidy`). Table : `docs/systeme/mathast/README.md` § Quelle fonction pour quel besoin.
- **D3** **Les étapes restent dans l'Atelier** seulement. Elles doivent aboutir à la réponse du
  registre.
- **D4** **Un corpus de réponses attendues** : des lignes, chacune avec la réponse brute écrite à
  l'avance. Il est le contrat du registre, et chaque outil (Atelier, `pnpm math`, calculatrice) est
  testé contre lui. Existants à reprendre, pas à recopier : les oracles des limites
  (`mathAST/limits/__tests__/oracle/corpus.ts`) et des primitives
  (`mathAST/integration/__tests__/oracle/primitives-corpus.ts`, avec son jugement de forme `checkForm`).

Remplace la direction du 2026-10-24 (« `pnpm math` branchée sur l'Atelier », via `runInput`) :
c'est le registre qui fait foi, pas la couche de l'Atelier.

## Pourquoi

Aujourd'hui l'Atelier appelle le registre, puis **jette sa réponse et la remplace** par un autre
calcul (exemple : `calcul.ts`, `if (name === 'diff')` → `deriveSteps`). Deux calculs de la même
chose, qui ne s'accordent pas ; `pnpm math` (`repl.ts`, sur le registre) montre l'autre réponse.

## Inventaire (2026-11-01, sonde jetable, runner de Vite)

Même ligne envoyée au registre (`WebReplEngine.execute`, nom anglais) et à l'Atelier (`runInput`).

**Même réponse** (habillage seul) : `.dériver x^2`, `ln(x²+1)`, `sin(x)²` ; `.résoudre`
d'équations (`x²−3x+1=0`, `eˣ=3`) ; `.évaluer` ; `.taylor` ; `.intégrer x^2 de 0 à 1` (`1/3`) ;
`.domaine` (`ℝ \ {0}`, `]2;+∞[`, écrit autrement) ; `.équivalent` (texte du moteur repris tel quel) ;
calculs sans lettre (`2+3*4`, `1/2+1/3`, `√8`).

**Réponses différentes** :

| Ligne                      | Registre                   | Atelier                              |
| -------------------------- | -------------------------- | ------------------------------------ |
| `.dériver x*e^x`           | `eˣ + xeˣ`                 | `(x+1)eˣ`                            |
| `.dériver (2x+1)/(x-3)`    | `(2(x−3) − (2x+1))/(x−3)²` | `−7/(x−3)²`                          |
| `.simplifier (x²−1)/(x+1)` | `x − 1` (perd x ≠ −1)      | inchangée (+ bouton « pour x ≠ −1 ») |
| `.résoudre 2x+1<7`         | `S = ]−∞ ; 3[`             | `x < 3`                              |
| `.intégrer x*e^x`          | `(x−1)eˣ`                  | `(x−1)eˣ + C`                        |

Les deux premières et `.simplifier` : le registre ne suit pas l'ADR 0032 (dérivée réduite ; pas de
simplification qui perd le domaine sans hypothèse, S3).

**Absentes du registre** (n'existent que dans l'Atelier) : `factoriser`, `développer`, `limite`,
`réciproque` ; statistiques et probabilités (`simuler`, `binomiale`, `géométrique`, `uniforme`,
`exponentielle`, `normale`, `comparer`, `croiser`, `filtrer`, `fréquence`, `échantillons`, `stats`,
`ajustement`) ; `tabuler`, `relever` (géométrie) ; la définition `f(x) = …` (le registre veut
`.def`).

**Absentes de l'Atelier** (registre seul, outils de développement ou retirées le 2026-10-13) :
`parse`, `tree`, `latex`, `custom`, `normal`, `hash`, `let`, `def`, `def'`, `inv`, `clear`,
`unset`, `undef`.

## Phase 0 — comportements visés

**Nominal**

- **R1** Pour toute commande du registre, l'Atelier affiche **la réponse du registre** (même forme),
  plus ses étapes. Le tableau « Réponses différentes » devient vide.
- **R2** `pnpm math` est un terminal sur `WebReplEngine` : mêmes entrées que le registre, mêmes
  réponses ; une seule session par console ; `pnpm math "ligne1" "ligne2"` rejoue puis rend la main.
- **R3** La forme de chaque commande suit l'ADR 0032 : `.dériver` réduite (`(x+1)eˣ`, `−7/(x−3)²`) ;
  `.simplifier` ne perd pas de domaine sans hypothèse.

**Limites**

- **R4** Quand l'Atelier n'a pas d'étapes (`sec(3x)`), il affiche la réponse du registre telle
  quelle (déjà le cas pour `.dériver`).
- **R5** Les étapes de l'Atelier qui n'aboutissent pas à la réponse du registre : on les corrige
  (pas la réponse) ; un test par commande le garde.

**Erreurs**

- **R6** Une commande refusée par le registre l'est avec le même message dans l'Atelier et le
  terminal.

## Questions — tranchées par David le 2026-11-01 (« je valide tes recos »)

Réponses retenues, en gras sous chaque question.

- **Q1 — Commandes de l'Atelier absentes du registre.** D1 veut qu'elles y descendent (sinon la
  calculatrice ne les a pas). Proposé : `factoriser`, `développer`, `limite`, `réciproque` et
  `f(x) = …` dans ce chantier ; statistiques, probabilités, `tabuler`, `relever` plus tard (elles
  lisent les listes et les figures de l'Atelier). **→ validé.**
- **Q2 — Une inéquation** : la réponse brute est-elle `S = ]−∞ ; 3[` (registre) ou `x < 3`
  (Atelier) ? **→ `S = ]−∞ ; 3[`**, comme les équations ; les étapes de l'Atelier peuvent passer
  par `x < 3` et conclure sur S.
- **Q3 — Une primitive** : `+ C` dans la réponse brute ? **→ oui**, ajouté par la commande du
  registre (le moteur calcule toujours F seul ; l'oracle des primitives ôte déjà le `+ C`).
- **Q4 — Commandes du registre seul** (`parse`, `tree`, `latex`, `custom`, `normal`, `hash`, `let`,
  `def`, `def'`, `inv`, `clear`, `unset`, `undef`). Proposé : garder les outils de développement
  pour `pnpm math` (`tree`, `hash`, `normal`, `latex`, `custom`), retirer `inv` et `def'` (réponses
  données à la main, que `.réciproque` et `.dériver` remplacent), garder les commandes de noms
  (la calculatrice en aura besoin). **→ validé.**
- **Q5 — Le nom du chantier.** `pnpm-math-atelier` ne dit plus ce qu'il fait. Proposé :
  `registre-reference` (nouveau journal, worktree et branche renommés). **→ validé, fait le
  2026-11-01.**

- **Q6 — Le corpus** (D4).
  - **Où** : un fichier de données sous `tests/fixtures/mathast/` (aucun test ne lit `docs/`), une
    entrée = `{ id, ligne, attendu, note? }`, regroupées par commande.
  - **Comparaison** : l'écriture exacte, à variations cosmétiques près (espaces, signe ×, ordre des
    termes — le `checkForm` déjà utilisé par l'oracle des primitives), plus un contrôle numérique
    quand c'est possible (une faute de frappe dans un attendu ne fabrique pas un faux « moteur
    faux »).
  - **Qui écrit les attendus** : je propose les lignes (cas réels des élèves, ~10 par commande) et
    les attendus d'après l'ADR 0032 ; **tu les valides** sur une page à cocher avant qu'ils fassent
    foi. Une ligne refusée par toi n'entre pas.
  - **Deux tests** : registre contre corpus ; Atelier contre corpus (sa réponse affichée = l'attendu).
    Les lignes qui divergent aujourd'hui sont marquées « connues fausses » (comme `known-wrong.ts`
    des limites) et se retirent de la liste au fil des PR.
  - **→ validé** (les quatre points).

## Découpage (validé avec Q1-Q6)

0. Le corpus (D4, Q6) et ses deux tests, lignes divergentes marquées « connues fausses ».
1. `.dériver` : forme réduite dans le registre, l'Atelier cesse de remplacer (pilote de la méthode).
2. `.simplifier`, `.résoudre`, `.intégrer` (même méthode).
3. Commandes de Q1 descendues dans le registre, une PR par famille.
4. `pnpm math` sur `WebReplEngine` (`repl.ts`, `cli.ts` réécrits) ; règle « ne plus sonder avec
   `pnpm math` » levée.

H. **Hypothèses `avec` / `dans` dans le registre** (ajouté le 2026-11-01, voir la section dédiée
plus bas) ; sa place par rapport à 1-3 sera fixée après l'étude.

## Étape H — hypothèses `avec` / `dans` dans le registre (décidé le 2026-11-01)

**Constat** (mesuré dans le code le 2026-11-01) : l'Atelier lit `avec CONDITION` / `dans
ENSEMBLE` sur une expression tapée et sur `.simplifier`, `.factoriser`, `.développer`
(`src/lib/atelier/hypotheses.ts`, chantier tidy-conditions, 2026-10-26) : `x/x avec x ≠ 0` → `1`,
`ln(x²) avec x > 0` → `2 ln x`, `x > 1` admis. Le registre (`WebReplEngine`, commandes de
`src/lib/mathAST/cli/commands/`) ne le lit pas : aucune trace de `avec` ni d'hypothèse. Le corpus de
la PR 0 n'a aucune ligne à hypothèse.

**Décision de David** (« ok ») : hors de la PR 0, mais dans le chantier (sinon l'Atelier redevient
plus riche que la référence). Une PR à part :

1. **Corpus d'abord** — 6 à 8 lignes validées sur la page à cocher (l'Atelier fait foi a priori) :
   simplification à condition (`x/x avec x ≠ 0`, `ln(x²) avec x > 0`), une avec `x > 1`, une avec
   `dans`, une où l'hypothèse ne suffit pas (écriture gardée + message), un refus de syntaxe.
2. **Puis le code** — la lecture des hypothèses descend dans le registre, l'Atelier l'appelle au
   lieu de la porter.

**À faire AVANT d'écrire quoi que ce soit (demande de David) : étude en profondeur de ce qu'il faut
transférer.** Pas seulement `hypotheses.ts` : suivre tout ce qui en dépend et tout ce dont il
dépend dans `calcul.ts` (découpe de la ligne, boutons « Simplifier pour … », mode « garder
l'écriture », note « on peut simplifier davantage »), `domain-guard.ts`, `simplify-steps.ts`,
`factor-steps.ts` ; dire ce qui relève de la réponse brute (registre) et ce qui relève de la
présentation (Atelier) ; où vit le module partagé (question ouverte). Rendre l'étude à David
avant le code.

## PR 0 — le corpus (2026-11-01)

- **Décision de David** (question posée en séance) : le registre déclare sa réponse brute dans un
  **champ `answer`** (LaTeX de la réponse seule) de `CommandResult` / `ReplExecutionResult`,
  rempli par `.diff`, `.simplify`, `.solve`, `.integrate` (`+ C`, Q3), `.eval`, `.taylor`,
  `.domain` (`D = …`, `domainToLatex`), `.equiv` (`\text{vrai}` / `\text{faux}`) et les calculs
  tapés seuls. Aucune réponse affichée ne change.
- **Corpus** : `tests/fixtures/mathast/registre-corpus.ts` (85 entrées `{ id, ligne, attendu,
refus?, note? }`). Juge : `src/lib/mathAST/cli/__tests__/registre-corpus/compare.ts`
  (`checkForm`, puis contrôle numérique : `forme` = même valeur ; ensembles découpés à la main,
  `checkForm` ne lit pas `S = …`). Tests : `registre.test.ts` et
  `src/lib/atelier/__tests__/registre-corpus.test.ts` ; écarts figés dans `connues-fausses.ts`
  (registre 15, Atelier 14). Preuve rouge : un attendu faussé fait échouer les deux outils.
- **Écarts trouvés en plus de l'inventaire** : `.dériver (3x-1)^2` (registre `6(3x−1)`),
  `(x²+1)e^(−x)` (registre non réduit, Atelier `−(x²−2x+1)e^{−x}`), `1/x` (registre
  `(−1)/x²`) ; `.simplifier x/x` → 1 (registre, S3) ; `.résoudre` des équations répond `x = …`
  (et `≈` pour eˣ = 3, ln x = 2) ; l'Atelier range `{1 ; −2}` ; `.équivalent` : l'Atelier affiche
  la sortie brute du moteur, et le registre dit sin² + cos² ≠ 1 (`normalFormsEquivalent`) ; le
  registre refuse la virgule décimale (`0,1+0,2`) ; messages de refus différents (R6).
- **Hors corpus pour l'instant** : `.variations` (tableau, pas une réponse en LaTeX) et les
  commandes de Q1 (elles entreront avec leur PR de descente).
- **Relecture, 1er passage (2026-11-01)** : `deriver-01…10` OK ; `deriver-10` corrigé en
  `−(x²−2x+1)e^{−x}` (règle de tidy-spec du 2026-10-20 : signe sorti d'un facteur dont le terme de
  gauche est négatif ; mon attendu la contredisait). `deriver-03`, `deriver-11` : question d'ordre
  (`(x+1)eˣ`, `ln(x)+1`), répondue par Q13 et S2 du chantier simplify-carte ; `checkForm` ignore
  l'ordre de toute façon.
- **Règle R-ordre (David, 2026-11-01)** : les solutions d'un ensemble fini se rangent dans
  l'ordre croissant de leur valeur ; une solution sans valeur (paramètre de signe inconnu) garde
  l'ordre du calcul — déjà la règle de `solve-latex.ts`, `absolute-value.ts`,
  `quadratic-renderer.ts`. Exception à corriger en PR 2 : le chemin « produit nul » de l'Atelier
  (`(x−1)(x+2)=0 → {1 ; −2}`). À verser dans la doc système avec cette PR.
- **Juge du corpus = règle E1, inchangé (David, 2026-11-01)** : `checkForm` sans remarque, comme
  `tidy-passe-le-juge.test.ts` ; une écriture que le juge reprocherait à un élève (`brackets`,
  `signs`, `reducedFractions`, `factorOne`…) sort en `forme`. Juge « strict » (égalité
  d'écriture) proposé puis écarté : une seconde définition de « bien écrit », contraire à l'ADR 0032
  § 4. `ln(|x|)` et `0.75` du registre passent le juge : acceptés ; la virgule se pose à
  l'affichage (`toFrenchDecimal`) — à retenir pour la calculatrice. Dérivées `1 + 1/x`,
  `1/x + 2x` (ordre de la règle) non ajoutées : le juge ignore l'ordre.

## Lot 2 — relevé (2026-11-01, agent Explore sur la doc, les journaux et les tests)

Décision (David, « je suis tes recos ») : PR « corpus, lot 2 » après la PR 0 et AVANT la PR 1.
Sources principales : `docs/systeme/mathast/tidy-spec.md`, `docs/adr/0032-*.md`,
`docs/systeme/atelier.md`, `docs/wip/mode-decimal-progress.md`, `docs/wip/grandes-fractions-progress.md`,
`docs/archive/wip/valeurs-remarquables-progress.md` ; tests `cli/__tests__/approximation.test.ts`,
`cli/web/__tests__/{exact-trop-long,mode-decimal,comparaisons-console,logique-console}.test.ts`,
`atelier/__tests__/degres-saisie.test.ts`, `tidy/__tests__/{tidy-decimaux,tidy}.test.ts`,
`eval/__tests__/exact-value.test.ts`. Relancer le relevé pour les `fichier:ligne` exacts.

| #   | Famille                                  | Lignes | Exemples                                                                |
| --- | ---------------------------------------- | ------ | ----------------------------------------------------------------------- |
| 1   | Décimal / fraction (S1, Q3, Q8, Q9, Q22) | ~14    | `1/3+0.5` → 5/6 · `0.5/2` → 1/4 · `0.5(x+1)` gardé · `√0.5` → √2/2      |
| 2   | Grands entiers, ×10ⁿ tapé (15 chiffres)  | ~6     | `2^40` → 1099511627776 · `3×10^20` gardé · `12×10^2` → 1200             |
| 3   | Plafond 1000, règle des 1 000 caractères | ~9     | `2^1000` calculé · `(1+1/1000)^1000` gardé · `1000!/999!` → 1000        |
| 4   | Valeurs remarquables, degrés (S4)        | ~10    | `.simplifier x cos(π/3)` → x/2 · `sin(30°)+1` → 3/2 · `cos(60)` radians |
| 5   | π, e, racines                            | ~12    | `√12+√3` → 3√3 · `2^{3/2}` → 2√2 · `1/(√3−1)` → (1+√3)/2                |
| 6   | Signes, fractions de sommes              | ~8     | `(6x−3)/(−9)` → (1−2x)/3 · `3(−x−1)` → −3(x+1)                          |
| 7   | Comparaisons, logique                    | ~12    | `1<2<3` → vrai · `1/2 != 0.5` → faux · `≈` dans une relation → refus    |
| 8   | Grandeurs                                | ~6     | `12000[m]` → 12 km · `1/3 km` garde la fraction                         |
| 9   | Scientifique, ≈                          | —      | question A                                                              |

Ordre des termes exclu (le juge le tolère). Plafond en vigueur : 1000 (la décision « d » à 10 000
a été annulée le jour même). Grille : règle distincte (10 chiffres significatifs).

**Questions ouvertes (recos : oui ×4)** — A : le registre rend `approx`, arrondi selon les règles
décidées, au point (`8.7700*10^9`), `answer` reste exact ; l'outil traduit virgule et « × ».
B : le registre rend toujours `answer` + `approx`, le mode décimal est un choix d'affichage de
l'outil (règle le point 1 de la revue). C : `2=2` → `\text{vrai}` (point 2). D : expression sans
commande → sa forme rangée ; seul `f` tapé seul n'a pas de réponse (point 3).

**Tranché (David, 2026-11-01, « ok pour les 4, decimal + decimalExact »)** — A : le registre rend
`decimal` (écriture décimale au point, arrondie selon Q3 : 4 décimales, scientifique au-delà) et
`decimalExact` (`true` si l'écriture est exacte) ; `answer` reste exact ; l'outil pose `=`/`≈`, la
virgule, le `×`. Le nom `approx` est rejeté (l'écriture peut être exacte). B : le registre rend
toujours `answer` + `decimal` + `decimalExact` ; le mode décimal est un choix d'affichage de l'outil.
C : égalité / comparaison tapée seule → `\text{vrai}` / `\text{faux}` dans `answer`. D : expression
nue → sa forme rangée (celle de l'Atelier) ; `f` seul sans réponse.

## Expressions nues : registre contre Atelier (sonde du 2026-11-01)

Sonde jetable (vitest sous `src/`, `produceRegistre` / `produceAtelier`), 25 lignes, supprimée après.

- **Pareil** : calculs sans lettre (`1/3+0.5` → 5/6, `√12+√3` → 3√3, `1/(√3−1)` → (1+√3)/2,
  `2^(3/2)` → 2√2, `calcul-01…10` du corpus) ; écritures déjà rangées (`x+1`, `3(x+1)`, `(x+1)²`,
  `x²−1`, `√(x²)`) ; `ln(eˣ)`, `sin²x+cos²x` réduits par aucun des deux.
- **Différent** : avec une lettre, le registre RECOPIE la ligne, en texte linéaire (`answer` =
  `x * x`, `2 x / 4`), l'Atelier la range : `2x+3x` → 5x · `x*x` → x² · `x+2+3` → x+5 ·
  `a+b-a` → b · `2x/4` → x/2 · `1/x+1/x` → 2/x · `(6x-3)/(-9)` → (1−2x)/3 · `3(-x-1)` →
  −3(x+1) · `e^x*e^2` → e²eˣ · `x/x` gardé par l'Atelier (S3) · `0.5x` → `0{,}5 x` (R-point).
- **Bug du registre** : `cos(pi/3)` lu `cos(p·i/3)` (i imaginaire) ; l'Atelier refuse (« Écris π
  avec \pi ou le symbole π. »). Pour le lot 2, famille 4.
- **Conséquence pour D** : ces lignes entrent au lot 2, attendu = la réponse de l'Atelier, registre
  en « connue fausse » jusqu'à la PR qui le corrige.

## Lot 2 — candidats et page à cocher (2026-11-01)

- **Page** : https://claude.ai/artifact/GZgw832zPgg2Eqqs9dpZF2 (« Corpus du registre, lot 2 », db
  `verdicts/<id>`), 108 lignes, familles 1-9, ids `decimal-`, `grands-`, `plafond-`,
  `remarquables-`, `racines-`, `signes-`, `comparer-`, `grandeurs-`, `approche-`. Source des
  données : relevé (agent Explore, tests cités `fichier:ligne`) + sonde des deux outils + `judge`
  réel ; scratchpad de la session (`build_candidates.py`, `juges-lot2.json`) — régénérable.
- **Attendus** : réponse de l'Atelier (`{,}` → point) ; écarts posés en question seulement ;
  C appliquée (`2=2`, `3! = 6`, `1/3+1/6=1/2`, `x+x=2x` → `\text{vrai}`). `decimal` tiré du bouton
  ≈ de l'Atelier, sinon du mode décimal du moteur ; absent pour les expressions à lettres, les
  comparaisons, les grandeurs (sauf `1/3[km]`, question), les angles.
- **Mesure** (juge actuel) : Atelier 96/108 juste, registre 57/108.
- **Écarts du registre trouvés** : degrés non lus (`cos(60°)` gardé ; l'Atelier traduit) ;
  `π` tapé lu comme une lettre dans `5π/6`, `π`, `π^20` (pas dans `cos(π/3)`) ; `pi` lu p·i ;
  expressions à lettres recopiées (famille 6) ; écriture gardée (> 1 000 car.) sans `answer` ;
  égalités `=` sans `answer` (« true »). Atelier : égalités `=` sans réponse lisible, `2 \approx 2`
  sans refus.
- **Juge à compléter dans la PR** : il ne lit pas `1000!`, `90{}^{\circ}`, `\mathrm{km}`
  composés/puissances, et compte `\unit{m}` contre `\mathrm{m}` comme « autre valeur ».
- **Questions sur la page (6)** : `plafond-02` 1000!/999! → 1000 ? · `plafond-04` écriture gardée
  avec `/` ou `\frac` ? · `grandeurs-01` 12000 m gardé ou → 12 km (tidy-units:24) ? ·
  `grandeurs-11` décimale d'une grandeur avec unité ? · `comparer-13` `2 \approx 2` → refus du
  registre ? · `approche-09` `decimal` en texte (`8.7700*10^9`) ou LaTeX (`8.7700 \times 10^{9}`) ?
- **Relecture en cours (2026-11-01)** : 20/108 fiches (`decimal-01…14`, `grands-01…06`), 17 OK.
  Questions de David répondues sur la page (champ `reponse`) : `decimal-07` (0,5(x+1) non
  distribué : tidy ne développe pas, comme 3(x+1)) → OK ; `decimal-10` (0,5/x : Q9 de
  simplify-carte) et `grands-06` (2,5×10⁻³ gardé : Q24 posée avec 3×10²⁰ seulement, l'exposant
  négatif n'a jamais été montré à part) → en attente.
- **Relecture, 2e passage** : 82/108. Tranché : `plafond-02` → **1000** (règle « calcul puis
  mesure » contre l'Atelier) ; `plafond-04` écriture gardée avec `/` OK ; `comparer-13` refus OK ;
  familles 4, 5, 7 entières OK. Répondu, en attente : `signes-06` (pas de réduction par 2 qui fait
  apparaître x+1 en haut et en bas) — **ma 1re raison était fausse** (« inviterait à barrer », David :
  x/x est déjà gardé) ; vraie raison : garde-fou technique de tidy (tidy-spec § réduction, 4fd94d6bd :
  réduction sur le terme accumulé, x+1 deviendrait le même facteur et s'annulerait). David veut
  peut-être `(x+1)/(2(x+1))`. **Vérifié (David : « tidy ne doit pas changer le domaine, on a ajouté
  des contraintes, vérifie »)** : `2(x+1)/(4(x+1))` → tidy `(x+1)/(2(x+1))`, avec conditions `1/2`
  (x ≠ −1) ; `(2x+2)/(4(x+1))` → inchangé dans les deux. Le garde-fou de `mergeFactors` (10-20) date
  d'avant S3/`keepDomain` (1394b7343, 10-23) ; son exception ne couvre qu'une base déjà écrite des
  deux côtés. Reste à corriger (contraire à « la réduction ne dépend pas de l'écriture »). Proposé :
  attendu `(x+1)/(2(x+1))`, les deux outils connus faux, correction de tidy en PR à part ; en attente ; `grandeurs-01` (David :
  « je ne sais pas encore ») (mon avis : garder
  12000 m, unité choisie seulement par un calcul, `.convertir` sinon ; tidy-units:24 = écart de
  tidy à signaler). Reste : `grands-09`, `grandeurs-02…11`, `approche-01…15`.

## Lot 2 — écriture, 1re partie (2026-11-02)

- **78 fiches** relues et tranchées écrites (familles 1-7 : `decimal-`, `grands-`, `plafond-`,
  `remarquables-`, `racines-`, `signes-`, `comparer-` ; sauf `decimal-10`, `grands-06`, `signes-06`
  en attente). `plafond-02` → `1000` (correction de David).
- **Juge** (`compare.ts`) : lisible = se parse (`1000!` se compare au texte) ; **grandeur / angle** :
  même unité (texte, `\unit{m}` = `\mathrm{m}`, `km^2`), puis le nombre ; une autre unité de même
  valeur est une autre réponse (`12 km` ≠ `12000 m`) ; **écriture décimale** jugée une fois la réponse
  juste, au texte près (virgule/point, `\times 10^{n}`/`*10^n`) et `=`/`≈` compris. Le registre doit
  la rendre (B : `décimal : absente` sinon) ; l'Atelier n'est jugé que s'il l'affiche (bouton ≈).
  Le format de `decimal` (question `approche-09`) ne change pas le verdict : le juge normalise.
- **Producteurs** : registre → `approximateLatex` en attendant le champ `decimal` (A) ; Atelier →
  `alternative.latex` quand il commence par `=` / `\approx` et ne porte pas de domaine.
- **Connues fausses** : registre 61 (dont 13 `décimal : absente`), Atelier 19 (`plafond-02`, égalités
  sans réponse lisible, `2 \approx 2` sans refus). Preuve rouge : `decimal-02` faussé (0.8334) →
  les deux outils échouent.

## Lot 2 — écriture, 2e partie (2026-11-02)

- David a tout relu (108/108). Tranché : `grands-06` OK (Q24 gardée, exposant négatif compris) ;
  `grandeurs-01` OK (`12000 m` gardé : l'unité ne se choisit que par un calcul ou `.convertir`) ;
  `decimal-10` corrigé en `1/(2x)` (**Q9 rouverte pour ce cas**) ; `signes-06` corrigé en
  `(x+1)(2(x+1))`, lu comme la fraction `(x+1)/(2(x+1))` (le produit n'a pas la valeur de la ligne) ;
  questions de la page : `grandeurs-11` (décimale avec unité) OK, `approche-09` OK → **`decimal` en
  LaTeX** (`8.7700 \times 10^{9}`), appliqué à toutes les écritures scientifiques.
- 30 fiches ajoutées (familles 8-9 : `grandeurs-`, `approche-`, et les 4 tranchées). Toutes les
  grandeurs passent les deux outils. Nouveaux écarts : `decimal-10`, `signes-06` (tidy, les deux
  outils) ; registre : `π`/`pi` (`approche-08/09/12`), `0.3^1000` sans `answer`, décimale absente
  de `3` et `100!`.
- **PR à part, à venir** : tidy — Q9 rouverte (portée à faire préciser), `signes-06` (garde-fou de
  `mergeFactors`, spec + `tidy-fraction-reduce.test.ts:77-84`), `tidy-units.test.ts:24` (12000 m → 12 km,
  contraire à `grandeurs-01`).

## Ordre et Q9 (David, 2026-11-02, « je valide »)

- **Q9 de simplify-carte rouverte en entier** : un décimal sous une barre se chasse aussi quand le
  dénominateur a une lettre — `0.5/x → 1/(2x)`, `1.5/x → 3/(2x)`, `0.5/(x+1) → 1/(2(x+1))`,
  `(x+0.5)/(x−1) → (2x+1)/(2(x−1))`, `x/(0.5x+1) → 2x/(x+2)`, `(0.5x+0.5)/(x+1) → (x+1)/(2(x+1))`
  (comme `signes-06`), `0.5x/x → x/(2x)` (S3 : x/x gardé). Raisons de 2026-10-23 tombées : S3 (David
  accepte `(x+1)/(2(x+1))`) et piste A (David corrige `0.5/x` en `1/(2x)`) ; une règle limitée à
  `0.5/x` dépendrait de l'écriture. Source : `docs/archive/wip/simplify-carte-progress.md` § 38.
- **Ordre** : (1) PR tidy Q9 + `signes-06` (même mécanisme ; `(0.5x+0.5)/(x+1)` a besoin des deux) ;
  (2) petite PR `tidy-units.test.ts:24` (vérifier d'abord qui utilise la conversion) ; (3) PR 1
  `.dériver`. Revue de la PR tidy : `code-reviewer` opus (change l'affichage élève).

## PR tidy Q9 + `signes-06` — phase 0 (David, 2026-11-02, « je te suis »)

- **Q9 en entier** : `0,5/x → 1/(2x)`, `1,5/x → 3/(2x)`, `0,5/(x+1) → 1/(2(x+1))`,
  `(x+0,5)/(x−1) → (2x+1)/(2(x−1))`, `x/(0,5x+1) → 2x/(x+2)`, `(0,5x+1)/(x+1) → (x+2)/(2(x+1))`,
  `(1,2x+0,6)/(x+3) → (6x+3)/(5(x+3))`, `0,5x/x → x/(2x)` (S3).
- **Q-a** (reco suivie) : quel que soit le dénominateur — `0,5√2/x → √2/(2x)`, `0,5/√x → 1/(2√x)`,
  `0,5/eˣ → 1/(2eˣ)`, `0,5/ln x → 1/(2 ln x)`.
- **`signes-06`** : une somme réduite égale à un facteur de l'autre côté y reste des deux côtés
  (comme S3), au lieu d'abandonner la réduction : `(2x+2)/(4(x+1)) → (x+1)/(2(x+1))`,
  `(4x+4)/(2(x+1)) → 2(x+1)/(x+1)`, `(2x+2)/(4(x+1)²) → 1/(2(x+1))` — chaque fois le résultat de
  l'écriture déjà réduite.
- **Limites** : L1 sans barre rien ne bouge (`0,5x`, `0,5(x+1)`, `0,5√2`, `0,4⁻¹ → 2,5`) ; L2 une
  lettre à puissance négative = dénominateur (`0,5x⁻¹ → 1/(2x)`, idempotence B1) ; L3 somme terme
  par terme (`0,5/x + 0,5 → 0,5 + 1/(2x)`) ; L4 idempotence ; L5 `tidyWithConditions` pareil pour
  les deux écritures (`1/2`, x ≠ −1).
- **Erreurs** : division par zéro, grandeurs, écriture gardée : inchangés ; `checkForm` n'utilise
  pas `tidy` (correction des élèves non touchée).

## PR tidy Q9 + `signes-06` — écriture (2026-11-02)

- **Code** (`collect.ts`) : `readsFraction` — une barre est une fraction quel que soit le
  dénominateur, un facteur resté au dénominateur aussi (`0,5x⁻¹`) ; `reduceFractionOfSums` ne garde
  plus les décimaux sous une barre à lettre ; `mergeKeepingDomain` remplace `mergeFactors` dans la
  réduction (S3 via `keepDomain`, au lieu d'abandonner) ; `meetsAcross` envoie le nombre d'une
  somme qui rejoint un facteur de l'autre côté au coefficient (`(4x+4)/(2(x+1)) → 2(x+1)/(x+1)`,
  sinon `(2x+2)/(x+1)`). `mergeFactors` reste pour `flipNumerator`.
- **Changement de plus, voulu** : Atelier, `0,5x/x` → « 1/2, pour x ≠ 0 » (avant « 0,5 » : revue du
  2026-10-26 qui découlait de l'ancienne Q9) — `domaine-garde.test.ts`.
- **Corpus** : `decimal-10`, `signes-06` justes pour l'Atelier (retirés) ; le registre reste connu
  faux sur ces deux lignes, pour la décision D (il recopie la ligne à lettres).
- **Mesures** : 41 rouges avant ; suite serveur 63 709 verts, 2 rouges (`domaine-garde`, corrigé ;
  `deploy-prod` « CI toujours en cours », rouge aussi sur main) ; banc **1 982 modèles de prod × 8
  tirages (15 856) : 0 différence** (témoin non construit) ; `check:incremental` 0 ; cliquet tenu ;
  `lint:fast` propre.
- **Revue `code-reviewer` opus, corrigé (8 rouges d'abord)** : (1) une grandeur passait en fraction
  (`0,5 m/x → (1/(2x)) m`) et (2) une division par zéro aussi (`1,5/0 → 3/(2·0)`) — contraires à
  E1 : `readsFraction` n'applique Q9 ni à un terme avec unité ni à un dénominateur nul ; (3)
  `(2x+2)/(x+1)` restait (pas de nombre commun) alors que `(4x+4)/(2(x+1)) → 2(x+1)/(x+1)` :
  réécrit aussi (`(3x+3)/(x+1)² → 3/(x+1)`). **Laissé (avant la PR, déjà ainsi)** : (4)
  `meetsAcross` ne reconnaît que l'autre côté écrit primitif — `(2x+2)/(4x+4) → (x+1)/(2x+2)`,
  `(4x+4)/(6x+6) → (2x+2)/(3x+3)`, `(2−2x)/(4(x−1))` sans `−1/2` conditionnel. Rien vu sur valeur,
  domaine, idempotence (74 entrées), narration. Après correction : banc 0 différence,
  `check:incremental` 0, cliquet tenu.

## Unité du résultat — reprise à zéro (David, 2026-11-02)

- **Constat** : deux choix d'unité. `tidy` par défaut (`'school'`, 12000 m → 12 km, contraire à
  l'ADR 0026) atteint l'Atelier par `f(4)` (f(x)=3000[m]·x → 12 km) et le registre par `.simplify`.
  `cli/quantities.ts` refait un choix par-dessus (`expressedInWritten`, écriture la plus courte) :
  `tidy` 21 600 000 J contre Atelier 6 kW·h, `tidy` 2,5 h contre Atelier 2 h 30 min.
- **Principes** (validés) : (1) indépendant de l'ordre d'écriture ; (2) indépendant du chemin, une
  seule fonction ; (3) pas de conversion non demandée → candidats = unités TAPÉES dans le calcul,
  `.convertir` sinon ; (4) lisible et exact.
- **Règle** (validée) : parmi les unités tapées, celle où la valeur s'écrit avec le MOINS DE
  CHIFFRES (zéros compris : `0,001` = 4, `5000` = 4) ; à égalité la plus petite unité ; produit /
  quotient : une unité tapée par dimension de base, ou l'unité composée tapée (`kW·h`). Sans écriture
  finie : la fraction la plus courte. Écartés : première tapée (ordre), plus petite toujours
  (`5000 m`), plus grande ≥ 1 (seuil arbitraire), toutes les unités usuelles (convertit à la place
  de l'élève).
- **Recos validées** : durées h-min-s quand ≥ 2 de h/min/s tapées et durée juste en secondes,
  DANS la règle commune ; terme à lettre inchangé (`x km + 0,5 km`) ; banc prod avant de coder ;
  retirer le second choix de `quantities.ts`. Ordre : banc → page à cocher → PR.
- **Mesures du prototype** : `12[km]+500[m]` 12,5 km ; `2000[m]+3[km]` 5 km (les deux ordres) ;
  `1[m]+1[km]` 1001 m ; `7[mm]×5[cm]` 3,5 cm² ; `2[cm]×3[mm]` 60 mm² ; `3[kW]×2[h]` 6 kW·h ;
  `2500[mL]` par `simplify` gardé (garde : le candidat développé ne gagne pas s'il écrit une unité
  absente). Tests : 31 rouges, tous des attentes de l'ancienne règle (dont `octets-calcul`
  `1[Ko]+1[o]` → 1001 o, `5[km]+3[m]` → 5003 m, `1[h]+45[min]+30[min]` → 135 min avant durées).
- **Banc** (25 modèles de `tests/fixtures/correction-cases-unite/`, 8 graines) : 5/200 changent,
  réponse attendue seule, énoncés « tu choisis l'unité » : `0bb7a4ca` 1,1 h → 66 min, `75956b22`
  3,85 h → 231 min (→ h-min avec la reco durées), `64e55fc7` 1,005 kL → 1005 L, 1,06 hg → 106 g.
  Oracle : 1 724 réponses, 0 verdict changé.
- **Banc prod** (12 modèles lus par David : 10 absents des fixtures + 2 peut-être périmés, 96
  tirages) : 0 différence. Total : 35 modèles à unités, 5 tirages changent (les 3 modèles ci-dessus).
- **Page à cocher** publiée : 5 cas réels, 24 cas types (avant : tidy / {{eval}} / Atelier
  mesurés, souvent en désaccord), 5 durées (prévues, pas codées).

## Unité du résultat — avis et PR (2026-11-03)

- **Avis** : 34/34 « ok », aucun commentaire (collection `avis`).
- **Durées** : `typesDurations` lit les unités tapées dans TOUT le calcul (`2*(1[h] 30[min])` → 3 h,
  comme l'Atelier avant) ; une partie suffit (`1[min]+3540[s]` → 1 h) ; négative : `-(2[h] 30[min])`
  sans parenthèses. `{{eval}}` : `{2[h]}{30[min]}` (format de `;hms`), négative ou `;sci` → une grandeur.
- **Mesure qui a changé le plan** : l'attendu h-min-s rendait FAUSSES toutes les réponses justes des
  4 modèles de durées (oracle : 160 verdicts ; corpus 462-468 rouge). Correctif : la correction et
  le clavier lisent l'attendu comme une durée dans sa plus petite unité. Après : 1 724/1 724 verdicts
  inchangés (sonde), oracle régénéré (1 647 saisies communes : verdict ET message identiques).
- **Portée réelle** : avec les durées, les 4 modèles de durées (0bb7a4ca, 2f3b42a3, 75956b22,
  90aaf9dd) changent l'AFFICHAGE de l'attendu à presque chaque tirage (34 attendus sur 200), pas
  seulement les 5 du banc d'avant ; verdicts inchangés.
- **Perf** : banc `tidy` (9 expressions × 3000) égal à `main` une fois la machine calmée.

## Revue de #2276 et correctifs (2026-11-03)

- **Findings** (code-reviewer Opus) : (1) une variable `{{eval}}` de durée en h-min-s cassait
  `{{eval:{{t}}*2}}` ; (2) unité imposée : l'attendu change d'unité (`1.5[km]` pour `m` imposé) →
  bonne réponse refusée ; l'oracle ne le voyait pas (0 modèle avec `required` dans les fixtures) ;
  (3) `1[h]+30[min]` sans étape ; (4) `;+ ;() ;d` perdus sur h-min-s ; (5) simplify ≠ tidy avec un
  terme à lettre (dimension invalide, laissé) ; (6) défaut `'hms'` pour tous (gardé : choix « tout
  sauf les variables »).
- **Prod (lecture seule)** : 0 modèle sur 2 013 avec `required` ; les seuls `{{eval}}` à plusieurs
  unités de durée sans `;hms` sont les attendus des 4 modèles de durées.
- **Décisions de David** : h-min-s partout sauf la valeur d'une variable ; attendu réécrit dans
  l'unité imposée au tirage ; dire le geste (`tidy-write-duration` « On décompose la durée en
  heures, minutes, secondes »).
- **Piège** : `1[h]+30[min]` en une grandeur donne `90[min]` (1,5 et 90 : 2 chiffres, la plus petite).

## Lot 2 — correction du registre (2026-11-03)

Relevé : 61 lignes du registre connues fausses (lot 2), 5 familles. Ordre (le contrat d'abord) :

1. **A/B** — `decimal` + `decimalExact` (14 lignes `décimal : absente`).
2. **D** — expression à lettres rangée comme l'Atelier (`tidy`, ordre gardé, S3) : 23 lignes.
3. **Lecture de l'entrée** — degrés, `π`, refus de `pi` (11 lignes).
4. **C** — égalité seule → `\text{vrai}`/`\text{faux}` (5 registre, 5 Atelier dont `comparer-13`).
5. **Plafond** — `1000!/999!` → 1000 (les deux outils) ; réponse de l'écriture gardée (4 lignes).

**PR 1 (A/B), mergée (#2281)** : `ReplExecutionResult.decimal` (LaTeX au point, sans signe,
`approximationLatex`) et `decimalExact`, pour un calcul tapé (dans les deux modes, nombre déjà
écrit compris) et une grandeur seule (`QuantityOutcome.decimalWriting`, `0.3333~\mathrm{km}`) ;
`answer` posée par le calcul, exacte même en mode décimal (avant : `0.3333` pour `1/3`). Pas pour
`.convert` (aucune réponse brute encore), ni l'écriture gardée (`answer` absente, PR 5). Le juge
lit `decimalExact` (le signe pour l'Atelier). Preuve rouge : 14 lignes du corpus + 6/9 tests de
`reponse-decimale.test.ts`. Suites `cli` + `atelier` : 8 038 verts. L'Atelier lit encore
`approximateLatex` (bouton ≈) : passer au champ `decimal` = travail de R1, plus tard.
Revue `code-reviewer` (Sonnet) : aucun bloquant ; corrigé — « sans signe » = sans `=`/`≈`, le
moins reste (doc + tests `-1/3`, `-3`, `2[h]-3[h]`) ; `decimal` d'une grandeur en `\unit{…}`
comme `answer` (le juge lit `\unit` = `\mathrm`).

**PR 2 (D), 2026-11-03** : une expression à lettres non liées (`createExpressionDisplayResult`)
répond par sa forme rangée, `tidiedExpression` = `tidy(…, { order: 'kept' })` sauf grandeur — la
règle de `resultToShow` de l'Atelier — dans `answer` ET `output` ; `ast` reste l'entrée (l'Atelier
la range lui-même ; ses autres lecteurs y lisent la saisie, non audités un par un). Justes : 21
lignes de D + `remarquables-06` (`2*45°` → 90°). Rendu changé, toujours faux (lecture, PR 3) :
`remarquables-08`, `racines-06`, `approche-08`. Preuve rouge : 25 tests du corpus en échec avant
la mise à jour de la liste. Test mis à jour : `reciproque-a-la-volee` `x^-1` → texte `1/x` (l'écran
affichait déjà `\dfrac{1}{x}`, seul le texte retardait). 1re retouche (dans `resultToShow` du
registre) sans effet, annulée : ce chemin ne voit que les lettres liées.

**PR 3 (lecture de l'entrée), 2026-11-03** : la lecture de l'Atelier descend dans le registre
(`mathAST/cli/core/`) : `degrees.ts` déplacé tel quel, `typed-line.ts` (`readTypedLine` :
`PI_IN_LETTERS` et `withPiCommand` venus de `names.ts`/`parse.ts`, `DEGREE_POWER` et
`ANGLE_POWER_MESSAGE` de `calcul.ts`), `angle-radians.ts` (`radiansInTrigonometry` venu de
l'Atelier, qui garde ses passages texte/LaTeX). `WebReplEngine.executeInput` lit chaque ligne
ainsi, sauf `.stats`, `.linreg`, `.convert` (le `°` de `.convert °` est l'unité cible : 3 tests de
`degres-revue` l'ont montré). Une commande de calcul reçoit `remarkableValuesInTrigonometry` :
valeur exacte seulement, sinon l'angle reste écrit — `.simplifier cos(20°)x` garde ses degrés
(`valeurs-remarquables.test.ts`, règle de l'Atelier ; une 1re version qui convertissait tout
rendait `cos(π/9)`). L'Atelier lit toujours avant d'appeler le moteur : relecture idempotente
(testé). Justes : `remarquables-01…04, 08, 12`, `racines-06`, `approche-08, 09, 12`. Preuve rouge :
6/12 tests de `lecture-saisie.test.ts` avec le moteur de `main`. Suites `mathAST` +
`geometry-core` (29 939) et composants de l'Atelier (651) vertes. Non fait : `.diff sin(x°)`
(échoue toujours, hors corpus), les commandes qui relisent `ctx.input` (`.solve`, `.eval`…) ne
reçoivent pas les radians — pas d'écart du corpus.

**Revue de la PR 3 (`code-reviewer`, Sonnet)** : un bloquant corrigé — `cos(60°)=1/2` et
`.equiv cos(60°) === 1/2` répondaient faux sans erreur (lus en degrés, jamais réduits) :
`remarkableValuesInTrigonometry` aussi dans `executeEquality` et `compareExpressions` de
`equiv.command.ts`. Corrigés aussi : un sin, cos, tan imbriqué (`sin(cos(60°))` → `sin(1/2)`, le
transformateur descend quand l'externe n'a pas de valeur), `.help pi` n'est plus refusé. Preuve
rouge : 4/16 tests. **Limite notée, non corrigée** : les commandes qui relisent `ctx.input`
(`.diff cos(60°)*x` → `cos(60[°])`, `.integrate`, `.taylor`) ne reçoivent pas la valeur
remarquable — aucune ligne du corpus ; à reprendre avec la descente des commandes (Q1).

**PR 4 (C), 2026-11-03** : une égalité ou une comparaison tranchée répond `\text{vrai}` /
`\text{faux}` dans `answer` et `latex`, avec un nœud booléen (`booleanResult` de
`web-repl-engine.ts`) — l'égalité `a = b` (`createEqualityResult`) n'en posait aucun, et le booléen
d'une chaîne (`2 = 2 = 3`, lue par `executeExpression` sans `withExpressionAnswer`) non plus. Le
texte reste `true` / `false` (une chaîne s'arrête au premier maillon qui n'est pas `true`). Une
comparaison que le calcul ne tranche pas (`2 \approx 2`, `isBooleanExpression` exporté
d'`evaluate.ts`) rend le code `RELATION_UNDECIDABLE`, ajouté aux `STUDENT_FACING_ERRORS` de
l'Atelier : refus au lieu de la ligne « Erreur de calcul : … ». Sonde avant/après : `x > 1`,
`!5 > 1`, `y < y+1` inchangés. Justes : `comparer-01, 05, 09, 12, 14` (registre),
`comparer-01, 05, 12, 13, 14` (Atelier). Preuve rouge : 10/10 tests du corpus. Suites `mathAST`

- `atelier` (32 426) et composants de l'Atelier (651) vertes. **Vu, hors périmètre** : `2 ≈ 2` avec
  le caractère `≈` (pas `\approx`) répond « Nombre « 2 » écrit après un facteur » dans les deux outils.

**Revue de la PR 4 (`code-reviewer`, Sonnet)** : aucun bloquant. Corrigé — « Garder » une
comparaison tranchée créait `a = true` (`promote` acceptait tout `ast` ; `2=2` n'en avait pas
avant, `2<3` déjà) : refusée comme une ligne sans valeur, preuve rouge 4/4 (`calcul.test.ts`).
**Limite notée, non corrigée** (antérieure, plus visible) : une variable libre entre parenthèses
est tranchée fausse — `(t>1)` → `\text{faux}`, `\lnot (t>1)` → `\text{vrai}`, `2<3<t` →
`\text{faux}` (`t>1` seul reste la relation). Aussi : `1/0=1` → « normalize: division by zero », en anglais.

**PR 5 (plafond), 2026-11-03** : deux causes. (1) `1000!/999!` : le moteur (`evaluate`) ne réduit
aucune factorielle au-delà de 2⁵³ et rendait `\dfrac{1000!}{999!}` (pas une affaire de plafond : la
mesure lisait déjà 1000). `shortFactorialValue` (`exact-size.ts`) : un résultat calculé fait de
factorielles / coefficients binomiaux, sans symbole, dont la valeur tient en 1 000 caractères, est
remplacé par sa valeur (`withFactorialsReduced` de `web-repl-engine.ts`) — l'Atelier suit, il lit
l'arbre. (2) L'écriture gardée (`exactTooLong`) n'avait pas d'`answer` : elle répond par l'arbre
affiché (`toLatex(exactShown)`, la règle de `render.ts`), dans les deux modes. Justes :
`plafond-02` (les deux outils), `plafond-04, 05, 06`, `approche-11`. Preuve rouge : 5 + 1 tests du
corpus, 10/11 de `plafond-reponse.test.ts` avec le moteur de `main`. Suites `mathAST` + `atelier` +
`geometry-core` (36 228) vertes. **Liste du lot 2 vide** côté registre ; restent les entrées du lot 1
(`.dériver`, `.simplifier`, `.résoudre`, `equivalent-04`, refus) et celles de l'Atelier.

**Revue de la PR 5 (`code-reviewer`, Sonnet)** : aucun bloquant. Corrigé — faux silencieux
antérieur, devenu incohérent : `1000!/999! = 1000` → `\text{faux}`, `1000!/999! > 999` refusé
(« non évaluable ») ; `boundedComparison` remplace un membre de factorielles courtes par sa valeur
(chaînes et `et` compris). Preuve rouge : 5/5 tests. **Limites notées, non corrigées** (antérieures) :
une grandeur garde ses factorielles (`5 m * 25!/24!`, chemin `quantityResult`) ;
`20000!/19999!` passe pour trop long (prévision par somme des tailles : `exactTooLong` 154 672 pour
une valeur de 20000), écriture gardée.

## PR 1 — `.dériver` réduite (2026-11-03)

Étape 1 du découpage (validé avec Q1-Q6), reprise après le lot 2 sur le « go » de David.

- **Registre** : `diff.command.ts` passait la dérivée du moteur par `tidyTerms` seul (`eˣ + xeˣ`) ;
  elle passe maintenant par `finalDerivative` (`final-form.ts`, ADR 0032 D1), la forme de la
  dernière étape de l'Atelier. Justes : `deriver-03, 04, 09, 10, 12` (liste du registre).
- **Mesure avant de brancher l'Atelier** (sonde jetable sur l'oracle des dérivées, 319 saisies de
  l'atelier) : registre et Atelier identiques à la virgule décimale près (habillage).
- **Atelier** : `.dériver` tapé et le bouton « Dériver » affichent la réponse du registre
  (`result.answer`, `f'(x) = …` pour le bouton) ; repli sur la réponse des étapes si le registre
  n'en rend pas. Les étapes ne changent pas.
- **Garde R5** : `src/lib/atelier/__tests__/deriver-registre.test.ts` — la réponse de
  `deriveSteps` = celle du registre, sur l'oracle (variable `t` comprise, lignes à `setup` et sans
  étapes — `sec`, valeur absolue — hors du test). Preuve rouge : 78 échecs avec le
  `diff.command.ts` de `main` (73 lignes de l'oracle + 5 du corpus).
- Tests mis à jour (ils figeaient l'ancienne forme du registre) : `diff-tidy.test.ts`
  (`xe^{−2x}`, `x²eˣ`), `derivee-exponentielle.test.ts` (`xeˣ`).
- Suites `mathAST` + `atelier` + `geometry-core` (36 535) et client `atelier` + `routes` (741)
  vertes ; `check:incremental` 0 erreur.
- **Revue** (`code-reviewer` opus) : aucun bloquant. Ajouté : `derivation-chemins.test.ts`, bouton
  et commande sur `xeˣ` (garde la forme affichée ; le branchement ne se distingue pas, étapes =
  registre). Mergée : #2316. CI : intégration rouge héritée de #2311 (`safeGetSession` absent des
  doublures), corrigée sur `main` par #2322 ; puis `wrapDynamicImport` au shard client 1, job relancé.

## PR 1 bis — exponentielle commune sous une barre de nombre (2026-11-03)

Relevée par la revue de #2316 : `.dériver (1/3)x²eˣ` → `2xeˣ/3 + x²eˣ/3` (l'exponentielle sous la
barre n'est pas vue), alors que `0,5x²eˣ` → `(0,5x² + x)eˣ`. David : « oui » à la règle, puis page à
cocher (https://claude.ai/artifact/XjzdKUR9M1SY1qdkVPVqXE, 11/11 relues) : famille A (coefficient
devant) validée ; famille B (division après) écrite **comme A**, `(x²/3 + 2x/3)eˣ`, et non
`\dfrac{(x² + 2x)eˣ}{3}` ; témoin `3xeˣ/2` aussi → `(3x/2 + 3/2)eˣ` (coquille `3x²/2` de David
corrigée, à confirmer).

- Corpus : `deriver-13` à `deriver-23` (dont 2 témoins inchangés). Rouges avant : 9 × 2 outils.
- Code (`final-form.ts`) : `commonExponential` / `withoutFactor` voient à travers `a/q` (q nombre) ;
  `withCommonExponential` distribue d'abord une somme divisée par un nombre ; le chemin du quotient
  essaie la distribution sur le numérateur avant sa mise en facteur (`(u′·3 − u·0)/3²` ne devient
  `…/3` qu'après `simplifiedQuotient`). Sans exponentielle commune, rien ne change
  (`((x³+x)/3)′ = (3x² + 1)/3`).
- Tests : `final-form-fraction.test.ts` (preuve rouge : 4/6 avec le `final-form.ts` de `main`, les
  2 témoins verts) ; sonde avant/après sur l'oracle des dérivées (308 lignes) : **aucune**
  différence. Suites `mathAST` + `atelier` + `questions` + `geometry-core` (42 643) vertes.
- **Revue** (`code-reviewer` opus) : 2 importants, corrigés. (1) Fraction négative : tidy écrit
  `−(a/3)` (nœud `opposite`), `-\frac{x^2e^x}{3}` tapé en LaTeX (questions) gardait sa barre alors
  que la saisie de l'atelier la distribuait → `distributable` traverse le −. (2) Tableau de
  variations : `factoredForSign` donnait `x(x/3 + 2/3)eˣ` → la barre commune ressort d'abord
  (`overCommonDenominator`, `display.ts`) : `x(x + 2)eˣ/3`, règle D2 (numérateur factorisé,
  dénominateur gardé). Mesuré : sur `main` ces cas n'étaient PAS factorisés au tableau
  (`\dfrac{x²eˣ + 2xeˣ}{3}`), contrairement à ce que disait la revue. Preuves rouges : 2/12 et
  5/7 ; sonde avant/après sur l'oracle (626 formes factorisées du tableau) : 0 différence.

## PR 2a — `.simplifier` garde le domaine (2026-11-03)

Étape 2 du découpage, sur le « go » de David.

- **Mesure** (sonde jetable, 208 lignes `.simplifier` des tests de l'Atelier, registre contre
  Atelier) : 126 écarts, ~90 réels. Hors hypothèses, l'Atelier a raison chaque fois : domaine gardé
  (`x/x`, `e^(ln x)`, `ln(x) − ln(x)`, `(x²−1)/(x+1)`) et exponentielles simplifiées
  (`e^{2x}/e^x → eˣ`, `ln(x³) → 3 ln x`, `e^x/e → e^{x−1}`). Le registre ne lit pas `avec`/`dans`
  (étape H). Remarque : `ln(2x) − ln(2x)` → `ln(x) − ln(x)` à l'Atelier (juste pour x > 0 : coupé
  avant l'étape qui change le domaine), inchangé ici.
- **Décision de David** (question posée) : descendre le calcul. `keepingDomain`,
  `writtenKeepingDomain` passent de `atelier/domain-guard.ts` à
  `mathAST/pedagogical-simplify/keep-domain.ts`, avec `simplifiedKeepingDomain` (moteur
  pédagogique, coupé avant la première étape qui change le domaine) et `simplifyKeepingDomain`
  (réponse brute ; repli : moteur de calcul gardé). `simplify.command.ts` l'appelle ; l'Atelier
  (`simplifySteps`) part du même calcul pour ses étapes et ses boutons, et affiche `result.answer`
  (repli sur la réponse des étapes si le registre n'en rend pas).
- **Trouvé en route** : (1) le registre lisait `(1/2)` en division « en ligne » (`1 / 2` en LaTeX) :
  la commande écrit les divisions tapées en fraction. (2) `2·x` (et `⋅`, `×`) tombait dans le repli
  LaTeX de `detectInputFormat`, qui lit `·` comme une lettre : `.dériver 2·x^2` → `4x·` au registre
  (et à l'Atelier depuis #2316). Le signe du produit est maintenant un motif de la syntaxe maison.
- **Sonde avant/après** (Atelier de `main` contre la branche, mêmes 208 lignes) : une seule ligne
  change, `(1/2)^x·(1/2)` tapé avec un point médian dans une phrase de test.
- Corpus : `simplifier-01`, `-10` justes (retirés de `connues-fausses.ts`). Garde R5 :
  `simplifier-registre.test.ts` (140 lignes, dernière étape = réponse du registre) ; détection :
  `input-detector-signe-produit.test.ts`.
- **Revue `code-reviewer` opus** (2026-11-03) : (1) `x/x*0` affiché `\dfrac{x}{x} * 0` — l'étoile
  du parseur LaTeX (`displayStyle: 'star'`) : la commande l'écrit en croix (`typedSigns`) ;
  (2) `(x²)^{1/2}` → `x`, faux pour x < 0 : `pow-of-pow` (moteur pédagogique, Atelier de `main`
  compris) ne s'applique plus pour m pair, n non entier, base de signe inconnu
  (`evenPowerLosesSign`) → `|x|` ; (3) avec des étapes, l'Atelier affiche leur fin
  (`simplified.answer`) : même calcul, mais sur SA lecture — `x*0/x` est lu `(x·0)/x` par le
  registre (repli LaTeX), `x·(0/x)` par l'Atelier (`READ_DIFFERENTLY` du test). Lire `*` en
  syntaxe maison au portier changeait 6 tests dont `grands-08` du corpus : écarté. Laissés,
  antérieurs : `2×π` → `2 \pi ×` (`×` à côté de π, syntaxe maison) ; `.simplifier` calcule deux
  fois le moteur pédagogique (registre puis `simplifySteps`).

## PR 2b — `.résoudre` répond par S (2026-11-03)

Étape 2 du découpage, sur le « go » de David.

- **Mesure** (sonde jetable, 193 lignes `.résoudre` des tests de l'Atelier, registre contre
  Atelier) : 81 écarts, dont ~55 titres de tests pris pour des lignes. Écarts réels : (1) solution
  unique `x = 3` (les deux outils ; `≈` dans la réponse pour `ln`) ; (2) inéquation : l'Atelier
  conclut `x < 3` (dernière étape `divide-both-sides`), le registre `S = ]−∞ ; 3[` ; (3) ordre :
  `-x^2+x+1=0` et produit nul non rangés à l'Atelier ; (4) paramètre : registre `x = 4/a`, Atelier
  refuse (V57) ; (5) décimaux tapés : registre `3/2`, Atelier `1,5` (Q46) ; (6) degrés : registre
  `1/cos(π/3 rad)`, Atelier `2` (limite notée à la PR 3 : `.solve` relit `ctx.input`). Familles
  périodiques et seuils de suites : même réponse, `x = … , k ∈ ℤ` et `n > … ≈ …`.
- **Décisions de David** (questions posées, recos suivies) : famille périodique
  `S = \{ π/4 + kπ, k ∈ ℤ \}` (deux familles : `S = \{ π/6 + 2kπ ; 5π/6 + 2kπ, k ∈ ℤ \}`) ; **seuil
  d'une suite gardé tel quel, `≈` compris** (exception assumée à Q2) ; paramètre : **le registre
  refuse aussi** (V57 descend) ; décimaux tapés : **Q46 descend dans le registre** (`1,5`).
- **Découpage** : PR 2b = la FORME (1-3 + périodiques) ; PR 2c = la LECTURE et les refus (4-6).

### Phase 0 de la PR 2b — comportements

- **Nominal** : `.résoudre 2x+1=7` → `S = \{3\}` (registre et Atelier) ; `e^x=3` → `S = \{\ln(3)\}`,
  `≈ 1,10` au bouton ; `2x+1<7` → `S = ]−∞ ; 3[` dans l'Atelier, dernière étape comprise (les
  étapes passent par `x < 3`, Q2) ; `cos(x)=sin(x)` → `S = \{ π/4 + kπ, k ∈ ℤ \}`.
- **Limites** : solutions rangées par valeur croissante (R-ordre), produit nul compris ; seuil
  `0.8^n<0.1 ; n` inchangé ; solution sous condition (`\text{si}`) : S aussi, condition gardée.
- **Erreurs** : aucun refus ne change.

### PR 2b — écriture (2026-11-03)

- **Registre** (`solve-latex.ts`, `solve.command.ts`) : une solution → `S = \{3\}` ; famille
  périodique → `S = \{ a + 2kπ ; b + 2kπ, k ∈ ℤ \}` ; solution en ln sans `≈`
  (`logarithmicExactLatex`), décimaux du ln gardés (S1) ; le bouton ≈ suit la forme
  (`S ≈ \{1,0986\}`). Seuil d'inéquation inchangé (`thresholdOf`, `n > … ≈ …`, `x > ln 5 ≈ 1,61`
  aussi : même mécanisme, variable x comprise). Terminal (texte) inchangé.
- **Atelier** (`solve-steps.ts`) : `concludedOn` ajoute « L'ensemble des solutions » (explication
  en détaillé seulement) ou réécrit l'ensemble de la conclusion dans l'ordre de la réponse ;
  `inequalitySet` (`<`, `≤`, `>`, `≥`, `≠` → `S = ℝ \ {3}`) ; `ascending` (R-ordre, produit nul et
  a < 0). L'Atelier affiche encore la fin de ses étapes, pas `result.answer` : sinon `x+0.5=2`,
  `cos(60°)x=1`, `a x = 4` régresseraient avant la PR 2c.
- **Corpus** : `resoudre-12` à `-17` (périodiques, a < 0, `dans`, variable t, racine double) ;
  juge : famille périodique lue (`periodic`). Justes, retirées de `connues-fausses.ts` : registre
  `resoudre-01, 06, 07` ; Atelier `resoudre-01, 02, 06, 07, 09, 10`.
- **Garde R5** : `atelier/__tests__/resoudre-registre.test.ts` (92 lignes `.résoudre` des tests de
  l'Atelier) : dernière étape = ligne affichée = réponse du registre ; si l'Atelier refuse, le
  registre ne répond pas ; 11 écarts de la PR 2c figés (`READ_DIFFERENTLY` : degrés ×7, `x+0.5=2`,
  paramètre ×3). Preuve rouge : 34 échecs (garde + corpus) avec les trois fichiers de `main`.
- ~200 attendus de tests mis à jour (`x = …` → `S = \{…\}`, étape de conclusion en plus), par
  script puis à la main ; une entrée de test réécrite par erreur par le script (`u_{n+1}=3`)
  rétablie.
- Suites `atelier` + `mathAST/cli` (8 549), `mathAST` + `questions` + `geometry-core` + `routes`
  (38 284) et client `atelier` + `routes` (741) vertes.

### PR 2b — revue et merge (2026-11-04)

- `docs/systeme/mathast/README.md` : la forme de `.solve` décrite (ligne `cli/`, champ `answer`).
- Revue `code-reviewer` (opus), rien de bloquant. Corrigé : plusieurs solutions en ln
  s'écrivaient au point dans `answer` (`S = {ln(0.5) ; ln 3}`) → virgule pour chacune ; garde :
  `(e^x-0.5)(e^x-3)=0`, avec et sans `dans`, dans `resoudre-registre.test.ts`, rouge avant.
  `approximateSolutionsLatex` perd `variable` et `asSet`.
- Relevé par la revue, laissé pour la PR 2c (David : « je te suis ») : le champ `text` de
  `.résoudre` reste `x = 3`, `x = ln(3) ≈ 1.10`, `x = π/6 + 2kπ ou …`. Seul le terminal de
  `pnpm math` l'affiche ; l'Atelier montre toujours le LaTeX.
- Mergée : #2360.

## PR 2c — `.résoudre` lit comme l'Atelier (2026-11-09)

Étape 3 du découpage (lecture et refus), plus le texte brut. Branche
`feat/registre-reference-lecture`.

- **Sonde** (21 lignes, registre contre Atelier, branche rebasée sur `main`) : paramètre (`a x = 4`)
  registre `S = {4/a}`, Atelier refuse ; `x+0.5=2` registre `3/2`, Atelier `1,5` ; `cos(60°)x=1`
  registre `1/cos(π/3 rad)`, Atelier `2` ; `cos(20°)x=1` registre `1/cos(π/9 rad)`, Atelier
  `1/cos(π/9)` ; `2x = 0,6` registre refuse la lecture, Atelier `S = {0,3}` ; texte de `2x+1=7` :
  `x = 3`.

### Phase 0 de la PR 2c — comportements (validée par David le 2026-11-09 : « je suis tes recos »)

- **Nominal** : (1) paramètre (V57 descend) : le registre refuse `a x = 4`, `a t = 3 pour t`,
  `b*x+5=14` avec le message de l'Atelier ; une lettre posée (`.let a = 2`) compte comme donnée ;
  (2) décimaux (Q46 descend) : `x+0.5=2` → `S = {1,5}`, `0.5x+3=1` → `S = {−4}` ;
  (3) degrés : `.solve` passe par les valeurs remarquables — `cos(60°)x=1` → `S = {2}`,
  `x+cos(420°)=1` → `S = {1/2}`, `x^3=cos(60°)` → `S = {∛(1/2)}` ; `READ_DIFFERENTLY` disparaît.
- **Q1 angle non remarquable** : `cos(20°)x=1` → `S = {1/cos(20°)}`, degrés gardés comme
  `.simplifier` (l'Atelier change : il écrivait `1/cos(π/9)`).
- **Q2 texte brut** (terminal) : étapes inchangées, dernière ligne `x = 3` → `S = {3}` ;
  `e^x=3` → `S = {ln(3)}`, mode décimal `S ≈ {1.0986}` ; deux solutions `S = {−2 ; 2}` ; seuil
  `n > … ≈ …` gardé ; point décimal dans le texte (le LaTeX garde la virgule).
- **Q3 virgule décimale** : le registre lit `2x = 0,6` comme l'Atelier, dans cette PR.
- **Limites** : `x + a = 0`, `x^2 = a` (« si a ⩾ 0 »), `(x−a)(x−1)=0`, `ln x = a` restent résolus.
- **Erreurs** : aucun autre refus ne change.

### PR 2c — écriture (2026-11-09)

- **Registre** (`solve.command.ts`) : virgule décimale lue (`decimalCommaInput`, importée de
  `atelier/decimal-comma.ts` comme `cosmetic-transforms.ts`) ; valeurs remarquables
  (`remarkableValuesInTrigonometry`) ; lettre posée remplacée (`a := 2`, `a x = 4` → `S = {2}`) ;
  écriture des solutions `SolutionWriting` (`solve-latex.ts`) : registre décimal (Q46) et
  `anglesAsTyped` (`core/angle-radians.ts`, Q1). Refus V57 : `core/parameter-refusal.ts`
  (descendu de `calcul.ts`, avec `dependsOnMessage`/`lettersText` de `atelier/types.ts`, qui les
  réexporte), code `PARAMETER_DEPENDS`, après le moteur comme avant. Texte (Q2) :
  `solutionsSetText`, `approximateSolutionsText` (mode décimal), familles `S = {…, k ∈ ℤ}`, `dans`
  compris. Laissés tels quels : « Pas de solution… », « Solutions infinies… ».
- **Atelier** : l'argument de `.résoudre` n'est plus converti en radians (`engineArgument`) ; le
  refus V57 est celui du registre ; `solveSteps` passe ses étapes par `anglesAsTyped`
  (`stepsAsShown`, nouveau paramètre) et écrit les unités comme `.simplifier`
  (`degreeSignWritten(displayUnitsInLatex(…))`) — `cos(20°)x=1` : étapes et réponse en degrés.
- **Garde R5** (`resoudre-registre.test.ts`) : `READ_DIFFERENTLY` retiré ; contrôle dans les deux
  sens (l'Atelier répond ⇒ le registre aussi). Registre : `solve-lecture.test.ts` (30 cas).
  Preuve rouge : 37 échecs avec les sources de `main`.
- ~45 attendus de texte mis à jour (`x = 3` → `S = {3}`) ; `ax+e=0 x` (solve-euler) devient
  `2x+e=0` : la première divise par a, refusée maintenant (V57).
- Suites : `atelier` + `mathAST/cli` (8 666), `mathAST` + `questions` + `geometry-core` + `routes`
  (38 699), reste du projet serveur (65 622 ; `deploy-prod` en délai dépassé sous charge, vert
  seul), client `atelier` + `routes` (749) vertes.

### PR 2c — revue (2026-11-09)

- Revue `code-reviewer` (opus), rien de bloquant, aucune réponse fausse introduite. Corrigé :
  (I1) famille périodique venue de degrés : `rad` affiché (`cos(x) = cos(20°)`) → `writing` passé
  aux familles, LaTeX et texte ; (I2) `sin(-20°)x=1` perdait les degrés (le moteur sort le
  signe) → `anglesAsTyped` reconnaît l'angle opposé (`withOppositeAngle`) ; (M1) texte d'une
  inéquation écrit comme son LaTeX (`domainWritten`, `x^2>0.25` → `]-∞ ; -0.5[ ∪ …`). Gardes :
  3 cas dans `solve-lecture.test.ts`, 3 lignes dans `resoudre-registre.test.ts`.
- Laissés (mineurs, notés) : (M2) `cos(20°)x = cos(π/9)` → `cos(20°)/cos(20°)` (angle tapé en
  radians réécrit en degrés, fraction non réduite) ; (M3) `x = max(1,5 ; 2)` → `max(3/2, 2)` non
  évalué ; (M4) `a := 2` puis `.solve a^2 = 4` → « Solutions infinies » (main : refus).
- **Hors PR, déjà sur main, FAUX** : `.solve x^2=a dans [0;1]` → `S = ∅` (a = 0,25 : x = 0,5) ;
  V57 ne le voit pas (coefficient dominant 1, ni condition ni dénominateur). À traiter. Aussi :
  le message de `dans [-3,3]` cite « [-3.3] ».

## PR « dans + paramètre » — `S = ∅` faux et citation « [-3.3] » (2026-11-29)

Reprise du chantier ; David : « on suit ton ordre », PR à part avant `.intégrer`. Branche
`fix/registre-reference-dans-parametre`.

### Phase 0 — comportements

- **Nominal** : `.résoudre x^2=a dans [0;1]` (a non posé) → refus « Le résultat dépend de a :
  donne-lui une valeur (a = 2) pour l'étudier. », le message de V57, dans le registre et l'Atelier.
  Même refus pour `x=a`, `x+a=0`, `ln(x)=a`, `(x-a)(x-1)=0 dans [0;2]` (répondait `S = {1}` : la
  solution `a` disparaissait en silence), et avec une autre inconnue (`t^2=b dans [0;1] ; t`).
- **Limites** : une solution qui ne cite aucun paramètre reste résolue (`x-1=a-a dans [0;2]` →
  `S = {1}`, `a=a dans [0;1]` → `S = [0 ; 1]`) ; une lettre posée est une valeur (`a := 0.25` →
  `S = {0,5}`) ; sans `dans`, `x^2=a` garde sa réponse « si a ⩾ 0 ».
- **Erreurs** : le refus d'un intervalle mal écrit cite la ligne tapée — `dans [-3,3]` → « pas
  « [-3,3] » » (le registre citait « [-3.3] ») ; une borne à virgule (`[0 ; 0,8]`) se lit toujours.
- **Choix du refus plutôt qu'une réponse sous condition** (« S = {√a} si 0 ⩽ a ⩽ 1 ») : règle
  « faux exotique → refus honnête » ; aucun cas réel d'élève. À rouvrir si David le veut.

### Écriture

- **Cause** : `findZerosWithStatus` écarte toute solution sans valeur numérique
  (`filterSolutionsInDomain`) ; V57 ne voyait rien (pas de division par le paramètre).
- **Code** : `parameterIntervalRefusal` (`core/parameter-refusal.ts`), appelé par
  `refusedForParameter` quand la ligne porte `dans` : une solution du solveur qui cite un paramètre
  → refus `PARAMETER_DEPENDS`. Citation : `CommandArguments.intervalTyped` (`variable-argument.ts`,
  l'ensemble avant `decimalPoint`), porté jusqu'à `readSolvingDomain`.
- **Tests** : `commands/__tests__/solve-dans-parametre.test.ts` (15 cas ; preuve rouge : 8 échecs
  avec les sources de `main`) ; 2 lignes dans la garde R5 `resoudre-registre.test.ts`. Corpus non
  touché (une ligne n'y entre que validée par David, Q6).
- **Mesures** : `atelier` + `mathAST/cli` 9 005 verts ; `mathAST` + `questions` + `routes` 36 716
  verts ; `check:incremental` 0 erreur.
- **Vu, hors périmètre** : `x=x+a dans [0;1]` → `S = ∅` (vrai sauf a = 0, comme sans `dans`) ;
  `x>a dans [0;1]` → « Je ne sais pas encore résoudre cette inéquation » (refus, pas faux).

### Revue (2026-11-29)

- Revue `code-reviewer` (opus) : aucun bloquant, aucune réponse fausse introduite ; ~45 lignes
  sondées (refus à bon droit, familles périodiques, inéquations, degrés, lettre posée, autre
  inconnue, pas de refus en trop). Mineur pris : commentaire sur `intervalTyped`.
- **Restent FAUX, déjà sur main, cause dans le solveur (hors PR)** : `.solve sqrt(x+a)=1` → `S = ∅`
  avec ou sans `dans` (a = 0,5 : x = 0,5 ; `solve()` rend `no-solution`) ; `.solve x-x=a` et
  `0x=a` → `S = ∅` (faux pour a = 0 ; `parameterSolveRefusal` sort sur le degré 0). À porter au
  registre des écarts.

## PR `.intégrer` — phase 0 (2026-11-29, À VALIDER par David)

**Sonde** (22 lignes, registre contre Atelier, `main` après #3350). Pareil : `x*e^x`, `x^2 de 0 à 1`,
`2·x`, `(1/2)x`, `t^2 pour t`, `a x`, bornes à virgule (`de 0 à 0,5`), refus du pôle (`1/x de -1 à
1`) et de la primitive non trouvée. `ln(|x|)` contre `ln|x|` : habillage, accepté par le juge.

**Écarts** :

1. Angle remarquable : `.intégrer cos(60°)*x` → registre `½x²cos(π/3 rad) + C`, Atelier `¼x² + C` ;
   `x*sin(30°) de 0 à 2` → registre `2 sin(π/6 rad)`, Atelier `1`.
2. Angle quelconque : `.intégrer cos(20°)*x` → registre `½x²cos(π/9 rad) + C`, Atelier
   `½x²cos(π/9) + C`. Et `.dériver cos(20°)*x` → registre `cos(20°)`, Atelier `cos(π/9)`.
3. Borne en degrés : `.intégrer cos(x) de 0 à 90°` → `sin(π/2 rad)` dans les deux outils (non calculé).
4. Variable en degrés : `.intégrer cos(x°)` → registre refuse, Atelier `180 sin(πx/180)/π + C` ;
   `.dériver sin(x°)` → registre « Écriture non reconnue », Atelier `π cos(πx/180)/180`.
5. Décimaux : `.intégrer 0,5x` → registre refuse la virgule ; `0.5x` → registre `¼x² + C`, Atelier
   `0,25x² + C`.
6. Paramètre : `.intégrer e^(a x) de 0 à 1` → registre `(−e^{a·0} + e^{a·1})/a`, Atelier
   `(eᵃ − 1)/a (a ≠ 0)`.
7. `.taylor` en degrés, FAUX au registre : `.taylor cos(60°)*x 2` → `−0,95 x` (cosinus de 60
   radians), Atelier `½x` ; `.taylor cos(20°)*e^x 2` → `0,408 + …`, Atelier `0,9397 + …`.

**Comportements proposés** (l'Atelier fait foi a priori) : (1) le registre calcule la valeur
remarquable, comme `.simplifier` et `.résoudre` ; (5) la virgule est lue et le décimal tapé reste
décimal (Q46, comme `.résoudre`) ; (6) le registre rend la forme réduite et sa condition `(a ≠ 0)`.
Garde R5 `integrer-registre.test.ts` : réponse de l'Atelier = réponse du registre sur les lignes
`.intégrer` des tests de l'Atelier.

**Questions à David** :

- **Q-a** Angle quelconque : garder les degrés, `½x²cos(20°) + C`, comme `.résoudre` (Q1 de la
  PR 2c) ? L'Atelier changerait (`cos(π/9)` aujourd'hui), pour `.intégrer` ET `.dériver`. Reco : oui.
- **Q-b** Borne en degrés (`de 0 à 90°`) : lire 90° comme π/2 et répondre `1`, ou refuser ? Reco :
  lire et répondre `1`.
- **Q-c** Variable en degrés (`cos(x°)`, `sin(x°)`) : le registre répond comme l'Atelier ? Reco : oui.
- **Q-d** `.taylor` en degrés dans cette PR (même cause, réponse fausse) ou PR à part ? Reco :
  même PR.
- **Q-e** Lignes de corpus (une par écart, attendu = réponse de l'Atelier, sauf Q-a) : validées par
  cette liste, ou page à cocher ? Reco : cette liste (8 lignes).

## Frontière de la virgule décimale (David, 2026-11-29 : « je valide tout »)

**Constat** (mesuré) : l'ADR 0031 fixe la langue interne du parseur (point seul, virgule
séparatrice, « ; » refusé) et dit que le français est traduit « avant, par qui le reçoit », sans
dire de quel côté est le registre. Aujourd'hui : `.solve` traduit la virgule dans la commande
(`decimalCommaInput`, importé de `atelier/` — PR 2c), les mots-clés la traduisent dans
`variable-argument.ts` (`decimalPoint` : `dans`, `en`, `de … à`), `.intégrer 0,5x` est refusé, et
l'Atelier traduit de son côté. En sortie : `answer` de `.solve` à la virgule (`S = {0{,}5}`), champ
`decimal` au point.

**Décision** :

1. **Langue interne** (point) : le parseur ET toutes les commandes du registre, en entrée comme en
   sortie. Aucune commande ne voit une virgule décimale : `.solve 2x = 0.6` → `S = {0.3}`.
2. **Langue de saisie** (virgule, « ; », `°`, `π`) : ce que tape et lit un humain.
3. **Une porte unique devant le registre** traduit dans les deux sens : la ligne tapée vers la
   langue interne, la réponse vers l'écriture française (`.résoudre 2x = 0,6` → `S = {0,3}`).
4. **Les outils** (Atelier, console, calculatrice) passent par cette porte et ne traduisent rien.

**Ce que ça défait** (accepté) : la virgule lue dans `.solve` et dans les mots-clés sort des
commandes ; les réponses de `.solve` repassent au point à l'intérieur ; les traductions de
l'Atelier avant et après l'appel disparaissent ; le fichier de traduction quitte `atelier/`.

**Aussi validé** : un nouvel ADR qui complète le 0031 ; ce travail AVANT `.intégrer` ; inventaire
complet d'abord, sans coder, rendu à David avec la phase 0.

## Frontière de la virgule — inventaire et phase 0 (2026-11-29, À VALIDER par David)

ADR écrit : [0046](../../adr/0046-registre-en-langue-interne-une-porte-traduit.md) ; glossaire :
« langue interne », « langue de saisie », « registre des commandes » (`CONTEXT.md`). Aucun code.

### Qui traduit quoi aujourd'hui (grep du 2026-11-29, hors tests)

**Dans le périmètre — le registre et ses entrées**

| Où                                                   | Sens   | Ce qui est fait                                                                                               |
| ---------------------------------------------------- | ------ | ------------------------------------------------------------------------------------------------------------- |
| `cli/commands/solve.command.ts:921`                  | entrée | `decimalCommaInput`, importé de `atelier/` (dépendance à l'envers)                                            |
| `cli/core/variable-argument.ts:548` (`decimalPoint`) | entrée | valeurs de `en`, bornes de `de … à`, intervalle de `dans` ; `CENTER` de `.taylor` lit `[.,]`                  |
| `cli/web/web-repl-engine.ts:1682` (`.stats`)         | entrée | « ; » présent → virgule décimale ; sinon ancienne écriture, virgule séparatrice                               |
| `cli/web/web-repl-engine.ts:1729` (`.linreg`)        | entrée | pareil, et un message qui réécrit la ligne à la virgule (l. 1743)                                             |
| `cli/core/typed-line.ts` (`readTypedLine`)           | entrée | `°`, `π`, refus de `pi` : **l'embryon de la porte**, déjà appelé par `WebReplEngine.execute`, sans la virgule |
| `atelier/calcul.ts:2234, 2269, 4459, 4525`           | entrée | `decimalCommaInput` avant l'appel ; `commaRefusal` l. 2262, 4337, 4453 (`1,2,3`, `max(1,5)`)                  |
| `cli/commands/solve-latex.ts:106`                    | sortie | `0.3` → `0{,}3` dans `answer` et `latex` de `.solve` ; son texte reste au point                               |
| `atelier/calcul.ts:4022-4111`                        | sortie | `resultWithDecimalComma` : texte, LaTeX, étapes, tableaux, notes                                              |
| `cli/cli.ts`, `cli/repl.ts` (`pnpm math`)            | —      | aucune traduction, et pas de `readTypedLine` : appellent `registry.get` directement                           |

**L'Atelier hors registre — même fichier de traduction (`atelier/decimal-comma.ts`, 373 lignes)**

`parse.ts:272` (définitions : `decimalCommaInput` pour ce que tape l'élève, `legacyDecimalCommas`
pour les textes rangés) ; affichage des objets : `formula.ts` (7 appels), `construction.ts` (3),
`tabulate.ts` (2) ; champ MathLive : `mathfield.ts` `withDecimalCommas`, `DefinitionField.svelte`.

**Hors périmètre — autres frontières, régies par l'ADR 0031, à ne pas toucher**

- Réponse de l'élève à un exercice : `mathAST/decimal-comma.ts` (`bareDecimalCommaToPoint`,
  `expectsSeparatorComma`) dans `answer-validator`, `required-form-validator`, `expected-errors`,
  `correction-generator`, `math/index.ts` ; `normalizeDecimalComma` (`cosmetic-transforms`,
  `error-kind`).
- Affichage des exercices : `toFrenchDecimal` (`utils/french-math.ts`, 14 fichiers : cases
  préremplies, `instance-generator`, `variable-resolver`, opérations posées, page à cocher) ;
  `decimalPointToComma` (`mathAST/structure/`) ; `probability-tree-typst`.
- Géométrie et textes rangés : `legacyDecimalCommas` (5 fichiers) ; bloc courbe : `courbe-parser`.

### Mesuré sur `WebReplEngine.execute` (sonde du 2026-11-29)

| Ligne                             | Aujourd'hui                             |
| --------------------------------- | --------------------------------------- |
| `.solve 2x = 0,6` / `2x = 0.6`    | `S = {0{,}3}` les deux ; texte au point |
| `.simplify 0,5x + 0,5x`           | refus « , inattendu ici »               |
| `.diff 0,5x^2`, `.integrate 0,5x` | refus (message vide)                    |
| `.variations 0,5x^2`, `.domain …` | refus (message vide)                    |
| `0,5 + 1`                         | refus ; `0.5 + 1` → `1.5`               |
| `.eval 2a en a=1,5`               | 3                                       |
| `.integrate x de 0,5 à 1`         | 3/8                                     |
| `.taylor exp(x) en 0,5 ordre 2`   | lu, réponse au point                    |
| `.solve x^2=0,25 dans [0;1]`      | `S = {0{,}5}`                           |
| `.solve x^2=2 dans [0,1;1]`       | `S = ∅` (intervalle de 0,1 à 1)         |
| `.solve x^2=0.25 dans [0,1]`      | refus (message vide)                    |
| `max(1,5 ; 2)`                    | refus « Sépare … par une virgule »      |
| `max(1,5)`                        | 5 (lecture interne : deux arguments)    |
| `.stats 1,2,3` / `1;2;3`          | 3 valeurs                               |
| `.stats 1,5 ; 2,5` / `1.5, 2.5`   | 2 valeurs                               |
| `.linreg 1;2;3 : 2,1;3,9;6`       | `y = 1.95x + 0.1` (point)               |

Corpus du registre (211 entrées) : **déjà en langue interne** — 25 lignes et 15 réponses au point,
aucune virgule décimale ; 10 lignes portent un « ; » de commande (`dans [0;1]`, `; t`).

### Comportements proposés (phase 0)

Derrière la porte (registre, langue interne) :

- `.solve 2x = 0.6` → `S = {0.3}`, texte et LaTeX au point. `.solve 2x = 0,6` → refus, comme les
  autres commandes.
- `.eval 2a en a=1.5`, `.integrate x de 0.5 à 1`, `.stats 1.5 ; 2.5` : point seul.

Devant la porte (ce que tape et lit un humain) :

- **Nominal** : `.résoudre 2x = 0,6` → `S = {0,3}` ; `.intégrer 0,5x`, `.dériver 0,5x^2`,
  `.simplifier 0,5x + 0,5x`, `.variations 0,5x^2`, `.domaine 1/(x-0,5)`, `0,5 + 1` : lus, réponse à
  la virgule ; `max(1,5 ; 2)` → 2 ; `.ajustement …` → `y = 1,95x + 0,1`.
- **Limite** : `dans [0,1;1]` = de 0,1 à 1 ; `.stats 1,5 ; 2,5` = 2 valeurs ; un point tapé
  (`2x = 0.6`) reste lu, la réponse revient à la virgule.
- **Erreur** (règles de David du 2026-10-09, reprises telles quelles de l'Atelier) : `.stats 1,2,3`
  → « Pour séparer des valeurs, utilise « ; » : .stats 1 ; 2 ; 3 » ; `max(1,5)` → « Sépare les
  valeurs avec « ; » : max(1 ; 5) » ; `dans [0,1]` → refus qui cite la ligne tapée.

Critère de fin : les tests de l'Atelier ne changent pas (rien de visible pour l'élève), le corpus
reste vert sans retouche d'attendu, plus aucun import de `atelier/` dans `cli/`.

### Questions à David

- **Q-F1** Le « ; » des commandes (`dans [0;1]`, `en a=1 ; b=2`, `.dériver x^2 ; t`, `.stats 1 ; 2`)
  reste-t-il tel quel en langue interne, ou devient-il une virgule (`dans [0,1]`) ? Reco : il
  reste — c'est la ponctuation de la commande, pas du calcul ; le corpus l'écrit déjà ainsi.
- **Q-F2** Les objets propres à l'Atelier (définition `f(x) = 0,5x`, formules, tableaux, figures) ne
  passent pas par le registre. Reco : ils appellent le MÊME fichier de traduction, sorti de
  `atelier/` ; seul ce qui entre dans le registre passe par la porte.
- **Q-F3** `pnpm math` : branchée sur la porte maintenant, ou à son tour (étape 4 de l'ordre
  validé) ? Reco : à son tour ; d'ici là elle parle la langue interne.

### Réponses de David (2026-11-29 : « je valide tout »)

Comportements de la phase 0 validés, et :

- **Q-F1** le « ; » des commandes reste tel quel en langue interne.
- **Q-F2** les objets propres à l'Atelier appellent le même fichier de traduction, sorti de
  `atelier/`, sans passer par la porte.
- **Q-F3** `pnpm math` est branchée à son tour (étape 4).
- **`.intégrer`** : Q-a oui (degrés gardés, `.intégrer` et `.dériver`) ; Q-b lire 90° comme π/2 et
  répondre `1` ; Q-c le registre répond comme l'Atelier ; Q-d `.taylor` en degrés dans la même PR ;
  Q-e lignes de corpus validées par la liste (8 lignes).
- `sqrt(x+a)=1` et `x-x=a` → `S = ∅` : portés au registre des écarts, pas corrigés maintenant.
- `dans` + paramètre : le refus est gardé ; à rouvrir sur un cas réel.

## PR frontière de la virgule — écriture (2026-11-29)

Branche `refactor/registre-reference-frontiere-virgule`. V141 et V142 inscrits au registre des écarts.

- **La porte** : `cli/core/door.ts` — `readTyped` (ligne tapée → langue interne, ou refus de
  `1,2,3` et `max(1,5)` avec la forme corrigée) et `writeTyped` (réponse → virgule, messages
  compris). `WebReplEngine.executeTyped` les réunit ; `execute` reste en langue interne (c'est lui
  que juge le corpus et qu'appelle l'Atelier après ses substitutions).
- **Fichier de traduction** : `atelier/decimal-comma.ts` → `cli/core/decimal-comma.ts` (déplacé tel
  quel). Plus aucun import de `atelier/` dans `cli/`.
- **Sorti des commandes** : `decimalCommaInput` de `.solve` ; `decimalPoint` des mots-clés (`en`,
  `dans`, `de … à`) et la virgule du centre de `.taylor` ; `frenchDecimals` de `solve-latex.ts`
  (réponses au point) ; la virgule décimale de `.stats` et `.linreg`. `intervalTyped` (#3350) retiré :
  la citation de la ligne tapée est le travail de la porte (`[-3.3]` redit `[-3,3]`).
- **Ajouté derrière la porte** : `dans [-3,3]` refusé (une virgule entre deux chiffres n'est ni
  décimale ni séparatrice ; sans ce refus, le parseur des ensembles d'élève la lisait à la française).
- **Tests** : `cli/web/__tests__/porte-virgule.test.ts` (33 cas ; preuve rouge : 27 échecs avant le
  code) ; réécrits en langue interne : `solve-lecture`, `solve-dans-parametre`,
  `web-repl-engine-statistics` ; la garde R5 `resoudre-registre` compare l'Atelier au registre
  passé par la porte. Corpus et « connues fausses » : aucune retouche.
- **Mesures** : `mathAST` + `questions` + `routes` + `atelier` + `components` 45 029 verts ;
  `check:incremental` 0 erreur ; cliquet tenu ; lint rapide propre.
- **Limites, dites à David** :
  1. Le texte de `.stats` et `.linreg` est celui du bloc de statistiques, écrit en français dans le
     registre (`Moyenne = 7,75`) ; seul leur `latex` est au point. Le passer au point demande de
     séparer les nombres des phrases dans `statistics/` et `ubumark/utils/scatter-lines.ts`.
  2. L'Atelier appelle encore les fonctions de traduction à quatre endroits de `calcul.ts` (l. 2234,
     2269, 4459, 4525) et retraduit ses propres résultats (`resultWithDecimalComma`) : il fait ses
     substitutions entre la lecture et l'appel au registre. Une lecture unique en tête de
     `runInput` est une PR à part.
  3. `°` et `π` restent lus par `readTypedLine`, à l'intérieur d'`execute` (inchangé).
  4. Pas de vérification à l'écran : aucun `.svelte` touché, les réponses de l'Atelier sont
     celles de `runInput`, couvertes par ses tests.

## PR frontière de la virgule — revue (2026-11-29)

`code-reviewer` (opus) sur `git diff origin/main...HEAD -- src`, 5 points sondés par exécution
(54 lignes de l'Atelier derrière un espion d'`execute`, 44 lignes par `executeTyped` comparées à
`main`).

- **Corrigé — refus de `dans` trop large** : `/\d\s*,\s*\d/` attrapait la virgule suivie d'une
  espace, qui sépare. `.résoudre sin(x)=0 dans [0, 2π]`, `dans [0, 2]`, `dans {1, 2}`,
  `dans [0 , 1,5]` étaient refusés dans l'Atelier alors que `main` y répondait. Règle ramenée à
  `/\d,\d/` (celle de la virgule décimale de la porte) ; 4 cas ajoutés à
  `solve-dans-parametre.test.ts`, vérifiés rouges avant. `[-3,3]` et `[0,1]` restent refusés.
- **Écarté — « la porte ne reconnaît pas `.ajustement` / `.statistiques` »** : le registre ne
  connaît pas ces noms (`Commande inconnue : .ajustement`), ils sont du catalogue de l'Atelier,
  qui les résout avant d'appeler. À revoir seulement si `pnpm math` (étape 4) doit les accepter.
- **Noté, pas une régression** : `writeTyped` peut mêler « , » et « ; » dans un texte comme
  `a = 1, b = -1.5, c = 0.5` (`SEPARATOR_AFTER_DECIMAL`) ; l'Atelier faisait déjà pareil.
- **Rien trouvé** : aucune virgule décimale passée à `execute` par l'Atelier ; aucun consommateur
  de `solve-latex.ts` n'affiche un point ; `writeTyped` traduit tous les champs de texte ;
  `readTyped` sans faux refus ; `formatInterval` n'écrit jamais de virgule entre chiffres.
- **Mesures après correction** : `mathAST/cli` + `atelier` 9 054 verts ; `check:incremental` 0 erreur.

## Après #3360 — limites reprises (2026-11-29)

David, au bilan : « pourquoi tu n'as pas traité les points connus ? ». Les quatre limites de la PR
n'avaient jamais été tranchées, seulement dites. Ordre validé par lui : (1) vérification à l'écran,
(2) PR lecture de l'Atelier (`calcul.ts`, `°`, `π`), (3) PR `.stats` / `.linreg` au point, puis
`.intégrer`.

- **(1) Vérification à l'écran — faite.** `e2e/verifs/atelier-frontiere-virgule.spec.ts`
  (`VERIFS_PORT=5177 pnpm test:verifs atelier-frontiere-virgule`, ordinateur Chrome) : 12 lignes à
  la virgule répondent sans aucun point décimal à l'écran (formule et texte) ; `max(1,5)`,
  `.stats 1,2,3`, `dans [-3,3]` refusés avec la forme à écrire. Captures lues.
  Vu au passage, antérieur à #3360 : le refus de `dans` montre `\pi` brut à l'élève
  (« dans [0 ; 2\pi] »). À corriger dans la PR (2) : `2π`.
- **(2) Lecture de l'Atelier — lu, pas codé.** La SORTIE est déjà unique (`resultWithDecimalComma`
  en fin de `runInput`, `outcomeWithDecimalComma` pour les actions). L'ENTRÉE se lit à trois
  endroits, chacun après ses propres refus : argument d'une commande (l. 2262-2269, refus
  `series`), `.réciproque` (l. 2234), ligne de calcul (l. 4453-4459, refus `couples`) ; plus
  « Comment ? » (l. 4525) et le corps d'une définition (l. 4337, refus seul). Entre la ligne tapée
  et ces lectures, l'Atelier travaille sur le texte À LA VIRGULE : hypothèses (`avec`, `dans`),
  refus qui citent la ligne, `decimalRankMessage`, corps des objets tels qu'écrits.
  - **Q-L1** : (a) garder les trois endroits mais leur faire appeler LA fonction de la porte
    (`readTyped` avec ses options) — rien de visible ne change ; ou (b) une seule lecture en tête
    de `runInput` — tout l'Atelier travaille alors au point, ce qui touche ce que les objets
    gardent comme écriture et les messages qui citent la ligne.
  - **Q-L2** : `°` et `π` sont lus dans `execute` (`readTypedLine`). Les sortir vers la porte
    veut dire qu'`execute` ne lit plus `5π/6` ni `cos(60°)` : le corpus, qui juge `execute`, est à
    retoucher. Les laisser = le registre garde deux écritures de saisie.

## PR lecture de l'Atelier — écriture (2026-11-29)

Q-L1 et Q-L2 : David a répondu « je te suis » aux deux recommandations de Claude — (a) mêmes
endroits, fonction de la porte ; `°` et `π` laissés dans `execute`. Pas une décision d'architecture
nouvelle : rien ne change à l'écran, le corpus n'est pas touché.

- **`readTypedPart(part, line, options)`** dans `cli/core/door.ts` : refus (`series`, `couples`)
  puis traduction, d'un seul appel ; `readTyped` passe par elle. Tests : `core/__tests__/door.test.ts`
  (10 cas, rouges avant).
- **`calcul.ts`** : l'argument d'une commande et la ligne de calcul appellent `readTypedPart` au
  lieu de la paire `commaRefusal` + `decimalCommaInput`.
- **Restent hors de la porte, dit à David** : `.réciproque` (l. 2235) et « Comment ? » (l. 4523)
  traduisent sans refus (`decimalCommaInput` seul) ; le corps d'une définition (l. 4335) refuse sans
  traduire, l'objet garde son écriture à la virgule et ses propres lecteurs (`parse.ts`,
  `formula.ts`, `mathfield.ts`, `construction.ts`, `tabulate.ts`) la traduisent. C'est l'option (b),
  non retenue.
- **Message de `dans`** : « dans [0 ; 2π] » au lieu de `2\pi` brut (vu à l'écran) ; le test à
  l'écran vérifie qu'un refus ne montre aucun antislash.
- **Mesures** : `mathAST/cli` + `atelier` 9 064 verts ; `check:incremental` 0 erreur ;
  `test:verifs atelier-frontiere-virgule` 2 verts.
- **Revue** (`code-reviewer`, Sonnet) : aucun bloquant ni important ; équivalence avant / après
  lue aux deux sites. Corrigés : `docs/systeme/atelier-syntaxe.md` citait encore `2\pi` ; les tests
  de `readTyped` comparaient la fonction à elle-même, remplacés par des attendus littéraux.

## PR `.stats` / `.linreg` au point (2026-11-29)

Phase 0 validée par David (« je valide ») : le registre répond au point (`Moyenne = 7.75`,
`y = 1.95x + 0.1`), l'élève lit le même texte qu'avant par la porte, les blocs et la vue Données ne
changent pas, l'espace des milliers reste (`G(2000 ; 40 000.167)` : la porte ne saurait pas la
remettre), les refus sont les mêmes.

- **Code** : écriture `'internal'` (`StatWriting` de `statistics/format.ts` : phrases françaises,
  nombres au point), reçue par `formatSummary`, `formatStatNumber`, `formatApproxValue` et les
  fonctions de `ubumark/utils/scatter-lines.ts` ; `writingLocale` (langue des phrases) et
  `withDecimalMark` (séparateur). Seul le registre la passe (11 appels de `web-repl-engine.ts`).
  `readExactValue` non touché ; `formatLawApproxValue` et `formatLawIndicators` restent en
  `StatLocale` (les lois ne sont pas des commandes du registre).
- **Tests** : `statistics-commands.golden.json` porte deux textes par ligne — `output` (registre, au
  point) et `typedOutput` (ce que rend la porte, capturé AVANT le code) — et passe de 9 à 19 lignes
  (grands nombres, effectifs décimaux, négatifs, prévisions, deux changements de variable, deux
  refus). Preuve rouge : 24 échecs avant le code. Quatre attentes de `web-repl-engine.test.ts`
  passées au point.
- **Piège vu** : un refus qui cite un nombre tapé (`y = -1.5 au point 2`) sortait DÉJÀ au point du
  registre ; son `typedOutput` est donc à la virgule, pas l'ancien `output`.
- **Mesures** : `mathAST/cli` + `statistics` + `ubumark` + `atelier` 16 649 verts ;
  `check:incremental` 0 erreur ; cliquet tenu.
- **À l'écran** : `VERIFS_PORT=5177 pnpm test:verifs atelier-frontiere-virgule` (Chrome) — `.stats`
  et `.ajustement` dans l'Atelier, aucun point décimal affiché ; 2 tests verts.
- **Revue** (`code-reviewer`, Sonnet) : aucun finding. 32 commandes comparées entre `origin/main`
  et la branche, réponse entière passée par la porte : identiques. Risque noté, sans cas réel : une
  future phrase du bloc du type « 4.5, soit… » verrait sa virgule changée en « ; » par la porte ;
  le fichier de référence le détecterait.
- **Docs** : `docs/systeme/mathast/README.md` (l'exception de `.stats` / `.linreg` retirée),
  `docs/systeme/statistiques.md` (`StatWriting`).

## PR `.intégrer` — sonde élargie (2026-11-29, complément de phase 0 À VALIDER)

Branche `feat/registre-reference-integrer`, worktree `ubumaths-wt-registre-reference-integrer`.
Sonde jetable (290 lignes : les `.intégrer` et `.taylor` des tests de l'Atelier + les 26 de la
phase 0, registre par `executeTyped` contre `runInput`) : 188 pareilles, **102 écarts**. La phase 0
validée n'en voyait que 7 familles sur 22 lignes. Familles :

- **Déjà tranchées** (Q-a à Q-e) : degrés (remarquable, quelconque, borne, variable), `.taylor` en
  degrés, décimaux tapés (13 lignes : `0,5x de 0 à 1` → registre `1/4`, Atelier `0,25`), forme
  réduite et condition (35 lignes : `e^{a x}` → `… + C (a ≠ 0)`).
- **N1, refus de paramètre** (19 lignes) : l'Atelier refuse (« Le résultat dépend de a :
  donne-lui une valeur »), le registre répond, parfois FAUX : `1/(a x) de -1 à 1` → `0`,
  `x^a de 0 à 1` → `(−0^{a+1} + 1)/(a+1)`, `1/x de 1 à a` → `ln|a|`.
- **N2, écriture** (~35 lignes) : `ln(|x|)` / `ln|x|` ; `½ ln(a)` / `ln(a)/2` ; `−a + 1` / `1 − a` ;
  `a ln(2)` / `ln(2) a` ; `x^{a−1+1}` / `x^a`.
- `.intégrer 0,5x` n'est plus refusé (la porte, #3360).

Le code de l'Atelier qui fait la différence : `calcul.ts` (réduction, `reducedExponents`,
conditions Q3 / V61, refus d'une intégrale bornée à paramètre, `collapseLnAbs`).

**Réponses de David (2026-11-29)** : N1 oui (le registre refuse comme l'Atelier, même message) ;
N2 oui (le registre prend l'écriture de l'Atelier). Garde R5 écrite d'abord,
`src/lib/atelier/__tests__/integrer-registre.test.ts` (261 lignes, 106 rouges avant l'écriture).

## PR `.intégrer` — écriture (2026-11-29)

- **Registre** : `cli/core/integral-parameters.ts` (≈ 600 lignes DÉPLACÉES de `calcul.ts` : refus
  d'une intégrale bornée à paramètre, conditions Q3 / V61, `reducedExponents`) ; `writtenAnswer`
  d'`integrate.command.ts` (forme réduite, décimaux, conditions, `ln|x|`) ; degrés lus par
  `integrate`, `diff`, `taylor` (`anglesAsTyped`) ; une lettre posée (`.let a = 2`) est remplacée
  avant le calcul, comme `.solve`.
- **Atelier** : `runInput` montre `result.answer` ; garde ses objets (`segmentOutsideRefusal`,
  étapes). Étapes réécrites en degrés (`atelier/steps-angles.ts`, méthode de `.résoudre`).
- **Revue** (Opus) : 2 importants corrigés — lettre posée non remplacée (`.let a = -1` puis
  `1/x de 1 à a` → `ln|a|`) ; variable ET borne en degrés (`sin(x°) de 0 à 90°` ≈ 0,02) → refus.
- **Laissés** (mineurs) : le texte de terminal écrit encore `cos(π/9)` ; `.taylor cos(20°)*x 2`
  décimal sans `≈` ; `.integrate cos(20°)*0.5x` → `1/4` ; `.diff` / `.taylor` ne remplacent pas
  une lettre posée (réponse juste, en `a`) ; `e^(0 x)` non intégré ; dernière étape
  `cos(20°)x²/2` contre réponse `½x²cos(20°)` (ordre, comme sans degrés).
- **Tests** : garde `integrer-registre.test.ts` (261 lignes + valeurs attendues + Atelier rempli),
  `integrate-valeurs-liees.test.ts`, corpus `integrer-11` à `17` et `taylor-07`, `test:verifs`.

## Étape H — étude et phase 0 (2026-11-29, À VALIDER par David)

Étude demandée le 2026-11-01 (§ Étape H), faite avant tout code. Lu : `atelier/hypotheses.ts`,
`atelier/domain-guard.ts`, `atelier/simplify-steps.ts`, `calcul.ts` (`runInput`, `hypothesisOf`,
`withHypotheses`, `withDomainMode`, `literalKeepingDomain`, branche `simplify`),
`cli/commands/simplify.command.ts`, `cli/types.ts`.

### La chaîne de l'Atelier aujourd'hui

1. **Couper** (`hypothesisOf` → `splitHypotheses`) : seulement sur une ligne tapée, pour une
   expression nue sans `=`, `.simplifier`, `.factoriser`, `.développer`. `.résoudre` a son propre
   `dans`.
2. **Lire** (`readHypotheses`) : `avec` → une condition par lettre (`parseStudentDomain`), `dans` →
   un ensemble pour une seule lettre. Trois refus écrits (rien après le mot, `et` + `ou` mêlés,
   `dans` à plusieurs lettres) plus « ne se lit pas ».
3. **Calculer la ligne SANS l'hypothèse** : la réponse qui garde le domaine, et à côté « la
   simplification du bouton » (`DomainFacts` : réponse, conditions, `narrows`). Quatre fabriques,
   toutes dans `domain-guard.ts` : `engineAlternative` (moteur pédagogique, `simplifySteps`),
   `guardedAnswer` (repli), `tidyFurther` / `tidyAlternative` (expression nue, développer,
   factoriser).
4. **Trancher** (`withHypotheses`) : `meetsDomain` (l'expression existe-t-elle sous l'hypothèse),
   `guarantees` (chaque condition du bouton est-elle garantie) → la réponse du bouton sur la ligne,
   ou l'écriture gardée et une note.
5. **Réglage** (`withDomainMode`) : sans hypothèse, « garder l'écriture » ajoute la note « On peut
   simplifier davantage pour x ≠ 0 : ajoute « avec x ≠ 0 » » ; l'autre mode bascule ligne et bouton.

### Ce qui descend, ce qui reste (proposition)

- **Réponse brute → registre** : couper et lire (2 fonctions, leurs refus) ; trancher
  (`guarantees`, `meetsDomain`) ; le calcul de la simplification sous condition (réponse +
  conditions, sans étapes rendues) ; les trois notes de l'étape 4 (« ne garantit pas … », « jamais
  définie », « ne change rien ici »). `hypotheses.ts` et le calcul de `domain-guard.ts`
  n'importent QUE `mathAST` (vérifié) : rien de l'Atelier à démêler.
- **Présentation → Atelier** : le bouton (« Simplifier pour … », « Sans simplifier »), les étapes
  et leur résumé, le réglage et sa bascule, l'écho de la saisie avec l'hypothèse, la phrase
  « pour simplifier, écris « .simplifier … » » (elle cite une commande de l'Atelier).
- **Ce qui manque au registre** : `CommandResult` n'a pas de champ pour une note à côté de la
  réponse, ni pour « la réponse sous condition et ses conditions » (dont l'Atelier ferait son
  bouton au lieu de recalculer).
- **`.factoriser` / `.développer`** ne sont pas au registre (étape 3, Q1) : ils continuent
  d'appeler le module partagé depuis l'Atelier jusque-là.

### Sonde (vitest jetable, `produceRegistre` / `produceAtelier`, 26 lignes, supprimée)

- **Registre, faux sans refus** : `avec` est lu comme les lettres a, v, e, c. `x/x avec x ≠ 0` →
  `e·a·c·v·x²/x ≠ 0` ; `.simplifier ln(x^2) avec x > 0` → `e·a·c·v·x·ln(x²) > 0`. `dans ]0;+∞[` →
  refus « « ] » inattendu ici ».
- **Atelier, conforme** : `x/x avec x ≠ 0` → 1 · `x/x avec x > 0` → 1 ·
  `.simplifier (x^2-1)/(x+1) avec x ≠ -1` → x − 1 · `.simplifier ln(x^2) avec x > 0` (et `x > 1`) →
  2 ln(x) · `.simplifier ln(x)-ln(x) dans ]0;+∞[` → 0 · `x/x+y/y avec x > 0 et y ≠ 0` → 2 ·
  `.simplifier e^(ln(x)) avec x > 0` → x · `.simplifier x/x avec x > -1` → x/x + « x > -1 ne
  garantit pas x ≠ 0 : la ligne garde l'écriture. » · `.simplifier 2x+3x avec x > 0` → 5x + « ne
  change rien ici. » · `x/x + sqrt(-x) avec x > 0` → gardé + « jamais définie ».
- **Atelier, trouvé** :
  1. `.simplifier x/x avec` (rien après) → `e·a·c·v·x/x` : le motif exige une espace après le mot,
     le refus « Il manque ce qui suit « avec ». » n'est jamais atteint.
  2. `.dériver ln(x^2) avec x > 0` → refus générique « Je n'ai pas su lire cette expression ».
  3. `.simplifier sqrt(x^2) avec x ≥ 0` → `|x|` + « ne change rien ici » (l'hypothèse ne sert pas à
     ôter la valeur absolue) ; pareil `abs(x) avec x > 0`.

### Phase 0 — comportements proposés

- **H1 (nominal)** Le registre rend pour ces lignes la réponse de l'Atelier d'aujourd'hui (liste
  « conforme » ci-dessus) ; l'Atelier appelle le registre et n'ajoute que bouton, étapes, réglage.
- **H2 (limite)** Hypothèse qui ne suffit pas, inutile, ou expression jamais définie : écriture
  gardée + la note, rendue par le registre.
- **H3 (erreur)** Les refus de lecture viennent du registre, mêmes messages ; `avec` / `dans`
  sans rien après → « Il manque ce qui suit « avec ». » (trouvé 1 corrigé).
- **H4** Le registre reçoit le point décimal (`avec x ≠ 0.5`), l'Atelier traduit la virgule
  (règle R-point).

### Questions à David

- **Q-H1** La phrase « On peut simplifier davantage pour x ≠ 0 : ajoute « avec x ≠ 0 » » (ligne
  SANS hypothèse) : dite par le registre (donc aussi par la calculatrice) ou par l'Atelier seul ?
- **Q-H2** `.dériver ln(x^2) avec x > 0` : garder le refus générique, ou dire « « avec » se lit
  après une expression, `.simplifier`, `.factoriser`, `.développer` » ?
- **Q-H3** `.simplifier sqrt(x^2) avec x ≥ 0` → `|x|` aujourd'hui : laisser (registre des écarts)
  ou viser `x` dans ce chantier ?
- **Q-H4** Le module partagé : `src/lib/mathAST/hypotheses/` (lecture + décision), le calcul sous
  condition à côté de `pedagogical-simplify/keep-domain.ts` ?

### Réponses de David (2026-11-29)

- **Q-H1 → registre** (« je valide tout sauf Q-H2 ») : la phrase « On peut simplifier davantage
  pour x ≠ 0 : ajoute « avec x ≠ 0 » » vient du registre ; bouton et réglage restent à l'Atelier.
- **Q-H3 → registre des écarts**, pas ce chantier : `.simplifier sqrt(x^2) avec x ≥ 0` → `|x|`,
  avec `.dériver abs(x) avec x > 0` (refus) et `.dériver sqrt(x^2) avec x > 0` (`x/|x|`).
- **Q-H4 → validé** : `src/lib/mathAST/hypotheses/` (lecture, décision) ; calcul sous condition à
  côté de `pedagogical-simplify/keep-domain.ts`.
- **Q-H2 → refusée telle que posée** (« pourquoi .dériver ne devrait pas accepter avec ? »).
  Mesuré : `.dériver` simplifie sans rien dire (S3, « le domaine de f est acquis pour f′ ») :
  `x/x` → 0, `(x^2-1)/(x+1)` → 1, `ln(x)-ln(x)` → 0, `e^(ln(x))` → 1 ; `sqrt(x)` → `1/(2√x)`,
  `1/x` → `−1/x²`, `sqrt(x^2)` → `x/|x|` (la restriction se lit encore) ; `abs(x)` refusé.
  **Tranché (choix A)** :
  - `.dériver` lit `avec` / `dans` (mêmes refus de lecture). Pas d'extension à `.intégrer`,
    `.taylor`, `.variations`, `.domaine` dans ce chantier (non mesurées ; non tranché par David,
    seulement ma recommandation — à reposer si le sujet revient).
  - La dérivée reste simplifiée ; quand la réponse a EFFACÉ une restriction de f, elle la dit, à
    la forme du bouton : `.dériver (x^2-1)/(x+1)` → `1, pour x ≠ −1` ; `.dériver x/x` →
    `0, pour x ≠ 0`. Avec l'hypothèse qui la garantit (`avec x ≠ -1`) → `1` seul.
  - Inchangées : les dérivées dont l'écriture montre encore la restriction (`sqrt(x)`, `1/x`,
    `x*ln(x)`) ; les 23 lignes `deriver-*` du corpus ne doivent pas bouger (à vérifier par test).
  - À mesurer avant de coder : le coût de la comparaison de domaines (`domainChanges`) sur
    `.dériver` ; le dire à David s'il est plus gros que prévu.

### Mesure du choix A sur `.dériver` (sonde du 2026-11-29, supprimée)

`domainChanges(f, f′)` sur 53 lignes (30 sondées + les 23 `deriver-*` du corpus), < 3 ms par ligne.

- **La règle tient en un champ** : conditions non vides et `narrows: false` = restriction effacée,
  à dire ; `narrows: true` = l'écriture de f′ la montre encore (`sqrt(x)` → `1/(2√x)`,
  `sqrt(x^2)`, `sqrt(x^2-1)`), rien à dire.
- **Les 23 `deriver-*` ne bougent pas** (seule `sqrt(x)` a une condition, `narrows: true`).
- **Effacées, comme prévu** : `x/x` (x ≠ 0), `(x^2-1)/(x+1)` (x ≠ −1), `ln(x)-ln(x)` (x > 0),
  `e^(ln(x))` (x > 0), `ln(x)/ln(x)` (x > 0, x ≠ 1), `1/(x-1)-1/(x-1)` (x ≠ 1),
  `(x^2-4)/(x-2)+ln(x)` → `1 + 1/x` (x > 0, x ≠ 2), `x/x+y/y` (x ≠ 0, y ≠ 0).
- **⚠️ Non annoncé à David, lignes COURANTES touchées** : le logarithme. `ln(x)` → `1/x`
  (x > 0), `ln(3x)` → `1/x` (x > 0), `ln(2x+1)` → `2/(2x+1)` (x > −1/2),
  `ln(x-1)-ln(x+1)` (x > 1) : `1/x` existe pour x < 0, f non. Pas touchées : `x*ln(x)`,
  `ln(x)/x`, `x^2*ln(x)`, `ln(x)^2`, `e^x*ln(x)` (un `ln` reste dans f′), `ln(x^2)`, `ln(x^2+1)`.
  **Q-H5 posée à David** : `.dériver ln(x)` → `1/x, pour x > 0`, ou `1/x` seul ?

**Q-H5 → choix 1** (David, 2026-11-29) : `.dériver ln(x)` → `1/x, pour x > 0` ; une seule règle,
pas d'exception pour le logarithme ; `.dériver ln(x) avec x > 0` → `1/x` seul.

### Corpus des hypothèses — 18 lignes proposées à David (2026-11-29, À VALIDER)

Présentées dans la conversation (précédent : 8 lignes de la frontière de la virgule). Attendus de
1 à 12 = l'Atelier d'aujourd'hui (sonde), sauf 10 (bug corrigé) ; 13 à 18 = choix A et Q-H5.

1. `x/x avec x ≠ 0` → `1`
2. `.simplifier (x^2-1)/(x+1) avec x ≠ -1` → `x − 1`
3. `.simplifier ln(x^2) avec x > 0` → `2 ln(x)`
4. `.simplifier ln(x^2) avec x > 1` → `2 ln(x)`
5. `.simplifier ln(x)-ln(x) dans ]0;+∞[` → `0`
6. `x/x+y/y avec x > 0 et y ≠ 0` → `2`
7. `.simplifier x/x avec x > -1` → `x/x` + « x > -1 ne garantit pas x ≠ 0 : la ligne garde
   l'écriture. »
8. `.simplifier 2x+3x avec x > 0` → `5x` + « « x > 0 » ne change rien ici. »
9. `.simplifier x/x` → `x/x` + « On peut simplifier davantage pour x ≠ 0 : ajoute « avec x ≠ 0 »
   (ou « dans ℝ \ {0} »). »
10. `.simplifier x/x avec` → refus « Il manque ce qui suit « avec ». »
11. `.simplifier x/x avec x > 0 et x < 5 ou x > 9` → refus « « et » et « ou » ensemble ne se
    lisent pas : écris l'ensemble avec des intervalles, ∪ et ∩ (…). »
12. `.simplifier x/x+y/y dans ]0;+∞[` → refus « « dans » vaut pour une seule lettre : avec
    plusieurs, écris par exemple « avec x > 0 et y ≠ 0 ». »
13. `.dériver (x^2-1)/(x+1)` → `1, pour x ≠ −1`
14. `.dériver (x^2-1)/(x+1) avec x ≠ -1` → `1`
15. `.dériver ln(x)` → `1/x, pour x > 0`
16. `.dériver ln(x) avec x > 0` → `1/x`
17. `.dériver ln(2x+1)` → `2/(2x+1), pour x > −1/2`
18. `.dériver x/x avec x > -1` → `0, pour x ≠ 0`, sans note (la mention dit déjà ce qui manque) —
    comportement PROPOSÉ, jamais mesuré ni tranché.

**→ Les 18 lignes validées par David le 2026-11-29 (« je valide tout »)**, ligne 18 comprise
(`.dériver x/x avec x > -1` → `0, pour x ≠ 0`, sans note) — NE PAS reposer.

**Découpage de l'écriture** (deux PR, même worktree `ubumaths-wt-registre-reference-hypotheses`) :

- **PR H-a** — lignes 1 à 12 : `mathAST/hypotheses/` (lecture, décision), calcul sous condition à
  côté de `keep-domain.ts`, champ de note dans `CommandResult`, `.simplifier` et l'expression nue
  du registre lisent `avec` / `dans`, l'Atelier appelle le registre ; bug de la ligne 10.
- **PR H-b** — lignes 13 à 18 : `.dériver` lit `avec` / `dans` et dit la restriction effacée.

## PR H-a — le registre lit `avec` / `dans` (2026-11-29)

Worktree `ubumaths-wt-registre-reference-hypotheses`, branche `feat/registre-reference-hypotheses`.

- **Descendu** : `atelier/hypotheses.ts` → `mathAST/hypotheses/index.ts` (`git mv`), plus
  `hypothesisVerdict` (appliquée / inutile / jamais définie / insuffisante, et la note) ; le calcul
  de `atelier/domain-guard.ts` → `mathAST/pedagogical-simplify/under-condition.ts`
  (`UnderCondition`, `guardedKeepingDomain`, `tidyFurtherKeepingDomain`, `literalKeepingDomain`,
  `engineUnderCondition`, `simplifyUnderCondition`). `domain-guard.ts` ne garde que le bouton.
- **Registre** : `WebReplEngine.execute` coupe l'hypothèse avant toute lecture
  (`executeUnderHypotheses`), pour `.simplify` et une expression seule sans `=` ; champs `note` et
  `underCondition` de `ReplExecutionResult` ; l'expression à lettres passe par
  `literalKeepingDomain` (le calcul de l'Atelier). Sans hypothèse : `note` = « On peut simplifier
  davantage … » (Q-H1).
- **Atelier** : `withHypotheses` appelle `hypothesisVerdict` ; même calcul, mêmes phrases. Il
  coupe toujours la ligne lui-même (il lit l'expression avant d'appeler le registre) : modèle de
  la PR 2a (même calcul, garde par test), pas « l'Atelier envoie l'hypothèse au registre ».
- **Bug de la ligne 10** : le motif lit `avec` / `dans` en fin de ligne → « Il manque ce qui
  suit « avec ». » (Atelier et registre).
- **Corpus** : groupe « hypothèses », 12 lignes ; champ `message` (la phrase d'à côté), statut
  `note` du juge. Registre et Atelier justes sur les 12, aucune « connue fausse ».
- **Preuve rouge** : la sonde du 2026-11-29 sur `main` (§ Étape H — étude) — le registre rendait
  `e·a·c·v·x²/x ≠ 0` ou refusait `]` sur ces lignes. Les tests ont été écrits après le code du
  registre : pas de rouge rejoué sur la branche.
- **Garde** `cli/web/__tests__/hypotheses.test.ts` : 12 limites (point décimal, porte à la
  virgule, alias, `.solve` garde son `dans`) et 31 lignes « le registre répond comme l'Atelier »
  (réponse ET note). Piège : `.s` est `.solve`, pas `.simplify`.
- **Tests** : `src/lib/atelier`, `mathAST/cli`, `pedagogical-simplify`, `tidy` : 346 fichiers,
  11 719 tests verts ; `check:incremental` 0 erreur.
- **Non fait, dit** : le registre ne dit pas la phrase « pour simplifier, écris « .simplifier … » »
  d'une expression seule (il dit « ne change rien ici ») — elle cite une commande de l'Atelier.

### Revue de la PR H-a (`code-reviewer` Opus, 2026-11-29)

Aucun bloquant. Comparé : 39 lignes de l'Atelier avant / après (seule différence, voulue : `x/x
avec` refusé) ; 786 lignes du registre avant / après (hors notes, seules les lignes à `avec`
changent ; `x/x + ln(x)` → `1 + ln(x)`, comme l'Atelier).

- **Corrigé** : (1) la porte (`writeTyped`) ne traduisait pas `note` ni `underCondition.answer` :
  `executeTyped('.simplify x/x avec x ≠ 0,5')` citait `x ≠ 0.5` ; (2) `y <- x/x avec x ≠ 0` était
  coupée comme une hypothèse (`ASSIGNMENT_ARROW`) ; (5) `.simplify` calculait deux fois le moteur
  pédagogique : `simplifyWithCondition` rend réponse et condition d'un seul calcul ; (6)
  `tidyFurther` de `domain-guard.ts`, sans appelant, retiré.
- **Laissé, dit** : (3) la note « inutile » d'une expression seule diffère de l'Atelier (« ne
  change rien ici. » contre « … pour simplifier, écris « .simplifier … » ») — prévu ; (4) sous
  hypothèse appliquée, `output` (texte du terminal) est la réponse seule, sans le bloc
  « Simplified: … » — à reprendre à l'étape 4 (`pnpm math`) ; (7) `\text{ avec }` en LaTeX : refus
  dans les deux cas, message peu clair.
- **Vu en route, antérieur** : `0,5x/x avec x ≠ 0` → `1/2` (Atelier et registre), alors que
  `domain-guard` disait « un décimal tapé reste décimal ». Non traité.

## PR H-b — `.dériver` dit la restriction effacée, lit `avec` / `dans` (2026-11-29)

Worktree `ubumaths-wt-registre-reference-deriver`, branche `feat/registre-reference-deriver-avec`.

- **Règle** (`erasedRestriction`, `pedagogical-simplify/under-condition.ts`) : `domainChanges(f,
f′)` rend des conditions et `narrows: false` → dites avec la réponse, à la forme du bouton
  (`answerForConditions`, partagée avec `domain-guard.ts`). Toutes les conditions perdues sont
  dites (`ln(x)/ln(x)` → `0, pour x > 0 et x ≠ 1`).
- **Registre** : `DiffCommand` met la mention dans `answer` et dans la sortie texte, et rend le
  champ `restriction` (conditions, dérivée seule). `WebReplEngine` : `diff` rejoint les commandes à
  hypothèse ; `derivativeUnder` ôte les conditions que l'hypothèse garantit (`conditionsLeft`,
  `mathAST/hypotheses`), garde les autres, sans note. La variable tapée (`; y`, `pour t`) est lue
  avant l'hypothèse, `dans` vaut pour elle. La porte écrit `restriction.answer` à la virgule.
- **Atelier** : `hypothesisOf` lit l'hypothèse de `.dériver`, `derivativeUnder` (`calcul.ts`) refait
  le même tri ; la ligne garde ses étapes (qui aboutissent à la dérivée seule) et sa saisie
  entière. Le bouton « Dériver » d'une carte dit la même mention ; la carte `f′` non.
- **Corpus** : `hypotheses-13` à `18` ; le juge lit « réponse, pour condition » (statut
  `condition`). Registre et Atelier justes sur les 6, aucune « connue fausse ».
- **Preuve rouge** : corpus et tests écrits avant le code — 33 tests rouges (12 du corpus, 21 de
  `hypotheses.test.ts`), puis verts.
- **Tests existants adaptés** (prévu par Q-H5) : `deriver-registre.test.ts` compare la dernière
  étape à la dérivée seule (`restriction.answer`) ; `diff-tidy`, `diff-variable` (`ln` : « , pour
  x > 0 » dans la sortie texte) ; `carte-derivee-forme-finale` (bouton avec mention, carte sans).
- **Tests** : `src/lib/atelier`, `mathAST/cli`, `pedagogical-simplify`, `tidy`, `hypotheses` : 346
  fichiers, 11 768 verts ; `check:incremental` 0 erreur ; cliquet tenu.
- **Vu à l'écran** : `e2e/verifs/atelier-deriver-restriction.spec.ts` (Chrome), captures lues :
  « 1/x, pour x > 0 » se lit sur la ligne.
- **Doc** : `systeme/atelier.md`, `atelier-syntaxe.md`, `mathast/README.md`,
  `mathast/panel-simplifications.md`.

### Revue de la PR H-b (`code-reviewer` Opus, 2026-11-29)

Aucune mention fausse sur ~110 lignes sondées (quotients, ln, racines, hypothèses partielles,
autres variables, porte à virgule) ; registre et Atelier identiques.

- **Corrigé** : `.def f(x) = ln(x)` puis `.diff f(x)` ne disait rien (le domaine était lu sur
  l'appel `f(x)`) : la formule est dépliée avant la comparaison (`unfolded`, `diff.command.ts`).
- **Laissé, dit** : `.diff sin(x°)/sin(x°)` écrit la condition en radians (`sin(πx/180) ≠ 0`),
  comme f′ l'était déjà ; le bouton « Dériver » ne passe pas l'ensemble d'une fonction posée
  `sur [1;5]` (elle dirait encore « pour x > 0 » — non vérifié).

### Questions à David (PR H-b)

1. `.dériver ln(sin(x)+2)` → `cos(x)/(sin(x)+2), pour sin(x) + 2 > 0` : condition vraie mais
   toujours vraie (le moteur ne sait pas que sin(x) + 2 > 0). La règle validée est appliquée telle
   quelle ; la mesure du choix A ne l'avait pas vu. Paramètres : `ln(ax+b)` → « pour ax + b > 0 »,
   `e^(kx)/k` → « pour k ≠ 0 ».
2. Hypothèse sans effet (`.dériver x^2 avec x > 0`) : rien n'est dit (pas de « ne change rien
   ici ») — choix par défaut, dans la ligne de la ligne 18 (« sans note »).
3. La carte `f′` de f(x) = (x²−1)/(x+1) montre `1`, sans la restriction (antérieur).

### Réponses de David (PR H-b, 2026-11-29 : « je valide »)

1. **Condition toujours vraie → la taire**, par le moteur (sin et cos bornés), dans une petite PR
   à part avec revue Opus ; les conditions sur un paramètre (`ax + b > 0`, `k ≠ 0`) restent dites.
2. **Hypothèse sans effet sur `.dériver` → ne rien dire** (comportement livré).
3. **Carte `f′` → pas maintenant** : écart D46 ; `√(x²) avec x ≥ 0` : écart V151 (inscrits).

**CI de #3422** : premier passage rouge (`derivatives-oracle.test.ts` relisait « , pour x > 0 »),
corrigé dans le test (`derivativeAlone`) ; suite serveur entière verte en local (72 809 tests).

## PR « condition toujours vraie » — sin et cos bornés (2026-11-29)

Réponse 1 de David à la PR H-b. Aucune question nouvelle.

- **Où** : `tidy/sign.ts` (`isPositive`, `isNonNegative`, `cannotVanish`) demande, quand la
  structure ne conclut pas, les bornes de `tidy/bounds.ts` (`exactBounds`) : sin et cos dans
  [−1 ; 1], sommes, différences, produits, quotients à dénominateur de signe strict, puissances
  entières de 1 à 16, `abs`, `\sin^2`. Calcul en **rationnels exacts**.
- **Effets** : `.dériver ln(sin(x)+2)` → dérivée seule ; `.simplifier (sin(x)+2)/(sin(x)+2)` → 1,
  `(cos(x)−3)/(cos(x)−3)` → 1, `ln(sin(x)+2) − ln(sin(x)+2)` → 0, `√(1+cos(x)) − √(1+cos(x))` → 0,
  sans note ni bouton ; registre et Atelier.
- **Reste dit** : borne touchée (`sin(x) + 1 > 0`, `cos(x) − 1 ≠ 0`), paramètre hors du sinus
  (`a·sin(x) + 2`, `sin(x) + a`), plusieurs lettres (`sin(x) + y`).
- **Limite assumée** : une constante qui n'est pas un rationnel (`sin(x) + π`, `sin(x) + √2`)
  ne prouve rien, la condition reste dite (prudence ; pas de cas réel d'élève relevé).
- **Corpus** : `hypotheses-19` (`.dériver ln(sin(x)+2)`), `hypotheses-20` (`ln(sin(x)+1)`, la
  condition reste).
- **Tests** : `tidy/__tests__/tidy-bornes-sin-cos.test.ts`,
  `cli/web/__tests__/condition-toujours-vraie.test.ts` (rouges avant : 23 échecs), vérif à l'écran
  `e2e/verifs/atelier-deriver-restriction.spec.ts` (3 tests verts, capture regardée : la dérivée
  seule, sans « pour »).
- **Doc** : `docs/systeme/mathast/tidy-spec.md` (S3).

### Revue (`code-reviewer` Opus, 2026-11-29)

- **Corrigé** : la première version réutilisait `structuralBounds` (`limits/bounded.ts`, en
  flottants) ; `√(sin(x) + 1 − 10⁻²⁰)` était lu « défini partout » (`1 − 1e-20 === 1`). D'où
  `tidy/bounds.ts` en rationnels exacts ; les trois entrées de la revue sont dans les tests.
- **Sondé sans défaut** : plusieurs variables, paramètres, `i`, `∞`, `arcsin`, `1/sin(x)`,
  puissances négatives et fractionnaires, `tan`, `sin(x)/x`, appelants (`collect.ts`,
  `conditions.ts`, `final-form.ts`), pas de cycle d'import.
- **Laissé** : `tidy` et `tidyWithConditions` ne s'accordent pas toujours sur des cas à 10⁻²⁰
  (antérieur, aucune sortie fausse) ; pas de cache des bornes par nœud (19 ms sur une somme de
  14 sinus).

## Q1 — `.factoriser` / `.développer` — phase 0 (2026-11-29, validée par David)

Première famille de l'étape 3 (Q1, validée le 2026-11-01 : `factoriser`, `développer`, `limite`,
`réciproque`, `f(x) = …`, une PR par famille). Lu : `atelier/factor-steps.ts`, `atelier/expand.ts`,
`calcul.ts` (`runAtelierCommand`, `runExpandCommand`), `cli/commands/simplify.command.ts`.

### Aujourd'hui

Le registre n'a ni `factor` ni `expand` (« Commande inconnue »). L'Atelier sert les deux seul :
`factorSteps` (intention `factoriser` de `pedagogical-simplify`, domaine gardé) et
`expandExpression` (`explainExpansion`). Réponse et étapes sortent du même appel.

### Sonde (vitest jetable, `runInput`, 59 lignes, supprimée)

- **Réponses** : `x^2-4` → `(x−2)(x+2)` · `3x+6` → `3(x+2)` · `x^2+2x+1` → `(x+1)²` ·
  `x^2-5x+6` → `(x−2)(x−3)` · `4x^2-9` → `(2x−3)(2x+3)` · `2x^2-8` → `2(x−2)(x+2)` ·
  `(x+1)(x+2)+(x+1)(x-3)` → `(2x−1)(x+1)` · `x^3-x` → `x(x−1)(x+1)` · `9x^2-12x+4` → `(3x−2)²` ·
  `2x^2+3x-2` → `(2x−1)(x+2)` · `x^2-2` → `(x−√2)(x+√2)` · `x*e^x+e^x` → `(x+1)eˣ` ·
  `a*b+a*c` → `a(b+c)` · `x^4-1` → `(x−1)(x+1)(x²+1)`.
  `.développer (2x-1)(x+3)` → `2x²+5x−3` · `(x+1)^2` → `x²+2x+1` · `(a+b)^2` → `a²+2ab+b²` ·
  `(x-3)(x+3)` → `x²−9` · `3(x+2)` → `3x+6` · `(x+1)^3` → `x³+3x²+3x+1` · `x(x+1)-2(x-3)` →
  `x²−x+6` · `-(x-2)` → `−x+2` · `(x+1)(x+2)(x+3)` → `x³+6x²+11x+6` · `(sqrt(2)+1)^2` → `3+2√2` ·
  `e^x(e^x+1)` → `e^{2x}+eˣ` · `(2x+1)^2-(x-3)^2` → `3x²+10x−8` · `(0.5x+1)^2` → `0,25x²+x+1` ·
  `(1/2x+3)^2` → `¼x²+3x+9` · `sin(x)(1+cos(x))` → `sin(x)+cos(x)sin(x)`.
- **Une phrase, pas de réponse (ligne non rouge)** : `.factoriser x^2+1`, `x^2+x+1`, `0.5x+1` →
  « Je ne sais pas factoriser « … ». » · `(x+1)(x-1)`, `6` → « « … » n'est pas une somme : il n'y a
  rien à factoriser. » · `.développer 2x+3`, `5` → « « … » est déjà développée et réduite. » ·
  `(x+1)/(x-1)` → « Il n'y a rien à développer dans « … ». » · `(x+1)^n` → « … l'exposant n'est pas
  un nombre. » · `(x+1)^2000` → « … le calcul serait trop long. ».
- **Domaine gardé** : `.factoriser (x^2-x)/x` → `x(x−1)/x` + « On peut simplifier davantage pour
  x ≠ 0 : ajoute « avec x ≠ 0 » » ; `.développer x(1/x-1)` → `−x + x/x` + la même phrase ;
  `.développer x(1/x-1) avec x ≠ 0` → `−x+1` ; `… avec x > 0` sans effet → « « x > 0 » ne change
  rien ici. ».
- **Refus** : ligne vide (« Il manque l'expression à … ») ; `.factoriser 2x<4` ;
  `.développer (x+1)^2=4` et `2x<4` (« On développe une expression, pas une (in)équation. Pour la
  résoudre : .résoudre … »).
- **Trouvé** :
  1. `.factoriser 3x+6=0` → `3(x+2)=0` (accepté), alors que `.développer (x+1)^2=4` est refusé.
  2. `.développer (x+1)(x-1)/(x+1)` → `(x²−1)/(x+1)`, sans la phrase « on peut simplifier
     davantage pour x ≠ −1 » (que `.simplifier` propose pour la même fraction).
  3. `.développer x(1/x-1) avec x ≠ 0` : la ligne affiche `−x+1` mais son texte (historique,
     export) dit encore `-x+x/x`, et il n'y a pas d'étapes.

### Comportements proposés

- **FD1 (nominal)** Le registre connaît `.factoriser` (`factor`) et `.développer` (`expand`) et
  rend la réponse de l'Atelier d'aujourd'hui (liste « Réponses »). L'Atelier demande la réponse au
  registre et n'ajoute que les étapes, le bouton et le réglage ; un test garde que les étapes
  finissent sur la réponse du registre (R5).
- **FD2 (limite)** Rien à faire ou pas su : le registre rend la même phrase qu'aujourd'hui, sans
  réponse, et ce n'est pas un refus (la ligne de l'Atelier reste non rouge).
- **FD3 (limite)** Domaine gardé, `avec` / `dans` lus par le registre comme pour `.simplifier`
  (mêmes notes, mêmes refus de lecture).
- **FD4 (limite)** Décimaux : le registre reçoit et rend le point (`0.25x²+x+1`), l'Atelier
  affiche la virgule (règle R-point) ; le mode décimal de la session est lu par `.développer`.
- **FD5 (erreur)** Mêmes refus, mêmes messages, venus du registre ; un message qui cite la ligne
  la cite telle que tapée.
- **FD6** Trouvé 3 corrigé dans cette PR (le texte de la ligne suit la réponse affichée).

### Questions à David

- **Q-FD1** `.factoriser 3x+6=0` répond `3(x+2)=0`, `.développer (x+1)^2=4` refuse. Laisser les
  deux comme aujourd'hui, ou faire pareil des deux côtés (et alors lequel) ?
- **Q-FD2** `.développer (x+1)(x-1)/(x+1)` ne dit pas qu'on peut simplifier pour x ≠ −1 : registre
  des écarts, ou à corriger ici ?

### Corpus — 24 lignes (validées par David le 2026-11-29)

`.factoriser` : `x^2-4` → `(x-2)(x+2)` · `3x+6` → `3(x+2)` · `x^2+2x+1` → `(x+1)^2` ·
`x^2-5x+6` → `(x-2)(x-3)` · `4x^2-9` → `(2x-3)(2x+3)` · `2x^2-8` → `2(x-2)(x+2)` ·
`(x+1)(x+2)+(x+1)(x-3)` → `(2x-1)(x+1)` · `x^3-x` → `x(x-1)(x+1)` · `x*e^x+e^x` → `(x+1)e^x` ·
`x^2+1` → phrase « Je ne sais pas factoriser « x^2+1 ». » · `(x+1)(x-1)` → phrase « … n'est pas
une somme : il n'y a rien à factoriser. » · `(x^2-x)/x` → `x(x-1)/x` + phrase « On peut simplifier
davantage pour x ≠ 0 … ».

`.développer` : `(2x-1)(x+3)` → `2x^2+5x-3` · `(x+1)^2` → `x^2+2x+1` · `(a+b)^2` →
`a^2+2ab+b^2` · `(x-3)(x+3)` → `x^2-9` · `3(x+2)` → `3x+6` · `(x+1)^3` → `x^3+3x^2+3x+1` ·
`x(x+1)-2(x-3)` → `x^2-x+6` · `(2x+1)^2-(x-3)^2` → `3x^2+10x-8` · `(0.5x+1)^2` → `0.25x^2+x+1` ·
`2x+3` → phrase « « 2x+3 » est déjà développée et réduite. » · `(x+1)^2=4` → refus « On développe
une expression, pas une équation. Pour la résoudre : .résoudre (x+1)^2=4 » ·
`x(1/x-1) avec x ≠ 0` → `-x+1`.

### Réponses de David (2026-11-29 : « je valide », sur mes recos)

- Comportements FD1 à FD6 et les 24 lignes de corpus : validés.
- **Q-FD1 → laisser les deux comme aujourd'hui** : `.factoriser 3x+6=0` → `3(x+2)=0`,
  `.développer (x+1)^2=4` refusé. L'aligner serait une décision à part.
- **Q-FD2 → registre des écarts** : V152 (`.développer (x+1)(x-1)/(x+1)` sans la phrase).

### Écriture (2026-11-29)

- **Calcul commun** : `mathAST/pedagogical-simplify/factor-answer.ts` (`factorAnswer`) et
  `expand-answer.ts` (`expandAnswer`), descendus de `atelier/factor-steps.ts` et
  `atelier/expand.ts` sans changer une phrase. Ils reçoivent l'arbre déjà lu et rendent la
  réponse, la phrase ou le refus, plus la simplification sous condition (`UnderCondition`).
- **Registre** : commandes `factor` et `expand` (`cli/commands/`), `requiresAst = false` (la
  commande dit elle-même « n'est pas une expression valide »), refus `INPUT_REFUSED` ajouté à
  `ErrorCode`. Tapée seule, la commande est refusée même s'il reste une « dernière expression »
  dans le terminal. `expand` lit le mode décimal de la session. `factor` et `expand` ajoutés à
  `HYPOTHESIS_COMMANDS` du moteur web : `avec` / `dans` et la note « On peut simplifier
  davantage » viennent du registre.
- **Atelier** : appelle le même calcul (comme #3415 pour `avec` / `dans`), y ajoute le résumé des
  étapes et le bouton (`conditionAlternative`, qui remplace `domainAlternative`). Il ne passe pas
  par `engine.execute` : il substitue les noms d'objets et cite la ligne tapée avant.
- **Phrase sans réponse** : `success: true`, pas d'`answer`, la phrase dans `output`. Corpus :
  champ `phrase: true` (`attendu` = la phrase), jugé dans `compare.ts`.
- **Trouvé 3 corrigé** : `withHypotheses` (`calcul.ts`) écrit le texte de la ligne d'après la
  réponse sous hypothèse (`-x+1`, plus `-x+x/x`).
- **Tests** : corpus (24 lignes, rouges côté registre avant le code : « Commande inconnue ») ;
  `atelier/__tests__/factoriser-developper-registre.test.ts` (61 lignes de la sonde : même
  réponse, même phrase, même refus, même note des deux côtés ; étapes qui finissent sur la
  réponse ; registre seul : commande nue, mode décimal, hypothèses). Suite serveur entière :
  73 123 verts ; `check:incremental` 0 erreur.
- **Rendu à l'écran** : inchangé par construction (l'Atelier garde son chemin, le test compare
  son `latex` à la réponse du registre) ; pas de page revue.

### Fusion de `main` et revue (2026-11-29)

- **Fusion** : #3432 (écart V80) avait changé `factorSteps` sur `main` pendant l'écriture (bouton
  par `engineAlternative`, étapes passées par `collapseRepeats`). Reporté dans le calcul commun :
  `factorAnswer` appelle `engineUnderCondition`, `rawSteps` de la condition devient optionnel
  (absent quand les étapes ne valent pas sous la condition), l'Atelier garde `collapseRepeats`.
- **Revue** (`code-reviewer` Opus) : ni bloquant ni « à corriger », quatre mineurs.
  1. `expandExpression` : bouton et résumé n'étaient plus sous `try` → remis (un refus, jamais
     une ligne absente). **Corrigé.**
  2. Le juge du corpus ne lisait pas `message` sur une ligne `phrase` → note portée par
     `sans-reponse`, jugée ; test dans `compare.test.ts`. **Corrigé.**
  3. Le correctif `output` de `withHypotheses` ne vaut que pour une commande : une expression
     tapée (`x/x avec x ≠ 0`) garde `output: "x/x"` sous `latex: "1"`. Antérieur, **laissé**.
  4. Le registre resserre les espaces de la ligne citée (`2x  +  3` → « 2x + 3 »), pas
     l'Atelier. **Laissé** (aucun effet sur une ligne tapée normalement).
- Le test de parité compare deux appels au même calcul : ce sont les anciens tests de l'Atelier
  (`factoriser-commande`, `developper-commande`, `domaine-garde*`), verts, qui montrent que le
  déplacement n'a rien changé.

## Q1 — `.limite` — phase 0 (2026-11-29, validée par David le 2026-11-30)

Deuxième famille de l'étape 3. Lu : `atelier/limit.ts` (831 lignes : lecture de `EXPR en POINT`,
calcul par `evaluateLimit`, phrases, formule), `atelier/limit-steps.ts`, `calcul.ts` (branche
`known.name === 'limit'`), `cli/commands/factor.command.ts` (modèle de #3434).

### Aujourd'hui

Le registre n'a pas `limit` (« Commande inconnue »). L'Atelier sert `.limite` seul, par
`limitCommand`, qui mêle ce qui est du calcul (lire le point et le côté, deviner la lettre,
`evaluateLimit`, condition sur un paramètre, phrases « Pas de limite » / « Je ne sais pas ») et ce
qui est de l'Atelier (fonction ou suite citée par son nom, ensemble choisi `sur [0;+∞[`, valeur
`a`, étapes « Comment ? »).

### Sonde (vitest jetable, `runInput`, 108 lignes, supprimée)

- **Valeurs** : `(x^2-1)/(x-1) en 1` → 2 · `sin(x)/x en 0` → 1 · `1/x en 0+` → +∞ · `en 0-` → −∞ ·
  `en +∞`, `+inf`, `inf`, `-inf` → 0 · `1/x^2 en 0` → +∞ · `e^x en -∞` → 0 · `e^x/x en +∞` → +∞ ·
  `ln(x) en 0` → −∞ (la ligne écrit x → 0⁺) · `x*ln(x) en 0` → 0 (0⁺) · `ln(x)/x en +∞` → 0 ·
  `(1+1/x)^x en +∞` → e · `(2x^2+1)/(x^2-3) en +∞` → 2 · `x^2-x en +∞` → +∞ ·
  `sqrt(x+1)-sqrt(x) en +∞` → 0 · `(e^x-1)/x en 0` → 1 · `(1-cos(x))/x^2 en 0` → 1/2 ·
  `(x+1)/(x^2-1) en -1` → −1/2 · `tan(x) en π/2-` → +∞ · `x^2+1 en 3` → 10 · `t^2+1 en t=2` → 5 ·
  `1/x en 0,5` → 2 · `sqrt(x) en 0` → 0 (0⁺) · `x^x en 0+` → 1.
- **Côtés** : `0+`, `0^+`, `0 à droite`, `0 a gauche` lus pareil.
- **Paramètre** : `a*x en 0` → 0 · `sin(k*x)/x en 0` → k · `x^2+k*x en 0+` → 0 ·
  `1/(x^2+k) en 0` → `1/k, pour k ≠ 0` · `tan(x+k) en 0` → `tan(k), pour k ≠ π/2+nπ, n ∈ ℤ` ·
  `e^(a*x) en +∞`, `x/(k*x+1) en +∞` → « Je ne sais pas calculer cette limite : elle peut dépendre
  du signe de a. » (phrase, ligne non rouge).
- **Pas de limite (phrase, ligne non rouge)** : `1/x en 0`, `(3x+1)/(x-2) en 2`,
  `tan(x) en \pi/2` → « Pas de limite en 0 : à gauche -∞, à droite +∞. » · `abs(x)/x en 0` →
  « … à gauche -1, à droite 1. » · `sin(x) en +∞`, `sin(1/x) en 0` → « … l'expression oscille sans
  se rapprocher d'aucune valeur. » · `sqrt(x) en -1` → « … n'est pas définie au voisinage de
  -1. » · `sqrt(x) en 0-` → « … n'est pas définie à gauche de 0. ».
- **Refus** : `.limite`, `.limite en 0` (« Il manque l'expression … ») · `.limite 1/x`,
  `1/x en` (« Il manque le point … ») · `en +∞ à droite` (« À l'infini, pas de côté … ») ·
  `en ∞+`, `en a` sans valeur `a`, `en 1e3` (« Je n'ai pas su lire le point « … » … ») · `ln x`
  · `foo(x)` · `1/x en y=0` (« L'expression s'écrit avec x … ») · `a*t en 2` (« Plusieurs lettres
  … ») · `(x+1 en 0` (illisible) · `tan(x) en pi/2` (« Écris π avec \pi ou le symbole π. »).
- **Atelier seulement** : `f` citée (`lim f(x)`, `f'`, `f(t)`), suite (`u`, `u_n`, en +∞
  seulement, récurrente refusée), ensemble choisi (`f sur [0;+∞[` : `en 0` → 0⁺, `en -1` et
  `en -∞` refusés), valeur `a = 2` puis `en a`.
- **Trouvé** :
  1. `.limite x=2 en 0` → `lim x→0 x=2 = 0=2` ; `.limite x<2 en 0` → `… = 0<2`. Une équation est
     acceptée et la réponse n'a pas de sens.
  2. `.limite 1/x en 0 avec x > 0` (et `dans ]0;+∞[`) → « Je n'ai pas su lire le point « 0 avec
     x > 0 » … » : `avec` / `dans` ne sont pas lus par `.limite`, et le message ne le dit pas.
  3. `tan(x+k) en 0` : le TEXTE de la ligne écrit `k ≠ π:/2+nπ` (`:/` parasite) ; l'affichage est
     juste.

### Comportements proposés

- **L1 (nominal)** Le registre connaît `.limite` (`limit`) : même lecture de `EXPR en POINT`
  (côtés, infinis, `en x=1`), même calcul, mêmes valeurs que l'Atelier d'aujourd'hui. L'Atelier
  appelle ce calcul commun et garde ce qui lui est propre : noms de fonctions et de suites,
  ensemble choisi, valeurs, étapes, formule affichée. Un test garde que les étapes finissent sur
  la réponse du registre (R5).
- **L2 (nominal)** Forme de la réponse du registre → **Q-L1**.
- **L3 (limite)** « Pas de limite … » et « Je ne sais pas … » : une phrase sans réponse, pas un
  refus (comme FD2, champ `phrase` du corpus).
- **L4 (limite)** Paramètre : la condition suit la valeur (`1/k, pour k ≠ 0`), écrite comme les
  autres conditions du corpus.
- **L5 (limite)** Décimaux : le registre reçoit et rend le point, l'Atelier affiche la virgule.
- **L6 (erreur)** Mêmes refus, mêmes messages, venus du registre.
- **L7** Trouvé 3 corrigé dans cette PR (texte de la condition sans `:/`).

### Questions à David

- **Q-L1** Réponse du registre : la valeur seule (`2`, `+∞`) et l'Atelier garde sa formule autour
  (`lim x→1 … = 2`), ou la formule entière ? Reco : la valeur seule (comme `.dériver`, qui rend la
  dérivée et pas `f′(x) = …`) ; le texte de la ligne dit toujours la formule.
- **Q-L2** `.limite x=2 en 0` : refuser (« On cherche la limite d'une expression, pas d'une
  équation. ») dans cette PR, ou registre des écarts ? Reco : refuser ici.
- **Q-L3** `.limite 1/x en 0 avec x > 0` : laisser le refus d'aujourd'hui et l'inscrire au
  registre des écarts, ou autre chose ? Reco : écart (étendre `avec` est une décision à part).

### Corpus — 28 lignes (validées par David le 2026-11-30)

Valeurs : `(x^2-1)/(x-1) en 1` → `2` · `sin(x)/x en 0` → `1` · `1/x en 0+` → `+\infty` ·
`1/x en 0-` → `-\infty` · `1/x en +∞` → `0` · `1/x^2 en 0` → `+\infty` · `e^x en -∞` → `0` ·
`e^x/x en +∞` → `+\infty` · `ln(x) en 0` → `-\infty` · `x*ln(x) en 0` → `0` ·
`ln(x)/x en +∞` → `0` · `(1+1/x)^x en +∞` → `e` · `(2x^2+1)/(x^2-3) en +∞` → `2` ·
`x^2-x en +∞` → `+\infty` · `sqrt(x+1)-sqrt(x) en +∞` → `0` · `(1-cos(x))/x^2 en 0` →
`\frac{1}{2}` · `(x+1)/(x^2-1) en -1` → `-\frac{1}{2}` · `tan(x) en π/2-` → `+\infty` ·
`x^2+1 en 3` → `10` · `sin(k*x)/x en 0` → `k` · `1/(x^2+k) en 0` → `\frac{1}{k}`, pour `k ≠ 0`.

Phrases : `1/x en 0` → « Pas de limite en 0 : à gauche -∞, à droite +∞. » · `sin(x) en +∞` →
« Pas de limite en +∞ : l'expression oscille sans se rapprocher d'aucune valeur. » ·
`sqrt(x) en -1` → « Pas de limite en -1 : l'expression n'est pas définie au voisinage de -1. » ·
`e^(a*x) en +∞` → « Je ne sais pas calculer cette limite : elle peut dépendre du signe de a. ».

Refus : `.limite 1/x` → « Il manque le point : .limite 1/x en 0, par exemple. » ·
`1/x en +∞ à droite` → « À l'infini, pas de côté à préciser : .limite 1/x en +∞. » ·
`a*t en 2` → « Plusieurs lettres (« a », « t ») : écris la variable après « en », par exemple
« .limite … en t=2 ». ».

### Réponses de David (2026-11-30 : « je valide tout », sur mes recos)

- Comportements L1 à L7 et les 28 lignes de corpus : validés. `(x+1)/(x^2-1) en -1` → `−1/2`
  relue avec lui (forme 0/0, `1/(x−1)` après simplification).
- **Q-L1 → la valeur seule** (`2`, `+∞`) ; l'Atelier garde la formule autour, le texte de la
  ligne dit la formule.
- **Q-L2 → refuser dans cette PR** : « On cherche la limite d'une expression, pas d'une
  équation. ».
- **Q-L3 → registre des écarts** : `.limite 1/x en 0 avec x > 0` garde son refus d'aujourd'hui.

### Écriture (2026-11-30)

- **Calcul commun** : `mathAST/cli/core/limit-answer.ts`, descendu de `atelier/limit.ts` sans
  changer une phrase : `splitLimitLine`, `readLimitPoint`, `typedExpressionRefusal`,
  `limitLetter`, `expressionBody`, puis `concludeLimit`, qui rend la valeur (réponse brute,
  formule en texte et en LaTeX, côté imposé) ou une phrase (« Pas de limite … », « Je ne sais
  pas … », avec les deux limites latérales quand la phrase les écrit).
- **Registre** : commande `limit` (`cli/commands/limit.command.ts`), `requiresAst = false`.
  `answer` = la valeur seule (Q-L1), `output` = la formule en texte ; une phrase : `success:
true`, pas d'`answer`. Les fonctions (`.def`) et les valeurs (`a := 2`) de la session sont lues.
- **Atelier** : `limit.ts` (831 → ~330 lignes) garde la fonction ou la suite citée, l'ensemble
  choisi, la valeur lue après `en`, les étapes ; il appelle `concludeLimit` et écrit la formule.
- **Q-L2** : `relationRefusal`, dans le calcul commun (« On cherche la limite d'une expression,
  pas d'une équation. » / « … inéquation. »). **Q-L3** : écart V153, commité sur `main`.
- **L7** : `plainText` (`limits/parametric.ts`) écrit `/` et plus `:/` dans le texte d'une
  condition.
- **Corpus** : 28 lignes `limite-01` à `limite-28` ; `produce.ts` juge l'Atelier sur le membre de
  droite de sa formule, et lit « Pas de limite … » comme une phrase.
- **Différence gardée** : `.limite ln x en 0` → registre « Écris ln(x) avec des parenthèses. »,
  Atelier « « ln x » : écris ln(x) avec des parenthèses. » (règle V59, commune à toutes les
  commandes ; testée des deux côtés).
- **Tests** : `atelier/__tests__/limite-registre.test.ts` (66 lignes de la sonde en parité,
  Q-L1, L3, L4, Q-L2, L7, R5, ce qui reste à l'Atelier, registre seul). Preuve rouge : sans la
  commande enregistrée, 100 échecs (corpus + parité). Suite serveur entière : 73 404 verts (2
  dépassements de 5 s dans `scripts/__tests__`, verts rejoués seuls) ; `check:incremental` 0.
- **Rendu à l'écran** : inchangé par construction (formule de l'Atelier identique, gardée par
  `limite-commande.test.ts` et les tests d'étapes, non modifiés) ; pas de page revue.

### Revue (`code-reviewer` Opus, 2026-11-30)

Aucune régression de l'Atelier trouvée (comparé ligne à ligne à l'ancien `limitCommand`).

1. **À corriger, corrigé** : la commande du registre ne lisait pas les fonctions de la session :
   `.def h(x) = 1/x` puis `.limit h(x) en 0` répondait `h(0)`. `withSessionValues` remplace
   fonctions et valeurs avant le calcul ; deux tests.
2. **Mineur, corrigé** : une phrase rend maintenant l'expression lue en `ast` (le moteur
   reprenait sa lecture de toute la ligne, « en 0 » compris) ; un test.
3. **Mineur, corrigé** : commentaire d'en-tête d'`ATELIER_ONLY_COMMANDS`.
4. **Noté** : le test de parité compare deux appels au même calcul ; la non-régression de
   l'Atelier repose sur ses anciens tests (`limite-commande`, `limite-etapes*`,
   `limite-parametre-condition`), verts et non modifiés.

## Q1 — `.réciproque` — phase 0 (2026-11-30, À VALIDER)

Troisième famille de l'étape 3. Lu : `atelier/reciprocal.ts` (712 lignes : `reciprocalCommand`
lit `EXPR [sur I]` ou un nom de fonction, `computeReciprocal` de `mathAST/reciprocal/` calcule,
`outcomeOf` écrit formule, ensembles, étapes ; cartes `f⁻¹`, curseurs, `f⁻¹` citée à la volée),
`cli/commands/limit.command.ts` (modèle de #3441), `cli/commands/inv.command.ts`.

### Aujourd'hui

Le registre n'a pas `reciprocal` (« Commande inconnue »). Il a `inv` (réciproque donnée à la
main, jamais vérifiée ; Q4 du 2026-11-01 : à retirer). L'Atelier sert `.réciproque` seul.

### Sonde (vitest jetable, `runInput`, 74 lignes, supprimée)

- **Valeurs** (formule, puis `f⁻¹ : départ → arrivée`) : `2x+3` → `(x−3)/2`, ℝ → ℝ · `x^3` → `∛x`
  · `x^2 sur [0;+∞[` → `√x`, [0;+∞[ → [0;+∞[ · `sur ]-∞;0]` → `−√x` · `sur [0;2]` → `√x`,
  [0;4] → [0;2] · `e^x` → `ln(x)`, ]0;+∞[ → ℝ · `ln(x)` → `eˣ` · `1/x` → `1/x`, ℝ∖{0} → ℝ∖{0} ·
  `sqrt(x)` → `x²`, [0;+∞[ → [0;+∞[ · `sqrt(x+2)` → `x²−2`, [0;+∞[ → [−2;+∞[ ·
  `(2x+1)/(x-3)` → `(3x+1)/(x−2)`, ℝ∖{2} → ℝ∖{3} · `(x+1)/(x-1)` → elle-même ·
  `x^2+2x+1 sur [-1;+∞[` → `√x−1` · `x^2-4x+1 sur [2;+∞[` → `√(x+3)+2` · `e^(2x)+1` →
  `ln(x−1)/2` · `ln(x-1)` → `eˣ+1` · `x` → `x` · `-x` → `−x` · `x^(1/3)` → `x³` · `0,5x+1` et
  `0.5x+1` → `2x−2` · `2^x` → `ln(x)/ln(2)` · `10^x` → `ln(x)/ln(10)` ·
  `1/x^2 sur ]0;+∞[` → `√x/x` · `3t-1` → `f⁻¹(t) = (t+1)/3` · `x^2 pour x >= 0` → `√x` ·
  `x^3 sur R` → `∛x`.
- **Intervalle croisé avec le domaine, sans le dire** : `sqrt(x) sur [-1;1]` → `x²`,
  [0;1] → [0;1] · `ln(x) sur [-1;1]` → `eˣ`, ]−∞;0] → ]0;1] · `1/x sur [-1;1]` → `1/x`.
- **Refus (ligne rouge)** : `x^2`, `x^2 sur [-1;2]`, `x^2+1 sur ℝ`, `1/x^2` → « f n'est pas
  bijective sur ℝ : f(-1) = f(1) = 1, donc 1 aurait deux antécédents … Mais f est bijective sur
  chacun de ces intervalles … Choisis un intervalle, par exemple .réciproque f sur [0 ; +∞[. » ·
  `sin(x)` → « … Sa réciproque y est la fonction arcsin, que Chiphre ne sait pas encore
  calculer. » · `sin(x) sur [-π/2;π/2]`, `cos`, `tan`, `x^3+x`, `x^5+x+1`, `abs(x)`,
  `abs(x) sur [0;+∞[` → « Je ne sais pas calculer la réciproque de f algébriquement. » · `5` →
  « Une fonction constante n'a pas de réciproque. » · `a*x+b` → « Le résultat dépend de a et b :
  donne-leur une valeur (a = 2) pour l'étudier. » · `a*t+b` → « Je ne sais pas quelle lettre est
  la variable … » · `.réciproque`, `.réciproque sur [0;1]` → « Écris la fonction après la
  commande … » · `sur [0` → « Je n'ai pas su lire l'intervalle … » · `sur [2;0]` →
  « L'intervalle est vide. » · `sur [1;1]` → « … réduit à un point. » · `ln x`, `foo(x)`,
  `(x+1` → illisible.
- **Atelier seulement** : `f` citée par son nom (`.réciproque f`, `f(x)`, `f sur …`), carte `f⁻¹`
  créée ou mise à jour (« f⁻¹ existe déjà. »), curseurs (`f(x) = a*x+1`, a = 2 → `(x−1)/a`, note
  « Étapes faites avec a = 2 … »), `f^-1(5)` cité dans Calcul, `.réciproque f^-1` (« La
  réciproque de f⁻¹, c'est f. »), `g` inconnue (« « g » n'existe pas dans l'atelier. »).
- **Trouvé** :
  1. `.réciproque x=2`, `x<2` → « Je ne sais pas calculer la réciproque de f algébriquement. » ;
     `y=2x+3` → « Le résultat dépend de y … ». Une équation n'est pas reconnue.
  2. `.réciproque x^2 sur` (rien après) → « Le résultat dépend de r, s et u … » : « sur » lu
     comme trois lettres.
  3. `.réciproque x^2 avec x > 0` → « Le résultat dépend de a, c et v … » ; `dans [0;+∞[` →
     illisible. `sur` et `pour` sont lus, pas `avec` / `dans`.
  4. `.réciproque 3t-1` : la formule affichée est en t, le TEXTE de la ligne en x (`{x+1}/3`).
  5. Formes : `1/x^2 sur ]0;+∞[` → `√x/x` (et pas `1/√x`) ; `10^x` → `ln(x)/ln(10)` (et pas
     `log(x)`).

### Comportements proposés

- **R1 (nominal)** Le registre connaît `.réciproque` (`reciprocal`) : même lecture de
  `EXPR [sur I]`, même calcul, mêmes formules que l'Atelier d'aujourd'hui. L'Atelier appelle ce
  calcul commun et garde ce qui lui est propre : cartes `f⁻¹`, curseurs, `f⁻¹` citée, étapes,
  formule affichée avec ses ensembles. Un test garde que les étapes finissent sur la réponse du
  registre (R5 du chantier).
- **R2 (nominal)** Forme de la réponse du registre → **Q-R1**.
- **R3 (nominal)** Une fonction de la session du registre se cite par son nom (`.def f(x) = 2x+3`
  puis `.réciproque f`, `f(x)+1`), comme `.limite` depuis la revue de #3441 ; ses valeurs
  (`a := 2`) sont lues. Le registre ne range rien (pas de `f⁻¹` gardée) → **Q-R5**.
- **R4 (limite)** Pas bijective, pas su calculer, constante : un refus, comme aujourd'hui dans
  l'Atelier (ligne rouge), mêmes messages.
- **R5 (limite)** La lettre tapée est gardée → **Q-R2**. Décimaux : point au registre, virgule à
  l'Atelier.
- **R6 (erreur)** Mêmes refus, mêmes messages, venus du registre.
- **R7** Trouvé 1 → **Q-R3**. Trouvé 2 corrigé dans cette PR : « Il manque l'intervalle après
  « sur » : .réciproque x^2 sur [0;+∞[, par exemple. ».
- **R8** Trouvé 3 → **Q-R4** ; trouvé 5 → **Q-R6**.

### Questions à David

- **Q-R1** Réponse du registre : la formule seule, ou avec ses ensembles ? Trois choix pour
  `.réciproque sqrt(x)` : (a) `x²` ; (b) `x², pour x ≥ 0` (la condition seulement quand la formule
  seule ferait croire à un ensemble plus grand ; `.réciproque 2x+3` → `(x−3)/2` sans rien) ;
  (c) toujours `f⁻¹ : [0;+∞[ → [0;+∞[` en plus. Reco : (b), la règle « ne pas perdre le domaine »
  de l'ADR 0032, écrite comme les autres conditions du corpus ; le texte de la ligne dit la
  formule et les ensembles, l'Atelier garde son affichage.
- **Q-R2** `.réciproque 3t-1` : réponse en t (`(t+1)/3`), texte de la ligne compris (aujourd'hui
  en x) ? Reco : oui, en t partout.
- **Q-R3** `.réciproque x=2` : refuser dans cette PR (« On cherche la réciproque d'une fonction,
  pas d'une équation. ») ? Reco : oui, comme Q-L2.
- **Q-R4** `.réciproque x^2 avec x > 0` / `dans [0;+∞[` : registre des écarts (comme Q-L3, V153),
  ou les lire ici comme `sur` ? Reco : écart.
- **Q-R5** `inv` (réciproque donnée à la main, retrait validé en Q4) : retirée dans cette PR, ou
  à l'étape 4 avec `def'` ? Reco : étape 4.
- **Q-R6** `√x/x` et `ln(x)/ln(10)` : formes voulues ? Reco : hors du corpus dans cette PR, un
  écart par forme si David les juge fausses.

### Corpus — 26 lignes (À VALIDER ; conditions écrites selon la reco (b) de Q-R1)

Valeurs : `2x+3` → `\frac{x-3}{2}` · `x^3` → `\sqrt[3]{x}` · `x^2 sur [0;+∞[` → `\sqrt{x}` ·
`x^2 sur ]-∞;0]` → `-\sqrt{x}` · `x^2 sur [0;2]` → `\sqrt{x}`, pour `0 ≤ x ≤ 4` · `e^x` →
`\ln(x)` · `ln(x)` → `e^x` · `1/x` → `\frac{1}{x}` · `sqrt(x)` → `x^2`, pour `x ≥ 0` ·
`sqrt(x+2)` → `x^2-2`, pour `x ≥ 0` · `(2x+1)/(x-3)` → `\frac{3x+1}{x-2}` ·
`x^2-4x+1 sur [2;+∞[` → `\sqrt{x+3}+2` · `e^(2x)+1` → `\frac{\ln(x-1)}{2}` · `ln(x-1)` →
`e^x+1` · `0.5x+1` → `2x-2` · `3t-1` → `\frac{t+1}{3}` · `x` → `x` · `2^x` →
`\frac{\ln(x)}{\ln(2)}`.

Refus : `x^2` → « f n'est pas bijective sur ℝ : f(-1) = f(1) = 1, donc 1 aurait deux antécédents
et f⁻¹(1) ne saurait pas lequel choisir. Mais f est bijective sur chacun de ces intervalles, avec
une réciproque différente : sur ]-∞ ; 0] : … ; sur [0 ; +∞[ : …. Choisis un intervalle, par
exemple .réciproque f sur [0 ; +∞[. » · `sin(x)` → « f n'est pas bijective sur ℝ : f(0) = f(π) =
0, donc 0 aurait plusieurs antécédents. Elle l'est sur une infinité d'intervalles, par exemple
[−π/2 ; π/2]. Sa réciproque y est la fonction arcsin, que Chiphre ne sait pas encore calculer. » ·
`x^3+x` → « Je ne sais pas calculer la réciproque de f algébriquement. » · `5` → « Une fonction
constante n'a pas de réciproque. » · `a*x+b` → « Le résultat dépend de a et b : donne-leur une
valeur (a = 2) pour l'étudier. » · `.réciproque` → « Écris la fonction après la commande :
.réciproque f, ou .réciproque f sur [0;+∞[. » · `x^2 sur [2;0]` → « L'intervalle est vide. » ·
`x=2` → « On cherche la réciproque d'une fonction, pas d'une équation. » (Q-R3).

### Réponses de David (2026-11-30 : trois messages, puis « je valide » sur mes recos)

- **Q-R1 → toujours les deux ensembles** (départ → arrivée), ni (a) ni (b) : une fonction et sa
  réciproque n'ont pas le même domaine (`(2x+1)/(x-3)` : ℝ∖{3}, sa réciproque : ℝ∖{2}), et
  aucune règle « quand » ne tient (`sqrt(x)` et `x²` : même domaine, condition perdue).
- **Pas de `f⁻¹` si la fonction n'a pas été nommée** : `.réciproque 2x+3` → `(x−3)/2`, `ℝ → ℝ`
  (flèche seule). **Nommée** (`.réciproque f`, `.réciproque f(x)`) → `f⁻¹(x) = (x−3)/2`,
  `ℝ → ℝ`. `.réciproque f(x)+1` est une expression : pas de nom.
- **Même chose pour les dérivées** : `.dériver f` → `f′(x) = …`, `.dériver 2x+3` → la dérivée
  seule. **PR à part, juste après celle-ci**, avec sa sonde (validé).
- **L'Atelier perd aussi le `f` inventé** (`.réciproque 2x+3` : affichage et étapes), validé.
- **Messages de refus sans `f` inventé, réécrits dans cette PR** (« Cette fonction n'est pas
  bijective sur ℝ : … par exemple .réciproque x^2 sur [0 ; +∞[. »), validé. Les textes entiers
  sont à montrer à David avec le corpus final.
- **Q-R2 → en t partout.** **Q-R3 → refus** « On cherche la réciproque d'une fonction, pas d'une
  équation. ». **Q-R4 → registre des écarts.** **Q-R5 → `inv` retirée à l'étape 4.**
- **Q-R6** : pas de jugement donné sur `√x/x` et `ln(x)/ln(10)` → hors du corpus, aucun écart
  inscrit, question NON tranchée.
- R1 à R8 validés. Corpus : les 18 valeurs prennent la forme « formule, départ → arrivée »,
  `2^x` retirée (Q-R6) ; les refus suivent les messages réécrits.

### Écriture (2026-11-30)

- **Moteur** (`mathAST/reciprocal/index.ts`) : `name: null` = une expression sans nom. Messages
  réécrits pour ce cas (« Cette fonction n'est pas bijective sur ℝ : -1 et 1 ont la même image,
  1 : 1 aurait deux antécédents, et la réciproque ne saurait pas lequel choisir. Mais elle est
  bijective sur chacun de ces intervalles, avec une réciproque différente : sur ]-∞ ; 0] :
  $-\sqrt{x}$ ; … Choisis un intervalle, par exemple .réciproque x^2 sur [0 ; +∞[. », « 0 et π
  ont la même image, 0 : 0 aurait plusieurs antécédents. », « Je ne sais pas calculer la
  réciproque de cette fonction algébriquement. »), étapes 2 et 3 sans `f⁻¹`. Option `cited` : ce
  qui suit `.réciproque` dans la commande proposée. Avec un nom, rien ne change.
- **Calcul commun** : `mathAST/cli/core/reciprocal-answer.ts` (`reciprocalOfExpression`,
  `reciprocalOfNamedFunction`, `concludeReciprocal`, refus d'une équation, « sur » sans
  intervalle). Réponse : `formule\text{,}\quad départ \to arrivée` ; texte :
  `(x-3)/2, ℝ → ℝ`. Descendus de l'Atelier pour lire `EXPR sur I` : `interval-words.ts` (les
  mots « sur » / « pour », `atelier/interval-words.ts` réexporte) et `written-set.ts`
  (`readWrittenSet`, que `readInterval` appelle).
- **Registre** : commande `reciprocal` (`cli/commands/reciprocal.command.ts`). Fonction de la
  session citée par son nom (`f`, `f(x)`) → nommée ; fonctions et valeurs de la session lues ;
  rien n'est rangé (`inv` intacte, Q-R5).
- **Atelier** (`reciprocal.ts`) : une expression passe par le calcul commun ; la carte garde son
  chemin (curseurs, lettres), avec la nouvelle forme de réponse (`f⁻¹(x) = …, départ → arrivée`,
  sans `f⁻¹ :` devant les ensembles) et le texte de la ligne (avant : la définition en x).
- **Corpus** : 25 lignes `reciproque-01` à `reciproque-25` (17 valeurs, 8 refus) ; le juge lit
  « formule, départ → arrivée » (`splitSets`, statut `condition` si les ensembles manquent,
  diffèrent ou sont en trop).
- **Q-R4** : écart V154, commité sur `main`.
- **Différences gardées** : `.réciproque ln x` (règle V59, deux écritures) ; `foo(x)` → registre
  « Fonction inconnue : foo. … », Atelier « Je n'ai pas su lire « foo(x) ». » ; une écriture par
  morceaux tapée après `.réciproque` n'est lue que par l'Atelier ; `g` inconnue → Atelier
  « « g » n'existe pas dans l'atelier. », registre : la lettre g (identité).
- **Tests** : `atelier/__tests__/reciproque-registre.test.ts` (53 lignes de la sonde en parité,
  forme Q-R1, sans nom, nommée, Q-R2, Q-R3, R7, R5, session du registre, ce qui reste à
  l'Atelier). Preuve rouge : sans la commande enregistrée, 88 échecs (corpus + parité).

### Revue et vérifications (2026-11-30)

- **`code-reviewer` Opus** : aucun bloquant ; 49 lignes sondées registre et Atelier côte à côte,
  ensembles et crochets vérifiés à la main. Un point important, corrigé : `x := 3` puis
  `.réciproque 2x+3` répondait « Une fonction constante n'a pas de réciproque. » au registre
  (la valeur de la session remplaçait la variable). La variable se lit maintenant sur
  l'expression tapée (`typedVariable`), avant le remplacement des valeurs ; 3 lignes de test.
  `ReadingMode` n'est plus déclaré deux fois (`atelier/parse.ts` réexporte celui du registre).
- **Laissé, à dire à David (Q-R7)** : `.def f(x,y) = x+y` puis `.réciproque f` répond
  `f, ℝ → ℝ` au registre (f lue comme une lettre) ; un refus serait plus juste. Texte du
  registre `π x` (avec espace) pour `.réciproque x/π`, que l'Atelier ne lit pas : pas une
  régression.
- **Écran** : `e2e/verifs/atelier-reciproque.spec.ts` (2 tests, Chrome) : formule et ensembles
  sur la ligne, carte f⁻¹, refus « pas bijective » aux formules composées. Captures lues.
- **Suite serveur entière** après correctif : 73 713 verts, 1 dépassement de 5 s
  (`scripts/__tests__/ci-lint-fichiers.test.ts`), vert rejoué seul. `check:incremental` 0,
  `types:cliquet` tenu (1 erreur de type corrigée dans le nouveau test).

### Q-R7 — fonction à plusieurs variables (2026-11-30)

David : « Refus pour deux variables ». `.def f(x,y) = x+y` puis `.réciproque f`, `f(x)` ou
`f sur [0;1]` → « f a deux variables : une réciproque se cherche pour une fonction d'une seule
variable. » (« 3 variables » au-delà de deux). `.réciproque f(x,2)` reste une expression
(`x-2, ℝ → ℝ`). Registre seul : l'Atelier ne définit pas de fonction à deux variables
(`f(x,y) = x+y` y est lue comme un calcul, sondé). Preuve rouge : le test Q-R7 échoue sans
`severalVariablesRefusal`.

## Q1 — `.dériver f` nommée — phase 0 (2026-11-30, validée par David : « je te suis »)

Demande de David (2026-11-30, avec `.réciproque`) : `.dériver f` → `f′(x) = …` quand la fonction
est nommée, `.dériver 2x+3` → la dérivée seule.

### Sonde (registre et Atelier côte à côte, 33 lignes, 2026-11-30)

| Ligne (f(x) = x² sauf mention)   | Registre aujourd'hui                                               | Atelier aujourd'hui                                    |
| -------------------------------- | ------------------------------------------------------------------ | ------------------------------------------------------ |
| `.dériver 2x+3`                  | `2`                                                                | `2`                                                    |
| `.dériver f`                     | **`1`** (f lue comme une lettre, `d/df(f)`)                        | `2x`, texte `d/dx((x^2)) = 2x`, carte f′ créée         |
| `.dériver f(x)`                  | `2x`, texte `d/dx(f(x)) = 2x`                                      | `2x`, texte `d/dx((x^2)) = 2x`, carte f′               |
| `.dériver f ; x`                 | **`0`**                                                            | `2x`                                                   |
| `.dériver g` (g(t) = t³)         | **`1`**                                                            | `3t²`                                                  |
| `.dériver f` (f(x) = ln(x))      | **`1`**                                                            | `1/x, pour x > 0`                                      |
| `.dériver f avec x > 0` (ln)     | **`1`**                                                            | `1/x`                                                  |
| `.dériver f` (f(x) = a·x+1)      | **`1`**                                                            | `a` (avec a = 2 : `2`)                                 |
| `.dériver f` (f(x) = \|x\|)      | **`1`**                                                            | refus « la valeur absolue n'est pas dérivable en 0 … » |
| `.dériver f(x)+1`, `2f(x)`       | `2x`, `4x`                                                         | `2x`, `4x`                                             |
| `.dériver f(t)`                  | `2t`                                                               | `2t`                                                   |
| `.dériver f(2x)`                 | **`4096x`** (faux)                                                 | `8x`                                                   |
| `.dériver f'` (f(x) = x³)        | refus en anglais « Function 'f'' expects 1 argument(s) but got 0 » | `6x`                                                   |
| `.dériver f'(x)` (x³)            | `6x`                                                               | `6x`                                                   |
| `.dériver f` (f(x,y) = x+y)      | **`1`**                                                            | (pas de fonction à deux variables dans l'Atelier)      |
| `.dériver f(x,y) ; y` (f = x·y²) | **`0`** (faux : 2xy)                                               | « Je n'ai pas su lire… »                               |
| `.dériver f` (f jamais définie)  | `1`                                                                | `1`                                                    |

### Comportements proposés

- **N1** `.dériver f` et `.dériver f(x)`, f définie à une variable → réponse `f′(x) = 2x`, au
  registre et dans l'Atelier ; texte de la ligne `f'(x) = 2x` (plus de `d/dx((x^2))`).
- **N2** La lettre de la fonction : g(t) = t³ → `g′(t) = 3t²`.
- **N3** La restriction suit : f(x) = ln(x) → `f′(x) = 1/x, pour x > 0` ; `avec x > 0` l'ôte.
- **N4** Une expression reste sans nom : `.dériver 2x+3` → `2` ; `.dériver f(x)+1` → `2x` ;
  `.dériver 2f(x)` → `4x` (texte `d/dx(…) = …` inchangé).
- **L1** `.dériver f ; x` (la variable de f, redite) → comme `.dériver f`.
- **L2** Valeurs de la session : `a := 2`, f(x) = a·x+1 → `f′(x) = 2` ; sans valeur → `f′(x) = a`.
- **L3** Les étapes de l'Atelier et la carte f′ ne changent pas ; la dernière étape reste la
  formule de la réponse.
- **E1** Les refus ne changent pas (valeur absolue, `sin x` sans parenthèses…).
- **E2** f jamais définie : `.dériver f` reste `1` (la lettre f), comme aujourd'hui.

### Questions à David

- **Q-D1** `.dériver f(t)` quand f est définie en x : `2t`, sans nom (une expression, comme
  `.réciproque f(t)`) ? Reco : oui.
- **Q-D2** `.dériver f'` et `.dériver f'(x)` (f(x) = x³) : `f″(x) = 6x`, ou `6x` seul ? Reco :
  `f″(x) = 6x`, et le registre lit `f'` seul au lieu de son refus en anglais.
- **Q-D3** f à deux variables (registre seul) : `.dériver f` répond `1`. Refus comme pour la
  réciproque (« f a deux variables : écris par rapport à laquelle dériver, .dériver f(x,y) ; y. ») ?
  Et `.dériver f(x,y) ; y` rend `0` pour x·y² (faux) : corriger ici, ou registre des écarts ?
  Reco : refus ici, le calcul faux au registre des écarts.
- **Q-D4** `.dériver f(2x)` rend `4096x` au registre (l'Atelier : `8x`). Corriger dans cette PR,
  ou registre des écarts ? Reco : corriger ici si la cause est petite, sinon écart.

### Réponses de David (2026-11-30 : « je te suis », sur les quatre recos)

- **Q-D1 → oui** : `.dériver f(t)` pour f en x est une expression, `2t` sans nom.
- **Q-D2 → `f''(x) = 6x`**, et le registre lit `f'` seul.
- **Q-D3 → refus** au registre pour `.dériver f` (f à deux variables). Le calcul faux de
  `.dériver f(x,y) ; y` devait aller au registre des écarts : **corrigé ici à la place** (le
  message de refus propose cette commande, elle ne pouvait pas répondre 0 ; 13 lignes dans
  `differentiate.ts`). À dire à David.
- **Q-D4 → corrigé ici** : cause petite, cinq `substitute` sans `maxIterations: 1`.

### Écriture (2026-11-30)

- **Module commun** `mathAST/cli/core/derivative-name.ts` : `typedFunctionName` (`f`, `f(x)`,
  `f'`, `u_1(t)`), `namesTheFunction` (argument et variable = la lettre de f), `namedDerivative`
  (préfixe `answer`, la réponse du champ `restriction`, et remplace `d/dx(…)` dans le texte).
- **Registre** (`diff.command.ts`) : `citedFunction` → appel `f(x)` dérivé dans la lettre de f,
  résultat mis au nom ; refus pour plusieurs variables ; `functionsWithSessionValues` pose les
  valeurs de la session dans les formules (`a := 2` → `f'(x) = 2`, L2 ; avant : `a`).
- **Atelier** (`calcul.ts`) : `derivativeNameOf` sur la cible tapée, résultat mis au nom avant le
  rendu. Étapes et carte f′ inchangées.
- **`differentiate.ts`** : `ARGUMENT_ONCE` sur les cinq remplacements d'argument ; une fonction à
  plusieurs variables se dérive depuis sa formule.
- **Tests** : `atelier/__tests__/deriver-nommee-registre.test.ts` (18 tests, preuve rouge : 14
  échecs avant le code). 15 anciens tests attendaient la dérivée sans nom pour `.dériver f` :
  attendus mis au nom (7 fichiers). Écran : `e2e/verifs/atelier-deriver-nommee.spec.ts`, capture
  lue (`g′(t) = 1/t, pour t > 0`, cartes f′ et f″ créées) ; trois vérifs existantes mises au nom
  (`atelier-calcul` #1319 et #1365, `atelier-paquet3` #1656).
- **Vu en passant, antérieur, non touché** : la vérif `atelier-calcul` #1620 attend
  `.dériver \ln(3x)` → `1/x`, l'écran dit `1/x, pour x > 0` depuis la PR H-b (ligne périmée, à
  dire à David) ; au registre, `.def g(x) = f(2x)+f(x)` puis `.diff g` répond
  `2f'(2x)+f'(x)` (non déplié ; l'Atelier : `10x`) ; `.dériver g(x)` pour g définie en t crée
  la carte g′ alors que `.dériver g(t)` ne la crée pas.

### Revue et vérifications (2026-11-30)

- **`code-reviewer` Opus** : un point important, corrigé — `.def f(x) = a*x^2`, `a := 2x`,
  `.diff f` rendait `f'(x) = 4x²` (la valeur posée dans la dérivée rangée par `.def`, calculée
  avec a constant). Une valeur qui contient la lettre de f n'est plus posée : `f'(x) = 2ax`,
  comme sur `main` ; 2 lignes de test. Lecteurs de `answer` / `restriction.answer` vérifiés un
  par un, découpage au premier « = » sans défaut. ~90 lignes sondées registre et Atelier.
- **À dire à David (décisions)** : avec `a := 2`, `.diff a*x+1` (formule tapée) rend toujours
  `a`, `.diff f` rend 2 (L2) ; le bouton Copier copie `f′(x) = 2x` (le nom avec la réponse).
- **Antérieurs, non touchés** : `.diff g` pour g(x) = f(2x)+f(x) non déplié au registre ;
  `.def f(t) = x*t^2` puis `.diff f(x)` → `2x²` ; dans l'Atelier `h(x) = f⁻¹(x)` puis
  `.dériver h` → `d/dh(h) = 1`.
- **Suite serveur entière** après `merge origin/main` : 73 733 verts, 0 échec.
  `check:incremental` 0, `types:cliquet` tenu, `docs:check-a-jour` vert.

## Petite PR — Copier d'une dérivée nommée, vérif #1620 (2026-11-30)

Validée par David le 2026-11-30. Worktree `ubumaths-wt-registre-reference`, branche
`fix/registre-reference-copier`.

- **Copier** : `.dériver f` affiche `f′(x) = 2x`, le bouton copie `2x` (texte et LaTeX) ;
  `f''`, `u_1'`, `f^{(4)}` aussi. La condition reste : `.dériver g`, g(t) = ln(t), copie
  `(1/t), pour t > 0`, comme une dérivée sans nom. `answerToCopy` retire le nom en tête de la
  réponse (`DERIVATIVE_HEADING`, `copy-text.ts`) ; l'affichage ne change pas.
- **Vérif `atelier-calcul` #1620** : `.dériver \ln(3x)` attend `1/x, pour x > 0` (ligne périmée
  depuis la PR H-b).
- **Tests** : `copie-texte.test.ts`, un test de plus (preuve rouge : `f′(x) = 4x³` copié avant le
  code). Écran : `e2e/verifs/atelier-deriver-nommee.spec.ts`, test « Copier une dérivée
  nommée » (presse-papiers lu : `2x`, `2 x` en LaTeX, `(1/t), pour t > 0`) ; #1620 et #1417
  rejouées, vertes (Chrome, serveur de dev du worktree).
- **Doc** : `docs/systeme/atelier.md` § Copier une réponse.
- **Revue `code-reviewer`** : rien de bloquant ; un point corrigé, un nom à indice de deux
  chiffres (`u_12`, écrit `u_{12}` en LaTeX) gardait son nom à la copie ; deux cas de test
  ajoutés (`u_12`, bouton ≈ basculé). Faux positifs cherchés : aucun producteur de ligne ne
  commence par `f'\left( x \right) = ` hors `.dériver f`.
- **Suite serveur entière** : 73 735 verts, 1 échec de délai (`ci-lint-fichiers`, 5,5 s, machine
  chargée), vert rejoué seul. `check:incremental` 0, `types:cliquet` tenu, `docs:check-a-jour` vert.

## PR — les valeurs de la session lues par le registre (2026-11-30)

Worktree `ubumaths-wt-registre-reference`, branche `fix/registre-reference-deriver-variable-session`.

### Sonde (vitest jetable, `execute` et `runInput`, 32 lignes, supprimée)

Avec `a := 2` (Atelier : `a = 2`). L'Atelier remplace ses noms dans le texte avant d'appeler le
registre : il lit toujours la valeur. Le registre ne la lisait que dans `.intégrer`, `.limite`,
`.résoudre`, `.réciproque` (chacune son remplacement) :

| Ligne                          | Registre (avant)       | Atelier        |
| ------------------------------ | ---------------------- | -------------- |
| `.dériver a*x+1`               | `a`                    | `2`            |
| `.dériver sin(a*x)`            | `a cos(ax)`            | `2cos(2x)`     |
| `.simplifier a*x+x`            | `ax+x`                 | `3x`           |
| `.développer (a*x+1)^2`        | `a²x²+2ax+1`           | `4x²+4x+1`     |
| `.factoriser a*x^2-a`          | `a(x−1)(x+1)`          | `2(x−1)(x+1)`  |
| `.taylor e^(a*x) en 0 ordre 2` | `1+ax+a²x²/2`          | `1+2x+2x²`     |
| `.variations a*x^2`            | étude avec la lettre a | étude de `2x²` |
| `.domaine ln(a*x)`             | refus                  | `D = ]0 ; +∞[` |

### Tranché par David (2026-11-30) — NE PAS reposer

- **Périmètre** : les sept commandes dans la même PR (« je te suis »).
- **`.dériver a*x+1 ; a`** (a posée) : registre `x`, Atelier `0`. Cas fabriqué par la sonde, pas un
  cas d'élève : **rien n'est touché**, ni registre ni Atelier, pas d'écart.
- **`a := 2x`, `.dériver a*x+1`** : registre `a`, Atelier `4x`. Même raison : laissé tel quel.

### Écriture

- **`cli/core/session-values.ts`** : `withSessionValues(node, state, { variable, constantsOnly })`.
  La variable du calcul reste une lettre ; `constantsOnly` (`.diff` seul) ne pose pas une valeur
  qui contient la variable.
- Appelé dans `diff`, `simplify`, `expand`, `factor`, `taylor`, `variations`, `domain`. Dans
  `diff`, le choix de la variable remonte avant le remplacement (il se fait sur la ligne tapée).
  Le texte de la ligne garde l'expression tapée (`d/dx(a*x+1) = 2`), comme `.intégrer`.
- `.intégrer`, `.limite`, `.résoudre`, `.réciproque` gardent leur remplacement propre (non touchés).
- **Tests** : `atelier/__tests__/valeurs-session-registre.test.ts` (20 tests, preuve rouge : 14
  échecs avant le code ; les 6 verts sont « ce qui ne change pas »).
- **Pas de ligne de corpus** : le corpus n'a pas de session (une ligne seule), et un attendu ne
  s'y ajoute pas sans la page à cocher.
- **Vu en passant, non touché** : au registre, `.intégrer f` (f définie) lit f comme une lettre
  (`f²/2 + C`, l'Atelier : `x²+x+C`) — relève de l'étape « `f(x) = …` au registre » ; le registre
  accepte `x := 2`, l'Atelier refuse (« x est réservé »).

### Revue (`code-reviewer` Opus, 2026-11-30)

- **Important, corrigé** : une valeur qui se cite (`a := a+1`, ou `a := b` et `b := a`) rendait
  `a + 10` (les 10 passes de `substitute`). `withSessionValues` ne pose plus rien si une lettre
  posée reste après le remplacement : la lettre reste, comme avant la PR. Le même défaut existe
  dans `.intégrer` (remplacement propre, antérieur, non touché).
- **Mineurs, corrigés** : `.taylor a en 0 ordre 2` rendait `a` (rend 2) ; la ligne « Expression : »
  de `.variations` écrit l'expression tapée (elle écrivait `ln(-1*x)`).
- **Mineurs, laissés (cas fabriqués)** : `x := 2` puis `.factoriser x^2-1` refuse en citant « 3 » ;
  `a := 0` puis `.dériver ln(a*x)` répond 0.
- **À dire à David** : dans l'Atelier, `x := 2` (écriture du registre, pas `x = 2` qui est refusé)
  passe comme ligne de calcul et pose x dans le moteur ; `.simplifier x^2+1` y répond alors 5
  (avant : `x^2+1`), comme la ligne `x^2+1` tapée seule.
- Vérifié sans finding : restriction calculée sur l'expression remplacée (`a := -1`,
  `.dériver ln(a*x)` → `1/x, pour x < 0`), variables indicées, valeur à unité, double remplacement
  de l'Atelier sans effet.

## Q1 — `f(x) = …` au registre — phase 0 (2026-11-30, À VALIDER par David)

Dernière famille de l'étape 3. Worktree `ubumaths-wt-registre-reference`, branche
`feat/registre-reference-definition`. Lu : `cli/web/web-repl-engine.ts` (`executeInput`),
`cli/commands/def.command.ts`, `atelier/calcul.ts` (`runInput`).

### Sonde (vitest jetable, `executeTyped` et `runInput`, 60 lignes, supprimée)

**La ligne de définition.** Le registre lit `f(x) = 2x+3` comme un test d'égalité et répond
`faux` ; il ne définit que par `.def f(x) = …` ou `f(x) := …`. L'Atelier définit.

| Ligne                        | Registre aujourd'hui               | Atelier                           |
| ---------------------------- | ---------------------------------- | --------------------------------- |
| `f(x) = 2x+3`, `f(x) = 0,5x` | `faux`                             | f définie                         |
| `g(t) = t^3`                 | `faux`                             | g définie (rangée en x, lettre t) |
| `f(x) = 2x+`                 | refus « Expression incomplète… »   | f créée, en erreur                |
| `f(x) = x^2 sur [0;+∞[`      | refus « [ inattendu ici »          | f définie sur l'intervalle        |
| `f(x) = x pour x > 2`        | **`f(x) = oprux² > 2`** (charabia) | f définie pour x > 2              |
| `f(x,y) = x+y`               | `faux` (`.def` l'accepte)          | `faux`                            |
| `e(x) = 2x`, `x(t) = 2t`     | `faux`                             | refus « e est réservé… »          |
| `u(n) = 2n+1`                | `faux`                             | u définie, une SUITE              |
| `a = 2`                      | `faux` (le registre veut `a := 2`) | a définie, une valeur             |
| `f(2) = 4` (f(x) = x²)       | `vrai` (avec `.def`)               | `vrai`                            |
| `f(x) = 4` (f déjà définie)  | `faux`                             | f redéfinie                       |
| `f(x) = f(x)+1`              | `faux`                             | f en erreur                       |
| `f(x) = g(x)+1` (g inconnue) | `faux` (`.def` l'accepte)          | f en attente de g                 |

**Une fonction définie (par `.def`), citée dans une commande.** f(x) = x² sauf mention.

| Ligne                                  | Registre aujourd'hui                   | Atelier               |
| -------------------------------------- | -------------------------------------- | --------------------- |
| `f(2)`, `f'(3)`                        | `4`, `6`                               | `4`, `6`              |
| `f'(x)`                                | **`f'(x)`** (non calculée)             | `2x`                  |
| `.dériver f`                           | `f'(x) = 2x`                           | `f'(x) = 2x`          |
| `.intégrer f`                          | **`f²/2 + C`**                         | `x³/3 + C`            |
| `.intégrer f(x)`                       | **refus**                              | `x³/3 + C`            |
| `.intégrer f de 0 à 1`                 | **`1/2`** (faux)                       | `1/3`                 |
| `.simplifier f(x)+x`                   | **`f(x)+x`**                           | `x²+x`                |
| `.développer f(x+1)`                   | **« rien à développer »**              | `x²+2x+1`             |
| `.factoriser f` (f(x) = x²−1)          | **« pas une somme »**                  | `(x−1)(x+1)`          |
| `.résoudre f(x) = 4`                   | **refus**                              | `S = {−2 ; 2}`        |
| `.résoudre f = 4`                      | **`S = {4}`** (faux)                   | `S = {−2 ; 2}`        |
| `.limite f en +∞`                      | `+∞` par hasard (`lim f→+∞ f`)         | `+∞`                  |
| `.limite f(x) en +∞`                   | `+∞`                                   | `+∞`                  |
| `.variations f`, `.variations f(x)`    | **étude de la lettre f / non résolue** | étude de x²           |
| `.domaine f`, `f(x)` (f(x) = ln(x))    | **`D = ℝ`** (faux)                     | `D = ]0 ; +∞[`        |
| `.taylor f en 0 ordre 2` (eˣ)          | `1+x+x²/2`                             | `1+x+x²/2`            |
| `.réciproque f` (2x+3)                 | `f⁻¹(x) = (x−3)/2, ℝ → ℝ`              | idem                  |
| `.dériver g`, g(x) = f(2x)+f(x) (V155) | **`2f'(2x)+f'(x)`**                    | `g'(x) = 10x`         |
| `.fns`, `.undef f`, réponse de `.def`  | en anglais (« Defined: », « Removed ») | « Tes fonctions : … » |

### Comportements proposés

- **N1** `f(x) = 2x+3` tapée au registre définit f, comme `.def` ; `g(t) = t^3` aussi ; `f(x) = 0,5x`
  par la porte (`executeTyped`). Redire `f(x) = …` remplace f.
- **N2** Une fonction définie se cite par son nom (`f`) ou son appel (`f(x)`, `f(x+1)`) dans
  `.intégrer`, `.simplifier`, `.développer`, `.factoriser`, `.résoudre`, `.limite`, `.variations`,
  `.domaine`, `.taylor` : le registre répond comme l'Atelier (colonne de droite).
- **N3** (V155) Une fonction définie à partir d'une autre se déplie : `.dériver g` → `g'(x) = 10x`,
  que f soit définie avant ou après g.
- **N4** `f'(x)` tapée seule → `2x`.
- **L1** `f(2) = 4` reste un test (`vrai`) ; `sin(x) = 2` aussi (`faux`).
- **L2** Valeurs de la session : `a := 2`, `f(x) = a*x+1`, `.intégrer f` → `x²+x+C`.
- **E1** `f(x) = 2x+` : refus, rien n'est défini (ni remplacé).
- **E2** `e(x) = …`, `x(t) = …` : refus « … est réservé », le message de l'Atelier.
- **E3** `f(x) = f(x)+1` : refus (f se cite elle-même), f garde sa formule.
- L'Atelier ne change pas : il garde ses objets, ses cartes, ses étapes.

### Réponses de David (2026-11-30)

Discussion avant le code : « pourquoi le registre devrait lire f tout seul si l'Atelier est capable
de remplacer f par son expression ? ». Réponse : pour l'Atelier, aucune raison ; la calculatrice
et `pnpm math` n'ont pas d'Atelier devant eux. **David : « la calculatrice sera une calculatrice
niveau lycée »** → fonctions nommées, l'étape se fait.

- **Le remplacement se fait une fois, à l'entrée du registre**, pas commande par commande (idée
  née de sa question).
- **Une seule PR** : définir, lire f partout, réponses en français, refus.
- **« sur », « pour », par morceaux** : refus clair, à descendre quand la calculatrice en aura
  besoin.
- **Suites** (« ça me va ») : dans cette PR, `u(n) = 2n+1` passe comme une fonction de n ;
  **ensuite une famille « suites » à part, avec sa phase 0** (récurrence `u(n+1) = …`, indice
  `u_3`, variations d'une suite), **avant `pnpm math`**. L'ordre validé le 2026-11-29 devient :
  Q1 → suites → `pnpm math`.
- Pris au choix qui change le moins, dits à David sans objection : `f(x,y) = x+y` définit,
  comme `.def` ; `a = 2` n'est pas touché (le registre garde `a := 2`).

### Écriture (2026-11-30)

- **`cli/core/session-functions.ts`** (neuf) : `withSessionFunctions` (appel, `f'`, `f''`, nom
  seul lu `f(x)` dans la lettre de f), `definesItself`, `reservedFunctionName`,
  `intervalWordRefusal`, `citesSessionDerivative`.
- **L'entrée** : option `expandFunctions` de `parse` (`cli/core/pipeline.ts`), demandée par
  `.integrate`, `.solve`, `.limit`, `.variations`, `.domain`, `.taylor`, `.eval` ; par
  `executeCommand` pour `.simplify`, `.expand`, `.factor` ; `.diff` déplie avant de dériver (V155),
  son texte garde l'expression tapée. `.réciproque` garde son remplacement propre.
- **Moteur** : `TYPED_DEFINITION` → `defineFunction` (la commande `.def`, aussi pour `:=`, qui
  range maintenant la dérivée) ; `f'(x)`, `f''(2)` tapées seules se calculent.
- **`.def`** répond la formule seule (`answer` `f\left( x \right) = 2 x + 3`), refuse un nom
  réservé (x, y, n, e, i), une fonction qui se cite, « sur » / « pour » / « si ». `.fns`, `.undef`
  en français.
- **Tests** : `atelier/__tests__/definition-registre.test.ts` (73 tests, preuve rouge : 59 échecs
  sur les 66 de départ avant le code). 11 anciens tests mis à jour : 10 attendaient les textes
  anglais (`def`, `fns`, `undef`), 1 (`engine.test.ts`) prouvait que `.variations f(x)` ne savait
  pas conclure sur le moteur — il conclut.
- **Cas voisins pris dans la PR** (vus à la sonde d'après-code) : `f''(x)` restait écrite
  (l'Atelier : `6x`), `f''(2)` était refusée, `.évaluer f(x) en x=2` répondait « Fonction
  inconnue », `f(x) = x^2 si x > 0` définissait `x²·s·i·x > 0`.
- **Vu, non touché** : `f'` tapée seule (sans `(x)`) est refusée en anglais (« Function 'f''
  expects 1 argument(s) but got 0 », l'Atelier : `2x`) ; `f'(x) = 2x` répond `faux` (l'Atelier
  refuse : « f′ est la dérivée de f… ») ; `f(x)=2x=3` définit une fonction booléenne, au registre
  comme dans l'Atelier.
- **Pas de ligne de corpus** : le corpus n'a pas de session (une ligne seule).

### Revue et vérifications (2026-11-30)

- **`code-reviewer` Opus** : aucune régression dans l'Atelier (29 lignes passées par `runInput`
  sur `main` et sur la branche, sorties identiques : réciproque, morceaux, dérivées, suites,
  curseur, fonction en attente), aucune réponse fausse née du dépliage (capture de lettre,
  redéfinition, cycles par une dérivée). Corrigé d'après elle : `f\left(x\right)=2x+3` (les
  parenthèses de MathLive) répondait `faux`, elle définit ; commentaire de `NOT_AN_EXPRESSION`
  remis sur sa constante.
- **À dire à David (décision pour la calculatrice)** : f définie, `f(x) = 0` REMPLACE f par 0
  (comme l'Atelier, et comme validé : « la retaper remplace f ») ; un élève qui voulait résoudre
  f(x) = 0 perd f sans le savoir. Pistes : prévenir à la redéfinition, ou lire `f(x) = nombre`
  comme une équation quand f existe.
- **Écart V157 inscrit** (sur `main`) : f(x) = x², `f(-x) = f(x)` répond `faux` (registre et
  Atelier, antérieur).
- **Laissés (cas fabriqués)** : `b(x) = x+1` puis `.intégrer x^2 de 0 à b` (réponse fausse, la
  même que l'Atelier) ; `f(x) = 2x+3 = 5` définit une fonction booléenne ; `f(x) = f(-x)` refusée
  (« ne peut pas se définir à partir d'elle-même »).
- **Suite serveur entière** après `merge origin/main` : 74 556 verts, 2 échecs de délai (5 s)
  dans `scripts/__tests__` (`ci-integration-exclusions`, `ci-lint-fichiers`), machine très chargée
  (charge 38), sans lien avec la PR. `check:incremental` 0, `docs:check-a-jour` vert.

## Famille « suites » au registre — phase 0 (2026-11-30, À VALIDER par David)

Worktree `ubumaths-wt-registre-reference`, branche `feat/registre-reference-suites`. Lu :
`docs/systeme/atelier.md` (suites, noms indicés), `atelier/__tests__/suites*.test.ts`, décisions
S1 à S4 du 2026-10-04 (`docs/archive/wip/atelier-grapheur-phase0.md` §5).

### Sonde (vitest jetable, `executeTyped` et `runInput`, 75 lignes, supprimée)

**Définir.**

| Ligne                              | Registre aujourd'hui             | Atelier                                     |
| ---------------------------------- | -------------------------------- | ------------------------------------------- |
| `u(n) = 2n+1`                      | u définie, une fonction de n     | u définie, une suite explicite              |
| `u(n+1) = 0,5u(n)+3`               | `faux`                           | u définie, une récurrence, u₀ = 0           |
| `u_n = 2n+1`, `u_{n+1} = 0,5u_n+3` | `faux`                           | **`faux`** aussi                            |
| `u(0) = 3` (après la récurrence)   | `faux`                           | **`faux`** (u₀ se règle dans la carte)      |
| `u_0 = 3` (après la récurrence)    | `faux`                           | refus « u est une suite : u_0 désigne… »    |
| `u(n+2) = u(n+1)+u(n)`             | `faux`                           | `faux`                                      |
| `u(n) = u(n-1)+2`                  | refus « … à partir d'elle-même » | suite en erreur (« Seul u(n) est accepté ») |

**Les termes.**

| Ligne (u(n) = 2n+1 sauf mention) | Registre aujourd'hui                 | Atelier                                             |
| -------------------------------- | ------------------------------------ | --------------------------------------------------- |
| `u(5)`                           | `11`                                 | `11`                                                |
| `u_5`, `u_{12}`, `u_3 + 1`       | **`u_5`, `u_{12}`, `u_3 + 1`**       | `11`, `25`, `8`                                     |
| `u(2,5)`                         | **`6`**                              | refus « Le rang de u doit être un entier positif… » |
| `u(-1)`                          | `-1`                                 | `-1` (récurrence : refus)                           |
| `u(5)`, `u_5` (récurrence)       | **« Fonction inconnue : u »**, `u_5` | `5,8125`                                            |
| `u(100000)` (récurrence)         | « Fonction inconnue »                | refus « limité aux 1000 premiers termes »           |
| `u_5 = 11`                       | **`faux`**                           | refus « u_5 désigne son terme de rang 5 »           |

**Les commandes.**

| Ligne                              | Registre aujourd'hui                                                      | Atelier                                                                   |
| ---------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| `.variations u` (2n+1, n²−4n, 1/n) | étude de la FONCTION de n sur ℝ (dérivée, limite en −∞, minimum en n = 2) | la même                                                                   |
| `.variations u` ((-1)^n)           | « f'(n) = ln(−1)(−1)ⁿ », non déterminé                                    | le même                                                                   |
| `.variations u_n`                  | **étude de `2n+1_n`, « constante »**                                      | refus « u_n n'est pas une variable »                                      |
| `.simplifier u_{n+1}-u_n`          | **`2n+1_{n+1} − 2n+1_n`** (charabia)                                      | **le même charabia**                                                      |
| `.simplifier u(n+1)-u(n)`          | `2`                                                                       | `2`                                                                       |
| `.simplifier u(n+1)/u(n)` (3·2ⁿ)   | `2`                                                                       | `2ⁿ⁺¹/2ⁿ`                                                                 |
| `.limite u en +∞` ((2n+1)/(n+3))   | `2`                                                                       | `lim u_n = 2`                                                             |
| `.limite u` (sans point)           | refus « Il manque le point »                                              | le même refus                                                             |
| `.résoudre u(n) = 4`               | `S = {3/2}`                                                               | `S = {3/2}`                                                               |
| `.résoudre u(n) > 100`             | `S = ]99/2 ; +∞[`                                                         | le même                                                                   |
| `.résoudre u_n = 11`               | « Je ne sais pas encore… »                                                | refus « u_n n'est pas une variable »                                      |
| `.résoudre u(n) = 5` (récurrence)  | « Je ne sais pas encore… »                                                | refus « u est une suite récurrente : les commandes ne s'en servent pas… » |
| `.variations u` (récurrence)       | **étude de la lettre u, « croissante »**                                  | étude non conclue de 0,5u(n)+3                                            |
| `v(n) = u(n)+1` (u récurrence)     | v définie                                                                 | v en erreur, en français                                                  |
| `.fns` (u explicite)               | « Fonctions : u(n) = 2n+1 »                                               | « Aucune fonction… » (u est une suite)                                    |

### Comportements proposés

- **N1** `u(n+1) = 0,5u(n)+3` tapée au registre définit une récurrence (ordre 1, comme l'Atelier).
- **N2** `u_5`, `u_{12}`, `u_3 + 1` répondent le terme (`11`, `25`, `8`), suite explicite ou
  récurrence ; `u(5)` d'une récurrence aussi (`5,8125`).
- **N3** `u_n`, `u_{n+1}` se lisent `u(n)`, `u(n+1)` dans les commandes quand u est une suite :
  `.simplifier u_{n+1}-u_n` → `2` (fin du charabia), `.résoudre u_n = 11` → `S = {5}`.
- **L1** Une fonction de la lettre n est une SUITE : `u(2,5)` refusé comme dans l'Atelier.
- **L2** `u(5) = 11` reste un test (`vrai`).
- **E1** Récurrence dans une commande (`.résoudre`, `.variations`, `.limite`, `.dériver`…) : le
  refus de l'Atelier, plus jamais l'étude de la lettre u.
- **E2** `u(100000)` d'une récurrence : « limité aux 1000 premiers termes » ; ordre 2 et
  `u(n) = u(n-1)+2` : refus clair.
- **Questions à David** : premier terme d'une récurrence (pas de carte dans la calculatrice) ;
  `u_n = …` qui définit ; `.variations` d'une suite sur les entiers ; `.résoudre` en n entier ;
  `.limite u` sans point.

### Réponses de David (2026-12-01 : recos demandées, puis « oui »)

- **Premier terme** : `u(n+1) = 0,5u(n)+3 avec u(0) = 3` sur une ligne, et `u(0) = 3` tapé seul
  quand u est déjà une récurrence ; sans rien, u₀ = 0. Seul le rang de départ pose le premier
  terme : `u(5) = 11` reste un test.
- **`u_n = 2n+1`, `u_{n+1} = 0,5u_n+3` définissent**, au registre ET dans l'Atelier, même PR.
- **`.limite u` sans point** d'une suite : la limite en +∞, registre et Atelier.
- **Découpage** : une PR pour cette famille (définir, premier terme, termes, `u_n` lue dans les
  commandes, refus des récurrences, `.limite u`) ; **ensuite une PR « n entier »** avec sa phase 0
  (`.variations` d'une suite par le signe de u(n+1) − u(n), `.résoudre` en n entier). En
  attendant, la réponse « fonction sur ℝ » d'une suite explicite reste, inscrite aux écarts.

### Écriture (2026-12-01)

- **Tests d'abord** : `atelier/__tests__/suites-registre.test.ts`, 40 rouges sur les 50 cas de
  départ avant le code ; 74 après la revue (24 de revue, 21 vérifiés rouges avant correctif).
- **`cli/core/session-sequences.ts`** (neuf, agent `mathast-expert`) : lecture de
  `u(n+1) = … avec u(0) = 3`, de `u_n = …` (récrite `u(n) = …`), du premier terme tapé seul ;
  termes (`u_5` → `u(5)`, récurrence itérée en flottant, 15 chiffres, 1000 termes) ; `u_{n+1}`
  lue `u(n+1)` dans les commandes (appelé par `withSessionFunctions` : c'était la source du
  charabia `2n+1_{n+1}`, au registre comme dans l'Atelier) ; refus.
- **État** : `EvalState.recurrences` (corps, premier rang, premier terme), à côté de
  `functions` ; une suite explicite reste une fonction de la lettre n. Le registre ne reçoit
  jamais de récurrence de l'Atelier (`syncEngine` ne les lie pas).
- **Atelier** (`calcul.ts`, `limit.ts`) : `u_n = …` / `u_{n+1} = …` définissent, premier terme
  par `avec u(0) = 3` ou `u(0) = 3` seul (`recurrenceFirstTerm`), `.limite u` sans point. Les
  lecteurs de texte sont ceux du registre.
- **Vigilance tenue** : `u_n` tapée seule sur une ligne de calcul répond toujours `u_n`
  (`noms-indices-suites.test.ts`) ; seuls les termes à rang entier deviennent des appels.

### Revue et vérifications (2026-12-01)

- **`code-reviewer` Opus** (145 lignes comparées avec `origin/main`, registre et Atelier) :
  aucune ligne d'avant cassée (inconnues indicées, `avec` des hypothèses, `f(0) = 3` d'une
  fonction, `\mu_3`, `u_3(2)`). Corrigés d'après elle, test rouge d'abord : `u'(3)`, `u''(2)`,
  `u^{-1}(3)` d'une récurrence répondaient le TERME (refus : « « u » est une suite : elle ne se
  dérive pas. ») ; `.def u(n) = …` et `.undef u` refusés après une récurrence ; `f(n+1) = 2f(n)`
  remplaçait une fonction de x, `a_n = 3` une valeur, sans rien dire (refus de l'Atelier) ;
  premier terme non vérifié (`u(0) = x`) ; Atelier : `avec u(0)=1/3` refusé laissait la carte
  créée ; `.limite u` d'une récurrence ; `v_n` dans le corps d'une récurrence.
- **Écarts attendus avec `main`** : `x_n = 3` passe de `faux` à « x est réservé » ; avec `a(x)`
  définie, `.résoudre a_1+2=5` lit `a(1)` comme l'Atelier.
- **Laissés, dits à David** : les termes d'une récurrence sont des flottants montrés comme
  exacts (`u(60)` de `2u(n)`, `u(0) = 1` → `1152921504606850000`, sans `≈`), dans l'Atelier
  aussi, antérieur ; `.résoudre u_n = 11` répond `S = {5}` au registre et « u_n n'est pas une
  variable » dans l'Atelier ; `a(n) = 3` tapée directement remplace une valeur `a` sans rien
  dire (antérieur, `.def`) ; `.fns` ne liste pas les récurrences ; `v(n) = u(n)+1` avec u
  récurrente n'est refusée qu'au calcul.
- **Laissé (cas fabriqué)** : récurrence au rang 1, puis explicite, puis récurrence : le
  registre repart au rang 0, l'Atelier garde le rang 1.

## Termes exacts d'une récurrence (V159) et note de redéfinition (2026-12-01)

Ordre validé par David le 2026-12-01, points (1) et (2), une seule PR (`fix/registre-reference-exact`).

### Écriture

- **V159** : `mathAST/cli/core/recurrence-exact.ts` (`exactRecurrenceTerm`) itère en fractions
  avec l'évaluateur du moteur et son drapeau `exact`, tant que chaque terme est un rationnel
  d'au plus 1 000 caractères (`MAX_EXACT_CHARACTERS`, la règle des grandes fractions) ; sinon
  l'ancien calcul en flottants, et la réponse est dite « ≈ ». Registre : `withRecurrenceTerms`
  rend `approximate`, `saidApproximate` (`web-repl-engine.ts`). Atelier : `exactTermOf`
  (`engine.ts`), `recurrenceTermsIn` (`calcul.ts`). La grille et le tableau de valeurs gardent
  leurs décimaux (`termsOf`).
- **Choix d'écriture, dits à David** : une suite écrite en décimaux répond le décimal exact
  (`0,5u(n)+3` → `5,90625`, pas 189/32) ; une réponse approchée garde 15 chiffres quand c'est
  le terme seul, et passe au décimal du mode décimal (4 décimales) dès que le calcul en ferait
  une fraction de flottants ou plus de 15 chiffres (`u(3)+1/3` → `≈ 2,3162`) ; plus de
  « Valeur approchée » à côté d'une réponse déjà dite « ≈ ».
- **Note de redéfinition** (registre seulement, `defineTypedFunction`) : `f(x) = 0` avec f
  définie remplace f, et `note` dit « f est remplacée (elle valait x^2). Pour résoudre :
  .résoudre x^2 = 0 ». ⚠️ Écart avec le texte validé (« .résoudre f(x) = 0 ») : f vaut déjà 0,
  cette commande répondait `S = ℝ` (revue) ; la note cite donc l'ancienne formule. Pas de note
  quand la même formule est retapée (même avec une autre lettre) ; sans « Pour résoudre » pour
  une suite ou une fonction de plusieurs lettres. L'Atelier n'a pas la note : sa carte change
  sous les yeux de l'élève (à étendre si David le veut).

### Revue et vérifications

- **`code-reviewer` Opus** : aucune valeur fausse donnée pour exacte (négatifs, décimaux,
  grands nombres, premiers termes pris dans l'Atelier, refus et limites inchangés). Corrigés
  d'après elle : le conseil de la note (ci-dessus) et ses faux positifs ; `u(1)^2` d'une suite
  à racine montrait 29 chiffres (`≈ 3,0000000000000093754959444544`).
- **À l'écran** (Chrome, lien du tailnet, Atelier) : `u(2)` → 1/9, `u(40)` →
  1/12157665459056928801, `v(3)` d'une suite à racine → `≈ 1,96157056080646`, `v(3)+1/3` →
  `≈ 2,2949`.
- **Laissés, dits à David** : « ≈ » devant une valeur exacte par hasard (`u(n)^{0,5}` depuis
  4 → `≈ 2` : l'évaluateur ne dit pas exact) ; rien n'est mis en cache, `u(999)` d'une suite
  harmonique prend 130 ms, trois termes sur une ligne 350 ms ; `u(n)^2` depuis 2 : `u(12)`
  (1 234 chiffres) répond toujours « la suite diverge » (le flottant déborde, antérieur) ;
  Atelier : `u(n+1) = (-1)^n u(n) + 2^n` → « u est mal définie » (le registre répond, antérieur
  non vérifié sur `main`).

## PR « n entier » — phase 0 (2026-12-01, À VALIDER par David)

Worktree `ubumaths-wt-registre-reference`, branche `feat/registre-n-entier`. Écart V158, plus V160
et la note de redéfinition dans l'Atelier (partent avec, validé le 2026-12-01).

### Sonde (vitest jetable, `executeTyped` et `runInput`, 62 lignes, supprimée)

- **`.variations u`** d'une suite explicite : partout l'étude de la fonction de n sur ℝ, registre
  et Atelier (dérivée `f'(n)`, intervalles réels, limite en −∞). `n^2-4n` : minimum en n = 2,
  juste par hasard ; `n^2-5n` : « minimum f(5/2) = −25/4 », rang qui n'existe pas ; `1/n` :
  étudiée sur ]−∞ ; 0[ ; `(-1)^n`, `(-2)^n` : « non déterminés » ; `sin(n)` : points critiques en
  ±π/2. `.variations u(n)` et `.variations u_n` : la même étude. Récurrence : refus (E1, gardé).
- **`.résoudre`** avec une suite : solutions réelles. `u(n) = 4` (2n+1) → `S = {3/2}` ;
  `n^2-4n = 5` → `S = {−1 ; 5}` ; `n^2-4n = 4` → `{2−2√2 ; 2+2√2}` ; `u(n) > 100` →
  `S = ]99/2 ; +∞[` ; `u(n) < 0` → `S = ]−∞ ; −1/2[` ; `n^2-4n < 0` → `S = ]0 ; 4[` ;
  `2^n = 100` → `S = {ln(100)/ln(2)}` ; `2^n > 100` → `n > ln(100)/ln(2) ≈ 6,64` (tranché, reste).
- **V160** : `u(n+1) = u(n)^2`, `u(0) = 2` : `u(11)` répond ses 617 chiffres, `u(12)`, `u(20)`,
  `u(500)` → « n'est pas un nombre fini : la suite diverge ». `10u(n)` : `u(999)` écrit ses 1 000
  chiffres. `2^5000` tapé seul reste `2^{5000}` (« Valeur exacte trop longue »).
- **Note de redéfinition** : registre `f(x) = 0` → note ; Atelier → définition, aucune note.
- **Vu en passant** : `u(n) = 1/n`, `.résoudre u(n) < 0,01` : refus au registre, et l'Atelier
  répond `S = ]−∞ ; 0[` (faux, il manque ]100 ; +∞[, sortie texte vide) — à inscrire aux écarts.

### Comportements proposés

**`.variations` d'une suite explicite** (fonction de la lettre n, L1) — plus de dérivée, plus de
réels : la différence u(n+1) − u(n), son signe sur les rangs, la conclusion, la limite en +∞.

- **V-N1** `2n+1` : « u(n+1) − u(n) = 2 > 0 : u est croissante » ; limite +∞.
- **V-N2** `n^2-4n` : différence 2n − 3 ; « décroissante jusqu'au rang 2, croissante à partir du
  rang 2 ; plus petit terme u(2) = −4 ».
- **V-N3** `3*2^n` croissante, `0,5^n` décroissante, `5` constante.
- **V-L1** `n^2-5n` : différence 2n − 4, nulle au rang 2 : « décroissante jusqu'au rang 2,
  u(2) = u(3) = −6, croissante à partir du rang 3 ».
- **V-L2** `1/n` : pas de terme au rang 0, étudiée à partir du rang 1 : décroissante.
- **V-L3** `(-1)^n`, `(-2)^n`, `sin(n)` : « ni croissante ni décroissante : u(1) < u(0) et
  u(2) > u(1) » (deux écarts de signes contraires suffisent à le prouver).
- **V-E1** signe de la différence non établi : refus honnête, jamais l'étude sur ℝ.
- **V-E2** récurrence : le refus actuel, inchangé. Expression nue (`.variations n^2-4n`) et
  fonction de x : l'étude de fonction, inchangée.

**`.résoudre` quand la ligne appelle une suite** (`u(n)`, `u_n`) — n est un rang, entier ≥ 0.

- **R-N1** `u(n) = 11` (2n+1) → `S = {5}`. `u(n) = 4` → aucun rang (« n = 3/2 n'est pas un
  entier »).
- **R-N2** `u(n) > 100` → `n ≥ 50`. `u(n) < 10` → `n ≤ 4`. `n^2-4n < 0` → `1 ≤ n ≤ 3`.
  `n^2-4n > 10` → `n ≥ 6`.
- **R-L1** `n^2-4n = 5` → `S = {5}` (−1 écarté). `n^2-4n = 4` → aucun rang. `2^n = 100` → aucun
  rang ; `2^n = 8` → `S = {3}`.
- **R-L2** `u(n) < 0` (2n+1) → aucun rang. `u(n) > -5` → tous les rangs.
- **R-L3** `… dans [0;200]` : `50 ≤ n ≤ 200`. Deux suites (`u(n) = v(n)`) : entier aussi.
- **R-L4** seuil en ln (`2^n > 100`) : `n > … ≈ 6,64`, inchangé (tranché).
- **R-E1** ce que le moteur ne sait pas résoudre reste refusé ; `.résoudre 2n+1 = 4` sans suite
  et `u(x) = 4` restent sur ℝ.

**V160** — **T-N1** `u(12)` de `u(n)^2` → `≈ 1,04438888141315 × 10^1233` (15 chiffres, comme
les autres termes approchés). **T-E1** terme hors de portée (`u(500)`) : « trop grand pour être
calculé », plus « la suite diverge ».

**Note de redéfinition dans l'Atelier** — **A-N1** `f(x) = 0` avec f définie : la carte change
ET la ligne dit « f est remplacée (elle valait x^2). Pour résoudre : .résoudre x^2 = 0 » ; mêmes
règles qu'au registre (pas de note si la formule est la même, pas de « Pour résoudre » pour une
suite).

### Questions à David

1. Premier rang d'une suite explicite : 0, sauf si le terme n'existe pas (1/n → rang 1) ?
2. Écriture des inéquations : `n ≥ 50`, `1 ≤ n ≤ 3` (reco) ou la liste / un ensemble ?
3. `.variations` : garder la limite en +∞ sous la conclusion (reco) ?
4. Terme trop grand : « trop grand pour être calculé » à la place de « la suite diverge » (reco) ?

### Réponses de David (2026-12-01 : « je te suis »)

Les quatre recommandations sont prises : (1) premier rang 0, sauf terme inexistant (`1/n` → rang

1. ; (2) inéquations écrites `n ≥ 50`, `1 ≤ n ≤ 3` ; (3) limite en +∞ gardée sous la conclusion
   de `.variations` ; (4) « trop grand pour être calculé » à la place de « la suite diverge ».
   Écart vu à la sonde inscrit : **V162** (`1/n < 0,01` dans l'Atelier).

### Écriture, revue, écran (2026-12-01)

- **Code** (agent `mathast-expert`, tests d'abord : 35 rouges sur 47, puis 20 rouges sur 65 à la
  revue ; 70 tests à la fin, `suites-n-entier.test.ts`) : `cli/core/integer-ranks.ts` (premier
  rang, `rankSetting`, `solveOnRanks`), `sequence-variations.ts`, `redefinition-note.ts` (sortie
  de `defineTypedFunction`), `recurrence-exact.ts` (écriture scientifique, borne de 20 000
  chiffres). Un seul code pour le registre (`solve.command.ts`, `variations.command.ts`) et
  l'Atelier (`sequenceCommand`, `calcul.ts`). La conclusion de `.variations` et la raison de
  « aucun rang » vont dans `note` ; la réponse est la différence, ou les rangs.
- **`code-reviewer` Opus** (215 lignes sondées, 202 comparées à `main`) : 30 suites en
  `.variations` sans conclusion fausse, mantisses de V160 vérifiées contre BigInt, 55 lignes
  « inchangées » identiques. Corrigés d'après elle : valeur de session dans la formule
  (`a := 2`, `u(n) = a n` : refus et réponse sur ℝ au registre) ; suite constante (`S = ℝ` au
  registre) ; premier rang ≠ 0 écrit (`2 ≤ n ≤ 10`) et dit en note ; l'Atelier ne retombe plus
  sur ℝ quand les rangs ne répondent pas (`n^2 > 1000000` → `S = ∅` avant, refus maintenant, des
  deux côtés) ; palier au sommet ; `10^(-n)` ; refus de `u(15)` vite (borne du test portée de 300 ms à 3 s le 2026-12-01 : 871 ms mesurés dans la suite complète, machine chargée).
- **À l'écran** (Chrome, lien du tailnet, Atelier) : `.variations w` de `n^2-5n`, `.résoudre
w(n) < 0` → `1 ≤ n ≤ 4`, `t(12)` → `≈ 1,04438888141315 × 10^1233`, `t(500)` → « trop grand
  pour être calculé », `w(n) = 0` → note « w est remplacée (elle valait n^2-5n). ». Deux défauts
  vus là et corrigés : note en charabia (`{5-3sqrt(5)}/2` → `(5-3√5)/2`, `valueInWords`), palier
  dit deux fois. Vu aussi : la carte « à partir du rang » n'était pas lue → elle compte
  maintenant (`startsAt`).
- **Écarts avec le texte validé, dits à David** : seuil de 20 000 chiffres ; « u(k) ne se
  calcule pas : un des termes jusqu'à lui n'est pas un nombre réel. » ; une division par zéro
  dans une récurrence dit « trop grand pour être calculé » (le flottant ne distingue pas) ; pas
  de limite dite pour `(-1)^n`, `sin(n)`, `n·0,9^n` ; puissance `a^(cn+k)` mise en facteur.
- **Laissés** : `sqrt(n)`, `ln(n)`, `3^n/n` refusées par `.variations` (V-E1) ; `1/(n-250)`
  refusée ; `n^2 > 1000000` refusée (le moteur ne la résout pas sur ℝ) ; V162 : l'Atelier
  refuse maintenant comme le registre, la réponse juste manque toujours ; Atelier : premier
  terme en fraction (`u(0) = 3/2`) refusé, règle S1, donc u₀ reste 0 (pas un bug, le registre
  l'accepte).
- **Réponses de David (2026-12-01, recos demandées puis « je valide »)** : (a) suite avec un
  trou (`1/(n-3)`) : état actuel gardé, étudiée après le trou, avec la note ; (b) second chemin
  de `.variations` par la fonction : oui, dans une petite PR à part après celle-ci, limité au
  cas où le signe de la différence n'est pas trouvé et où la fonction est monotone sur tout
  l'intervalle à partir du premier rang.

## PR « .variations par la fonction » (2026-12-01)

Second chemin validé par David le 2026-12-01 (point (b) ci-dessus), `functionConclusion` dans
`cli/core/sequence-variations.ts`, un seul code pour le registre et l'Atelier.

- **Ordre** : signe de u(n+1) − u(n) ; sinon deux écarts contraires (« ni croissante ni
  décroissante ») ; sinon la fonction x ↦ u(x) ; sinon le refus, inchangé.
- **Quand la fonction conclut** : définie sur tout [premier rang ; +∞[ (ni trou ni point
  exclu), zéros de la dérivée trouvés, même sens sur tout l'intervalle. Une dérivée nulle au
  premier rang seulement est admise (`ln(n) - n` sur [1 ; +∞[). Garde-fou : 50 termes qui ne
  contredisent pas le sens. Le rang de départ de la carte compte (`ln(n)/n` à partir du rang 3 :
  décroissante).
- **Réponse** : la fonction (`x ↦ √x`), plus la différence qui ne conclut pas ; note « x ↦ √x
  est croissante sur [0 ; +∞[, donc u est croissante. Limite en +∞ : +∞. ».
- **Sonde** (vitest jetable, 48 formules, chaque conclusion par la fonction comparée à 300
  termes) : aucune conclusion fausse. Concluent : `sqrt(n)`, `ln(n)`, `3^n/n`, `ln(n) - n`,
  `n - ln(n)`, `n ln(n)`, `sqrt(n^2+1)`, `sqrt(n+1) - sqrt(n)`, `1/ln(n)`, `exp(n)/n`,
  `arctan(n)`, `exp(sqrt(n))`. Restent refusées : `sqrt(n) - n` et `n - sqrt(n)` (dérivée nulle
  en 1/4), `n + sin(n)`, `1/(n-250)`, `ln(n-2,5)`, `(1+1/n)^n`, `n sin(1/n)`.
- **Écarts avec le texte validé, à dire à David** : le signe de la dérivée est celui de l'étude
  de fonction de `.variations`, lu sur des valeurs entre deux zéros trouvés (comme pour une
  fonction) ; pas de limite dite pour `3^n/n` et `arctan(n)` (le moteur ne la trouve pas) ; un
  produit s'écrit `x*ln(x)` dans la note.
- **À l'écran** : `e2e/verifs/atelier-suites-ecriture.spec.ts` (réponse, note, refus de
  `sqrt(n) - n`) ; capture lue pour `ln(n) - n`.
- **`code-reviewer` Opus** (~190 formules sondées, 22 conclusions par la fonction, toutes
  justes ; domaines troués, valeurs absolues, parties entières, sinus : refusés). Corrigés
  d'après elle : phrase fausse « u(2) n'existe pas » quand le rang de départ de la carte dépasse
  le premier terme (défaut déjà sur `main`, pour toute `.variations` de suite) → « u est étudiée
  à partir du rang 3. » ; les morceaux doivent aller du premier rang à +∞.
- **Vu, non touché, à dire à David** : `.variations` de `2^n/n^100` ne rend pas la main (plus
  de 2 min). L'étude de fonction y prend 35 ms : le blocage est avant le second chemin, dans la
  différence ou son signe, donc déjà sur `main` depuis #3540. À inscrire aux écarts.
- **Suite serveur complète** : 75 216 verts, 2 tests chronométrés tombés sous charge, verts
  rejoués seuls ; `types:cliquet` tenu.

## PR « signe au-delà de 100, grande somme en un passage » (2026-12-01)

Les trois points validés par David (« je te suis »), un seul commit de code.

- **V163, la cause n'était pas où l'écart la plaçait.** `2^n/n^100` refuse en 150 ms sur `main` ;
  c'est `1,5^n/n^100` (base décimale) qui gelait. Profil : `tidy/sign.ts`, `positiveByStructure`
  et `nonNegativeByStructure` se relisaient l'une l'autre à chaque étage d'une somme, coût 2^n
  pour n termes ((n+1)^100 développé : 101 termes ; ×2 par unité d'exposant, 32 s à 26).
  Corrigé par un seul passage (`provenSign`, `signByStructure`) : même réponse, coût linéaire.
  Sonde jetable : 39 788 expressions tirées au hasard, 0 différence avec l'ancien code ; la
  revue en a refait 17 937 avec trois contextes de types, 0 écart. `1,5^n/n^100` : refus en
  0,3 s. `2^n/n^100` reste refusée (décroît jusqu'au rang 144 puis croît : ni le signe ni la
  fonction ne concluent).
- **V162, plus large que l'écart.** Les points d'essai du signe (`getSamplePoints`) s'arrêtaient
  à ±100 sur un intervalle infini : au-delà d'un zéro ≥ 100, signe inconnu. Étaient refusées :
  `.résoudre x > 100`, `u(n) > 1000` (u(n) = 2n+1), `1/n < 0,01`, `n^2 > 1000000`. Corrigé
  (`infinityStandIn`) : on part de la borne finie quand elle dépasse ±100. `1/n < 0,01` →
  `n ≥ 101`.
- **Tests qui assertaient le bug** : « revue 4 : ce que les rangs ne savent pas » tenait ces
  refus pour voulus ; ils attendent maintenant les réponses (`n ≥ 1001`, `n ≥ 101`, « aucun
  rang »), et `.variations` de `1/(n-250)` conclut (décroissante à partir du rang 251).
- **Phrase de `.résoudre`** : oui, elle disait aussi « u(2) n'existe pas » avec une carte qui
  commence au rang 3 (`rankSetting`). `studiedFromSentence(name, first, defined)` pour les deux
  commandes.
- **`code-reviewer` Opus, un finding bloquant, corrigé** : avec des points au-delà de 100, une
  valeur minuscule (`(x-100)*e^(-x)` ≈ 10⁻⁴⁴) était lue « nulle » → `S = ∅` et « constante » là
  où `main` refusait. `afterFarBound` : au-delà de ±100, « nul » devient « inconnu », le refus
  d'avant revient. Le même défaut existe sur `main` en deçà de 100 (`(x-50)*e^(-x) > 0` →
  `S = ∅`) : vu, non touché, à inscrire.
- **À l'écran** : `e2e/verifs/atelier-suites-ecriture.spec.ts` (`n ≥ 101` et sa note,
  `x > 100`, refus de `1,5^n/n^100` sans gel), capture lue.
- **Docs** : `docs/systeme/mathast/README.md`, `docs/systeme/mathast/tidy-spec.md`,
  `docs/systeme/atelier.md`.

## Frontière calcul / mémoire — étude (2026-12-01, À TRANCHER par David)

David, le 2026-12-01 : « le problème dans la descente vers le registre, c'est la distinction
entre la partie calcul du registre et la partie "mémoire" de l'atelier qui articule tous les
objets entre eux » ; puis « question primordiale qu'il faut trancher avant de continuer ».
Rien n'est codé. Trois inventaires par agents (mémoire de l'Atelier, mémoire du registre,
appels entre les deux : `calcul.ts` et `engine.ts` lus en entier), puis une sonde vitest
jetable (`executeTyped` et `runInput`, 22 suites de lignes, supprimée).

### Ce qui existe

- **Mémoire de l'Atelier** (`atelier.svelte.ts`, 4 575 lignes, runes Svelte) : six genres
  d'objets (valeur, fonction, suite, liste, point, courbe), rangés par leur TEXTE tapé. Les
  liens entre objets ne sont pas stockés : ils sont relus du texte, et tout l'atelier est
  recalculé à chaque changement (`recomputeAll`) — statuts prêt / en attente / en erreur,
  cycles, renommage et suppression en cascade. Ce qu'un calcul peut avoir besoin de savoir d'un
  objet : sa formule, sa lettre (`f(t)`), son ensemble écrit (« sur [0;5] », morceaux), le
  premier rang et le premier terme d'une suite, le paramètre qu'il attend (`f(x) = a x` sans
  `a`). Réglages : unité d'angle, mode de domaine ; le mode exact / approché vit dans le moteur.
- **Mémoire du registre** (`cli/core/eval-state.ts`, `WebReplEngine`) : un sac à plat —
  valeurs, fonctions, récurrences, mode, dernière expression, dernière grandeur. Aucun lien
  entre objets : tout est relu au moment du calcul. Elle s'écrit par des lignes (`f(x) = …`,
  `u(n+1) = …`, `a := 2`). Elle est née de la descente (`f(x) = …` au registre, suites) pour
  les outils sans Atelier.
- **`pnpm math`** (`repl.ts`, `cli.ts`) : un autre chemin encore, sans `WebReplEngine` — ni
  virgule décimale, ni fonctions dépliées, ni récurrences.

### Entre les deux : trois mécanismes à la fois

1. L'Atelier **recopie** ses objets prêts dans le sac du registre avant chaque calcul
   (`syncEngine`, `atelier/engine.ts:167` ; en-tête : « l'atelier détient les noms,
   `WebReplEngine` n'est qu'un calculateur qu'on remet en accord »). N'y entrent pas : les
   récurrences, les listes, les ensembles « sur », les morceaux, le premier rang, les objets en
   attente.
2. L'Atelier **remplace lui-même** les noms dans le texte de toute commande (`substituteNames`,
   `calcul.ts:1770`), y compris ce qu'il vient de recopier.
3. Le registre **sait lire** `f`, `a`, `u_n` dans son sac (`withSessionFunctions`,
   `withSessionValues`) — lecture qui ne sert jamais dans l'Atelier, la ligne arrivant déjà
   remplacée.

Plus ce qui passe à la main, argument par argument (`startsAt` pour le rang de la carte). Deux
décisions se contredisent : « l'atelier détient les noms » (chantier de l'Atelier) et « le
registre lit `f` tout seul » (ce chantier, pour la calculatrice). Quinze doublons relevés
(remplacer f, termes de récurrence, premier terme, `u_3`, `avec` / `dans`, virgule, degrés, nom
de la dérivée, refus « dépend d'un paramètre »…). L'Atelier n'appelle jamais la porte
`executeTyped` de l'ADR 0046 : il traduit la virgule lui-même et appelle `execute`.

### Mesuré (sonde du 2026-12-01)

- `f(x) = a*x`, `a := 2`, `f(3)` : registre « Écriture non reconnue », Atelier `6` (V165).
- `b <- 5` dans l'Atelier : aucune carte, `b+1` → `6`, puis `b + 1` dès qu'un objet change :
  une valeur fantôme dans le sac du moteur (V166).
- `a = 2` : l'Atelier crée la valeur ; le registre répond `faux` (c'est un test).
- `.variations f` avec `f(x) = a x` : l'Atelier refuse (« dépend de a »), le registre étudie
  avec la lettre.
- `.dériver a^2 pour a`, a = 3 : Atelier `0`, registre `2a` (famille déjà dite « cas
  fabriqué » le 2026-11-30).
- `u(n+1) = 2u(n) avec u(0) = 1/3` : refusée dans l'Atelier, acceptée au registre (déjà dit).
- `f(x) = x^2-4 sur [0;5]`, fonction par morceaux : l'Atelier seul ; le registre refuse.
- `.variations u`, carte au rang 3 : l'Atelier étudie à partir de 3 (par `startsAt`), le
  registre à partir de 0.
- Pareils des deux côtés : `.dériver f` avec `f(t)`, `g` qui cite `f` redéfinie, premier terme
  nommé, `.intégrer f` avec une valeur.

### Les questions

- **F1 — Le registre garde-t-il une mémoire ?**
  - (a) **Non : il calcule.** Chaque appel reçoit la ligne ET une « fiche des objets » (ce que
    l'appelant sait : formules, lettres, ensembles, rangs, valeurs, réglages). Il ne retient
    rien entre deux lignes. L'Atelier remplit la fiche depuis ses objets et cesse de remplacer
    le texte lui-même : une seule lecture des noms, celle du registre. `startsAt` disparaît
    dans la fiche. Une ligne qui définit (`f(x) = …`, `u(0) = 3`) est LUE par le registre, qui
    répond « ceci définit f » ; c'est l'appelant qui range.
  - (b) **Oui : il porte la mémoire commune**, et l'Atelier n'y ajoute que l'écran (cartes,
    couleurs, figures). Il faut alors y descendre les liens, les statuts, le renommage, la
    suppression en cascade, l'annulation : le cœur des 4 575 lignes de l'Atelier.
  - (c) Les deux mémoires restent, avec une règle de recopie écrite. C'est l'état actuel, mis
    par écrit.
- **F2 — Quelle mémoire pour la calculatrice et `pnpm math` ?** (seulement si F1 = a)
  - (a) Le petit sac d'aujourd'hui, sorti du registre : il range et fournit la même fiche.
  - (b) La mémoire de l'Atelier sans son écran, partagée (un seul module de mémoire pour les
    trois outils). Plus propre à terme, gros travail (séparer la classe de Svelte).
- **F3 — Ce qu'un calcul a le droit de savoir d'un objet** (le contenu de la fiche) : formule
  et lettre ; ensemble écrit (« sur », morceaux) ; pour une suite, explicite ou récurrence,
  premier rang, premier terme ; valeur ; paramètre attendu ; mode exact / approché ; unité
  d'angle. Jamais : couleur, carte, tracé, listes de la grille tant que stats et lois restent
  dans l'Atelier (Q1).

### Reco (pas une décision)

F1 (a), F2 (a) maintenant sans fermer (b), F3 telle quelle. Raisons : c'est la même forme que
l'ADR 0046 (une porte, les outils ne traduisent rien) ; c'est ce que dit déjà l'en-tête de
`engine.ts` ; les deux défauts mesurés (V165, V166) et `startsAt` viennent tous du sac caché ;
(b) de F1 revient à réécrire l'Atelier. Coût de (a) : pendant la transition l'Atelier garde son
remplacement pour ce que la fiche ne porte pas encore (en attente, `f'`, `f⁻¹`, morceaux,
« sur »), avec une liste écrite qui se vide PR par PR ; chaque divergence mesurée ci-dessus
devient une petite question de comportement. Si David tranche : ADR (skill `domain-modeling`),
puis phase 0 de la première PR.

### Trois étages (VALIDÉ par David le 2026-12-01 : « je valide »)

David : « il me faut le résultat le plus propre et le plus maintenable, quelle que soit la
quantité de travail demandée. Comment articuler l'atelier, la calculatrice, pnpm math ? ils sont
censés avoir chacun leur propre mémoire, non ? ou alors une mémoire dans le registre
permettrait de faire fonctionner les 3 bien séparément ? »

Réponse donnée : chacun son CONTENU, mais un seul CODE de mémoire. Le coût ne comptant plus,
la reco de F2 passe de (a) à (b).

1. **Calcul** (le registre) : ligne + fiche → réponse, ou « ceci définit f ». Ne retient rien.
2. **Mémoire** (un module neuf, TypeScript pur, ni dans l'Atelier ni dans les commandes) : les
   objets par leur texte, leurs liens, prêt / en attente / en erreur, renommer, supprimer, les
   règles de nom (`a = 2` définit-il ? `a(n) = 3` écrase-t-il `a` ?). Il fabrique la fiche. Il
   appelle le calcul pour lire une ligne ; le calcul ne le lit jamais.
3. **Outils** : l'Atelier (cartes, tracés, figures, grille, annuler, rangement), la calculatrice,
   `pnpm math`. Chacun crée SA mémoire (une instance) et passe par la porte de l'ADR 0046.

Écartés, avec la raison : trois codes de mémoire (les règles de nom divergent, c'est ce qui est
mesuré) ; la mémoire cachée dans les commandes (réponse qui dépend de ce qui a été tapé avant,
valeur fantôme V166, deux sources à remettre d'accord dans l'Atelier).

Point ouvert à étudier en phase 0, pas décidé : les liens traversent les genres (un point sur
une courbe cite une fonction, une formule de liste cite une valeur) ; le module commun doit-il
connaître les six genres de l'Atelier, ou trois (valeur, fonction, suite) avec des genres
ajoutés par l'outil ?

**ADR 0048 écrite le 2026-12-01** (`docs/adr/0048-calcul-memoire-outils-trois-etages.md`), termes
« mémoire des objets » et « contexte de calcul » au glossaire (`CONTEXT.md`), validés par David
(« je valide ») à la place de « fiche des objets », qui heurtait « fiche d'exercices ».

## Six genres — étude (2026-12-01, VALIDÉ par David : « je valide les recos des 3 premiers points »)

Lu : `atelier.svelte.ts` (`recomputeAll` l. 3563, `#refsOf`, `#readRefsOf`, `#shortcutKinds`,
`#numberRefs`, liste des méthodes publiques), `rename.ts`, `types.ts`, imports des modules
voisins. Pas lu en entier : `calcul.ts`, `formula.ts`, `construction*.ts`.

- Un seul espace de noms, un seul mécanisme de liens (relus du texte), ajouts par genre : premier
  terme d'une suite, bornes d'un « sur [k;5] », cartes `f′` / `f⁻¹`.
- Listes : lien dans un sens (la grille lit les objets, `#recomputeGrid` en dernier, Q1).
- Points, courbes : emmêlés avec les valeurs (`A = (a ; 2a)`, `S = AM`, `(AB)` qui change de
  genre, refus `a = A + 1`). Les lectures reçoivent déjà `isPoint` / `kindOf` en paramètre.
- Trois calculateurs : registre, géométrie (`construction.ts`, `measures.ts`, sur
  `geometry-core`), formules (`formula.ts`). Tous en TypeScript sans Svelte, tous reçoivent
  `Atelier` en type : ils recevront la mémoire.
- Svelte dans la classe : `items = $state([])` modifié en place, `cells` en `SvelteMap`,
  `#revision`, `#formats`, `#values`, `#figureFrame`. Rien d'autre.
- Affichage rangé sur l'objet : `plotted`, `display`, `slider`, `plottedWith`, `column`.
- Filet : 290 fichiers sous `src/lib/atelier/__tests__/`.

Décidé → ADR 0049 (six genres sans ajout ; calcul = trois calculateurs ; pochette). Le mot
« pochette » est le mien, pas au glossaire. Restent à valider avec le découpage : frontière de la
grille, ordre du travail (cf. « Reprendre ici »).

## Découpage — phase 0 (2026-12-01, VALIDÉ par David : « je valide », rien n'est codé)

Mesuré : 327 fichiers de tests font `new Atelier()` ; les composants appellent une soixantaine
de méthodes de la classe ; `calcul.ts` n'en lit presque que quatre (`get`, `functionNames`,
`names`, `objects`). Donc la classe `Atelier` GARDE ses méthodes pendant tout le chantier : elle
devient une coquille (Svelte, cartes, annulation) posée sur la mémoire. Les tests ne bougent pas.

- **Étape A — sortir la mémoire, à comportement identique** (aucune question de comportement) :
  A1 module neuf, objets + liens + états (`recomputeAll`) ; A2 créer, modifier, renommer,
  supprimer en cascade ; A3 listes et textes de la grille ; A4 photo / restauration (la pile
  d'annulation reste à l'Atelier) ; A5 l'affichage passe dans la pochette (format des fichiers
  enregistrés inchangé) ; A6 les modules voisins reçoivent la mémoire au lieu de l'`Atelier`.
- **Étape B — `pnpm math` minimal sur la mémoire** : la preuve qu'elle vit sans écran.
- **Étape C — le contexte de calcul** : le registre le reçoit ; `syncEngine`,
  `substituteNames`, `startsAt` et l'état caché (`EvalState`) disparaissent ; `.def`, `.let`…
  deviennent des gestes de la mémoire. Une PR par famille, chacune avec ses divergences
  (`a = 2`, V165, V166, `.variations f` à paramètre, premier terme `1/3`, « sur », morceaux).
  Règle par défaut : la réponse de l'Atelier fait foi. Découpage fin à écrire après A
  (`calcul.ts`, 4 598 lignes, pas encore lu en entier).
- **Étape D — `pnpm math` complet**, puis la calculatrice.
  **Corrigé le 2026-12-05** (David : « je valide ») : l'étape D = `pnpm math` complet SEUL. La
  calculatrice est construite par la session « calc », hors de ce chantier ; celui-ci répond
  seulement à ses demandes (réponses rangées, formes des réponses).

Pièges prévus : la réactivité (aujourd'hui `items[i] = …` sur un tableau `$state`) — mesurer le
glissement d'un curseur avant / après dès A1 ; une PR = une session.

## PR A1 — la mémoire des objets sort de la classe Atelier (2026-12-01)

Go de David (« go ») sur le découpage validé. Aucune question de comportement.

### Écriture

- **Module neuf** `src/lib/object-memory/object-memory.ts`, classe `ObjectMemory` (1 400 lignes
  sorties de `atelier.svelte.ts`, 4 575 → 3 300), déplacées par blocs, sans réécriture : `cited`,
  `#refsOf` et son mémo, `dependents`, `allDependents`, `citedNames`, `citesItself`, `build`,
  `recomputeAll` et toutes ses passes, `valuesOf`, `intervalValues`, les ensembles à paramètre,
  les mémos par révision (mesures, arbres, constructions, angles, approchées), `isMiswritten`.
  Constantes et messages suivis : `CIRCULAR`, `brokenMessage`, `pendingMessage`,
  `functionAsNumberMessage`, `WRITTEN_ANGLE`, `UNIT_WRITTEN`, `DEFAULT_SLIDER`, `widenedSlider`.
- **Réactivité : le rangement est PRÊTÉ** (`ObjectStore` : `items`, `revision`). L'Atelier donne
  des accesseurs vers son tableau `$state` et son compteur (`#ownStore`) ; la mémoire écrit
  `items[i] = …` sans connaître Svelte, le setter de `revision` appelle toujours
  `#touchedOutsideStep`. Choix fait seul, parce que c'est le seul qui ne change RIEN au suivi des
  cartes ; à redire à David (autre voie écartée : la mémoire prévient, l'Atelier recopie — le
  suivi case par case serait perdu).
- **Transitoire, jusqu'à A6** : la mémoire garde l'`Atelier` (`#host`, type seul) pour le passer
  aux calculateurs voisins (`engine.ts`, `construction.ts`, `measures.ts`, `reciprocal.ts`) ; la
  grille se recalcule par un rappel (`#afterStatuses` → `#recomputeGrid`, jusqu'à A3). Donc une
  mémoire seule, sans Atelier, ne juge encore que des objets en attente ou vides.
- La classe `Atelier` garde toutes ses méthodes publiques (délégations) ; aucun test existant
  modifié. Test neuf `src/lib/object-memory/__tests__/sans-ecran.test.ts` : aucun fichier du
  module ne charge Svelte (import, `export … from`, `import()`, sous-dossiers).

### Mesures (figure de 24 objets, un cran du curseur `a`)

|                                                | avant (`origin/main`) | après                 |
| ---------------------------------------------- | --------------------- | --------------------- |
| node, 400 crans, médiane (3 passes)            | 4,49 · 4,51 · 4,46 ms | 4,52 · 4,50 · 4,69 ms |
| Chromium, `slideTo` (`banc-curseur`, 3 passes) | 6,7 · 6,8 · 6,8 ms    | 6,7 · 6,6 · 6,8 ms    |
| Chromium, rendu compris                        | 13,2 · 13,0 · 13,2 ms | 13,5 · 13,2 · 13,4 ms |

### Revue et vérifications

- `code-reviewer` (Opus) : aucune différence de comportement (1 421 lignes retirées retrouvées
  une à une, aucun état en double, ordre d'initialisation, setter de `revision`, proxy `$state`,
  523 modules chargés sans Svelte). Corrigé : garde du test trop étroite (regex, sous-dossiers),
  titre du test du rangement trop large, six commentaires renvoyant à des membres partis.
- `check:incremental` 0 erreur, cliquet tenu ; 8 047 tests serveur de `src/lib/atelier`, 1 005
  tests navigateur (`src/lib/components/atelier`, `src/lib/atelier`). Suite serveur entière :
  4 échecs sous charge (`ci-integration-empreinte`, `ci-integration-exclusions`,
  `ci-lint-fichiers`, `answer-complexity-corpus`), verts rejoués seuls.
- À l'écran : `pnpm test:verifs` sur 8 fichiers de l'Atelier (géométrie, cartes, calcul,
  intervalle à paramètre, réciproque, annuler, suites, morceaux), ordi-chrome : 109 passées,
  **2 en échec, À L'IDENTIQUE sur `origin/main`** (ancien fichier remis le temps du test), donc pas
  de cette PR, non touchées, à dire à David : `atelier-cartes.spec.ts:66` (#1305 : « sur » tapé
  dans une carte rend `x^2\text{sur}[0;+\infty[` au lieu de `x^2sur[0;+\infty[`) et
  `atelier-fonctions-par-morceaux.spec.ts:84` (`x+1 pour x!=1,5 pour x=1` : « Je n'ai pas su lire
  la condition »).

## PR A2 — créer, modifier, renommer, supprimer passent dans la mémoire (2026-12-01)

Go de David (« go ») sur la prochaine action du bloc. Aucune question de comportement.

### Écriture

- **Déplacés par blocs** (script, sans réécriture) de `atelier.svelte.ts` (3 300 → 2 660 lignes)
  vers `ObjectMemory` : `create`, `update`, `rename`, `remove`, `removalOf`,
  `removeWithDependents`, `setSequence`, `#checkedInterval`, `#checkedPieces`, `#letterUse`,
  `#renamedIn` ; les types rendus (`Created`, `Updated`, `Renamed`, `Removed`,
  `RemovedWithDependents`, `Refused`, `CreateInput`, réexportés par `atelier.svelte.ts` : aucun
  import à changer ailleurs) ; `sequencePatchSchema`, `sequenceSettings`, `MAX_FIRST_INDEX`,
  `GRID_FULL`.
- **L'outil est prévenu** (`ObjectMemoryOwner`, donné à la création de la mémoire, remplace le
  rappel unique de A1) : `renamed(from, to)` et `removed(names)`, dits avant le recalcul — les
  diagrammes de l'Atelier (`charts`), rangés par nom, suivent. Ces deux-là RESTENT (les
  diagrammes restent à l'Atelier). Choix fait seul, à redire à David (autre voie : la mémoire
  rend ce qui a changé et l'Atelier agit après — l'ordre par rapport au recalcul changerait).
- **Coutures transitoires** : `afterStatuses` (grille, A3) ; `columnFor` (colonne d'une liste
  neuve, A3) ; paramètre `fromGrid` de `update` (A3) ; les titres des colonnes vidés par
  l'Atelier après une suppression en cascade (A3) ; drapeau public `restoring`, posé par
  `#restoreState` (A4) ; `definitionChanged` (`#dropImpossibleCobweb`, A5) ; les reports
  d'affichage de `update` (`plotted`, `inFigure`, `display`, `slider`, `sliderShown`) lisent
  encore l'objet — ils deviendront la pochette en A5 (le curseur élargi, lui, LIT ses bornes :
  à trancher alors, pochette ou mémoire).
- **Reste à l'Atelier** : `step` et l'annulation, le reçu (`#receipts`), `createDerivative`,
  `createReciprocal`, `createFromOffer`, curseurs, points glissés, `sweep`, grille, affichage.
- Tests neufs `src/lib/object-memory/__tests__/gestes.test.ts` (12, rouges avant) : les gestes
  sur un rangement ordinaire, l'outil prévenu avant le recalcul (compteur lu dans le rappel).

### Mesures (figure de 24 objets, un cran du curseur `a`, machine chargée)

|                                    | avant (`origin/main`) | après                 |
| ---------------------------------- | --------------------- | --------------------- |
| node, 40 crans, médiane (3 passes) | 5,39 · 5,48 · 5,39 ms | 5,39 · 5,44 · 5,41 ms |
| Chromium, `slideTo` (3 passes)     | 6,7 · 6,7 · 6,7 ms    | 6,7 · 6,4 · 6,6 ms    |
| Chromium, rendu compris            | 13,4 · 13,4 · 13,2 ms | 13,1 · 12,9 · 13,1 ms |

### Revue et vérifications

- `code-reviewer` (Opus) : aucune différence de comportement (blocs comparés un à un : ordre
  des refus, ordre des effets par rapport à `recomputeAll`, identité du reçu, `step`, 502
  modules chargés sans Svelte). Remarques appliquées : tests qui assertent le message du refus,
  le nom proposé, la colonne voulue, et « avant le recalcul » par le compteur ; un commentaire.
- `check:incremental` 0 erreur ; 8 063 tests serveur (`src/lib/atelier`, `object-memory`) ;
  1 005 tests navigateur (`src/lib/components/atelier`, `src/lib/atelier`).
- À l'écran : `pnpm test:verifs`, ordi-chrome, 9 fichiers de l'Atelier (géométrie, cartes,
  calcul, intervalle à paramètre, réciproque, annuler, suites, morceaux, données) : 135 passées,
  2 en échec, les mêmes que sur `main` (`atelier-cartes.spec.ts:66`,
  `atelier-fonctions-par-morceaux.spec.ts:84`), toujours à dire à David.

## PR A3 — les listes et les textes de la grille passent dans la mémoire (2026-12-01)

Go de David (« je te suis ») sur la prochaine action du bloc, et sur un changement de dessin.

### Tranché par David (2026-12-01, « je te suis ») — NE PAS reposer

**La mémoire ne prévient plus l'outil d'un renommage ni d'une suppression.** Les deux rappels
`renamed` / `removed` de `ObjectMemoryOwner` (choix fait seul en A2) sont retirés : l'outil a
demandé le geste, il en lit le résultat et accorde ce qu'il range par nom juste après l'appel.
Raisons données à David : le recalcul ne lit jamais les diagrammes (l'ordre ne compte pas) ;
l'Atelier sait déjà ce qui a changé (`from`, `to`, `receipt.removed`) ; la calculatrice et
`pnpm math` n'auraient eu ces rappels à fournir que pour rien. Vérifié avant de retirer : la
mémoire n'appelle jamais `rename`, `remove` ni `removeWithDependents` d'elle-même.

### Écriture

- **Déplacés par blocs** (script, sans réécriture) de `atelier.svelte.ts` (2 742 → 2 429 lignes)
  vers `ObjectMemory` (2 155 → 2 620) : `columnOf`, `listAt`, `cellValue`, `citingCells`, `cell`,
  `titleOf`, `setTitle`, `usedExtent`, `editCells`, `nameColumn`, `unnameColumn`, `#holdsNoData`,
  `#isFreeColumn`, `#firstFreeColumn`, `freeColumns`, `randomCells`, `#recomputeGrid`,
  `#formulaList`, la graine (`gridSeed`, `setSeed`), `#gridState`, `lastGridComputed`,
  `definitionTooLong`, `newGridSeed`.
- **Le rangement prêté s'élargit** (`ObjectStore`) : `cells`, `titles` (les deux `SvelteMap` de
  l'Atelier), `cellValues` (son `$state.raw`), `listEntries` (son `$derived`, calculé par
  `listEntriesOf(items)` que la mémoire exporte). Choix fait seul pour `listEntries`, à dire à
  David : la grille relit les entrées des colonnes nommées à CHAQUE cellule affichée ; sans ce
  cache prêté, chaque cellule s'abonnerait à tous les objets. Un outil sans écran donne
  `listEntriesOf(items)` tel quel (`__tests__/rangement.ts`).
- **Les quatre coutures de A2 sont défaites** : `afterStatuses` (la mémoire appelle son
  `#recomputeGrid`) ; `columnFor` (`#columnFor`) ; `fromGrid` (drapeau privé `#gridWriting`, comme
  il l'était dans l'Atelier) ; le vidage des titres après une suppression en cascade (dans
  `#removeWithDependents`). `ObjectMemoryOwner` ne garde que `definitionChanged` (A5).
- **`setTitle` reçoit `record`** : ce qui entoure l'écriture (l'étape d'annulation de l'Atelier),
  jamais appelé pour un refus ni pour le même titre — comme avant.
- **Reste à l'Atelier** : `step`, le reçu d'une suppression (`#removed`), la mise en forme,
  les diagrammes, `pasteTable`, `fillDown`, `tabulate`, `relaunch` (il tire la graine et ouvre
  l'étape). **Coutures pour A4** : `serialize`, `#restoreState` et `isBlank` lisent et écrivent
  encore `cells`, `titles` directement, et la graine par `gridSeed` (accesseur en écriture, posé
  tel quel, sans recalcul).
- Tests neufs `src/lib/object-memory/__tests__/grille.test.ts` (17) sur un rangement ordinaire ;
  écrits avant le code, mais PAS lancés rouges (ils ne compilaient pas sans lui). `gestes.test.ts`
  et `sans-ecran.test.ts` : plus de rappels à fournir, le compteur est asserté à la place.

### Vu, non touché, à dire à David

**Retirer le nom d'une colonne à formules vide ses formules à l'écran** (sondé, vitest jetable,
IDENTIQUE sur `origin/main`) : `A1 = 3`, `A2 = =A1+1`, `B1 = =A2*2`, nommer A « L », retirer le
nom → `A2` et `B1` s'affichent vides (le texte `=A1+1` est bien là) jusqu'à la saisie suivante,
qui les recalcule. Cause : `unnameColumn` verse les cellules APRÈS le recalcul. Non inscrit au
registre des écarts, non corrigé (étape A = identique).

### Mesures (figure de 24 objets, un cran du curseur `a`)

|                                    | avant (`origin/main`) | après                 |
| ---------------------------------- | --------------------- | --------------------- |
| node, 40 crans, médiane (3 passes) | 5,38 · 5,28 · 5,32 ms | 5,39 · 5,32 · 5,42 ms |
| Chromium, `slideTo` (3 passes)     | 6,7 · 6,6 · 6,6 ms    | 6,6 · 6,5 · 6,7 ms    |
| Chromium, rendu compris            | 13,0 · 12,9 · 13,0 ms | 12,9 · 12,9 · 13,1 ms |

### Revue et vérifications

- `code-reviewer` (Opus) : aucune différence de comportement (blocs lus des deux côtés : ordre
  des refus, effets par rapport à `recomputeAll` et à `revision++`, étapes ouvertes, reçu,
  `sweep`, graine relue, réactivité ; `charts` n'est lu par aucun calcul ; aucun appel interne de
  la mémoire à `rename` / `remove`). Remarques appliquées : trois tests des diagrammes dans
  `list-charts.test.ts` (renommer la liste ou la partenaire, renommage refusé, retirer le nom
  d'une colonne — les deux premiers et le dernier vérifiés ROUGES en retirant les appels à
  `#renameCharts` / `#removeCharts`) ; `cells` et `titles` en `readonly` ; deux en-têtes de
  commentaire ; la graine relue ne recalcule pas, la grille pleine ne range rien.
- `check:incremental` 0 erreur, cliquet tenu ; 8 079 tests serveur (`src/lib/atelier`,
  `object-memory`) ; 1 005 tests navigateur (`src/lib/components/atelier`, `src/lib/atelier`).
- Suite serveur entière (75 395 tests) : 1 échec sous charge, `ci-lint-fichiers` (délai de 5 s
  dépassé), vert rejoué seul.
- À l'écran : `pnpm test:verifs`, ordi-chrome, 9 fichiers de l'Atelier (données, annuler, cartes,
  calcul, console, barre, géométrie, morceaux, suites) : 150 passées, 2 en échec, les mêmes que
  sur `main` (`atelier-cartes.spec.ts:66`, `atelier-fonctions-par-morceaux.spec.ts:84`).

## Correctif — retirer le nom d'une colonne à formules (2026-12-01)

Demandé par David après A3 (« s'il faut corriger quelque chose, on le fait tout de suite »).

- **Bug** (déjà sur `main` avant A3) : `A1 = 3`, `A2 = =A1+1`, `B1 = =A2*2`, nommer A « L »,
  retirer le nom → `A2` et `B1` vides jusqu'à la saisie suivante. **Correctif** :
  `ObjectMemory.unnameColumn` recalcule la grille après avoir versé les cellules (une ligne ; le
  compteur ne bouge pas, « Annuler » du toast marche toujours). Test neuf dans
  `atelier/__tests__/grille.test.ts`, vérifié ROUGE avant (`{ kind: 'empty' }`). Mergé (#3566) ;
  sa CI a d'abord eu un rouge sans rapport (`grapheur/__tests__/lecture-graphique.svelte.test.ts:80`,
  « expected 270 to be greater than 300 »), vert à la relance du lot : test instable, non étudié.
- **Diagnostic des deux vérifs rouges de `main`** (agent `debugger`, rien de corrigé) :
  - `atelier-cartes.spec.ts:66` : PÉRIMÉE. Depuis #3321 (2026-11-28, `cardWordAtCaret`,
    `natural-input.ts`), « sur » + espace devient `\text{ sur }` dès la frappe ; la vérif (du
    2026-11-23) attend l'ancienne forme collée. Suite de la vérif (refus de `f(-1)`,
    rechargement) non rejouée.
  - `atelier-fonctions-par-morceaux.spec.ts:84` : la VIRGULE. Depuis #3351 (2026-11-29,
    `withDecimalCommas`, `mathfield.ts`), `x≠1,5 pour x=1` est lu « x ≠ 1,5 pour x = 1 », un seul
    morceau à condition illisible. `1, 5` passe. Les tests unitaires (`atelier.create`) ne
    passent pas par `withDecimalCommas`. Ce que vit l'élève : déduit du code, pas rejoué.
  - Deux décisions attendues de David : voir « Reprendre ici ».

## PR A4 — la mémoire se range et se restaure (2026-12-01)

- **Dans `ObjectMemory`** : `isBlank` ; `storedGrid()` (cellules sans nom, titres, graine tels
  qu'ils se rangent — bloc déplacé de `serialize`) ; `restore(état, { provenances, restored })`
  (bloc déplacé de `#restoreObjects` : graine, liste vidée, titres, cellules hors des colonnes
  réclamées, objets un par un avec leurs relances sans ensemble puis sans lettre, recalcul) ;
  `SkippedObject` et `sequenceInputOf` y descendent (`merge.ts` importe le second de là).
- **Les trois coutures de A3 sont défaites** : l'`Atelier` n'écrit plus `cells`, `titles` ni la
  graine (grep : il ne reste que le prêt du rangement, `#ownStore`). Le drapeau `restoring` de la
  mémoire devient privé, posé par `restore` ; l'accesseur en écriture de `gridSeed` disparaît.
- **Reste à l'`Atelier`** : la photo d'Annuler (`#photo`, `#apply`, la pile), la partie « objets »
  de `serialize` (définition ET affichage mêlés : à séparer en A5), la mise en forme, les
  diagrammes, les lois, le repère. **Couture pour A5** : le rappel `restored` de `restore`, par
  lequel l'`Atelier` pose l'affichage de chaque objet aussitôt recréé (l'ordre compte : une
  couleur de tracé dépend des courbes déjà là).
- **Ordre des écritures** : mise en forme, diagrammes, repère et lois sont remis à zéro AVANT la
  graine et la liste (avant : entremêlés). Aucun lecteur entre les deux (revue).
- Tests neufs `src/lib/object-memory/__tests__/restauration.test.ts` (17) sur un rangement
  ordinaire, écrits après le code (ils ne compilaient pas sans lui). `grille.test.ts` : la « graine
  relue posée telle quelle » n'existe plus comme geste, elle passe par `restore`.
- Revue `code-reviewer` : aucune différence de comportement (ordre des écritures, `create` direct
  au lieu de `step` court-circuité, fenêtre du drapeau, ordre des clés de `serialize().grid`,
  réactivité de `isBlank`, pas de cycle d'import). Un bloquant corrigé : `grille.test.ts` écrivait
  encore la graine par l'accesseur retiré. Un cas ajouté : le rappel court pendant la relecture.

## Message de la session « calc » (2026-12-01) — rapporté, à confirmer par David

Reçu d'une autre session (future calculatrice, rien de codé, après l'étape D). Ce sont SES mots
sur ce que David lui a dit : rien n'a été entendu de David dans cette session-ci.

1. **Dit « tranché par David »** : les étapes restent à l'Atelier seul (D3 confirmé pour la
   calculatrice) — dans une question, des étapes feraient l'exercice à la place de l'élève.
2. **Dit « tranché par David »** : statistiques, probabilités (dont la binomiale `P(X = k)`,
   `P(X ≤ k)`) et tableau de valeurs (`.tabuler`) sont indispensables à la calculatrice. Ils
   devront descendre au registre, ou à un calculateur servi par le contexte de calcul —
   contrairement à Q1, qui les gardait « plus tard » dans l'Atelier. Rien à faire tout de suite ;
   **l'étape C ne doit pas être découpée comme si ces calculs restaient propres à l'Atelier**.
3. **Proposé, PAS tranché** : collège et lycée = un seul moteur, deux préréglages de fonctions,
   sans règles de calcul propres au collège ; le registre répond « à la lycéenne »
   (`S = ]−∞ ; 3[`), d'où « résoudre » hors du préréglage collège.

À rapprocher de ce journal : « calculatrice GRAPHIQUE de niveau lycée » y est tranché
(2026-12-01) ; deux modèles collège / lycée, intégrables dans une question, l'élargissent — à
faire redire par David. Aucune PR de l'étape A n'est touchée : la mémoire porte déjà les listes
et la grille (A3), `tabulate` est resté à l'Atelier (il pose des titres et ouvre une étape).

### Second message de « calc » (2026-12-01) : confirmé par David, selon elle

- Les points 1 et 2 restent valables ; pour le 2, David attend de voir l'avancement d'ici.
- Point 3, mots de David rapportés : « je confirme deux modèles sur un seul moteur avec deux
  préréglages ». Le modèle lycée reste graphique ; un modèle collège s'ajoute, même moteur,
  préréglage de fonctions différent, pas de règles de calcul propres au collège. Cela ÉLARGIT
  « calculatrice graphique de niveau lycée », tranché ici le même jour.
- Nouveau : un module « résoudre » pourra exister au collège. La calculatrice HABILLE la réponse
  du registre (`S = {3}` → `x = 3`, `S = ]−∞ ; 3[` → `x < 3`) avec `parseStudentDomainPieces`
  (`mathAST/domain/validation`) et `formatCondition` : le registre n'a RIEN à changer, ni forme
  « collège », ni réponse rangée. **Conséquence ici : l'écriture des `answer` de `.résoudre`
  devient un contrat lu par un autre outil — prévenir « calc » avant de la changer.**

### Troisième message de « calc » (2026-12-01) : les applications, tranchées par David selon elle

Rapporté par « calc », pas entendu de David dans cette session-ci.

- **Collège** : Calculs · Fonctions allégée (courbe, tableau de valeurs, image d'un nombre) ·
  Statistiques (moyenne, médiane, étendue) · Hasard (nombre aléatoire, simulation). **Pas de
  Résoudre au collège pour commencer.**
- **Lycée** : Calculs · Fonctions (image, zéros, intersections, extremums) · Suites (termes,
  tableau, nuage, seuil, limite conjecturée ; récurrence comprise) · Statistiques (écart-type,
  quartiles, ET deux variables : point moyen, ajustement affine) · Probabilités (n!, k parmi n,
  binomiale `P(X = k)`, `P(X ≤ k)`) · Résoudre.
- **Ce que ça ajoute pour le registre** (ou un calculateur servi par le contexte de calcul), en
  plus des statistiques, des probabilités et de `.tabuler` : les **suites par récurrence**
  (premier terme, seuil) et l'**ajustement affine** (deux variables). Rien à faire tout de suite ;
  à garder en tête en découpant l'étape C.
- Contexte dit par David, selon elle : la calculatrice ne viendra que dans les modèles de
  questions complexes ; le prof n'y règle que le préréglage et les applications (pour alléger,
  pas pour interdire).

### Quatrième message de « calc » (2026-12-01) : l'application Fonctions au lycée

Rapporté par « calc » (validé par David auprès d'elle, « je valide » ; décision 15 de
`docs/wip/calculatrice-progress.md`), pas entendu de David dans cette session-ci.

- **Outils sur la courbe** : zéros · minimum / maximum · antécédents de k · intersection de deux
  courbes · nombre dérivé et tangente en un point (1re) · intégrale avec l'aire coloriée (Tle).
- **Valeurs** : exactes quand le registre les trouve, avec l'approchée (`x = 2 − √3 ≈ 0,27`) ;
  sinon l'approchée seule, cherchée sur la courbe par la calculatrice, sans message.
- **Ce que ça demande au registre** (rien tout de suite, pour l'étape C) : résoudre `f(x) = 0`,
  `f(x) = k`, `f(x) = g(x)` (déjà `.résoudre`) ; extremums exacts (valeur et abscisse) ; nombre
  dérivé en un point ; intégrale sur `[a ; b]`. **La calculatrice doit savoir quand le registre
  n'a PAS trouvé de valeur exacte**, pour se rabattre sur sa recherche numérique.
- **Écartés** : tableau de variations automatique, coloriage de `f(x) < k`, asymptotes, courbe de
  `f′` seule.

### Cinquième message de « calc » (2026-12-01) : l'application Statistiques

Rapporté par « calc » (validé par David auprès d'elle, « je valide » ; décision 16 de
`docs/wip/calculatrice-progress.md`, commit fb3b97ae86), pas entendu de David dans cette session-ci.

- **Données** : liste de valeurs OU tableau valeurs / effectifs (pas de classes pour commencer).
- **Collège** : effectif total, moyenne (pondérée), médiane, étendue, min, max, fréquences en %,
  effectifs cumulés. **Lycée** : en plus Q1, Q3, écart interquartile, écart-type. Quartiles = ceux
  du programme de 2de (`docs/systeme/statistiques.md`, `describeList`), jamais ceux des
  calculatrices.
- **Deux variables (lycée)** : point moyen, droite d'ajustement affine (moindres carrés),
  coefficient r, y pour un x donné.
- **Pour le registre (étape C, rien tout de suite)** : ces calculs « descendent » ; la forme
  valeurs + effectifs doit être acceptée, pas seulement une liste. Changement de variable (ln y) :
  plus tard, seulement sur cas réel.

### Sixième message de « calc » (2026-12-01) : l'application Suites (lycée)

Rapporté par « calc » (validé par David auprès d'elle, « je valide » ; décision 18 de
`docs/wip/calculatrice-progress.md`, commit f061fb4cd3), pas entendu de David dans cette session-ci.

- Une ou plusieurs suites u, v, w ; chacune par formule OU par récurrence (`u(n+1) = f(u(n))`).
- **Premier terme d'une récurrence** (la calculatrice n'a pas de carte) : un champ de la
  définition, avec départ u₀ ou u₁ au choix.
- **Calculs demandés (étape C, rien tout de suite)** : termes de n = a à b ; seuil (premier n tel
  que `u(n) < k` ou `> k`) ; somme de `u(a)` à `u(b)` ; une suite définie à partir d'une autre
  (`v(n) = u(n) − 200`).
- **Écartés** : limite et sens de variation automatiques.

## Le séparateur des morceaux : « ; » (2026-12-01, hors étape A — Atelier seul)

**Tranché par David (« je valide ») — NE PAS reposer.** Parti de la vérif rouge
`atelier-fonctions-par-morceaux.spec.ts:84` (`x+1 pour x≠1,5 pour x=1` refusé depuis #3351).

- **Constats** (sondés sur `piecesOf`) : `x pour x<2,3x pour x>=2` était refusé aussi — tout
  morceau qui commence par un chiffre après une borne entière, pas un cas rare ; la touche « , »
  du clavier à l'écran écrit `{,}` (décimale), seule sa touche « ; » sépare (lu dans
  `virtual-keyboard.ts`, pas essayé au téléphone) ; partout ailleurs l'Atelier dit déjà « « ; »
  sépare les valeurs » (listes, points, `max(1 ; 2)`, constructions) ; la virgule n'avait jamais
  été posée en question à la phase 0 des fonctions par morceaux (elle venait de l'exemple).
- **Décision** : (1) « ; » sépare les morceaux ; (2) la virgule reste lue quand elle n'est pas
  entre deux chiffres (fonctions déjà rangées) ; (3) une virgule entre deux chiffres reste
  décimale, sans réessai, le refus dit « ; » ; (4) le champ de la carte réaffiche « ; », même
  pour une fonction tapée avec des virgules. Écartés : « et » (relie déjà deux conditions),
  retour à la ligne (Entrée valide), réessai en coupant à la virgule (accepterait une fonction
  fausse sans le dire).
- **Erreur de ma part, dite à David** : j'avais écrit que l'affichage ambigu (`x ≠ 0, 1 pour
x = 0`) n'était pas corrigé ; il l'est AU REPOS depuis `carte-morceaux-lignes` (accolade, un
  morceau par ligne). Le point (4) ne change que le champ en cours de modification.
- **Code** : `piecewise.ts` — `topLevelCuts` (« ; » et virgules de premier niveau ; ni le « ; »
  d'un ensemble, `SET_SEMICOLON`, ni `\,` / `\;`), `piecesOf` (lecture stricte ; si une virgule
  décimale existe et que la relecture qui la prend pour séparateur donne davantage de morceaux,
  tous bien écrits → `decimalCommaBetweenPieces`), `withPieceSeparator` ; `mathfield.ts`
  (`PIECE_SEPARATOR`). Messages `PIECE_WITHOUT_CONDITION` et `WRITE_WITH_POUR` : exemples au « ; ».
- **Tests** : `atelier/__tests__/morceaux-separateur.test.ts` (16, 13 rouges avant) ; vérif à
  l'écran : la virgule collée refusée avec « ; » dans le message, puis `x+1 pour x!=1;5 pour x=1`
  dans une autre carte ; attendu du champ de `f` passé au « ; » ; capture du champ ouvert.
- **Limite connue** : les conditions sont des comparaisons, pas des ensembles ; si `x sur [0 ; 2[`
  devenait une condition de morceau, `SET_SEMICOLON` protège déjà son « ; ».

## PR A5 — l'affichage passe dans la pochette (2026-12-01)

Go de David (« go »). Deux questions de forme posées, expliquées deux fois (fiche cartonnée et
enveloppe agrafée), **tranchées par David : « ok pour A et A » — NE PAS reposer**.

1. **Une vraie pochette** (pas des champs laissés à plat par convention) : l'objet porte un seul
   champ `pouch`, que la mémoire transporte sans l'ouvrir. Raison retenue : la règle se tient
   toute seule, et la calculatrice y mettra ce qu'elle veut.
2. **Les bornes du curseur vont dans la pochette** ; la mémoire dit seulement si une valeur est
   pilotable, et tend la pochette à l'outil quand la définition change.

Question de David en passant : « pourquoi un curseur ne peut pas être une grandeur ou une
mesure ? ». Répondu : la mesure, par nature (elle suit ses points) ; la grandeur à unité, par
décision (D4 — la carte dit « on ne fait pas glisser une longueur »). Rien n'est changé à cette
règle ; un curseur sur `d = 12 km` serait une autre décision.

### Écriture

- **`types.ts`** : `plotted`, `display` (×5), `inFigure`, `plottedWith`, `slider`, `sliderShown`
  quittent les objets. Arrivent `pouch?: Pouch` (type FERMÉ, sans champ lisible : la mémoire ne
  peut pas écrire `o.pouch.display`) et, sur une valeur, `steerable?: true` (pilotable : fait de
  calcul).
- **`atelier/pouch.ts`** (neuf) : les pochettes de l'Atelier par genre (`ValuePouch`…),
  `pouchOf(objet)` (jamais `undefined`, objet absent compris), `toPouch` (vide → pas de pochette),
  `DEFAULT_SLIDER` et `widenedSlider` descendus de la mémoire (ce sont des règles d'écran).
- **`ObjectMemory`** : `setPouch(nom, pochette)`, seul geste d'écriture, sans recalcul ;
  `ObjectMemoryOwner.pouch(next, previous, cause)` remplace `definitionChanged` — la mémoire tend
  l'objet SANS pochette à chaque objet neuf ou refait (`#pouched` : création, dérivée /
  réciproque, `update`, `setSequence`, changement de genre `(AB)`, bascule mesure ↔ libre) ;
  `NO_POUCH` pour un outil sans affichage ; `#measures` bascule `steerable` au lieu du curseur ;
  la liste refaite par la grille recopie `pouch` en entier. Plus aucun mot d'affichage dans le
  fichier (garde).
- **`Atelier`** : `#pouchAfter` (ce qui survit, par cause — reprise exacte des reports de
  `update`, de `#measures` et de `#dropImpossibleCobweb`) ; tous les gestes d'affichage écrivent
  par `#putPouch` → `setPouch` (18 écritures directes de `items[i]` en moins ; il en reste une,
  `reciprocalOn`, qui n'est pas de l'affichage : pour le test de garde de fin d'étape A) ;
  `serialize` lit la pochette et range À PLAT, format inchangé ; le rappel `restored` de `restore`
  reste (l'ordre compte pour les couleurs), il pose maintenant des pochettes.
- **Lecteurs** : 15 fichiers de code (`plot-sync`, `figure-sync`, `actions`, `desk`, 11
  composants) et 44 fichiers de tests passent à `pouchOf(o).…` (balayage guidé par le
  vérificateur de types).
- ⚠️ **Tests verts à tort, corrigés** : 9 lectures sans type (`'slider' in S && S.slider` →
  `toBeFalsy`, dans `mesures*.test.ts`, `calcul.test.ts`) seraient restées vertes quoi qu'il
  arrive ; `affichage-figure.test.ts` (`'display' in object`) et `grapheur-entree` (
  `toMatchObject({ plotted })`) lisaient l'ancien endroit. Le vérificateur de types ne les voyait
  pas : cherchées par grep (`' in `, `toMatchObject`, `toHaveProperty`).

### Preuve « identique »

`atelier/__tests__/pochette-identique.test.ts` : 9 cas, 27 relevés de `serialize()` (format
inchangé, donc lisible avant comme après) **pris sur `origin/main`** dans un worktree témoin
(retiré), puis rejoués tels quels sur la branche : verts. Couvre le curseur réglé qui s'élargit,
la valeur redéfinie en mesure puis en nombre, la valeur devenue mesure SANS être récrite (ses
points arrivent, puis l'un part : « curseur affiché » survit, les bornes non), la grandeur,
Annuler, le tracé qui survit à une définition et à un renommage, la relecture.
`object-memory/__tests__/pochette.test.ts` (10) : transport, causes, objet tendu sans pochette,
`NO_POUCH`, et la garde (ni import de `pouch.ts`, ni lecture d'un champ de pochette).

### Revue et vérifications

- **Revue `code-reviewer` (Opus)** : aucune différence de comportement trouvée (comparaison ligne à
  ligne de `update`, `#measures`, `build`, changement de genre, liste refaite par la grille, ordre
  des appels, invariant « curseur ⇔ pilotable », réactivité, photo d'Annuler), rien de bloquant.
  Deux mineurs : la garde ne voyait ni `display` ni les détours (`pouch as`, décomposition,
  `Object.keys`) — renforcée ; pas de test du changement de genre `(AB)` valeur → droite avec une
  pochette réglée (l'affichage repart de zéro, comme avant) — non écrit.
- **Écran** : `pnpm test:verifs atelier-cartes atelier-graphe atelier-geometrie
atelier-proprietes atelier-annuler` : 40 verts (les 6 d'`atelier-annuler` rouges au premier
  passage, serveur froid — LCP 10 s —, verts rejoués seuls) ; `pnpm voir "/atelier?f=x^2" --chrome
--ordi` : courbe tracée, 0 erreur de console.
- **Tests** : `check:incremental` 0 erreur ; `types:cliquet` tenu ; composants 705 verts.

### Vu, non touché, à dire à David

- `plottedWith` (« nuage avec N ») ne suit pas le renommage de N et ne se range pas dans le
  fichier : déjà vrai avant A5 (lu, pas essayé à l'écran).
- Une liste redéfinie par sa carte perd `plottedWith` (`update` ne le reportait pas) : gardé tel
  quel, identique.
- Le mot « pochette » (`pouch` dans le code) n'est toujours pas dans `CONTEXT.md`.

## PR A6 — les calculateurs voisins reçoivent la mémoire, fin de l'étape A (2026-12-01)

Go de David (« go ») sur le découpage validé. Aucune question de comportement.

### Écriture

- **Six calculateurs** (`engine.ts`, `construction.ts`, `measures.ts`, `reciprocal.ts`,
  `formula.ts`, `figure-sync.ts`) : le paramètre `atelier: Atelier` devient `memory: ObjectMemory`
  (renommage par script, hors chaînes et commentaires). Leurs appelants passent `atelier.memory`
  (accesseur neuf) : 74 appels de code, 146 de tests, basculés en suivant le vérificateur de types
  — `ObjectMemory` a des champs privés, TypeScript refuse un `Atelier` à sa place, donc les caches
  de `engine.ts` (rangés par mémoire) ne peuvent pas recevoir deux identités.
- **`ObjectMemory`** : plus de `#host` ; `new ObjectMemory({ store?, owner? })`, rangement par
  défaut `plainStore()` (le prêt facultatif de l'ADR 0048), propriétaire par défaut `NO_POUCH`.
  Descendus : `reciprocalOutcome`, `setReciprocalOn`, `sweep` (déplacé tel quel), `angleUnit` /
  `setAngleUnit`.
- **`reciprocal-command.ts`** (neuf) : `reciprocalCommand` et `reciprocalResult`, les deux gestes
  qui créent la carte `f⁻¹` — sortis de `reciprocal.ts`, qui ne connaît plus l'`Atelier`.
- **Écarts au plan, à dire à David** :
  - `calcul.ts` GARDE l'`Atelier` (il crée des cartes, lit les modes de la console) et passe
    `atelier.memory` aux calculateurs ; le journal le listait parmi les modules à basculer —
    c'est l'étape C.
  - Trois écritures directes, pas une : `reciprocalOn` (annoncée), la liste remise par `sweep`
    (`this.items = saved`) et l'unité d'angle (`this.#angleUnit = unit`).
  - **L'unité d'angle est rangée dans le rangement prêté** (`ObjectStore.angleUnit`, le `$state`
    de l'Atelier) : choix fait seul, dans la ligne du prêt validé (réglage de calcul selon
    l'ADR 0048, écran qui le suit). Confirmé par David (« je te suis »), écrit dans l'ADR.
  - L'`Atelier` avance encore le compteur (`revision++`) après un réglage d'affichage sans
    recalcul : la garde ne porte que sur la liste, la grille et l'unité d'angle.

### Tests

- `object-memory/__tests__/sans-atelier.test.ts` (neuf) : une mémoire SEULE, sans rangement prêté,
  juge des objets qui se citent (valeur, fonction, suite), une réciproque et sa carte, une mesure
  d'angle dans les deux unités, un relevé ; deux mémoires ne partagent rien. Gardes : aucun des
  six calculateurs ni la mémoire ne cite `atelier.svelte`, même pour un type ; **garde de fin
  d'étape A** (`directStoreWrites`) — prouvée rouge sur `origin/main`, où elle trouve
  `items[index] =`, `this.items =` et `this.#angleUnit =`.
- Trois tests qui disaient « jusqu'à A6, ne se juge pas ici » jugent maintenant : une formule de
  la grille lit un objet de sa mémoire et le suit ; « Relancer » change le tirage ; même graine
  restaurée, même tirage.

### Revue et vérifications

- **Revue `code-reviewer` (Opus)** : aucune différence de comportement (renommage comparé fichier
  par fichier à `origin/main`, attentes des tests inchangées, chaque `#host` → `this` était une
  délégation, caches de `engine.ts`, `setReciprocalOn`, `setAngleUnit`, `sweep`). Trois mineurs
  corrigés : un commentaire périmé, la garde qui compte un accesseur par champ prêté (et dit ce
  qu'elle ne voit pas : alias, champ d'objet, opérateur composé), un `void` de trop.
- **Tests** : `check:incremental` 0 erreur ; cliquet tenu ; suite serveur entière (75 517 verts,
  2 chronométrés tombés sous charge — `ci-integration-exclusions`, `ci-lint-fichiers` —, verts
  rejoués seuls) ; 1 005 tests navigateur de l'Atelier.
- **Écran** : `pnpm test:verifs atelier-cartes atelier-graphe atelier-geometrie
atelier-reciproque atelier-annuler` : 38 verts.

## Étape B — phase 0 (2026-12-01, VALIDÉE par David le 2026-12-02 : « je valide », les six recos)

Go de David (« go ») pour le worktree et cette phase 0. Worktree
`ubumaths-wt-registre-reference`, branche `feat/registre-reference-math-minimal`.

### Lu

- `cli/repl.ts` et `cli/cli.ts` (`pnpm math` d'aujourd'hui) : un terminal en anglais, branché sur
  les commandes sans passer par la porte (pas de virgule décimale), avec son propre sac de valeurs
  (`x = 5`) ; `f(x) = …` y part vers `.def` ; trois bascules de saisie (`.latex`, `.custom`,
  `.auto`) ; `a === b` pour comparer.
- `object-memory.ts` : `create`, `update`, `rename`, `remove`, `removeWithDependents`, `objects`,
  sans rangement prêté depuis A6.
- `atelier/engine.ts` : `syncEngine(memory, engine)` reçoit déjà la mémoire (A6) ; il recopie les
  objets PRÊTS (valeurs, fonctions, suites explicites) dans le sac du registre.
- `calcul.ts`, `runInput` : la lecture d'une ligne tapée (« ceci définit f » → geste de la
  mémoire) y est liée à la classe `Atelier`. Elle n'en sort qu'à l'étape C : l'étape B ne peut
  pas la réutiliser.

### Ce que je propose de construire

Une session de `pnpm math` = UNE mémoire des objets (son propre rangement) + le registre. Pour
chaque ligne : si elle définit un objet, c'est un geste de la mémoire ; sinon elle passe par la
porte (`executeTyped`), après la recopie `syncEngine` — le mécanisme transitoire de l'Atelier,
que l'étape C remplacera par le contexte de calcul. La session est une fonction « ligne →
texte » testée sans terminal ; le terminal ne fait que lire et écrire.

### Comportements

**Nominal**

- **B1 définir** : `f(x) = 2x+3` crée la fonction f dans la mémoire, le terminal redit
  `f(x) = 2x+3`. `u(n) = 2n+1` crée la suite u. Une valeur : voir Q-B1.
- **B2 calculer** : `f(2)` → `7` ; `.dériver f` → `2` ; `0,5 + 1` → `1,5` (la porte : virgule
  décimale, réponses en français, les mêmes qu'au registre).
- **B3 les liens vivent** (la preuve de l'étape) : `f(x) = a x + 3`, a vaut 2, `f(2)` → `7` ;
  a redéfinie à 5, `f(2)` → `13`, sans rien retaper.
- **B4 lister** : `.objets` écrit une ligne par objet, avec son état :
  `a = 5`, `f(x) = a x + 3`, `g(x) = b x   (en attente de b)`.
- **B5 supprimer, renommer** : `.supprimer a` ; `.renommer f g` (une `h(x) = f(x)+1` devient
  `h(x) = g(x)+1`). Voir Q-B3.
- **B6 rejouer** : `pnpm math "f(x) = 2x+3" "f(2)"` écrit les deux réponses et rend la main
  (R2 de la phase 0 du 2026-11-01).

**Limites**

- **B7 objet en attente** : `g(x) = b x` sans b est créé, dit « en attente de b » ; `g(2)`
  reçoit la réponse du registre telle quelle (g n'est pas recopiée) — à relever à l'écriture,
  sans la corriger ici (étape C).
- **B8 ce que la mémoire sait ranger mais que `pnpm math` ne lit pas à l'étape B** : points,
  listes, courbes, « sur [0;5] », morceaux, récurrences. Refus d'une phrase : « pas encore dans
  `pnpm math` ». Aucune perte : le `pnpm math` d'aujourd'hui ne les a pas non plus.
- **B9 outils de développement gardés** (Q4 du 2026-11-01) : `.tree`, `.hash`, `.normal`,
  `.latex x^2`, `.custom x^2`.
- **B10 commandes qui écrivent le sac** (`.def`, `.let`, `.undef`, `.unset`, `.clear`, `.fns`,
  `.vars`) : voir Q-B5.

**Erreurs**

- **B11** les refus de la mémoire, avec ses phrases : nom réservé (`e(x) = …`), fonction qui se
  cite (`f(x) = f(x)+1`), `.supprimer g` sans g (« g » n'existe pas.).
- **B12** ligne vide : rien ; `.quit` ou Ctrl+D : fin.

### Questions

- **Q-B1 — `a = 2` tapée seule.** Dans l'Atelier elle crée la valeur a ; au registre elle répond
  « faux » (c'est un test d'égalité). (a) `pnpm math` fait comme l'Atelier : `a = 2` crée a
  (reco : c'est la règle de la mémoire, et la règle par défaut de l'étape C) ; (b) elle reste un
  test, et une valeur se pose par `a := 2`.
- **Q-B2 — quels objets à l'étape B.** (a) valeur, fonction, suite explicite (reco : les trois
  que le registre sait déjà recevoir) ; (b) aussi les récurrences (`u(n+1) = 2u(n)`, `u(0) = 3`),
  ce qui demande de sortir de `calcul.ts` leur calcul dès maintenant.
- **Q-B3 — les mots.** `.objets`, `.supprimer f`, `.renommer f g` : des mots neufs (dans
  l'Atelier ce sont des boutons de carte). Supprimer a quand f la cite : (a) f part avec elle,
  comme dans l'Atelier, et le terminal le dit (« a supprimée, et f qui en dépendait ») (reco) ;
  (b) f reste, en attente de a.
- **Q-B4 — l'ancien terminal.** (a) remplacé en entier : plus d'accueil en anglais, plus de
  bascules `.latex` / `.custom` / `.auto`, plus de `a === b` (`.équivalent` le fait) (reco) ;
  (b) gardé à côté sous un autre nom. Les sous-commandes à un coup (`pnpm math tree "x^2"`)
  ne bougent pas avant l'étape D ; seul `pnpm math "ligne"` change (il rejoue la ligne).
- **Q-B5 — `.def`, `.let`, `.undef`, `.unset`, `.clear`, `.fns`, `.vars`.** Elles écrivent le
  sac du registre à côté de la mémoire (la valeur fantôme de V166). (a) refusées dans
  `pnpm math`, avec la phrase qui dit quoi taper (`f(x) = …`, `.supprimer f`, `.objets`) (reco) ;
  (b) laissées telles quelles jusqu'à l'étape C.
- **Q-B6 — où vit l'outil.** La session a besoin de la mémoire, donc de modules de `atelier/`
  (`engine.ts`). (a) un dossier neuf hors de `mathAST` (`src/lib/math-terminal/`), le script
  `pnpm math` pointe dessus : `mathAST` ne dépend toujours pas de l'Atelier (reco, c'est le
  troisième étage de l'ADR 0048) ; (b) il reste dans `mathAST/cli/`.

### Tests prévus (rouges d'abord)

Une suite « ligne → texte » sur la session (B1 à B12, un cas par ligne ci-dessus) ; une garde :
le dossier de l'outil ne charge ni Svelte ni la classe `Atelier`. Revue : `code-reviewer`
(Sonnet), pas de données d'élèves. Piège connu : `pnpm math` tourne sous `tsx`.

## PR B — `pnpm math` minimal sur la mémoire (2026-12-02)

Phase 0 validée par David (« je valide » : les six recos, Q-B1 à Q-B6).

### Écriture

- **Dossier neuf `src/lib/math-terminal/`** (Q-B6) : `session.ts` (`createSession`, `runLine` :
  ligne → texte, toute la conduite), `terminal.ts` (readline et rejeu), `cli.ts` (l'entrée de
  `pnpm math` : terminal, rejeu de lignes, ou sous-commande à un coup de `mathAST/cli/cli.ts`).
- **Retirés** (Q-B4) : `mathAST/cli/repl.ts`, son test, `startRepl`, la sous-commande `repl` et
  l'action par défaut de `cli.ts`. `pnpm math "x^2"` ne montre plus l'arbre : il rejoue la ligne
  (`pnpm math parse "x^2"` le fait toujours).
- **Trouvé par l'essai réel sous `tsx`** : la mémoire plantait hors de Vite (`import.meta.env.DEV`
  dans `atelier/parse.ts` et `atelier/engine.ts`) → `import.meta.env?.DEV`. C'est ce que l'étape
  devait prouver ; gardé par un test qui lance `pnpm math` pour de bon.
- Doc neuve `docs/systeme/pnpm-math.md` ; retouches de `docs/systeme/mathast/README.md`,
  `docs/systeme/atelier.md`, `docs/pratiques/commandes.md`, `src/lib/mathAST/cli/README.md`.

### Transitoire, à reprendre à l'étape C

- la recopie `syncEngine` avant chaque calcul ;
- `define` (`session.ts`), version courte de `defineObject` (`calcul.ts`) : deux lectures d'une
  définition tant que celle de `calcul.ts` n'est pas un geste de la mémoire ;
- le sac du registre remis en l'état après chaque calcul (`calculate`), pour qu'aucun nom n'y
  vive à côté de la mémoire.

### Revue (`code-reviewer`, Sonnet, 2026-12-02)

Aucun bloquant. Corrigé avant la PR : `f(x,y) = …` sur un nom existant réécrivait la fonction
dans le sac sans que `syncEngine` le voie (le sac est désormais remis en l'état après chaque
calcul, et la forme est refusée d'une phrase) ; un refus du registre sans texte (`.résoudre 2+2`)
n'écrivait rien ; `d = 5 km` se rangeait « en attente de k, m » (refusé : « Les grandeurs : pas
encore ») ; `f'(x) = 3x` répondait `false` (phrase) ; test du mode exact / décimal ajouté ; titre
de la garde précisé. Laissé : `d : y = 3x-2` répond `false` (les courbes ne sont pas lues) ;
`import.meta.env?.DEV` à regarder au prochain build (le minifieur doit replier `{DEV:false}?.DEV`).

### Vus, à dire à David

- Un objet en attente n'est pas recopié : `g(x) = b x` puis `g(2)` répond « Fonction inconnue :
  g — définis-la d'abord » (phrase du registre, trompeuse ici). Laissé, c'est B7 ; étape C.
- `.résoudre 2+2` répond « L'entree doit etre une equation » : phrase du registre sans accents
  (déjà sur `main`), que l'ancien terminal ne montrait pas.
- `.aide` liste encore `let`, `def`… (aide du registre) ; la session écrit au-dessus ses propres
  mots et dit que ceux-là n'y servent pas.
- L'écart **D30** du registre des écarts (« la console `pnpm math` ne répond pas comme
  l'Atelier ») a pour preuve le chemin du script dans `package.json` : elle change de sens avec
  cette PR. À rejouer (`pnpm ecarts rejouer`) et à trancher après le merge, sur `main`.

### Message de la session calc (septième, 2026-12-02)

Contenu de l'application Probabilités (lycée) validé par David à la session « calc » : n! et
k parmi n exacts ; variable aléatoire par tableau (espérance, variance, écart-type, somme ≠ 1
signalée) ; binomiale (P(X = k), ≤, ≥, entre a et b, tableau, seuil) ; géométrique (P(X = k),
P(X ≤ k)) ; valeurs approchées seules pour les lois. Écartées : normale, exponentielle, uniforme.
**Rien à faire avant l'étape C** ; à garder en tête pour son découpage. Source :
`docs/wip/calculatrice-progress.md`, décision 19.

### Message de la session calc (huitième, 2026-12-02)

Contenu de l'application Résoudre (lycée) validé par David à la session « calc » : équations et
inéquations à une inconnue, systèmes 2 × 2, intervalle facultatif ; la réponse est l'`answer` de
`.résoudre` telle quelle (le contrat déjà signalé vaut ici). **Besoin pour l'étape C** : que le
registre dise clairement quand il n'a PAS de solution exacte (la calculatrice passe alors au
numérique), accepte un intervalle de recherche et les systèmes 2 × 2. Source :
`docs/wip/calculatrice-progress.md`, décision 20.

## PR B bis — retouches de `pnpm math` (2026-12-02)

David : « des défauts / manques à corriger ? » puis « corrige ». Cinq retouches, worktree
`ubumaths-wt-registre-reference-retouches`, branche `fix/registre-reference-math-retouches` :

1. une ligne de calcul qui cite un objet en attente ou en erreur reçoit sa ligne et son état
   (`g(2)`, `.dériver g` → `g(x) = b x — En attente de « b », …`), plus « Fonction inconnue » ;
2. `d : y = 3x-2` → « Les courbes : pas encore dans pnpm math. » (`6 : 3` reste la division) ;
3. une commande de calcul n'écrit plus ses lignes « LaTeX: », « Custom: », « Hash: » (les
   commandes d'écriture `parse`, `tree`, `latex`, `custom`, `normal`, `hash` gardent tout) ;
4. « L'entrée doit être une équation » : accents remis dans `solve.ts` et `solve.command.ts` ;
5. `src/lib/mathAST/cli/README.md` : les sections de l'ancien terminal sont coupées.

Revue (`code-reviewer`, 2026-12-02) : aucun bloquant. Corrigé : `.h x+1` (raccourci commun à
l'aide et à l'empreinte) rendait une réponse vide ; un indice (`x_g`) n'est plus pris pour l'objet
g. Laissé : `a : b = 2` (un rapport égal à 2) est lu comme une courbe.

Laissés pour les étapes C et D, dits à David : `.simplifier` répond « Simplified: 5x » (en
anglais) ; `.aide` est l'aide du registre ; les genres non lus ; les deux lectures d'une
définition ; le build de prod non lancé pour `import.meta.env?.DEV`.

### Vérifications à l'écran (2026-12-02, Chrome par le lien du tailnet, serveur du worktree)

- `s(n) = 1/n` tapée dans la console : la carte affiche « à partir du rang 0 », les points
  partent du rang 1. Confirmé → **V167** (inscrit sur `main`).
- Carte de fonction `x+1 pour x!=1,5 pour x=1` (refusée : « « 1,5 » est lu comme un nombre à
  virgule. Sépare les morceaux avec « ; » … »), tout sélectionner (Cmd+A) puis Retour arrière :
  le champ est vide, aucun reste `\text{our}x=1`. Vu sous Playwright seulement : oublié.
- Rangement signalé par `pnpm pr:merger 3587` (« Cannot fast-forward your working tree ») : le
  dépôt principal est propre et à jour après coup (`git status -sb`), rien à récupérer.

## Étape C — découpage fin et phase 0 de C1 (2026-12-02, VALIDÉS par David : « je te suis »)

Go de David (« go »). Worktree `ubumaths-wt-registre-reference-contexte`, branche
`refactor/registre-reference-contexte`.

### Lu

`atelier/calcul.ts` en entier (4 603 lignes) ; la porte et la conduite d'une ligne du registre
(`web-repl-engine.ts` : `execute`, `executeTyped`, `executeInput`, `executeCommand`,
`executeSequenceLine`, `typedDefinition`) ; `eval-state.ts`, `session-values.ts`,
`session-functions.ts` ; `atelier/engine.ts` (`syncEngine`) ; `math-terminal/session.ts` ;
ADR 0048 et 0049 ; les messages de la session « calc ».

### Ce que `calcul.ts` fait aujourd'hui autour du registre

Pour une ligne tapée, `computeInput` fait dans l'ordre : (1) des refus de lecture ; (2) **lit
lui-même les lignes qui définissent** (`defineObject`, `defineCurve`, `definePoint`,
`constructionLine`, récurrence, premier terme) ; (3) **remplace lui-même** dans le texte ce que le
registre ne connaît pas — termes d'une récurrence, `u_3`, mesures (`AM`), fonctions à paramètre,
`f'`, `f⁻¹` ; (4) refuse d'après l'état des objets (en erreur, en attente, hors de l'ensemble
« sur », liste ou point cité) ; (5) recopie les objets prêts dans le sac (`syncEngine`) et appelle
le registre ; (6) habille la réponse (étapes, bouton ≈, cartes `f′`, tracé d'office, réglage du
domaine). Pour une commande, `runEngineCommand` ajoute `substituteNames` (les noms remplacés par
leur formule, partie par partie), la lettre de la fonction (`f(t)`), l'ensemble « sur » passé par
`dans`, et les rangs d'une suite (`startsAt`).

Trois lectures d'une ligne qui définit existent : celle-ci, celle du registre
(`typedDefinition`, `executeSequenceLine`, `:=`) et la version courte de `pnpm math` (`define`).

État caché du registre, à faire disparaître : valeurs, fonctions, récurrences (le sac), le mode
exact / décimal, la dernière expression (`.arbre` nu), la dernière grandeur (`.convertir m`).
Hors du registre mais du même genre : la loi retenue d'une variable aléatoire (`#laws`, dans la
classe `Atelier`).

### Principe de la transition

- Le **contexte de calcul** est fabriqué par la mémoire et donné à chaque appel. Il **grossit PR
  par PR** : à chaque famille, le registre apprend à lire dans le contexte ce que l'Atelier
  remplaçait à la main, et ce remplacement sort de `calcul.ts`. L'Atelier marche à chaque PR.
- La **conduite d'une ligne** (définir → geste de la mémoire ; sinon calculer) devient un module
  commun sans écran, à côté de la mémoire (ADR 0048 : « elle appelle le calcul »). L'Atelier,
  `pnpm math` et la calculatrice l'appellent ; `calcul.ts` ne garde que l'habillage (étapes,
  cartes, tracés, réglage du domaine, « Garder », boutons).
- L'ancien sac reste pour les appels SANS contexte (corpus du registre, `/dev/saisie-naturelle`)
  jusqu'à la dernière PR, qui le retire.
- Règle par défaut : la réponse de l'Atelier fait foi. Chaque PR a sa phase 0, avec ses
  divergences mesurées par une sonde ; seules celles que la règle ne tranche pas deviennent une
  question.

### Les PR (une PR = une session)

| PR     | Famille                                                                                             | Ce qui sort de `calcul.ts` / du registre                                                                                                    | Divergences connues                                                                           |
| ------ | --------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| **C1** | Le contexte passe la porte, contenu identique à la recopie d'aujourd'hui                            | `syncEngine` ; le sac remis en l'état de `pnpm math`                                                                                        | `b <- 5`, `a := 2` dans l'Atelier (V166)                                                      |
| **C2** | Une seule lecture d'une ligne qui définit : le registre répond « ceci définit f », la mémoire range | `defineObject` et ses voisines ; `define` de `pnpm math` ; `typedDefinition` / `:=` du registre                                             | `a = 2` (réglé : crée) ; `a(n) = 3` sur une valeur `a` ; `f(x,y) = …`                         |
| **C3** | Valeurs et fonctions sur une ligne de calcul : `f(2)`, `a+1`, `f'(2)`, fonction à paramètre         | `parameterizedLine`, `expandedCalls`, `expandInput` côté ligne                                                                              | V165 (`f(3)` avec `f(x) = a x`) ; `f(2) = 4` à paramètre                                      |
| **C4** | Valeurs et fonctions dans les commandes, et les boutons des cartes                                  | `substituteNames`, `replaceCalls`, `substituteArguments`, la lettre `f(t)`, les refus « en erreur » / « en attente »                        | `.variations f` à paramètre ; `.dériver a^2 pour a` ; `.résoudre u_n = 11`                    |
| **C5** | Suites : rang de départ, premier terme, termes d'une récurrence, `u_3`                              | `recurrenceTermsIn`, `indexedTermsAsCalls`, `startsAt` ; leurs doublons du registre                                                         | carte au rang 3 ; premier terme `3/2`                                                         |
| **C6** | « sur », fonctions par morceaux, réciproque                                                         | les appels à `interval.ts`, `piecewise-*`, `reciprocal*` depuis `calcul.ts`                                                                 | tout ce que le registre refuse aujourd'hui (« sur n'est pas encore lu ici »)                  |
| **C7** | La figure et la grille dans une ligne : `AM`, `A`, `(AB)`, `.stats L`, `L : M`                      | `measuredText`, `figureLine`, `constructionLine`, `withListsByRow` passent dans la conduite commune                                         | aucune attendue (le registre ne les lit pas)                                                  |
| **C8** | Statistiques, lois, `.tabuler`, `.relever`, simulations (indispensables à la calculatrice)          | `SIMULATIONS` : elles reçoivent la mémoire, plus l'`Atelier` ; la loi retenue                                                               | phase 0 propre, avec les besoins de « calc » (valeurs + effectifs, binomiale, deux variables) |
| **C9** | Le dernier état caché, et la clôture                                                                | mode, dernière expression, dernière grandeur ; le sac ; `.def`, `.let`, `.undef`, `.unset`, `.clear`, `.inv`, `.def'` ; gardes ; doc versée | `.convertir m` après une grandeur                                                             |

Après C7, `pnpm math` lit les six genres sans code propre : c'est l'essentiel de l'étape D.
À chaque PR qui touche l'écriture d'une réponse de `.résoudre` : prévenir la session « calc ».

### Phase 0 de C1 — le contexte passe la porte

Ce qui est construit : la mémoire fabrique le contexte (`contexte de calcul`, ADR 0048) avec ce
que `syncEngine` recopie aujourd'hui — les valeurs, les fonctions et les suites explicites
PRÊTES, `f'` et `f⁻¹` déjà dépliées — plus le mode exact / décimal. La porte du registre le reçoit
à chaque appel et ne garde rien après. L'Atelier et `pnpm math` passent par là.

**Nominal**

- **C1-N1** Atelier : `a = 3`, `f(x) = a x + 1`, puis `f(2)` → `7` ; a passe à 5, `f(2)` → `11`.
  Comme aujourd'hui.
- **C1-N2** `pnpm math` : les douze comportements de l'étape B (B1 à B12), inchangés.
- **C1-N3** Le registre ne retient rien : deux appels de suite avec le même contexte donnent la
  même réponse, et rien de ce que la première ligne aurait écrit ne se lit à la seconde.
- **C1-N4** `.mode décimal` puis `1/3` → `≈ 0,3333` ; le mode reste d'une ligne à l'autre (il
  est encore tenu là où il l'est aujourd'hui ; il bouge en C9).

**Limites**

- **C1-L1** Un objet en attente ou en erreur n'entre pas dans le contexte, comme il n'entrait pas
  dans le sac : mêmes refus, mot pour mot.
- **C1-L2** Vitesse : le contexte n'est refabriqué que si un objet a changé (comme la recopie).
  Mesure avant / après sur la figure de 24 objets, un cran du curseur `a` (la mesure de A1).
- **C1-L3** `b <- 5` ou `a := 2` tapé dans l'Atelier : voir Q-C2.

**Erreurs**

- **C1-E1** Tous les refus de l'Atelier et du registre, inchangés (corpus du registre, suite de
  l'Atelier).

**Tests (rouges d'abord)** : le registre appelé avec un contexte ne garde rien ; une garde : plus
aucun `syncEngine` dans `src` ; `pnpm math` ne remet plus le sac en l'état (il n'y en a plus).
« Identique » : toute la suite de l'Atelier, le corpus du registre, les tests de la session.
Revue : `code-reviewer` en Opus (mathAST). Pas de données d'élèves.

### Questions à David

- **Q-C1 — le découpage.** Neuf PR dans cet ordre, une session chacune. D'accord, ou un autre
  ordre (par exemple les suites avant les commandes) ?
- **Q-C2 — `b <- 5` et `a := 2` tapés dans l'Atelier.** Aujourd'hui : aucune carte n'apparaît,
  mais `b + 1` répond `6` jusqu'à ce qu'un objet change (la valeur fantôme, V166). (a) L'Atelier
  refuse d'une phrase, comme `pnpm math` depuis l'étape B : « écris b = 5 » (reco : une seule
  écriture pour définir, aucun élève ne tape `<-`) ; (b) `b <- 5` fait comme `b = 5` : la carte
  b est créée.
- **Q-C3 — statistiques, lois, `.tabuler`.** (a) dernière famille de l'étape C (C8), avant de
  finir `pnpm math` (reco : la calculatrice en a besoin, et sans elles `pnpm math` ne rejoue pas
  un Atelier entier) ; (b) après l'étape D, dans un chantier à part avec la calculatrice.

### Réponses de David (2026-12-02 : « je te suis »)

Après « je ne comprends rien à ce que veut faire l'étape C » et une explication en mots simples
(le bricolage d'aujourd'hui : l'Atelier recopie ses objets dans un carnet caché du registre et
réécrit la ligne ; l'étape C le remplace par une fiche donnée à chaque calcul). Q-C1 : les neuf
PR dans cet ordre. Q-C2 : (a), refus d'une phrase. Q-C3 : (a), famille C8.

### Message de la session calc (neuvième, 2026-12-02)

Rapporté par « calc » (décisions 22 et 32 de `docs/wip/calculatrice-progress.md`), pas entendu de
David dans cette session-ci.

- **Commandes en mots acceptées dans la ligne de Calculs de la calculatrice** : résoudre, tabuler,
  évaluer, intégrer, stats, ajustement, binomiale, géométrique, simuler, aide ; au lycée seulement
  factoriser, développer, simplifier, dériver, limite, domaine, réciproque. Graphies sans accent
  et conjuguées, la liste de l'Atelier (`CONJUGATIONS`, `atelier/natural-input.ts`). Refusées :
  variations, équivalent, taylor, normale, uniforme, exponentielle, exact, décimal, et les outils
  de l'Atelier (latex, arbre, analyser, empreinte, exporter, mode).
- **`f(x) = …` quand f existe** : la calculatrice ne remplace jamais en silence, elle demande
  (« Remplacer f ou résoudre f(x) = 0 ? »). **Besoin pour la PR C2** : que la lecture d'une ligne
  dise, AVANT de ranger, qu'elle redéfinirait un nom existant, et lequel — la lecture (« ceci
  définit f ») et le geste de la mémoire doivent rester deux temps que l'outil peut séparer.
- Q-H1 : la calculatrice montre la phrase « On peut simplifier davantage pour x ≠ 0 » du
  registre ; rien à faire.

## PR C1 — le contexte de calcul passe la porte (2026-12-02)

Worktree `ubumaths-wt-registre-reference-contexte`, branche `refactor/registre-reference-contexte`.

### Écriture

- **Le contexte** : `mathAST/cli/core/calculation-context.ts` (`CalculationContext` : `values`,
  `functions`). `WebReplEngine.execute(ligne, contexte)` et `executeTyped(ligne, contexte)` :
  le temps de la ligne, le registre lit les noms du contexte et pas ceux du sac (`withContext`) ;
  ce que la ligne écrirait part avec elle ; le contexte donné n'est pas modifié. Sans contexte,
  le sac d'avant sert encore (corpus du registre, `/dev/saisie-naturelle`), jusqu'à C9.
- **La mémoire le fabrique** : `calculationContextOf(memory)` (`atelier/engine.ts`) remplace
  `syncEngine` — même contenu (valeurs, fonctions, suites explicites PRÊTES, `f'` et `f⁻¹`
  dépliées), refabriqué seulement quand l'empreinte de la mémoire change.
- **L'Atelier** : `calculate(session, ligne)` dans `calcul.ts`, les neuf appels à `syncEngine`
  retirés ; la variable devinée d'une commande lit les valeurs du contexte.
- **`pnpm math`** : `calculate` donne le contexte à la porte ; la sauvegarde et la remise en
  l'état du sac disparaissent.
- **V166 (tranché, Q-C2)** : `b <- 5`, `a := 2`, `f(x) := x^2` tapés dans l'Atelier sont refusés
  (`engineAssignmentRefusal`) : « Pour définir « b », écris b = 5. Pour comparer, laisse une
  espace : b < -5. » (la seconde phrase pour `<-` seulement).
- Reste au registre jusqu'à C9 : le mode exact / décimal, la dernière expression, la dernière
  grandeur.

### Tests et mesures

- Rouges d'abord : `cli/web/__tests__/calculation-context.test.ts` (9, dont 4 rouges avant) et
  `atelier/__tests__/sans-recopie.test.ts` (7, dont 5 rouges avant : plus aucun appel à
  `syncEngine` dans `src`, sac vide après des calculs, les trois refus).
- « Identique » : 333 fichiers de tests serveur (`atelier`, `object-memory`, `mathAST/cli`,
  `math-terminal`), 10 435 tests verts ; `engine.test.ts` récrit sur le contexte ; un test de la
  session de `pnpm math` change de sens (le sac reste vide après un calcul).
- Tests navigateur de l'Atelier (96 fichiers) : 6 fichiers tombés sur des délais dans le lot
  (machine chargée, pas les mêmes d'un passage à l'autre), verts rejoués seuls.
- Vitesse (banc jetable, node, 24 objets) : un appel au registre avec contexte coûte environ
  2,5 µs de plus que sans (13,6 µs contre 11,3 µs) ; un cran du curseur `a` avec une carte de
  valeur et une ligne recalculées : 1,3 ms. Pas de mesure « avant » sur `origin/main` : la
  différence est bornée par ces 2,5 µs par appel.
- `check:incremental` 0 erreur, lint rapide, cliquet des types tenu.

### Revue (`code-reviewer`, Opus, 2026-12-02) et écran

- **Bloquant, corrigé (test rouge d'abord)** : `ENGINE_ASSIGNMENT` prenait tout ce qui est entre
  parenthèses pour un paramètre — `f(2)<-1`, une comparaison qui répondait, était refusée par
  « écris f(2) = 1 ». Seuls des NOMS entre parenthèses font une affectation, comme au registre ;
  avec `<-`, la phrase dit toujours aussi comment comparer (`f(x) < -x^2`).
- **Important, antérieur, corrigé** : le mode d'une suite n'était pas dans l'empreinte de la
  mémoire (`atelierMark`). Une récurrence retapée en explicite sans changer sa formule
  (`u(n+1) = 3n`, `u(0) = 1`, `u(2)`, puis `u(n) = 3n`, `u(2)`) répondait « Fonction inconnue :
  u » — sur `main` aussi. Le mode entre dans l'empreinte ; `u(2)` répond 6.
- **Tests renforcés** : la ligne qui LÈVE (espion, le sac d'avant revient) ; le contexte donné
  garde le même objet `f` ; le test « deux appels, même réponse », qui ne prouvait rien, retiré.
- **Vérifié sans finding** : rien dans l'Atelier ne dépendait du sac entre deux appels
  (`.convertir` après une grandeur, récurrences, cartes, boutons, « Garder ») ; `.help`,
  `.exact`, `.decimal` sans contexte sont justes ; `withContext` ne fuit pas (pile, copie
  superficielle suffisante : les `set…` remplacent l'entrée, ne la modifient pas).
- **Écran** : le refus de `b <- 5` est asserté sur le RENDU, dans Chromium
  (`CalculView.svelte.test.ts` : la ligne `.refus` porte la phrase, puis `b + 1` ne répond pas 6).
- **Vu, non touché, à dire à David** : une comparaison tapée seule répond `false` / `true` en
  anglais dans Calcul (`f(2)<-1` → `false`), antérieur.
- Après corrections : 10 437 tests serveur verts sur les quatre dossiers, typecheck 0 erreur.

## PR C2 — phase 0 : une seule lecture d'une ligne qui définit (2026-12-02, VALIDÉE par David)

Worktree `ubumaths-wt-registre-reference-c2`, branche `feat/registre-reference-c2`. Rien n'est codé.

### Sonde (jetable, non commitée) : 61 lignes passées aux trois lectures

`runInput` (Atelier), `runLine` (`pnpm math`), `executeTyped` sans contexte (registre).

**Pareil dans l'Atelier et `pnpm math`, le registre diverge (l'Atelier fait foi, pas de question)** :
`a = 2`, `a = 3` sur a, `u_1 = 3`, `A = 5`, `a = f(3)`, `a = b + 1` (en attente) → le registre
répond `faux` ; `a(n) = 3` et `a(x) = x^2` sur une valeur a, `f(n) = 2n` sur une fonction f,
`u(x) = 2x` sur une suite u → l'Atelier refuse (« est déjà … »), le registre remplace sans rien
dire ; `f = 3`, `g = t+1` (garde la lettre), `g = x+1` (refus), `h = x^2`, `g = f'` → `faux` au
registre ; `x`, `e`, `i`, `n = 3` (réservés) → `faux` ; `f(t) = t^2 + x` → refus, le registre
accepte ; `f(x) = f(x) + 1` (circulaire), `f(x) = 2x +` → carte en erreur, le registre échoue
sans texte.

**Pareil partout** : `f(x) = 2x+3`, `f(x) = 0` sur f (avec la note), `u(n) = …`, `u_n = …`,
`F(x)`, `f (x)=3x`, `f(x)=3,5x` ; `f(2) = 4`, `sin(x) = 2`, `ab = 3`, `ab(x) = 3x` restent des
tests (`faux` / `vrai`).

**Phrases de `pnpm math` plus courtes que celles de l'Atelier** (alignées sur l'Atelier, pas de
question) : « est déjà une valeur. », le refus de `y = 3`, le refus de `f'(x) = 2x`.

**Vus dans l'Atelier, à trancher ou à dire** :

- `f(a) = 4` avec `a = 2` : l'Atelier refuse (« a est déjà un objet : il ne peut pas être la
  variable de f »), le registre y lit un test — Q-C2-1.
- `a == 2`, `f(x) == 4` : l'Atelier lit une définition de corps « = 2 » ; la carte passe en
  erreur, et un a qui valait 2 PERD sa valeur. Le registre recopie `a=2  (variables: a)` —
  Q-C2-2.
- `f(x,y) = x+y` : l'Atelier recopie la ligne comme si f était définie, rien n'est créé, `f(1,2)`
  répond « Fonction inconnue » ; `pnpm math` dit « pas encore » — Q-C2-3.
- Laissés sans cas d'élève, à dire : `a = 2 = 2`, `k = n^2`, `a = 1/0` créent une carte « prête »
  qui ne calcule pas (`a+1` → erreur de calcul) ; un nom de plusieurs lettres (`ab = 3`) répond
  `faux` au lieu de dire qu'un nom tient en une lettre ; `f\left(x\right)=2x+3` passé tel quel à
  `runInput` ne crée rien (l'écran ne l'envoie pas sous cette forme, non vérifié).

### Ce qui est construit

- **Deux temps** (besoin de « calc ») : (1) LIRE — « cette ligne définit f, une fonction de t, de
  formule t^2 ; f existe déjà et c'est une fonction » ou « refus : … » ou « ce n'est pas une
  définition » ; rien n'est écrit ; (2) RANGER — le geste de la mémoire. L'Atelier et `pnpm math`
  enchaînent les deux (f toujours remplacée, tranché le 2026-12-01) ; la calculatrice pourra
  demander entre les deux.
- **La lecture est au registre** (table de l'étape C : « le registre répond ceci définit f ») :
  avec un contexte de calcul, `executeTyped` rend la lecture au lieu d'écrire dans le sac ; elle
  reçoit du contexte les noms et genres existants. Sans contexte (corpus, `/dev/saisie-naturelle`)
  rien ne change jusqu'à C9.
- **Le rangement est un module commun sans écran** à côté de la mémoire ; `defineObject`
  (`calcul.ts`) et `define` (`math-terminal/session.ts`) disparaissent au profit des deux temps.
- **Périmètre de C2 : valeur, fonction, suite explicite** (les trois genres de `pnpm math`).
  Récurrence et premier terme (C5), « sur » et morceaux (C6), point, courbe, liste, grandeur,
  construction (C7) gardent leur lecture dans `calcul.ts` jusqu'à leur PR ; `pnpm math` continue
  de dire « pas encore ».

### Comportements

**Nominal**

- **C2-N1** `a = 2` → la valeur a est créée ; `a = 3` → elle vaut 3. Atelier et `pnpm math`.
- **C2-N2** `f(x) = 2x+3`, `g(t) = t^2` (rangée en x, montrée en t), `u(n) = 2n+1`, `u_n = 2n+1`.
- **C2-N3** `f(x) = 0` quand f existe : f remplacée, avec la note « f est remplacée (elle valait
  x^2). Pour résoudre : .résoudre x^2 = 0 » — désormais aussi dans `pnpm math`.
- **C2-N4** `f = t + 1` quand f(t) existe : redéfinie dans SA lettre ; `h = x^2` crée une fonction.
- **C2-N5** La lecture seule (sans ranger) dit le nom, le genre demandé, et l'objet existant du
  même nom s'il y en a un ; après elle, la mémoire est inchangée.
- **C2-N6** `f(2) = 4`, `sin(x) = 2` : des tests, comme aujourd'hui.

**Limites**

- **C2-L1** Le genre ne change pas : `a(n) = 3` sur une valeur a, `f(n) = 2n` sur une fonction f,
  `u(x) = 2x` sur une suite u → la phrase de l'Atelier, partout (« « a » est déjà un nombre :
  supprime-le ou choisis un autre nom pour créer une suite. »).
- **C2-L2** `f(x) = a x` sans a : créée, « en attente de a » ; `f(x) = f(x) + 1` : créée, en
  erreur (circulaire). Comme aujourd'hui.
- **C2-L3** `d = 5 km`, `A = (1;2)`, `L = 1;2;3`, `f(x) = x^2 sur [0;1]`, `u(n+1) = …` : Atelier
  inchangé, `pnpm math` « pas encore ».

**Erreurs**

- **C2-E1** Noms réservés (`x`, `e`, `i`, `n`, `y`), lettre déjà prise (`f(a) = …`, selon
  Q-C2-1), `g = x+1` pour g(t), `f'(x) = 2x` : les phrases de l'Atelier, partout.
- **C2-E2** Selon Q-C2-2 et Q-C2-3.

**Tests (rouges d'abord)** : la lecture seule ne range rien et nomme l'existant ; la table de la
sonde rejouée sur les trois outils (mêmes phrases Atelier / `pnpm math`) ; garde : plus de
`defineObject` ni de `define` hors du module commun. « Identique » : suites de l'Atelier, du
registre, de la session. Revue : `code-reviewer` en Opus (mathAST). Pas de données d'élèves.

### Questions à David

- **Q-C2-1** — a vaut 2, f(x) = x². L'élève tape `f(a) = 4`. (a) c'est une question : « vrai »
  (reco : c'est ce que dit la ligne, et `f(2) = 4` répond déjà « vrai ») ; (b) refus, comme
  l'Atelier aujourd'hui : « a est déjà un objet, il ne peut pas être la variable de f ». Quand f
  n'existe pas, le refus reste dans les deux cas.
- **Q-C2-2** — a vaut 2. L'élève tape `a == 2` (l'écriture de Python). Aujourd'hui la carte a
  passe en erreur et perd sa valeur. (a) `==` ne définit jamais : la ligne est une question et
  répond « vrai » (reco) ; (b) refus d'une phrase : « Pour comparer, écris a = 2 sur une ligne
  de calcul… » — mais `a = 2` définit, donc (b) laisse l'élève sans moyen simple de comparer.
- **Q-C2-3** — `f(x,y) = x+y`. Aujourd'hui l'Atelier recopie la ligne comme si elle avait
  marché, et f n'existe pas. (a) refus d'une phrase, comme `pnpm math` : « Les fonctions de
  plusieurs variables ne sont pas encore lues ici. » (reco) ; (b) laisser.

### Réponses de David (2026-12-02) — NE PAS reposer

Après deux explications (ce que « le registre diverge » veut dire ; la règle « = définit, ==
demande ») et sa propre proposition — « objet déjà défini à gauche → test, sinon définition »,
qui retirerait la redéfinition : non retenue, « oui ça me convient » sur la recommandation.

- **La règle** : la FORME du membre de gauche décide. Un nom seul ou `f(lettre libre)` → la
  ligne définit (et redéfinit : tranché le 2026-12-01, inchangé). Autre chose → une question.
  `==` pose toujours une question, ne définit jamais ; il n'est indispensable que lorsque le
  membre de gauche est exactement le nom d'un objet (`a == 3`, `f(x) == 2x`).
- **Q-C2-1 : (a)** — `f(a) = 4` avec a un objet ET f qui existe : une question (« vrai »). Si f
  n'existe pas, le refus d'aujourd'hui reste.
- **Q-C2-2 : (a)** — `a == 2` répond « vrai », a garde sa valeur.
- **Q-C2-3 : (a)** — `f(x,y) = x+y` refusé : « Les fonctions de plusieurs variables ne sont pas
  encore lues ici. »

### Message de la session calc (dixième, 2026-12-02)

Rapporté par « calc » (`docs/wip/calculatrice-progress.md`, § « Sonde du registre pour K1 », Q5
et Q6), pas entendu de David dans cette session-ci.

- **Q5** — David : « le registre calcule toujours la valeur approchée avec le plus de décimales
  possible, c'est l'outil qui s'adapte aussi ». Aujourd'hui `decimal` est arrondi à 4 décimales ;
  la calculatrice veut 7 chiffres significatifs.
- **Q6** — le contexte de calcul porte une unité d'angle facultative ; en degrés, `cos(60)` se
  lit `cos(60°)`. Sans unité : radians, l'Atelier ne change pas.
- « calc » fait une PR « K0 » ADDITIVE (branche `feat/calculatrice-k0`) : un champ neuf de
  `ReplExecutionResult` (valeur approchée à pleine précision, sans toucher `decimal` ni le
  corpus) et `angleUnit?` dans `CalculationContext`. Fichiers : `web-repl-engine.ts` (autour de
  `decimalFields` / `withContext`), `approximation.ts`, `calculation-context.ts` — les deux
  premiers et le dernier sont aussi touchés par C2 (`names`, `this.context`) : conflit possible,
  petit. **À reprendre par ce chantier plus tard** : retirer l'arrondi du registre (l'outil
  arrondit lui-même), corpus compris.
- **Vus par « calc », à inscrire au registre des écarts** : `√(−1)` → `√−1` et `ln(0)` → `ln(0)`
  répondus au lieu d'un refus « pas de valeur réelle ».
- **Onzième message de « calc » (2026-12-02)**, rapporté : David a demandé l'inscription —
  **V168** (√ d'un négatif recopiée) et **V169** (ln d'un négatif ou nul recopié) sont au
  registre des écarts (`main`). Q7 : en degrés, les réciproques répondent en degrés, sans °
  (`arccos(1/2)` → 60), seulement quand le contexte porte `angleUnit: 'deg'` (PR K0 de « calc »).

## PR C2 — une seule lecture d'une ligne qui définit (2026-12-02)

Worktree `ubumaths-wt-registre-reference-c2`, branche `feat/registre-reference-c2`.

### Écriture

- **La lecture, au registre** : `mathAST/cli/core/definition-line.ts`, `readDefinitionLine(ligne,
{ names, values })` → « ceci définit f » (`DefinitionLine` : nom, paramètre, membre de droite),
  un refus, ou `null`. La forme du membre de gauche décide ; ni `==` ni `=>` ne définissent ;
  `f(a) = 4` est une question quand a est une valeur PRÊTE et f une fonction ou une suite ;
  plusieurs lettres entre parenthèses → refus. `CalculationContext.names` : tous les noms pris
  et leur genre (`calculationContextOf`).
- **La porte** : avec un contexte, `execute` / `executeTyped` rendent `definition` et ne rangent
  rien ; `executeTyped` rend le membre de droite tel que tapé (`1,5`). Sans contexte, le sac
  d'avant (`typedDefinition`, `:=`) jusqu'à C9.
- **Le rangement, à côté de la mémoire** : `object-memory/definition.ts` — `planDefinition` (genre,
  formule en x, lettre, objet existant, note de remplacement, ou refus ; rien n'est écrit),
  `storeDefinition` (crée ou redéfinit). `DefinitionHolder` : la mémoire, ou l'Atelier (pour son
  historique). `definedKindOf`, `derivativeDefinitionRefusal`, `KIND_NAMES` y vivent.
- **L'Atelier** : `defineObject`, `writtenBefore`, `kindOf`, `DEFINITION`, `DERIVATIVE_DEFINITION`
  retirés de `calcul.ts` ; `storedDefinition` enchaîne les deux temps et habille (grandeur,
  tracé d'office, notes). Récurrences, « sur », points, courbes : lecture inchangée (C5 à C7).
- **`pnpm math`** : `define`, `kindOf` et quatre regex retirés ; `defineStored`. Phrases de
  l'Atelier pour le genre gardé et la dérivée ; note de remplacement sur une seconde ligne ;
  `y = 3` garde la phrase générale des noms réservés.

### Tests et mesures

- Rouges d'abord : `atelier/__tests__/une-seule-lecture.test.ts` (16 rouges sur 20 avant le
  code : Q-C2-1 à 3, mêmes phrases Atelier / `pnpm math`, garde « plus de `defineObject` ni de
  `define` ni de regex `DEFINITION` »). Puis `definition-line.test.ts` (27),
  `definition-reading.test.ts` (la porte), `object-memory/__tests__/definition.test.ts` (les
  deux temps). Trois tests de `session.test.ts` changent de phrase.
- « Identique » : 337 fichiers serveur (`atelier`, `object-memory`, `mathAST/cli`,
  `math-terminal`), 10 500 tests verts ; tests navigateur de l'Atelier, 60 fichiers, 709 verts.
- **Écran** : `CalculView.svelte.test.ts` (Chromium) asserte sur le rendu `a == 2` → « vrai » et
  carte intacte, `f(a) = 4` → « vrai », `f(x,y) = x+y` → la ligne `.refus`.
- `check:incremental` 0 erreur, lint rapide, cliquet tenu, garde de doc verte.

### Revue (`code-reviewer`, Opus) — ~90 lignes rejouées sur `origin/main` et sur la branche

- **Important, corrigé (test rouge d'abord)** : `f(a) = 4` avec a EN ATTENTE (`a = b`) devenait
  une question, et le registre, qui ne reçoit pas a, répondait « 4 ». La règle exige une valeur
  prête (`values` du contexte) ; sinon le refus de la lettre reste.
- **Corrigé** : `definition.body` rendu tel que tapé par `executeTyped` (`1,5`, pas `1.5`) ;
  test `g(2)` qui ne prouvait rien → « Fonction inconnue : g » ; champ `context` rangé avec les
  autres.
- **Différences non demandées, à dire à David** : `a => 2` ne crée plus de carte en erreur
  (« > 2 »), la ligne est refusée par le calcul (test ajouté) ; `f’(x) = 3x` avec apostrophe
  typographique reçoit le refus de la dérivée ; `f(x;y) = …` reçoit la phrase des plusieurs
  variables ; `f\left(x\right)=…` définirait (aucun écran ne l'envoie).
- **Vérifié sans finding** : ordre des refus, lettre héritée, « sur » posé puis retiré,
  récurrences, listes, grandeurs, notes, tracé d'office, fraîcheur de `names` (l'empreinte porte
  nom et genre), `this.context` remis dans le `finally`.
- **Vus, non touchés, à dire à David** : `f(1,5) = 2,25` répond « faux » avec `f(x) = x^2`
  (antérieur ; `f(1,5) - 2,25` → 0) ; `f(a) = 4 avec a > 0` rend du charabia (antérieur pour
  `f(2) = 4 avec x > 0`) ; `a + 1 = 3` avec a en attente répond « faux » (antérieur) ;
  `f(x) == x^2` recopie l'égalité au lieu de « vrai ».

### Message de la session calc (douzième, 2026-12-02) — rapporté

K0 de « calc » mergée (#3605, après C2). `CalculationContext` gagne `angleUnit?: 'deg' | 'rad'`
et `fullPrecision?: boolean` ; `ReplExecutionResult` gagne `fullDecimal` / `fullDecimalExact`
(calculés seulement sous `fullPrecision`) ; réécriture en degrés dans
`mathAST/cli/core/angle-unit.ts`, lignes de calcul seulement ; `decimal` et le corpus inchangés.
Défauts antérieurs de `decimal` vus par sa revue, NON inscrits (David n'a pas répondu) :
`ln(1+10^(-12))` → 1,0001×10⁻¹², `e^(10^(-10))-1` déclaré exact, `tan(1,5707963)`,
`floor(e^40)`. À garder en tête pour le retrait de l'arrondi du registre (Q5), qui revient à ce
chantier.

## PR C3 — phase 0 : valeurs et fonctions sur une ligne de calcul (2026-12-02, VALIDÉE par David)

Worktree `ubumaths-wt-registre-reference-c3`, branche `feat/registre-reference-c3`. Rien n'est codé.

### Sonde (jetable, non commitée) : 105 lignes, douze décors, trois lectures

`runInput` (Atelier), `runLine` (`pnpm math`), `executeTyped` avec le contexte de l'Atelier mais
sans aucun remplacement de `calcul.ts` (le registre seul).

**Pareil partout** (objets prêts) : `f(2)`, `a+1`, `2a`, `f(a)`, `g(f(2))`, `f(2)a`, `f(1/3)`,
`f(1,5)`, `f(2) = 4`, `f(2) > 3`, `u(3)`, `u(1,5)` (refus du rang). **V165 ne se reproduit plus
avec un contexte** : `a = 2`, `f(x) = a x`, `f(3)` → 6 dans l'Atelier, `pnpm math` et le registre
seul (le contexte porte la formule déjà remplacée). Il reste vrai dans le sac (`:=`), retiré en C9.

**L'Atelier répond, le registre non (l'Atelier fait foi, pas de question)** :

- dérivées : `f'(2)` → 4, `f'(a)`, `f''(2)` → 2, `f'` → `2x`, `f'(x)` → `2x`, `g'(2)` avec g(t) ;
  le registre : « Dérivée f' sans définition » ; `h'(2)` sans h : « « h » n'existe pas : sa
  dérivée non plus. » ;
- fonction à paramètre (`f(x) = a x`, a non posé) : `f(2)` → `2a`, `f(2)+1`, `f'(2)` → a,
  `h(2)` → `a/2`, `g(f(2))` → `4a²`, `f(2) - 2a` → 0, `f(1,5)` → `1,5a`, `f` → `a x` ; `h(0)` →
  « Division par zéro » ; `f(2) = 4`, `f(2) > 1` → « Le résultat dépend de a : donne-lui une
  valeur (a = 2) pour l'étudier. » ; `pnpm math` répond partout « f(x) = a x — En attente de a » ;
- `f` seule : l'Atelier montre `x^2`, `pnpm math` « Fonction: f(x) = x^2 ».

**Vus dans l'Atelier, à trancher** :

- `f(x)`, `f(x+1)`, `f(2x)`, `f(t)` avec f PRÊTE : recopiés (`f(x+1)`), alors que `f'(x)` répond
  `2x` et qu'avec une fonction à paramètre `f(x)` répond `a x`, `f(f(x))` → `a²x` — Q-C3-1.
- valeur en attente (`a = b + 1`, b non posé) : `a` → `a`, `a+1` → `a + 1`, `a + 1 = 3` →
  « faux » ; `pnpm math` : « a = b + 1 — En attente de b » — Q-C3-2.
- suite explicite à paramètre (`u(n) = a n`) : `u(3)` → « Fonction inconnue : u — définis-la
  d'abord », `u(3) = 6` → « faux » — Q-C3-2.
- fonction en attente d'une FONCTION (`p(x) = q(x)+1`, q absente) : `p(2)` → `2q + 1`, `p` →
  `q x + 1`, `p'(2)` → q (q lue comme un nombre) ; `pnpm math` donne le message de la carte —
  Q-C3-3.

**Vus, laissés, à dire** : `g` seule avec `g(t) = t^2+1` répond `x^2 + 1` (en x, pas en t) ;
`f(2)/f(1)` à paramètre reste `2a/a` (non réduit, a peut être nul) ; un objet en erreur cité
(`f(2)`) : « mal définie » dans l'Atelier, message de la carte dans `pnpm math` — c'est C4.

### Ce qui est construit

- **Le contexte grossit** : il porte aussi les fonctions (et suites explicites) à paramètre, avec
  leurs lettres en attente, et de quoi dériver (`f'`, `f''`) — ce que `bindingsOf` fabrique déjà
  dans `engine.ts` (`derivableFunctions`).
- **Le registre fait le remplacement** : un module de `mathAST/cli/core` remplace dans l'ARBRE les
  appels (`f(2)`, `f'(2)`, `g(f(2))`), réduit chaque appel remplacé, dit « dépend de a » pour une
  égalité ou une comparaison, et « Division par zéro ». Sortent de `calcul.ts` :
  `parameterizedLine`, `expandedCalls` côté ligne, l'appel de `expandInput` sur la ligne. Les
  commandes (`substituteNames`, `pendingCall`) attendent C4 ; `f⁻¹` attend C6.
- **`pnpm math` répond comme l'Atelier** sans code propre : dérivées, fonctions à paramètre.
- Sans contexte (corpus, `/dev/saisie-naturelle`) : rien ne change jusqu'à C9. Aucune réponse de
  `.résoudre` n'est touchée : rien à dire à la session « calc ».

### Comportements

**Nominal**

- **C3-N1** a = 2, f(x) = x², g(x) = 2x+1 : `f(2)` → 4, `a+1` → 3, `f(a)` → 4, `g(f(2))` → 9,
  `f(1/3)` → 1/9, `f(2) = 4` → vrai. Inchangé, partout.
- **C3-N2** `f'(2)` → 4, `f''(2)` → 2, `f'` → `2x`, `f'(x)` → `2x`, `g'(2)` avec g(t) = t²+1 → 4 :
  Atelier inchangé ; `pnpm math` répond désormais de même.
- **C3-N3** f(x) = a x, a non posé : `f(2)` → `2a`, `f(2)+1` → `2a + 1`, `f'(2)` → a,
  `g(f(2))` → `4a²`, `f` → `a x` : Atelier inchangé ; `pnpm math` de même.
- **C3-N4** a = 2 puis f(x) = a x : `f(3)` → 6 partout (V165 clos pour qui donne un contexte).
- **C3-N5** `f` seule : la formule (`x^2`), aussi dans `pnpm math`.

**Limites**

- **C3-L1** `h(0)` avec h(x) = a/x → « Division par zéro », partout.
- **C3-L2** deux paramètres dont un posé (`f(x) = a x + b`, a = 2) : `f(3)` → `b + 6`.
- **C3-L3** `f(x)`, `f(x+1)` avec f prête : selon Q-C3-1.
- **C3-L4** valeur ou suite en attente d'une valeur : selon Q-C3-2.

**Erreurs**

- **C3-E1** `f(2) = 4`, `f(2) > 1` avec f à paramètre → « Le résultat dépend de a : donne-lui une
  valeur (a = 2) pour l'étudier. », partout.
- **C3-E2** `h'(2)` sans h → « « h » n'existe pas : sa dérivée non plus. », partout.
- **C3-E3** fonction en attente d'une fonction : selon Q-C3-3.
- **C3-E4** objet en erreur cité : inchangé (C4).

**Tests (rouges d'abord)** : la table de la sonde rejouée sur l'Atelier et `pnpm math` (mêmes
réponses) ; le registre seul avec contexte répond comme l'Atelier ; garde : plus de
`parameterizedLine` ni d'`expandInput` sur la ligne dans `calcul.ts`. « Identique » : suites de
l'Atelier, du registre, de la session ; tests navigateur de l'Atelier. Revue : `code-reviewer` en
Opus (mathAST). Pas de données d'élèves.

### Questions à David

- **Q-C3-1** — f(x) = x². L'élève tape `f(x+1)`. Aujourd'hui l'Atelier recopie `f(x+1)` (et
  `f(x)` → `f(x)`), alors que `f'(x)` répond `2x`. (a) répondre la formule : `f(x)` → `x²`,
  `f(x+1)` → `(x+1)²`, `f(2x)` → `4x²` (reco : c'est déjà ce qui se passe pour une fonction à
  paramètre et pour `f'(x)`) ; (b) laisser recopié.
- **Q-C3-2** — a = b + 1, et b n'existe pas encore. L'élève tape `a + 1`. Aujourd'hui : `a + 1`
  (recopié), et `a + 1 = 3` répond « faux ». Pour une FONCTION qui attend b, on répond déjà avec
  la lettre (`f(2)` → `2b`). (a) même règle pour les valeurs et les suites : `a + 1` → `b + 2`,
  `u(3)` → `3a` avec u(n) = a n, et `a + 1 = 3` → « Le résultat dépend de b… » (reco) ;
  (b) refus : « a attend b, qui n'est pas encore défini » ; (c) laisser.
- **Q-C3-3** — p(x) = q(x) + 1, et q n'existe pas. L'élève tape `p(2)`. Aujourd'hui : `2q + 1`
  (q lue comme un nombre, c'est faux). (a) refus avec le message de la carte : « En attente de
  « q », qui n'est pas encore défini. » (reco, c'est ce que répondent déjà les commandes) ;
  (b) laisser.

### Réponses de David (2026-12-02) — NE PAS reposer

- **Q-C3-1 : (a)** (« je valide ») — `f(x)` → `x²`, `f(x+1)` → `(x+1)²`, `f(2x)` → `4x²`.
- **Q-C3-2 : (a)** (« je valide ») — une valeur ou une suite explicite en attente d'une valeur
  répond avec la lettre (`a + 1` → `b + 2`, `u(3)` → `3a`) ; égalité ou comparaison → « Le
  résultat dépend de b… ».
- **Q-C3-3 : (a)** (« ok pour a ») — `p(2)` quand p attend une FONCTION : refus avec le message
  de la carte. David avait proposé `q(2) + 1` avec une note ; écarté pour C3 parce que
  `p(x) = q(x)+1` puis `q = 3` est accepté aujourd'hui (p(2) → 7, `q(x)` lu q × x) : tant que q
  n'existe pas, on ne sait pas si c'est une fonction. Non inscrit comme question à part (il n'a
  pas demandé).

## PR C3 — valeurs et fonctions sur une ligne de calcul (2026-12-02)

Worktree `ubumaths-wt-registre-reference-c3`, branche `feat/registre-reference-c3`.

### ⚠️ Q-C3-3 : NON codée, à reposer à David

Ma phrase « les commandes répondent déjà ainsi » était FAUSSE (vérifié après sa réponse) : avec
`p(x) = q(x)+1` et q absente, `.dériver p` répond `p'(x) = q`, `.résoudre p(x) = 0` « Le résultat
dépend de q ». L'Atelier lit `q(x)` comme q × x PARTOUT, et le dit (`parametersOf`, `types.ts` :
« p est donc à paramètre q »). Un refus sur la seule ligne de calcul contredirait les commandes.
Sa réponse « ok pour a » reposait sur cette phrase : je ne l'ai pas codée (`p(2)` répond encore
`2q + 1`, inchangé), et le refus d'un objet en attente relève de C4. À lui redire, avec le fait.

### Écriture

- **Le contexte** : `CalculationContext.pending` (facultatif) — fonctions, suites explicites et
  valeurs en attente de VALEURS seulement, leur formule avec les seules lettres attendues, et
  `awaited` (les lettres, par nom). Fabriqué par `pendingOf` (`atelier/engine.ts`) : valeurs en
  attente remplacées entre elles (`c = a + 2` → `b + 3`).
- **Le registre** : `mathAST/cli/core/context-calls.ts`, `withContextCalls(arbre, contexte)` →
  l'arbre lu, un refus (avec son code) ou « division par zéro ». Appelé par `executeExpression`
  et `executeEquality` (`inContext`) quand la porte a reçu un contexte. Le résultat porte
  `contextCalls: true` quand un appel a été remplacé : `ast` est alors la ligne LUE.
  Code d'erreur neuf `VALUE_AWAITED` (« Le résultat dépend de a… »), ajouté aux refus destinés à
  l'élève de `calcul.ts`. `withContext` : les fonctions en attente sont des noms de fonction pour
  le parseur, sans être liées.
- **L'Atelier** : `parameterizedLine` retirée ; `expandedCalls` réduite aux commandes
  (`pendingCall`, C4) ; sur la ligne, `expandInput` remplacée par `expandReciprocals` (f⁻¹ seule,
  C6) ; le champ « image » d'une carte à paramètre appelle le registre ; `literalKeepingDomain`
  lit `result.ast` quand `contextCalls`.
- **`pnpm math`** : `unreadyCitedIn` laisse passer, sur une ligne de calcul, un objet que le
  contexte porte en attente d'une valeur.
- `readTypedLine` lit l'apostrophe typographique (`f’(2)`), que `expandInput` lisait.

### Règles tenues (au-delà de la phase 0)

- Appel à lettre libre : la formule est POSÉE, pas réduite (comme tapée) — la garde du domaine
  joue (`f(x)/x` → `x²/x` et sa note). Objet en attente cité : chaque appel réduit (`simplify`),
  comme avant.
- Sans lettre libre ni objet en attente, `f(2)` n'est pas remplacé : le calcul l'évalue comme
  avant (étapes « Comment ? », plafonds).
- Une fonction par morceaux prête garde ses appels écrits (C6).

### Tests et mesures

- Rouges d'abord : `atelier/__tests__/valeurs-et-fonctions-sur-une-ligne.test.ts` (44 rouges sur
  51 avant le code), puis 8 cas de la sonde. Quatre attendus changent : `f(x)` dans l'Atelier
  (`definition-registre`), `g(x)` avec `g = f'` (`engine-derivative`), `u_3 + w` → `7+w`
  (`noms-indices-suites`), les trois lignes de B7 de `session.test.ts`.
- **Sonde « avant / après »** : 652 lignes, 18 décors, rejouées sur `origin/main` (worktree
  jetable) et sur la branche. Régressions trouvées et corrigées : `f'(x)` de `1/(x−2)` gardait
  son écriture avec une note « on peut écrire… » (la garde du domaine lisait le texte tapé) ;
  `f(2)!` à paramètre ; ordre d'import (`structurallyEqual is not a function` dans les limites :
  `context-calls.ts` importé après `tidy`).
- « Identique » : 338 fichiers serveur (`atelier`, `object-memory`, `mathAST/cli`,
  `math-terminal`), 10 610 tests verts ; navigateur Atelier : 94 fichiers, 1 009 verts (un
  « Frame was detached » de `CurveSettings`, vert seul).
- **Écran** : `CalculView.svelte.test.ts` (Chromium) asserte sur le rendu `f(2)` → `2a`,
  `f(2) = 4` → la ligne `.refus`, `f(x+1)` → `(x+1)²`, `a + 1` → `b + 2`, `f'(3)` → 6.
- `check:incremental` 0 erreur, lint rapide, cliquet tenu, garde de doc verte.

### Revue `code-reviewer` Opus (2026-12-02) : 2 importants, 4 mineurs

Corrigés dans la PR (7 tests rouges d'abord, bloc « revue Opus de C3 » du fichier de tests) :

- **Durée** : `f(2^{30000000}) + x` avec `f(x) = 1/x` figeait 18 s (`hasZeroDenominator`
  réduisait le dénominateur hors plafond), et `h(2^{30000000}) + 1` avec `h(x) = a/x` 51 s (le
  `simplify` de l'appel remplacé). Les deux passent par `isTooLongToCompute`.
- **`u_3` hors de l'Atelier** : le registre lit lui-même `u_3` comme `u(3)` avant de remplacer
  (`indexedTermsAsCalls`, `context-calls.ts`). `u_3 + 1 = 4` avec `u(n) = a n` : « dépend de a »
  dans `pnpm math` (répondait `false`) ; `u_3 + x` avec u prête : `7 + x`.
- **`2f`, `f + 1` avec f en attente dans `pnpm math`** : de nouveau l'état de l'objet (répondait
  `2f (variables: f)`) ; seuls les appels, les dérivées et `f` seule vont au registre.
- **Tests** : la valeur rendue par `pnpm math` est assertée pour Q-C3-2.

Laissés, à dire à David : `f(2) > 1 && 2 > 1` avec f en attente ne refuse pas (répond
`2a > 1 ∧ 2 > 1`, antérieur à C3) ; `f(x) - f(x)` et `g` seule en x (déjà ci-dessous).

### Changé sans demande (en mieux), à dire à David

- `f'(x)` avec `a = 2`, `f(x) = a x²` : `4x` (avant `2 a x`, a restait une lettre).
- `g = f'` puis `g'(x)` : `6x` pour f = x³ (avant 0) ; `h'(2)` de même.
- `f(sin(x))` avec f à paramètre : `a sin(x) + 1` (avant `arcsin(x) + 1`, faux).
- dérivée de `|x|` : « La dérivée de « f » ne se calcule pas. » (avant une exception) ;
  `u'(2)` d'une suite : « « u » est une suite : elle n'a pas de dérivée. » (avant 0).
- `f(2) == 4` à paramètre : refus « dépend de a » (avant « faux »).
- `f(2) + x` : `4 + x` ; `u_3 + w` : `7 + w` (avant recopiés ; suite de Q-C3-1).

### Vus, non touchés, à dire à David

- `u(n+1) - u(n)` avec `u(n) = 2n+1` répond `2(n+1) + 1 - (2n+1)`, pas 2 : la formule est posée
  comme tapée, et une ligne à lettres n'est pas réduite. `f(x) - f(x)` avec `f(x) = 3x+1`
  répond `3x + 1 - (3x + 1)` (avant 0, les deux `f(x)` identiques s'annulaient).
- `f(x+1)` d'une fonction « sur [0;3] » répond `(x+1)²` sans dire l'ensemble (C6).
- le sac du registre (sans contexte) laisse `f(x)` écrite ; retiré en C9.
- `g` seule avec `g(t) = t²+1` répond en x ; `f(2)/f(1)` à paramètre reste `2a/a`.

## PR C4 — phase 0 : valeurs et fonctions dans les commandes, boutons des cartes (2026-12-02, VALIDÉE par David)

Worktree `ubumaths-wt-registre-reference-c4`, branche `feat/registre-reference-c4`. Rien n'est codé.

### Sonde (jetable, non commitée) : ~150 commandes, cinq décors, trois lectures, les boutons

`runInput` (Atelier), `runLine` (`pnpm math`), `executeTyped` avec le contexte de l'Atelier et le
nom de commande traduit (le registre seul), `runAction` (boutons). Décors : objets prêts (`a = 2`,
`f(x) = x^2`, `g(t) = t^3`, `u(n) = 2n+1`, `h(x) = a x^2`, `k(x) = 1/x`) ; à paramètre
(`f(x) = a x`, `k(x) = a x^2 + b`, `u(n) = a n`, `c = b + 1`) ; en attente d'une fonction
(`p(x) = q(x) + 1`) ; en erreur (`f(x) = f(x) + 1`, `g(x) = f(x) + 2`) ; valeurs seules.

**Pareil dans l'Atelier et `pnpm math`** (objets prêts, à l'habillage près) : `.dériver f`,
`f(x)`, `f(2x)`, `f'`, `h`, `k`, `f(g(x))` ; `.résoudre f(x) = 4`, `f = 4`, `f(x) = a`,
`h(x) = 8`, `g(t) = 8`, `a x = 4`, `f(x) > a`, `u_n = 11`, `u(n) = 11`, `u_n > 10` ;
`.variations f`, `h`, `k`, `u` ; `.intégrer` ; `.limite f en +inf` ; `.évaluer f en x=3` ;
`.simplifier`, `.développer`, `.factoriser`, `.taylor`, `.domaine`, `.réciproque g`.

**L'Atelier répond, `pnpm math` non ou autrement (l'Atelier fait foi, pas de question)** :

- la lettre d'une fonction : `.dériver g` → `g'(t) = 3t²` (`pnpm math` : `g'(x) = 3x^2`) ;
  `.dériver g(t)`, `.variations g` en t ; `.évaluer g en t=2` → 8 (`pnpm math` : « « t »
  n'apparaît pas dans g ») ;
- `.dériver f + g` → `2x + 3x²` et la note des lettres différentes (`pnpm math` : « Plusieurs
  lettres (« f », « g ») », f et g lues comme des lettres) ;
- `.résoudre f'(x) = 0` → `S = {0}` (`pnpm math` : « Je ne sais pas encore résoudre ») ;
- `.limite k en a` → 1/2 (`pnpm math` : « Je n'ai pas su lire le point « a » ») ;
- `.équivalent f et x^2` → vrai (`pnpm math` : faux, f lue comme une lettre) ;
- `.évaluer 2a en a=1` avec a posé : « a vaut déjà 2 dans l'atelier… » (`pnpm math` : « « a »
  n'apparaît pas dans 2a ») ;
- fonction à paramètre (`f(x) = a x`) : `.dériver f` → `f'(x) = a`, `.dériver f(2x)` → `2a`,
  `.intégrer f de 0 à 1` → `a/2`, `.simplifier f(2)` → `2a`, `.développer f(x+1)`,
  `.évaluer f en x=1 ; a=2` → 2, `.évaluer f en x=1` → « Il manque la valeur de a… » ;
  `.résoudre`, `.variations`, `.limite`, `.domaine` → « Le résultat dépend de a… » ; `pnpm math`
  répond partout « f(x) = a x — En attente de « a »… » ; le registre seul lit f comme une lettre
  (`.dériver f` → 1, `.intégrer f de 0 à 1` → 1/2, `.domaine f` → ℝ) ;
- objet en erreur : « « f » est mal définie (sa ligne est en erreur) : corrige sa définition
  d'abord. », ou « g : Dépend de « f », qui est en erreur. » (`pnpm math` : la définition suivie
  du message de la carte ; le registre seul : `.dériver f` → 1).

**Vus dans l'Atelier, à trancher** :

- `p(x) = q(x) + 1`, q absente : q est lue comme un nombre PARTOUT (`.dériver p` → `p'(x) = q`,
  `.simplifier p(2)` → `2q + 1`, `.intégrer p de 0 à 1` → `q/2 + 1`, `.évaluer p en x=2 ; q=3`
  → 7, `.résoudre` → « dépend de q »), alors que la carte dit « En attente de « q » » — Q-C4-1
  (l'ancienne Q-C3-3).
- `a = 2` puis `.dériver a^2 pour a` : 0 dans l'Atelier, `2a` dans `pnpm math` — Q-C4-2.
- `.dériver u` d'une suite (`u(n) = 2n+1`) : 2, alors que `u'(2)` répond « « u » est une suite :
  elle n'a pas de dérivée. » (C3) — Q-C4-3.
- commandes d'écriture : `.latex f` → `\left( x^2 \right)`, `.latex f(x) + a` → `(x^2) + (2)`,
  `.latex b` → `(2 + 1)`, `.texte f` → `(x^2)` ; `pnpm math` : `f`, `f(x) + a`, `b` — Q-C4-4.
- valeur ou suite en attente d'une valeur (`c = b + 1`, `u(n) = a n`) dans une commande : lues
  comme des lettres inconnues — `.simplifier c + 1` → `c + 1`, `.simplifier u(3)` → `u(3)`,
  `.dériver c` → 1, `.dériver u` → 1, `.résoudre u_n = 11` → `S = {11}` (faux),
  `.variations u` → `f'(u) = 1`, `.limite u en +inf` → `lim u_n = u`, `.évaluer c en b=2` →
  « « b » n'apparaît pas dans c » — Q-C4-5 (la suite de Q-C3-2).

**Boutons des cartes** (fonctions seulement : une suite n'a ni « Dériver », ni « Résoudre », ni
« Variations ») : pareils que la commande, sauf la lettre — `g(t) = t^3` : le bouton « Dériver »
écrit `g'(x) = 3x²`, la commande `g'(t) = 3t²` ; « Variations » écrit `g'(x)`, la commande
`f'(t)`. Objet en erreur : le bouton donne le message de la carte seul, la commande « g : … ».

### Ce qui est construit

- **Le contexte grossit** : la lettre de chaque fonction (`g` en t) ; les objets qu'on ne peut
  pas citer et pourquoi (en erreur ; en attente d'une fonction, selon Q-C4-1).
- **Le registre fait le remplacement dans les commandes** : chaque partie de l'argument (
  l'expression, les bornes, la valeur après `en`, l'intervalle, la seconde expression) est lue en
  ARBRE et ses noms, appels et dérivées remplacés d'après le contexte — jamais la variable ni le
  nom après `en`. Il récrit dans la lettre de la fonction, refuse un objet en erreur, refuse
  « dépend de a » pour `.résoudre`, `.variations`, `.limite`, `.domaine`, refuse « a vaut déjà 2 »
  pour `.évaluer`.
- **Sortent de `calcul.ts`** : `substituteNames`, `replaceCalls`, `substituteArguments`,
  `expandedCalls`, `pendingCall`, `functionLetterOf`, `brokenObjectRefusal`,
  `pendingFunctionRefusal`, le refus « vaut déjà ». Les boutons appellent la commande par le NOM
  de la fonction (`.diff g`), plus par sa formule.
- **`pnpm math`** perd `unreadyCitedIn` : il répond comme l'Atelier, sans code propre.
- **Restent pour plus tard** : listes dans `.stats L` (C7, C8) ; récurrences, rangs (C5) ;
  « sur », morceaux, `f⁻¹` (C6) ; sans contexte (corpus, `/dev/saisie-naturelle`) rien ne change
  jusqu'à C9. L'écriture des réponses de `.résoudre` n'est pas touchée : rien à dire à « calc ».

### Comportements

**Nominal**

- **C4-N1** objets prêts : toutes les lignes « pareil » de la sonde, inchangées, partout.
- **C4-N2** lettre : `.dériver g` → `g'(t) = 3t²`, `.dériver g pour x` → `3x²`,
  `.évaluer g en t=2` → 8, `.dériver f + g` → `2x + 3x²` et sa note : Atelier inchangé,
  `pnpm math` de même.
- **C4-N3** dérivée et valeur dans une commande : `.résoudre f'(x) = 0` → `S = {0}`,
  `.limite k en a` → 1/2, `.équivalent f et x^2` → vrai, partout.
- **C4-N4** fonction à paramètre : `.dériver f` → `f'(x) = a`, `.intégrer f de 0 à 1` → `a/2`,
  `.simplifier f(2)` → `2a`, `.évaluer f en x=1 ; a=2` → 2, partout.
- **C4-N5** boutons : « Dériver », « Résoudre f(x) = 0 », « Variations » répondent ce que
  répond la commande tapée, lettre comprise (`g'(t) = 3t²`).

**Limites**

- **C4-L1** deux paramètres dont un donné : `.évaluer k en x=1 ; a=2` → « Il manque la valeur
  de b… ».
- **C4-L2** `.dériver a^2 pour a` avec a posé : selon Q-C4-2.
- **C4-L3** commandes d'écriture : selon Q-C4-4.
- **C4-L4** valeur ou suite en attente d'une valeur : selon Q-C4-5.

**Erreurs**

- **C4-E1** `.résoudre f(x) = 4`, `.variations f`, `.limite f en +inf`, `.domaine f` avec f à
  paramètre → « Le résultat dépend de a : donne-lui une valeur (a = 2) pour l'étudier. », partout.
- **C4-E2** objet en erreur cité, ligne de calcul ou commande : « « f » est mal définie (sa
  ligne est en erreur) : corrige sa définition d'abord. » ou « g : Dépend de « f », qui est en
  erreur. », partout (C3-E4).
- **C4-E3** `.évaluer 2a en a=1` avec a posé → « a vaut déjà 2 dans l'atelier : retire
  « a=1 », ou efface a avant. », partout.
- **C4-E4** fonction en attente d'une fonction : selon Q-C4-1.
- **C4-E5** `.dériver u` d'une suite : selon Q-C4-3.
- **C4-E6** `f(2) > 1 && 2 > 1` avec f à paramètre : « Le résultat dépend de a… » (la règle
  C3-E1, qui ne regardait que le haut de la ligne ; laissé à la revue de C3).

**Tests (rouges d'abord)** : la table de la sonde rejouée sur l'Atelier et `pnpm math` (mêmes
réponses), le registre seul avec contexte répond comme l'Atelier ; les boutons contre la commande
tapée ; garde : plus de `substituteNames` ni de `replaceCalls` dans `calcul.ts`, plus de
`unreadyCitedIn` dans `session.ts`. « Identique » : suites de l'Atelier, du registre, de la
session ; tests navigateur de l'Atelier ; sonde « avant / après » comme en C3. Revue :
`code-reviewer` en Opus (mathAST). Pas de données d'élèves.

### Questions à David

- **Q-C4-1** (l'ancienne Q-C3-3) — p(x) = q(x) + 1, et q n'existe pas. Aujourd'hui q est lue
  comme un nombre partout (`p(2)` → `2q + 1`, `.dériver p` → q), alors que la carte dit « En
  attente de « q » ». (a) refus partout — ligne, commandes, boutons — avec le message de la
  carte, tant que q n'existe pas (reco) ; (b) laisser : q est une lettre partout.
- **Q-C4-2** — a = 2, puis `.dériver a^2 pour a`. Atelier : 0 ; `pnpm math` : `2a`. (a) refus,
  comme `.évaluer 2a en a=1` : « a vaut déjà 2 dans l'atelier : efface a avant. » (reco) ;
  (b) 0 ; (c) `2a`.
- **Q-C4-3** — u(n) = 2n + 1, `.dériver u` répond 2, alors que `u'(2)` répond « « u » est une
  suite : elle n'a pas de dérivée. ». (a) le même refus (reco) ; (b) laisser 2.
- **Q-C4-4** — f(x) = x², `.latex f`. Atelier : `(x^2)`, entre parenthèses ; `pnpm math` : `f`.
  (a) la formule, sans les parenthèses en trop : `x^2`, et `.latex f(x) + a` → `x^2 + 2`
  (reco) ; (b) ce qui est tapé : `f`.
- **Q-C4-5** (la suite de Q-C3-2) — c = b + 1 sans b, u(n) = a n sans a. Dans une commande, c et
  u sont lues comme des lettres inconnues (`.résoudre u_n = 11` → `S = {11}`, faux). (a) la règle
  des lignes de calcul : `.simplifier c + 1` → `b + 2`, `.simplifier u(3)` → `3a`, et
  `.résoudre`, `.variations`, `.limite`, `.domaine` → « Le résultat dépend de a… » (reco) ;
  (b) laisser.

### Réponses de David (2026-12-02 : « je valide tes recos ») — NE PAS reposer

- **Q-C4-1 : (a)** — fonction en attente d'une FONCTION (`p(x) = q(x) + 1` sans q) : refus
  partout (ligne, commandes, boutons) avec le message de la carte. Clôt Q-C3-3.
- **Q-C4-2 : (a)** — `.dériver a^2 pour a` avec a posé : refus « a vaut déjà 2 dans l'atelier… ».
- **Q-C4-3 : (a)** — `.dériver u` d'une suite : « « u » est une suite : elle n'a pas de dérivée. ».
- **Q-C4-4 : (a)** — commande d'écriture : la formule, sans parenthèses en trop (`.latex f` →
  `x^2`).
- **Q-C4-5 : (a)** — valeur ou suite en attente d'une valeur dans une commande : la règle des
  lignes de calcul (`b + 2`, `3a`), et « dépend de a » pour `.résoudre`, `.variations`,
  `.limite`, `.domaine`.
- Dit sans objection : le bouton répond comme la commande, lettre comprise (`g'(t) = 3t²`) ;
  `f(2) > 1 && 2 > 1` à paramètre refuse « dépend de a ».

## PR C4 — valeurs et fonctions dans les commandes, boutons des cartes (2026-12-02)

Worktree `ubumaths-wt-registre-reference-c4`, branche `feat/registre-reference-c4`.

### Écriture

- **Le contexte** (`calculation-context.ts`, fabriqué par `engine.ts`) : `letters` (la lettre
  d'une fonction écrite `g(t)`, `lettersOf`) et `refused` (les objets qu'aucune ligne ne peut
  citer, avec la phrase du refus, `refusedOf` : en erreur — l'ancienne `brokenObjectRefusal` —
  et en attente d'une fonction).
- **Le registre** : `mathAST/cli/core/context-arguments.ts`, `withContextArgument(commande,
texte, contexte)`. Refus (objet refusé cité ; « dépend de a » pour `.solve`, `.variations`,
  `.limit`, `.domain`, `.reciprocal` ; lettre nommée déjà posée ; `.diff` d'une suite), puis
  chaque partie de l'argument lue en arbre, ses noms remplacés (`contextExpression`), récrite
  par `toCustom` ; la lettre de la fonction ; la dérivée à nommer. `executeCommand` l'appelle
  quand la porte a reçu un contexte. `withContextCalls` (lignes de calcul) refuse un objet de
  `refused`, et une relation à n'importe quelle profondeur (`f(2) > 1 && 2 > 1`).
- **L'Atelier** : `substituteNames`, `replaceCalls`, `expandedCalls`, `pendingCall`,
  `substituteArguments`, `functionLetterOf`, `derivativeNameOf`, `brokenObjectRefusal`,
  `pendingFunctionRefusal`, le refus « vaut déjà » et `expandInput` (`engine.ts`) sont retirés.
  `runEngineCommand` appelle `withContextArgument` pour ses étapes, puis le registre.
- **`pnpm math`** : `unreadyCitedIn` retirée ; `:/` (quotient en ligne de la langue interne)
  écrit `/` à la sortie.

### Écarts à la phase 0, à dire à David

- **Q-C4-1, le critère exact** : la mémoire ne distingue pas `q(x)` d'un produit (q inconnue,
  la grammaire lit q·x). Est « en attente d'une fonction » (`awaitsFunction`, `types.ts`) une
  fonction ou une suite dont un nom manquant est suivi, dans la définition, de SA lettre seule
  entre parenthèses : `q(x)`, `q(t)` pour p en t, `q(n)` pour une suite. `a(x+1)`, `a(2x)`
  restent des produits : `f(x) = a(x+1)` est à paramètre a.
- **Les boutons gardent la formule de la mémoire** (`expressionOf`), ils n'appellent pas la
  commande par le nom : les cartes `f′` et `f⁻¹` ont ces boutons, et leur nom (`f^-1`) n'est pas
  lu par le registre avant C6. Ils répondent dans la lettre de la fonction (C4-N5).
- **`argumentRead`** : l'Atelier lit l'argument (pour ses étapes) puis le donne au registre en
  le disant (`execute(ligne, contexte, { argumentRead: true })`) : pas de seconde lecture.
  Transitoire : ses autres remplacements (rangs, « sur », degrés) descendent en C5, C6.
- **Restent à l'Atelier** (`prepared`, `calcul.ts`) : `f⁻¹` (C6), les valeurs d'une liste dans
  `.stats L` (C7). **Reste au registre** : sa propre lecture d'une suite explicite PRÊTE dans
  `.solve`, `.variations`, `.limit` (`keepSequences`, jusqu'à C5).
- **`2f`, `f + 1` avec f en attente dans `pnpm math`** : de nouveau `2f  (variables: f)`, comme
  l'Atelier (`2 f`) — la revue de C3 avait rétabli « l'état de l'objet » par `unreadyCitedIn`,
  retirée ici. f lue comme une lettre dans un calcul : antérieur dans l'Atelier, non tranché.

### Tests et mesures

- Rouges d'abord : `atelier/__tests__/valeurs-et-fonctions-dans-les-commandes.test.ts` (68
  rouges sur 86 avant le code). Attendus changés : `session.test.ts` B7 (`.dériver g` répond
  `g'(x) = b`), le test « 2f » de C3.
- **Sonde « avant / après »** : les ~150 commandes et 33 boutons de la sonde de phase 0 rejoués
  après le code : 200 réponses identiques ; dans l'Atelier, 40 changées, toutes dans les cinq
  questions validées ; 21 cas limites de plus (LaTeX collé, virgule, degrés, `avec`, `dans`,
  `f_1`, grandeurs, liste, valeurs nommées x, t, e) identiques à `origin/main` (worktree jetable).
- « Identique » : 340 fichiers serveur (`atelier`, `object-memory`, `mathAST/cli`,
  `math-terminal`), 10 705 tests verts ; navigateur Atelier : 96 fichiers, 1 010 verts (un
  échec de `CurveSettings`, vert relancé seul, comme en C3).
- **Écran** : `CalculView.svelte.test.ts` (Chromium) asserte sur le rendu `.dériver g` →
  `g′(t) = 3t²`, `.simplifier c + 1` → `b + 2`, `.latex g` sans parenthèses, les refus de
  `.dériver p`, `p(2)`, `.dériver a^2 pour a`.
- `check:incremental` 0 erreur, cliquet tenu.

### Revue `code-reviewer` Opus (2026-12-02) : 3 importants, 5 mineurs

~260 entrées rejouées sur la branche et sur `origin/main`. Corrigés dans la PR (7 tests rouges
d'abord, bloc « revue Opus de C4 ») :

- **`.réciproque` dans `pnpm math`** ne refusait plus rien (objet en attente, en erreur) :
  `reciprocal` n'est pas une commande à expression, les refus passaient après ce filtre.
- **`dans [a ; +∞[`** : un intervalle qui cite une valeur était lu comme une expression, et
  refusé (« Je n'ai pas su lire ») — régression de l'Atelier. Les valeurs y sont remplacées mot
  à mot (`posedValuesIn`), comme dans le point d'une limite.
- **Q-C4-1 dans l'écriture du champ** : `p\left(x\right)=q\left(x\right)+1` (MathLive)
  n'était pas reconnue par `awaitsFunction` — la décision n'était pas tenue à l'écran.
- `.équivalent X === Y` qui cite un nom : chaque membre lu à part.
- `.limite 1/x en f(a)` dans `pnpm math` : le point lu comme une expression quand il cite une
  fonction ; la valeur d'une lettre posée n'est réduite que si elle est citée.
- un terme indicé (`.simplifier u_3`, u en attente) dans `pnpm math` ; un nom sous un indice
  (`u_n`) n'est jamais remplacé ; une commande d'écriture garde `u_3` tel que tapé.
- `.réciproque c` d'une VALEUR en attente : de nouveau « Seule une fonction a une réciproque ».

Laissé, à dire à David : une partie qui cite un objet mais ne se lit pas (`.simplifier [a ; 5]`
avec a posé) répond « Je n'ai pas su lire cette expression… » au lieu du message précis du
parseur (« « [ » inattendu ici »).

### Vus, non touchés, à dire à David (antérieurs, identiques sur `origin/main`)

- `.factoriser a x + a` répond `(x + 1) a` (le facteur commun après) ; `(ax)+a` → `a(x + 1)`.
- `.simplifier n!` avec `n = 3` répond `n!`.
- `t = 2` puis `g(t) = t^3` : `.dériver g` répond 1.
- `.équivalent` et `.arbre` répondent le bloc du terminal, en anglais (« Equivalent: true »).
- `.variations h` tapée écrit `f'(x) = …` (le bouton, lui, écrit `h'(x)`).
- `.intégrer g de 0 à c` avec `c = b + 1` : `1/3 b³ + b² + b + 1/3`, développé (suite de Q-C4-5).

## PR C5 — phase 0 : suites (rang de départ, premier terme, termes d'une récurrence, `u_3`) (2026-12-02, VALIDÉE par David)

Worktree `ubumaths-wt-registre-reference-c5`, branche `feat/registre-reference-c5`. Rien n'est codé.

### Sonde (jetable, non commitée) : ~440 lignes, dix décors, quatre lectures

`runInput` (Atelier), `runLine` (`pnpm math`), `executeTyped` avec le contexte de l'Atelier (le
registre seul), `executeTyped` sans contexte (le sac du registre, ses doublons). Décors : suite
explicite prête (`u(n) = 2n+1`) ; la même, carte réglée au rang 3 ; avec un trou (`1/(n-3)`) ;
récurrence (`u(n+1) = 2u(n)+1`, `u(0) = 3`) ; récurrence au rang 1, premier terme `3/2` posé par
la carte ; au rang 5 ; à lettre sans valeur (`b u(n)`) ; premier terme = la valeur `a` ;
décimale ; qui explose (`u(n)^2`). Plus les lignes qui définissent et le premier terme tapé seul.

**Suite explicite : pareil partout** (Atelier, `pnpm math`, registre avec contexte) : `u(3)`,
`u_3`, `u_{12}`, `2u(3)+1`, `u(3) + a`, `u(a)`, `u(u(1))`, `u(n+1) - u(n)`, `u_n` (reste écrit),
`u(2,5)` (refus du rang), `u'(3)`, `.dériver u` (refus), `.variations u`, `.résoudre u_n = 11`,
`.résoudre u(n) > 10`, `.développer u(n+1)`, `.simplifier u_3 + 1`.

**L'Atelier sait, le registre avec contexte ne sait pas (l'Atelier fait foi, pas de question)** :

- carte réglée au rang 3 : `.variations u` → « u est étudiée à partir du rang 3… pour tout
  n ≥ 3 » ; le registre répond « pour tout n » (il ne connaît pas le rang) ;
- récurrence, tout : `u(3)` → 31, `u_3`, `2u(3)+1` → 63, `u(3)/u(2)` → 31/15, `u_3 > 5` → vrai ;
  le registre avec contexte répond « Fonction inconnue : u » ou lit `u_3` comme une lettre (le
  contexte ne porte pas les récurrences) ;
- refus des rangs : `u(2,5)`, `u(-1)`, `u(n)`, `u(a)` → « Le rang de u doit être un entier
  positif : u(5), pas u(…). » ; `u(1000)` → « limité aux 1000 premiers termes » (comptés depuis
  le premier rang : au rang 5, `u(1000)` → 1991) ; rang 5 : `u(3)` → « u(3) n'existe pas : la
  suite commence au rang 5. », et `u_3` → le même refus avec `u_3`, tel que tapé ;
- lettre sans valeur (`u(n+1) = b u(n)`) : « En attente de « b », qui n'est pas encore défini. »
  (le sac : « u(n+1) cite b, qui n'a pas de valeur. ») ;
- premier terme = la valeur `a` : il suit a (`u(3)` → 5 avec a = 2) ;
- récurrence dans une commande : « « u » est une suite récurrente : les commandes ne s'en
  servent pas. Ses termes se calculent un par un, comme u(5). » ; `.limite u` : « u est une suite
  récurrente : .limite ne sait pas encore en calculer la limite. » ; `.dériver u`, `u'(3)` :
  « « u » est une suite : elle n'a pas de dérivée. » ;
- lignes qui définissent : `u(n+1) = 2u(n)+1`, `u_{n+1} = 2u_n+1`, `… avec u(0) = 3`,
  `u(0) = 3` / `u_1 = 5` tapés seuls, `u(2) = 5` (un test), ordre 2 refusé, `f(n+1) = …` et
  `a(n+1) = …` refusés (nom pris), `u(x) = x^2` sur une suite refusé : Atelier et sac pareils.

**Vus dans l'Atelier, à trancher ou à dire** :

- premier terme écrit comme un calcul : `u(0) = 3/2`, `sqrt(2)`, `a + 1` → « Le premier terme
  « 3/2 » n'a pas de valeur : il faut un nombre, ou le nom d'une valeur. » (règle S1 du
  2026-10-04) ; `1,5` et `a` passent ; le sac accepte `3/2` et `sqrt(2)` — Q-C5-1 ;
- `.évaluer u en n=3` d'une récurrence → « « n » n'apparaît pas dans u. » — Q-C5-2 ;
- `u(u(1))` d'une récurrence → « Erreur de calcul : Fonction inconnue : u » (le sac : 511) : la
  lecture par motif de l'Atelier ne voit pas un terme dans un terme — corrigé d'office (dit) ;
- vus, laissés : suite explicite réglée au rang 3, `u(1)` répond 3 (une récurrence refuse
  « n'existe pas ») ; `u(n+1) = u'(n)` crée une carte prête ; `u = 3` sur une récurrence change
  sa relation en `u(n+1) = 3` ; `.limite u` écrit `lim u_n` dans l'Atelier, `lim (2n+1)` au
  registre (habillage) ; le sac écrit `u(1)=3:/2`.

### Ce qui est construit

- **Le contexte grossit** : le premier rang de chaque suite ; les récurrences (relation, premier
  rang, premier terme, les noms connus déjà remplacés) ; celles qui attendent une valeur, avec
  la phrase de leur carte.
- **Le registre calcule lui-même, d'après le contexte** : les termes d'une récurrence dans
  l'ARBRE de la ligne (plus par motif dans le texte), exacts tant qu'ils s'écrivent ; `u_3` lu
  `u(3)` ; les refus de rang ; le refus d'une récurrence dans une commande ; `.variations` et
  `.résoudre` sur les rangs à partir du premier rang de la carte.
- **Une seule lecture d'une ligne qui définit une récurrence** (`u(n+1) = … [avec u(0) = 3]`,
  `u(0) = 3` seul) : la lecture commune de C2 la reconnaît, la mémoire range.
- **Sortent de `calcul.ts`** : `recurrenceTermsIn`, `indexedTermsAsCalls`, `typedTermsIn`,
  `indexedTermsInArgument`, `sequenceCommand` (et son `startsAt`), `recurrenceFirstTerm`, le bloc
  `RECURRENCE_DEFINITION` ; du registre : `keepSequences`.
- **Restent** : `pnpm math` répond toujours « Les suites récurrentes : pas encore » (écart D30,
  étape D, tranché) ; sans contexte (corpus, `/dev/saisie-naturelle`) le sac ne change pas
  jusqu'à C9 ; « sur », morceaux, `f⁻¹` (C6). L'écriture des réponses de `.résoudre` n'est pas
  touchée : rien à dire à « calc ».

### Comportements

**Nominal**

- **C5-N1** suite explicite : toutes les lignes « pareil » de la sonde, inchangées, partout.
- **C5-N2** termes d'une récurrence (`u(n+1) = 2u(n)+1`, `u(0) = 3`) : `u(3)` → 31, `u_3` → 31,
  `u_{12}` → 16383, `2u(3)+1` → 63, `u(3)/u(2)` → 31/15, `u(3) + a` → 33, `u_3 > 5` → vrai,
  `u_3 + z` → `31+z` : Atelier inchangé, le registre avec contexte de même.
- **C5-N3** définir : `u(n+1) = 2u(n)+1` (u₀ = 0), `u_{n+1} = 2u_n+1`, `… avec u(0) = 3`,
  `u(0) = 3`, `u_1 = 5` tapés seuls ; une relation retapée garde son premier terme : inchangé.
- **C5-N4** premier rang : carte au rang 3, `.variations u` → « à partir du rang 3 », Atelier
  inchangé, le registre avec contexte de même ; `.résoudre u(n) > 10` part du même rang.
- **C5-N5** premier terme = la valeur `a` : `u(3)` suit a.

**Limites**

- **C5-L1** terme exact tant qu'il s'écrit (`1/9`), décimal pour une suite écrite en décimaux,
  « ≈ » et écriture scientifique au-delà (`u(12)` de `u(n)^2`) : inchangé.
- **C5-L2** `u(u(1))` d'une récurrence → 511 (aujourd'hui : erreur) ; hors rang, le refus du rang.
- **C5-L3** `u(2) = 5`, `u(3) == 7` restent des tests ; `u_n` seule reste écrite.
- **C5-L4** premier terme écrit comme un calcul : selon Q-C5-1.

**Erreurs**

- **C5-E1** rang : `u(2,5)`, `u(-1)`, `u(n)`, `u(a)` → « Le rang de u doit être un entier
  positif… » ; `u(1000)` → « limité aux 1000 premiers termes » ; avant le premier rang →
  « u(3) n'existe pas : la suite commence au rang 5. », avec `u_3` si c'est ce qui est tapé.
- **C5-E2** récurrence dans une commande : le refus des récurrences ; `.limite u` et
  `.dériver u` gardent leur phrase ; `.évaluer u en n=3` : selon Q-C5-2.
- **C5-E3** récurrence en attente d'une valeur : « En attente de « b », qui n'est pas encore
  défini. », ligne de calcul et commandes.
- **C5-E4** définir : ordre 2, `u(n) = u(n-1)+2`, nom pris (`f`, `a`), `avec u(2) = 3`, premier
  terme sans valeur (`u(0) = z`) : les refus d'aujourd'hui.

**Tests (rouges d'abord)** : la table de la sonde rejouée sur l'Atelier et sur le registre avec
contexte (mêmes réponses) ; garde : plus de `recurrenceTermsIn`, `indexedTermsAsCalls`,
`sequenceCommand` dans `calcul.ts`, plus de `keepSequences`. « Identique » : suites de l'Atelier
(`suites*.test.ts`, `noms-indices-suites.test.ts`), du registre, de la session ; tests navigateur
de l'Atelier ; sonde « avant / après ». Revue : `code-reviewer` en Opus (mathAST). Pas de
données d'élèves.

### Questions à David

- **Q-C5-1** — le premier terme d'une récurrence écrit comme un calcul : `u(0) = 3/2`.
  Aujourd'hui l'Atelier refuse (« il faut un nombre, ou le nom d'une valeur »), il faut taper
  `1,5` ; `1/3` ne peut pas s'écrire du tout. (a) accepter tout calcul qui a une valeur :
  `3/2`, `1/3`, `sqrt(2)`, `a + 1` (qui suit a), gardé exact (reco) ; (b) laisser : un nombre ou
  un nom, et le registre refuse comme l'Atelier.
- **Q-C5-2** — u est une récurrence, `.évaluer u en n=3` répond « « n » n'apparaît pas dans
  u. ». (a) la phrase des récurrences, comme les autres commandes : « … Ses termes se calculent
  un par un, comme u(5). » (reco) ; (b) laisser.
- **Dits, sans question** : `u(u(1))` d'une récurrence calculera (511) au lieu d'une erreur ;
  `pnpm math` garde « Les suites récurrentes : pas encore » jusqu'à l'étape D.

### Réponses de David (2026-12-02) — NE PAS reposer

- **Q-C5-1** — « n'importe quelle expression devrait être acceptée » : le premier terme d'une
  récurrence est toute expression qui a une valeur (`3/2`, `1/3`, `sqrt(2)`, `a + 1` qui suit a),
  gardée exacte. La règle S1 d'octobre (« un nombre ou le nom d'une valeur ») est levée. Dit sans
  objection : une lettre sans valeur (`u(0) = z`) reste refusée.
- **Q-C5-2** — « u(3) c'est comme f(3) » : ni (a) ni (b) ; `.évaluer u en n=3` d'une récurrence
  répond le terme (31), comme pour une suite explicite (« oui »). Les autres commandes gardent
  le refus des récurrences.
- Dits sans objection : `u(u(1))` calculera ; `pnpm math` garde « pas encore » jusqu'à l'étape D.

## PR C5 — suites : rang de départ, premier terme, termes d'une récurrence, `u_3` (2026-12-02)

Branche `feat/registre-reference-c5`. Phase 0 validée le jour même (section précédente).

### Écriture

- **Tests d'abord** : `atelier/__tests__/suites-dans-le-contexte.test.ts`, 58 rouges avant le
  code ; 101 à la fin (12 de revue, rouges avant correctif). `definition-line.test.ts` : 9 de
  plus. Vérification à l'écran : `e2e/verifs/atelier-suites-contexte.spec.ts` (2 tests, Chrome).
- **Contexte** (`calculation-context.ts`, `calculationContextOf`) : `recurrences` (relation aux
  noms remplacés, premier rang, premier terme ; `waiting` = la phrase de la carte quand la suite
  attend ou est en erreur) et `firstRanks`. ⚠️ `atelierMark` lit maintenant `firstIndex` et
  `firstTerm` : sans eux le contexte mémoïsé gardait l'ancien premier terme.
- **Registre** : `withContext` remplit `EvalState.recurrences` et `firstRanks` ; les termes sont
  itérés par `withRecurrenceTerms` (un refus cite `u_3` tel que tapé, `withTypedTerms`) ;
  `recurrenceRefusalIn` (dans `withContextArgument`) ; `evaluatedTermLine` ; `.variations` et
  `.solve` lisent `firstRanks` ; marqueurs `onRanks` et `approximateTerms` sur la réponse.
  `keepSequences` est devenu la règle interne `RANK_COMMANDS`, avec l'option inverse `onReals`.
- **Une lecture d'une récurrence** : `readDefinitionLine` (`DefinitionLine.recurrence`,
  `first-term`) ; `planDefinition` / `storeDefinition` posent le mode et le premier terme
  (`sequence` du plan), `storeFirstTerm` pose `u(0) = 3` ; `firstTermRefusal` sur la mémoire.
- **Premier terme = toute expression qui a une valeur** (`firstTermRead`, `engine.ts`) : schéma
  zod (60 caractères), dépendances (`#readRefsOf`), renommage, `merge.ts`, export Python, carte.
- **Sortis de `calcul.ts`** : `recurrenceTermsIn`, `indexedTermsAsCalls`, `typedTermsIn`,
  `indexedTermsInArgument`, `recurrenceFirstTerm`, `RECURRENCE_DEFINITION`, le calcul des rangs
  (`sequenceVariations`, `rankSetting`, `solveOnRanks`, `startsAt`) ; d'`engine.ts` :
  `exactTermOf`, `termBeyondFloatOf`. `calcul.ts` : 4070 → 3822 lignes.

### Écarts à la phase 0, à dire à David

- `sequenceCommand` reste dans `calcul.ts`, réduite à l'habillage : elle demande la réponse au
  registre et met au-dessus les étapes de la résolution sur ℝ.
- `u(0) = sqrt(2)` est accepté, mais les termes suivants sont approchés (`≈ 2,828…`) : seules
  les fractions s'itèrent en exact.
- `.évaluer u en n=3` répond aussi le terme SANS contexte (le sac), alors que « sans contexte
  rien ne change jusqu'à C9 » ; de même le refus `.résoudre u(n) > b`.
- Une commande d'écriture écrit une récurrence au lieu de la refuser (`.latex u_3`,
  `.latex u(3)`) ; `.simplifier u + 1` (u récurrente, nom seul) passe de `u+1` au refus des
  récurrences ; `.résoudre u(n) > π` répond « tous les rangs » (refusait « autre lettre »).
- `'INPUT_REFUSED'` est maintenant un refus montré en rouge dans l'Atelier (`u(n+2) = …` :
  même phrase, plus une ligne de calcul).
- La porte du registre avec contexte rend une ligne `u(n+1) = …` comme une définition (plus la
  réponse du sac) : la calculatrice la refuse comme toute définition. À dire à « calc ».

### Tests et mesures

- Atelier, registre, terminal, calculatrice, mémoire : 10 886 verts ; suite serveur complète
  verte (un test chronométré, `ci-lint-fichiers`, tombé sous charge, vert seul).
- `check:incremental` 0 erreur ; cliquet tenu ; `lint:fast` rien ; garde de doc verte.
- Sonde « avant / après » (440 lignes, quatre lectures) : dans l'Atelier, seuls changent
  `u(u(1))`, `.évaluer u en n=3`, `.latex u_3`, le premier terme écrit comme un calcul, et
  `u(n+2) = …` en refus ; `pnpm math` : rien.
- À l'écran (`pnpm test:verifs`, Chrome) : premier terme `3/2` puis `a + 1` dans la carte, le
  graphique suit, refus en rouge, premier rang réglé sur la carte lu par `.variations` et
  `.résoudre`.

### Revue `code-reviewer` Opus (2026-12-02) : 1 bloquant, 3 importants, 7 mineurs

- **B1 corrigé** : `f_3` avec `f(x) = x^2 sur [0;2]` répondait 9 (la réécriture `f_3` → `f(3)`
  retirée, le refus « sur » ne voyait plus le terme) → `outsideIntervalRefusal` lit le terme
  indicé, jusqu'à C6.
- **I1 corrigé** : `u(0) = f(3)` hors de l'ensemble de f était accepté. **I2 corrigé** :
  `.résoudre u(n) > b` conseillait « pour n », qui menait au refus des rangs. **I3 corrigé** :
  l'écho d'une récurrence par la porte disait `u(n) = …`.
- Mineurs corrigés : « pas u(…) » (`u(u(1))` à rang non entier → « u(5), par exemple. ») ;
  `.évaluer u en n=3` rend une ligne de commande ; code mort d'`engine.ts` ; commentaires et doc
  qui citaient les fonctions retirées ; conversion forcée du renommage.
- Trouvé sain (≈ 230 entrées, avant / après) : `f_3` et ses variantes sans « sur », les refus
  `INPUT_REFUSED`, l'ordre des refus, les rangs (seuil en ln, `dans`, premier rang), la branche
  « ≈ », le premier terme (grandeur, liste, point, cycle impossible), renommage, suppression,
  `readDefinitionLine` (ne vole aucune ligne), `pnpm math`.

### Vus, non touchés, à dire à David

- Suite explicite réglée au rang 3 : `u(1)` répond quand même 3 (une récurrence refuse).
- `u(n+1) = u'(n)` crée une carte prête ; `u = 3` sur une récurrence change sa relation.
- `u(1000)` d'une récurrence en fractions affiche un nombre de 400 chiffres (exact, antérieur).

## PR C6 — phase 0 : « sur », fonctions par morceaux, réciproque (2026-12-02, VALIDÉE par David)

Worktree `ubumaths-wt-registre-reference-c6`, branche `feat/registre-reference-c6`. Rien n'est codé.

### Sonde (jetable, non commitée) : ~250 lignes, sept décors, quatre lectures

`runInput` (Atelier), `runLine` (`pnpm math`), `executeTyped` avec le contexte de l'Atelier (le
registre seul), `executeTyped` sans contexte (le sac). Décors : « sur » (`f(x) = x^2 sur [0;+∞[`,
`h(x) = 1/x sur ]0;+∞[`) ; ensemble hérité (`k(x) = f(x-2) + 1`, f sur `[1;+∞[`) ; borne qui cite
une valeur (`sur [a;+∞[`) et autre lettre (`g(t) = t^2 sur [0;5]`) ; « pour » à un morceau
(`x^2 pour x > 0`, `x+1 pour x ≠ 2`) ; morceaux (`g(x) = x pour x < 2 ; x^2 sinon`, et un trou :
`q(x) = 1 pour x < 0 ; 2 pour x > 1`) ; réciproque à la volée (`p(x) = 2x+3`, `f(x) = x^2`,
`c(x) = x^2 sur [0;+∞[`) ; cartes `p⁻¹` et `f⁻¹` posées par `.réciproque`. Plus 46 lignes qui
définissent.

**Pareil dans l'Atelier et au registre avec contexte** : les images DANS l'ensemble (`f(2)`,
`f(a)`, `f(p(1))`, `k(3)`), `f(x)`, `f(x+1)`, `f'(2)` ; les images d'une fonction par morceaux
(`g(1)`, `g(3)`, `g(2)`, `g(a)`, `g(p(1))`, `g(1) = 1`) ; `.dériver f`, `.intégrer f de 0 à 1`,
`.développer f(x+1)`, `.factoriser f(x) - 4` ; `.réciproque p`, `.réciproque f sur [0;+∞[`,
`.réciproque 2x+3`, les refus « pas bijective » d'une fonction sans « sur ».

**L'Atelier sait, le registre avec contexte ne sait pas (l'Atelier fait foi, pas de question)** :

- hors de l'ensemble, une ligne de calcul : `f(-1)`, `f(-a)`, `f(-1) + f(2)`, `p(f(-1))`,
  `f(-1) = 1`, `f'(-1)`, `h(0)`, `k(2)` (hérité), `g(6)` → « -1 n'est pas dans l'ensemble de
  définition de f, [0 ; +∞[. » ; le registre répond 1 (il ne connaît pas l'ensemble) ;
- commandes sur l'ensemble : `.résoudre f(x) = 4` → `S = {2}` (registre : -2 et 2),
  `.résoudre f(x) > 1` → `]1 ; +∞[`, `… dans [-5;1]` croisé, `… dans [-5;-1]` → « Aucun nombre
  de [-5;-1] n'est dans l'ensemble de définition de f » ; `.variations f` sur `[0 ; +∞[`, `dans
[-2;2]` croisé ; `.intégrer f de -1 à 1`, `.évaluer f en x=-1`, `.limite f en -inf`, `.limite h
en 0 à gauche`, `.limite f en -3` refusés ; `.limite h en 0` → limite à droite ; `.domaine f` →
  « f est définie sur [0 ; +∞[ (ensemble choisi) ; sans ce choix, elle le serait sur ℝ. »,
  hérité : « (ensemble hérité : x−2 doit être dans [1 ; +∞[) » ; `f(x^2)` dans une commande →
  le refus des composées (« … que pour une expression de la forme ax + b ») ;
- morceaux : `g'(1)`, `g'(x)`, et toute commande sauf `.domaine`, `.tabuler`, `.résoudre` →
  « g est définie par morceaux : .variations ne l'étudie pas encore. Calcule ses images, par
  exemple g(3), ou son ensemble avec .domaine g. » (le registre dérive, ou répond « Il manque
  « } » ») ; `.résoudre g(x) = 4`, `g(x) > 1`, `g(x) = p(x)`, `2g(x) = 8` résolus morceau par
  morceau (registre : « Je ne sais pas encore ») ; `.domaine g` → « réunion des conditions de
  ses morceaux » ; `q(1/2)` (dans le trou) → le refus de l'ensemble ;
- réciproque : `p^{-1}(5)`, `p⁻¹(5)`, `p^(-1)(5)` → 1, `p^{-1}(x)` → `(x-3)/2`,
  `p(p^{-1}(7))` → 7, `c^{-1}(4)` → 2, `c^{-1}(-4)` → refus de l'ensemble de c⁻¹, `f^{-1}(4)` →
  le refus « pas bijective » ; `.variations c^{-1}`, `.dériver p^{-1}`, `.résoudre c^{-1}(x) =
2`, `.domaine c^{-1}`, `.intégrer c^{-1} de 0 à 4` ; `.réciproque c` (c « sur » `[0;+∞[`) →
  `c⁻¹(x) = sqrt(x)` ; `.réciproque z` → « « z » n'existe pas », `.réciproque a` → « Seule une
  fonction a une réciproque : « a » est une valeur. » Le registre lit `p^{-1}(5)` « Écriture non
  reconnue », `p⁻¹(5)` comme un produit, `.réciproque c` « pas bijective sur ℝ » ;
- lignes qui définissent : `f(x) = x^2 sur [0;+∞[`, `sur R`, `sur [0;1] ∪ [2;3]`, `sur R*`,
  `pour x > 0`, `pour x ≥ 0 et x < 3`, `f(t) = t^2 sur [0;5]`, `sur [a;+∞[` (suit a), `sur
[b;+∞[` (en attente de b), les morceaux (« ; » ou virgule), et leurs refus : intervalle vide,
  illisible, `1/x sur [0;1]`, « Seule une fonction se définit sur un intervalle. » (`a = 2 sur
[0;1]`, `u(n) = n sur [0;5]`), morceau sans condition, « sinon » pas en dernier,
  chevauchement, suite par morceaux, `p^{-1}(x) = 2x` (« elle se calcule, elle ne se définit
  pas »), `k(x) = f^{-1}(x)` avec f non bijective. Le sac : « « sur » n'est pas encore lu ici ».

**`.résoudre u(n) > π`** (à sonder d'après le bloc « Reprendre ici ») : `n ≥ 2` pour
`u(n) = 2n+1`, juste, dans les quatre lectures et pour cinq suites. Rien à inscrire.

**Vus dans l'Atelier, à trancher ou à dire** :

- `.évaluer g en x=3` d'une fonction par morceaux est refusée (« ne l'étudie pas encore »),
  alors que `g(3)` répond 9 — Q-C6-1 ;
- `.domaine f(x+1)`, `.domaine f(x) + h(x)`, `.domaine 2f(x)` ignorent les ensembles choisis
  (`D = ℝ`, `D = ℝ \ {0}`), alors que `.variations f(x) + h(x)` étudie bien sur `]0 ; +∞[` —
  Q-C6-2 ;
- `f(x) = x^2 si x > 0` crée une carte « en attente de « s » » (s·i lu en lettres) — Q-C6-3 ;
- `p^{-1}'(2)` répond « « ' » inattendu ici » comme un RÉSULTAT (ligne noire, pas un refus) —
  deviendra un refus, dit ;
- `.résoudre g(x) = 4` (morceaux) écrit sa réponse en LaTeX (`S = \left\{ 2 \right\}`) jusque
  dans le texte, là où toute autre résolution écrit `S = {2}`.

### Ce qui est construit

- **Le contexte grossit** : pour chaque fonction, son ensemble de définition quand il n'est pas
  le domaine naturel (choisi après « sur » ou « pour », hérité d'une fonction citée, borne qui
  suit une valeur) et d'où il vient ; les fonctions par morceaux, dites telles (leur formule y
  est déjà) ; la réciproque de chaque fonction — sa formule et son ensemble, ou la phrase du
  refus —, calculée seulement quand une ligne la cite.
- **Le registre fait lui-même, d'après le contexte** : sur une ligne de calcul, le refus d'une
  image hors de l'ensemble et la lecture de `p^{-1}(5)`, `p⁻¹(5)`, `p^(-1)(5)` ; dans une
  commande, l'étude sur l'ensemble (`.résoudre`, `.variations`, croisé avec `dans`), les refus
  hors de l'ensemble (`.intégrer`, `.évaluer`, `.limite`), la phrase de `.domaine f`, le refus
  des composées, le refus des fonctions par morceaux et leur résolution morceau par morceau,
  `.réciproque f` avec l'ensemble de f, `f⁻¹` dans toute commande.
- **Une seule lecture d'une ligne qui définit** avec « sur », « pour » ou des morceaux : la
  lecture commune de C2 la reconnaît (ensemble et morceaux à part), la mémoire range.
- **Sortent de `calcul.ts`** : `outsideIntervalRefusal`, `citedIntervalDomain`,
  `citedReciprocalInterval`, `valueOutsideRefusal`, `segmentOutsideRefusal`,
  `chosenDomainAnswer`, `composedMessage`, `splitInterval` ; `piecewiseEquationOf`,
  `solvePiecewiseEquation`, `piecewiseCommandRefusal`, `pendingPiecewiseRefusal`,
  `piecewiseCitedIn` ; `expandReciprocals` (et `prepared` pour `f⁻¹`), `reciprocalRefusalIn`,
  `reciprocalDefinitionRefusal`, `withReciprocalNotation`, `reciprocalCommand`. `calcul.ts`
  garde l'habillage : étapes, carte `f⁻¹` posée, bouton ≈, écriture LaTeX.
- **`pnpm math`** : gagne sans code propre `p^{-1}(5)` et `f⁻¹` dans les commandes (aujourd'hui
  « Écriture non reconnue »), `.réciproque a` refusée comme dans l'Atelier ; garde « Un ensemble
  après « sur » : pas encore dans pnpm math. » et « Les fonctions par morceaux : pas encore »
  jusqu'à l'étape D, comme les récurrences. Sans contexte (corpus, `/dev/saisie-naturelle`), le
  sac ne change pas jusqu'à C9.
- **Session « calc »** : l'écriture des réponses de `.résoudre` existantes ne change pas ; la
  résolution d'une fonction par morceaux, nouvelle au registre, s'écrira `S = {2}` en texte
  comme les autres (le LaTeX reste pour l'écran). À lui dire au merge.

### Comportements

**Nominal**

- **C6-N1** images dans l'ensemble, `f(x)`, `f'(2)`, images d'une fonction par morceaux : les
  lignes « pareil » de la sonde, inchangées, Atelier et registre avec contexte.
- **C6-N2** `.résoudre f(x) = 4` (f sur `[0;+∞[`) → `S = {2}` ; `f(x) > 1` → `]1 ; +∞[` ;
  `.variations f` sur `[0 ; +∞[` ; `dans` croisé avec l'ensemble : Atelier inchangé, le registre
  avec contexte de même. Pareil pour un ensemble hérité (`k`), une borne `a`, la lettre `t`.
- **C6-N3** `.domaine f` → la phrase de l'ensemble choisi ; hérité → sa phrase ; morceaux →
  « réunion des conditions de ses morceaux ».
- **C6-N4** `.résoudre g(x) = 4`, `g(x) > 1`, `g(x) = p(x)`, `2g(x) = 8`, `q(x) = 2` : morceau
  par morceau, mêmes solutions, mêmes étapes dans l'Atelier.
- **C6-N5** `p^{-1}(5)` → 1 dans les trois écritures et depuis le champ mathématique ;
  `p^{-1}(x)`, `p(p^{-1}(7))`, `2p^{-1}(5) + 1`, `c^{-1}(4)` ; `f⁻¹` dans `.variations`,
  `.dériver`, `.résoudre`, `.domaine`, `.intégrer`, `.évaluer`, `.simplifier`, `.développer`.
- **C6-N6** `.réciproque p`, `.réciproque c` (ensemble de c), `.réciproque f sur [0;+∞[`,
  `.réciproque 2x+3` : mêmes réponses, la carte `f⁻¹` posée comme aujourd'hui.
- **C6-N7** définir : toutes les lignes « sur », « pour », morceaux de la sonde rangent le même
  objet qu'aujourd'hui ; retaper `f(x) = x^3` sans « sur » retire l'ensemble.

**Limites**

- **C6-L1** borne de l'ensemble : `f(0)` → 0 (fermée), `h(0)` refusé (ouverte) ; `g(2)` → 4 (le
  morceau « sinon ») ; `.limite f en 0` → la limite à droite, `.limite h en 0` → +∞.
- **C6-L2** borne qui suit une valeur : a passe de 2 à 0, `f(1)` refusé devient 1 ; borne sans
  valeur (`sur [b;+∞[`) : la carte attend b, et ses lignes disent ce qu'elle attend.
- **C6-L3** composée affine (`f(2x) = 2`, `k(x) = f(x-2) + 1`) : l'ensemble se déduit ; autre
  composée (`f(x^2)`) dans une commande : le refus des composées.
- **C6-L4** `.résoudre f(x) = 4 dans [-5;1]` → « Pas de solution dans cet intervalle ».
- **C6-L5** `.évaluer g en x=3` (morceaux) : selon Q-C6-1 ; `.domaine f(x+1)` : selon Q-C6-2.

**Erreurs**

- **C6-E1** hors de l'ensemble : ligne de calcul, `.évaluer`, `.intégrer`, `.limite`, bouton
  « image » de la carte, définition (`b = f(-1)`) → « … n'est pas dans l'ensemble de définition
  de f, [0 ; +∞[. » (`f′`, `c⁻¹`, `k` nommés dans la phrase).
- **C6-E2** fonction par morceaux : `g'(1)`, et toute commande sauf `.domaine`, `.tabuler`,
  `.résoudre` (sans `dans`) → « g est définie par morceaux : … ne l'étudie pas encore. … » ;
  morceaux en attente d'une valeur → ce qu'elle attend.
- **C6-E3** réciproque : `f^{-1}(4)` et `.variations f^{-1}` avec f non bijective → le refus
  « pas bijective… Choisis un intervalle » ; `c^{-1}(-4)` → hors de l'ensemble de c⁻¹ ;
  `.réciproque z`, `.réciproque a`, `.réciproque g` (morceaux) ; `p^{-1}(x) = 2x` → « elle se
  calcule, elle ne se définit pas » ; `p^{-1}'(2)` → un refus (aujourd'hui un faux résultat).
- **C6-E4** définir : intervalle vide, illisible, formule non définie sur tout l'ensemble,
  « Seule une fonction se définit sur un intervalle. », morceau sans condition, « sinon » mal
  placé, chevauchement, suite par morceaux : les refus d'aujourd'hui ; `si` : selon Q-C6-3.

**Tests (rouges d'abord)** : la table de la sonde rejouée sur l'Atelier et sur le registre avec
contexte (mêmes réponses) ; garde : plus aucun des noms listés dans « Sortent de `calcul.ts` ».
« Identique » : `intervalle-*.test.ts`, `fonctions-par-morceaux*.test.ts`, `morceaux-*.test.ts`,
`reciproque-*.test.ts`, les tests navigateur de l'Atelier (cartes, boutons) ; sonde « avant /
après ». Revue : `code-reviewer` en Opus (mathAST, gros diff). Pas de données d'élèves.

### Questions à David

- **Q-C6-1** — g est par morceaux (`x pour x < 2 ; x^2 sinon`). `g(3)` répond 9, mais
  `.évaluer g en x=3` répond « g est définie par morceaux : .évaluer ne l'étudie pas encore ».
  (a) `.évaluer g en x=3` répond 9, comme `g(3)` (reco : c'est ta réponse pour les suites,
  « u(3) c'est comme f(3) ») ; (b) laisser le refus.
- **Q-C6-2** — f est définie sur `[0;+∞[`. `.domaine f` répond bien `[0 ; +∞[`, mais
  `.domaine f(x+1)` répond `D = ℝ` alors que `f(x+1)` n'existe que pour x ≥ -1 ; de même
  `.domaine f(x) + h(x)`. (a) le registre tient compte des ensembles choisis : `.domaine f(x+1)`
  → `D = [-1 ; +∞[` (reco) ; (b) laisser, et l'inscrire comme écart.
- **Q-C6-3** — un élève tape `f(x) = x^2 si x > 0`. Aujourd'hui : une carte « en attente de
  « s » ». (a) un refus d'une phrase : « Écris « pour » : f(x) = x^2 pour x > 0. », comme le
  refus des morceaux écrits avec « si » (reco) ; (b) lire « si » comme « pour » ; (c) laisser.
- **Q-C6-4** — taille : C6 touche trois familles (ensembles, morceaux, réciproque), environ
  2 500 lignes de modules lus par `calcul.ts`. (a) deux PR dans l'ordre : C6a « sur » et
  morceaux, puis C6b réciproque — revues plus petites (reco) ; (b) une seule PR, comme écrit
  dans le découpage.
- **Dits, sans question** : `pnpm math` gagne `p^{-1}(5)` mais garde « pas encore » pour
  « sur » et les morceaux jusqu'à l'étape D ; `p^{-1}'(2)` deviendra un refus ; la résolution
  d'une fonction par morceaux s'écrira `S = {2}` en texte (l'écran ne change pas).

### Réponses de David (2026-12-02 : « je valide ») — NE PAS reposer

- **Q-C6-1** (a) : `.évaluer g en x=3` d'une fonction par morceaux répond 9, comme `g(3)`.
- **Q-C6-2** (a) : `.domaine` d'une expression qui cite f tient compte de son ensemble choisi
  (`.domaine f(x+1)` → `D = [-1 ; +∞[`).
- **Q-C6-3** (a) : `f(x) = x^2 si x > 0` → refus « Écris « pour » : f(x) = x^2 pour x > 0. ».
- **Q-C6-4** (a) : deux PR, C6a (« sur » et morceaux) puis C6b (réciproque).
- Dits sans objection : `pnpm math` et « pas encore » jusqu'à l'étape D ; `p^{-1}'(2)` refusé ;
  `S = {2}` en texte pour les morceaux.

### Vus, non touchés, à dire à David (antérieurs)

- `f(x) = x^2 sur N` crée une carte « en attente de 4 noms » ; `f(x) = x^2 avec x > 0` attend
  « a », « v », « c » ; `f(x) = x^2 dans [0;1]` crée une carte en erreur.
- `a = 1 pour x < 2 ; 2 sinon` crée une FONCTION nommée a (sans `(x)`) ; `k = p^{-1}` crée une
  valeur.
- `.tabuler p^{-1}` : « « p^-1 » n'existe pas dans l'atelier : … par exemple p^-1(x) = x^2. »
- `.réciproque p+1` répond `p-1` (p lu comme une lettre) — déjà dit le 2026-12-01.
- `.résoudre g(x) = 4 dans [0;1]` et `.limite g en 2` d'une fonction par morceaux : refusées
  (« ne l'étudie pas encore »), laissées.
- `.résoudre f(x) < 0` (f sur `[0;+∞[`) répond « Pas de solution dans cet intervalle », pas
  `S = ∅`.

## PR C6a — « sur » et fonctions par morceaux (2026-12-02)

Worktree `ubumaths-wt-registre-reference-c6`, branche `feat/registre-reference-c6`.

### Écriture

- **Le contexte grossit** (`calculation-context.ts`, fabriqué par `engine.ts`) : `sets` — par nom
  de fonction, l'ensemble (choisi ou hérité, conditions, cartes `f'` et `f^-1` comprises) ;
  `piecewise` — les fonctions par morceaux et celles qui en citent une (lettre, morceaux en x
  avec leur ensemble, phrase de celle qui attend).
- **Modules neufs du registre** (`mathAST/cli/core/`) : `context-sets.ts` (refus d'une image
  hors ensemble, ensemble étudié par une commande, composées, `.eval` / `.integrate` / `.limit`
  hors ensemble, phrase de `.domain f`) ; `context-pieces.ts` (refus des commandes d'étude,
  fonction en attente) ; `piecewise-solve.ts` (la RÉPONSE de `.solve f(x) = 4`, morceau par
  morceau, par `solve` et `solveInequality`) ; `written-pieces.ts` (ex-`atelier/piecewise.ts`).
- **Branchements** : la porte (`executeInput`) refuse l'image hors ensemble et la fonction en
  attente ; `withContextArgument` rend `study`, `pieces`, la variante `answer`, et refuse les
  morceaux (`piecewiseRefusalIn`) ; `withContextCalls` refuse `g'(1)` ; `SolveCommand` résout
  par morceaux, `DomainCommand` croise avec `EvalState.studiedSet` ; `readDefinitionLine` rend
  `line.set` et refuse « si » ; `planDefinition` refuse `ONLY_FUNCTIONS` et l'image hors ensemble.
- **Une seule implémentation** : `atelier/interval.ts` délègue à `context-sets.ts`
  (`setLookupFrom`) — la mémoire hérite les ensembles avec le même `citedSet` ;
  `atelier/limit.ts` appelle `sideWithinSet` ; `atelier/piecewise-refusals.ts` supprimé.
- `calcul.ts` : 3822 → 3726 lignes.

### Écarts à la phase 0, à dire à David

- `solvePiecewiseEquation` reste appelé depuis `calcul.ts` : ce sont les ÉTAPES (une par
  morceau), à l'Atelier ; la réponse texte vient du registre. Le bouton « Résoudre » d'une carte
  par morceaux écrit toujours sa réponse en LaTeX (non touché).
- `splitInterval` reste dans `calcul.ts` pour les courbes (`d : y = … sur …` refusé) ;
  `intervalDomainOf` pour le bouton « image » et les boutons « Résoudre » / « Variations ».
- L'ensemble de départ d'une réciproque citée dans une commande est encore lu par l'Atelier
  (option `cited` de `withContextArgument`), jusqu'à C6b.
- Le registre SEUL nomme une commande sans mots-clés par son nom anglais dans le refus des
  morceaux (`.simplify ne l'étudie pas encore`) ; l'Atelier passe son mot (`.simplifier`).
- Suites de Q-C6-2 : `.domaine f'` (sans carte f′) répond l'ensemble de f (`D = [0 ; 2]`,
  avant ℝ) ; `.domaine f(x^2)` reçoit le refus des composées (avant `D = ℝ`).
- Ordre des refus : `f(3) + L` (L une liste, 3 hors ensemble) dit maintenant « L est une
  liste… » avant le refus de l'ensemble ; `y = 2 sur [0;1]` propose sa phrase sans le « sur ».
- `si` n'est refusé que dans une FONCTION (`f(x) = … si …`) : `b = si > 4` reste un produit,
  `u(n) = n si n > 0` garde sa réponse d'avant.

### Tests et mesures

- `atelier/__tests__/sur-et-morceaux-dans-le-contexte.test.ts` : 111 tests (rouges d'abord),
  Atelier et registre avec contexte, gardes de `calcul.ts`.
- Sonde du début rejouée « avant / après » (~250 lignes) : 13 réponses de l'Atelier changent,
  toutes voulues (Q-C6-1, Q-C6-2, Q-C6-3, texte `S = {2}`) ; `pnpm math` : `si` seulement.
- Suites `atelier`, `mathAST`, `object-memory`, `math-terminal` : 35 893 verts ; suite serveur
  entière verte (2 tests chronométrés de `scripts/` rejoués seuls) ; `check:incremental` 0
  erreur ; cliquet des types tenu. `fonctions-par-morceaux.test.ts` : un test récrit (Q-C6-1).

### Revue `code-reviewer` Opus (2026-12-02) : 3 importants, 6 mineurs

- Importants, corrigés avec leur test : le cache du contexte gardait la LETTRE d'une fonction
  réécrite (`g(t)` puis `g(x)` : `atelierMark` porte maintenant `letter`) ; `.évaluer` d'une
  fonction qui CITE des morceaux ou en attente rendait « Je n'ai pas su lire » (refus clairs
  rendus) ; `A = (1;2) sur [0;1]` créait le point en perdant « sur » (refusé).
- Mineurs corrigés : `\pi` dans le refus (écrit π) ; une grandeur en argument (`f(d)`, d = 3 km)
  garde le refus de l'unité ; `si` limité aux fonctions ; commentaire en double.
- Laissés, dits ci-dessus : ordre des refus avec une liste, `y = … sur`, bouton « Résoudre ».
- Trouvé sain (290 lignes avant / après) : images, définitions en LaTeX, `.évaluer`,
  `.résoudre`, `.variations`, `.intégrer`, `.limite`, 24 équations par morceaux (étapes et
  registre d'accord), boutons, pas de fuite de `studiedSet`, pas d'import de l'Atelier.

### Vus, non touchés, à dire à David (antérieurs)

- Une image hors ensemble n'est PAS refusée quand l'argument porte des parenthèses ou vient du
  champ de maths : `f\left(-1\right)`, `f(sqrt(9))`, `f(p(-3))`, `f(AB)` (la lecture par motif
  ne juge que `f(…)` sans parenthèse dedans) ; `f(−1)` avec un moins typographique rend le
  message du parseur. Candidats à un écart.
- `.domaine k` d'une fonction qui cite des morceaux : « Je n'ai pas su lire cette expression ».
- Ceux de la phase 0 : `sur N`, `avec x > 0`, `a = 1 pour x < 2 ; 2 sinon`, `.limite g en 2`.

## PR C6b — la réciproque (2026-12-03)

Worktree `ubumaths-wt-registre-reference-c6b`, branche `feat/registre-reference-c6b`.

### Sonde (jetable, non commitée) : 121 lignes, trois décors, trois lectures

`runInput` (Atelier, avec les cartes posées), `executeTyped` avec le contexte de l'Atelier (le
registre seul), `runLine` (`pnpm math`). Décors : dix objets (valeur, affine, `x^2`, `x^2 sur
[0;+∞[`, morceaux, suite, fonction en t, fonction à paramètre, fonction en attente, nom à
indice) ; les cartes `p⁻¹`, `c⁻¹`, `f⁻¹` posées ; des fonctions qui citent `f⁻¹`. Avant : le
registre répondait « Écriture non reconnue » à `p^{-1}(5)`, un produit à `p⁻¹(5)`, `5/p` à
`p^(-1)(5)`, « pas bijective sur ℝ » à `.réciproque c` (c « sur » `[0;+∞[`).

### Écriture

- **Le contexte grossit** (`calculation-context.ts`) : `reciprocals(base, on?)`, un ACCÈS que la
  mémoire sert quand une ligne cite `f⁻¹` (`reciprocalsOf`, `engine.ts`) — la formule en x,
  l'ensemble de départ, la ligne de `.réciproque f` et ses étapes, ou la phrase du refus. Rien
  n'est calculé avant ; celle qui se cite est gardée tant que la mémoire ne change pas.
- **Module neuf du registre** : `mathAST/cli/core/context-reciprocals.ts` — l'écriture `f^{-1}`
  (`reciprocalsWritten`), le remplacement dans un arbre (`reciprocalsReplaced`), les refus
  (`citedReciprocalRefusal`), l'ensemble étudié (`citedReciprocalSet`), `.reciprocal f [sur I]`
  d'une fonction de l'appelant (`reciprocalOfCallerFunction`).
- **Branchements** : la porte (`executeInput`) écrit `f^{-1}` et refuse ; `withContextCalls`
  (ligne de calcul) et `contextExpression` (commande) remplacent ; `withContextArgument` refuse
  et lit l'ensemble de départ (plus d'option `cited`) ; `executeCommand` répond à `.reciprocal f`
  et rend `reciprocal: { base, on }` ; la commande `.reciprocal` rend ses étapes (`steps`) ; code
  d'erreur `NOT_BIJECTIVE` (le refus cite des formules).
- **Une seule implémentation** : `atelier/reciprocal.ts` garde le calcul de la carte
  (`reciprocalOfFunction`) et délègue `citedReciprocalInterval` au registre (la mémoire hérite
  les ensembles avec la même lecture) ; `reciprocal-command.ts` habille (`reciprocalLine` : la
  carte posée, la note) ; `expandReciprocals`, `expandCommandArgument` (`engine.ts`) supprimés.
- **Sortis de `calcul.ts`** : `expandReciprocals` (et `f⁻¹` dans `prepared`),
  `reciprocalRefusalIn`, `reciprocalDefinitionRefusal`, `withReciprocalNotation`,
  `reciprocalCommand`, `citedReciprocalInterval`.
- **`pnpm math`** : gagne `p^{-1}(5)`, `f⁻¹` dans les commandes, les refus de `.réciproque a` et
  `.réciproque z`, sans code propre (une ligne : écrire `f^{-1}` à l'entrée de `runLine`).
- **Tranché après C6a, fait** : le bouton « Résoudre » d'une carte par morceaux écrit `S = {0}`
  en texte, comme la commande.

### Écarts à la phase 0, à dire à David

- `calcul.ts` appelle encore DEUX lectures du registre à sa propre porte (`reciprocalsWrittenIn`,
  `citedReciprocalRefusal`) : ses lectures de figure, de grille et de définition passent avant le
  registre, et doivent recevoir `f^{-1}` déjà écrit. Le registre fait les mêmes à la sienne.
- `p^{-1}'(2)` : le refus dit « La dérivée de p⁻¹ ne s'écrit pas ainsi : tape .dériver p^{-1}. »
  (la phrase n'était pas dans la phase 0 ; avant : « « ' » inattendu ici », rendu comme un
  résultat).
- `.réciproque foo(x)` rend maintenant le refus du registre (« Fonction inconnue : foo.
  Fonctions disponibles : … »), comme `.dériver foo(x)` ; avant : « Je n'ai pas su lire
  « foo(x) ». » Un test de `reciproque-registre.test.ts` récrit.
- `pnpm math` dit « « z » n'existe pas dans l'atelier. » : le mot de l'Atelier, jusqu'à l'étape D.
- Le registre SEUL écrit `(x-3):/2` (quotient en ligne de la langue interne) dans le texte de
  `.variations p^{-1}` ; l'Atelier et `pnpm math` l'affichent `/`, comme pour toute formule
  remplacée dans une commande (C4).
- Rouge d'abord : attesté par la sonde « avant » (les réponses du registre ci-dessus), pas par un
  lancement du fichier de tests avant le code — il n'aurait pas compilé (`reciprocal`, `steps`).

### Revue `code-reviewer` Opus (2026-12-03) : 2 importants, 3 mineurs

Elle a comparé `origin/main` et la branche sur ~470 lignes, sept décors (LaTeX, définitions
enchaînées, mutations de la mémoire, virgule, cartes reposées, cycle, boutons).

- Importants, corrigés avec leur test : `s^{-1}(0,25)` (s sur `]0;1]`) était refusé à tort — la
  virgule décimale lue comme deux arguments, 0 jugé ; un appel à plusieurs arguments n'est plus
  jugé à la porte de l'Atelier, le registre le rejuge sur la ligne au point. `.réciproque
p^{-1}(x) + 1` (une EXPRESSION qui cite `f⁻¹`) ne se calculait plus : `reciprocalExpressionRead`
  remplace `f⁻¹` avant la commande, et rend le refus de f quand elle n'est pas bijective.
- Mineur corrigé : `departureOf` n'est plus exporté.
- Laissés, à une PR suivante : deux caches de la même réciproque dans `engine.ts`
  (`reciprocalResolver` pour les définitions, `reciprocalsOf` pour les lignes) — rien de périmé,
  un calcul en double ; `.réciproque f sur I` et le bouton « Résoudre » par morceaux calculent
  deux fois (réponse du registre, puis habillage).
- Trouvé sain : aucun import de l'Atelier ni de la mémoire dans `mathAST/cli/core` ; cache non
  périmé après une carte reposée ou une redéfinition ; pas de boucle sur un cycle.

### Vus, non touchés, à dire à David (antérieurs)

- `.limite c^{-1} en -1` refuse en nommant c, pas c⁻¹ (« … l'ensemble de définition de c ») ;
  `.limite c^{-1} en +inf` écrit `lim x→+∞ c^(-1)` dans son texte.
- `u^{-1}(3)` (u une suite) répond « Erreur de calcul : Écriture non reconnue » comme un
  RÉSULTAT (ligne noire) ; `j(3)` avec `j(x) = f⁻¹(x)` refusée à la définition répond `3j`.
- `k = p^{-1}` crée une valeur ; `.réciproque p+1` répond `p-1` ; `.tabuler p^{-1}` : « « p^-1 »
  n'existe pas… par exemple p^-1(x) = x^2 » (déjà dits).
- `tabuler.test.ts` (« abscisses et images d'un tableau ») tombe une fois en machine chargée
  (`≈ 6,75` au lieu de `6,75`), vert seul.

## PR C7 — phase 0 : la figure et la grille dans une ligne (2026-12-03, VALIDÉE par David)

Worktree `ubumaths-wt-registre-reference-c7`, branche `feat/registre-reference-c7`. Rien n'est codé.

### Sonde (jetable, non commitée) : 135 lignes, deux décors, trois lectures

`runInput` (Atelier), `executeTyped` avec le contexte de l'Atelier (le registre seul), `runLine`
(`pnpm math`). Décor « figure » : `A = (0;0)`, `B = (4;0)`, `C = (4;3)`, `E = (1;2)`, `a = 2`,
`f(x) = x^2`, `d = (AB)`, `I = milieu(A, C)`, `c : y = 2x+1`, `k = cercle(A, 2)`. Décor
« grille » : `L = 1 ; 2 ; 3 ; 4`, `M = 2 ; 4 ; 5 ; 8`, `a = 2`, `f(x) = x^2`.

**L'Atelier sait, le registre avec contexte ne sait pas (l'Atelier fait foi, pas de question)** :

- mesures sur une ligne de calcul : `AC` → 5, `2AE + 1` → `1+2sqrt(5)`, `AE^2`, `AC + a`,
  `f(AC)` → 25, `AC = 5` → vrai, `AC > 3`, `sqrt(AC)`, `AC/AE`, `AC m` → `5 m`,
  `distance(A, C)`, `distance(E ; (AB))`, `distance(E, d)`, `aire(A, B, C)` → 6,
  `périmètre(A, B, C)`, `angle(A, B, C)` → `90°`, `angle(B, A, E)` → `≈ 63,4349°` ; le registre
  lit `AC` A fois C, et « Fonction inconnue : distance » ;
- la figure tapée seule : `A` → `A(0 ; 0)`, `I` → `I(2 ; 3/2)`, `d` → `d : y=0`, `c`, `k` →
  `k : x^2+y^2=4`, `(AB)` → `(AB) : y=0`, `[AB]` → « segment de longueur 4 », `[AB)`,
  `milieu(A, B)` → `(2 ; 0)`, `cercle(A, 2)`, `intersection(d, c)`, `droite(A, C)` ;
- les refus : `A + 1`, `2A`, `f(A)`, `AZ` (Z absent) → « On ne calcule pas encore avec des
  points. » ; `d + 1` → « On ne calcule pas avec une courbe. » ; `distance(A, Z)` → « « Z »
  n'est pas encore défini. » ; `aire(A, B)`, polygone croisé ; `mediatrice(A, B)` → « pas encore
  dans l'atelier » ; `A(1 ; 2)`, `(1 ; 2)` → la phrase qui dit comment définir un point ;
  `(ab)` avec a valeur → « « a » n'est pas un point. » ;
- définir : `s = AC`, `g(x) = AC x`, `u(n) = AC n`, `P = (AC ; 0)`, `J = milieu(A, B)`,
  `m = (AC)`, `A = milieu(B, C)` ; `I = 5` → « « I » est déjà un point. », `d = 3` → « déjà une
  courbe » ;
- la grille : `.stats L`, `.stats L : M` (valeurs : effectifs, ligne par ligne), `.stats L ; M`
  (réunies), `.stats L ; 5`, `.stats L : 1 ; 1 ; 2 ; 1`, `.ajustement L : M` (`.linreg`) ; `L`,
  `L + 1`, `2L`, `f(L)`, `max(L)`, `M = L`, `b = L` → « L est une liste : utilise .stats L » ;
  `somme(L)`, `médiane(L)` → « … est une fonction de la grille (onglet Données). Pour une liste,
  tape .stats L. » Le registre répond « certaines valeurs ne sont pas des nombres valides ».

**Pareil partout, rien à faire** : `.stats 1 ; 2 ; 3`, `.stats 1 ; 2 : 3 ; 4`, `.stats`,
`.stats L : M : L`, `ab` (deux valeurs), les commandes sans point ni liste.

**Vus dans l'Atelier, à trancher** :

- une mesure dans une COMMANDE n'est pas lue : `.résoudre AC x = 10` → « Le résultat dépend de
  A et C : donne-leur une valeur (A = 2) » ; `.simplifier AC + AE` → `AC+AE` (des lettres) ;
  `.dériver AC x^2` → `2ACx` ; `.évaluer f en x=AC` → « doit être un nombre, pas « AC » » ;
  `.simplifier distance(A, C) + 1`, `.résoudre aire(A, B, C) x = 12` → « On ne calcule pas
  encore avec des points. » ; alors que `.dériver A x`, `.simplifier A` sont refusées — Q-C7-1 ;
- une liste dans une autre commande que `.stats` / `.ajustement` : `.simplifier L` → « « ; »
  inattendu ici » rendu comme un RÉSULTAT ; `.résoudre x = L`, `.dériver L x`, `.variations L` →
  « Je n'ai pas su lire cette expression » ; **`.stats 2L` répond une moyenne de 7,5, fausse**
  (le « 2 » collé au premier nombre : `21 ; 2 ; 3 ; 4`) ; `.stats L + 1` → « certaines valeurs
  ne sont pas des nombres valides » — Q-C7-2.

**`pnpm math` aujourd'hui** : `A = (0;0)` → « Les points : pas encore », `L = 1 ; 2` → « Les
listes : pas encore », `c : y = 2x+1` → « Les courbes : pas encore » ; mais `d = (AB)` crée une
VALEUR en attente de A et B, `I = milieu(A, C)` un objet en erreur — Q-C7-3.

### Ce qui est construit

- **La grille — le contexte grossit** : les listes de nombres de l'appelant (leurs valeurs,
  ligne par ligne, cases vides comprises). Le registre fait lui-même : `.stats L`, `.stats L ;
M`, `.stats L : M` et `.ajustement L : M` appariées ligne par ligne (avec la note des lignes
  écartées et le refus « aucune ligne commune »), et le refus d'une liste citée comme un nombre.
  Sortent de `calcul.ts` : `withListsByRow`, `listValuesIn`, `prepared` (et l'option `prepare`
  du registre), `listCitedAsNumber`.
- **La figure — la conduite commune** : le registre ne lit ni point ni courbe (ADR 0049 : la
  géométrie est un calculateur à part). Un module sans écran, à côté de la mémoire, conduit la
  ligne : une construction nommée (`I = milieu(A, B)`, `A = (1 ; 2)`, `d : y = …`) → geste de
  la mémoire ; une construction ou un nom de la figure tapés seuls → la réponse de la
  géométrie ; une mesure → remplacée par sa valeur, puis le registre ; un point ou une courbe
  cités dans un calcul → le refus. Il rend une réponse sans carte ; `calcul.ts` garde
  l'habillage (LaTeX, « ≈ », « Garder », étapes retirées). Sortent de `calcul.ts` :
  `constructionLine`, `countsAsConstruction`, `defineConstruction`, `definePoint`,
  `defineCurve`, `builtLine`, `figureLine`, `pointLine`, `curveLine`, `pointCallRefusal`,
  l'appel à `measuredText`.
- **Session « calc »** : rien ne change dans l'écriture des réponses ; `.stats L` lu par le
  registre lui sert (C8 fera les besoins propres : valeurs + effectifs, deux variables).

### Comportements

**Nominal**

- **C7-N1** toutes les lignes « l'Atelier sait » de la sonde : mêmes réponses dans l'Atelier
  (texte, LaTeX, « ≈ », bouton « Garder » d'une mesure et d'une construction).
- **C7-N2** le registre avec contexte répond comme l'Atelier à `.stats L`, `.stats L ; M`,
  `.stats L ; 5`, `.stats L : M`, `.stats L : 1 ; 1 ; 2 ; 1`, `.ajustement L : M`.
- **C7-N3** définir : `s = AC`, `g(x) = AC x`, `P = (AC ; 0)`, `J = milieu(A, B)`, `m = (AC)`,
  `d : y = 3x - 2` rangent le même objet qu'aujourd'hui ; A bouge, `s` suit.

**Limites**

- **C7-L1** `(ab)` : deux valeurs → le produit ; deux points → la droite ; un nom absent → la
  construction attend ; un point et une valeur → refus (règle du 2026-10-18, inchangée).
- **C7-L2** `.stats L : M` avec une case vide au milieu de M : la ligne est écartée, la note le
  dit ; aucune ligne commune → le refus d'aujourd'hui.
- **C7-L3** angle non remarquable (`angle(B, A, E)`) → `≈ 63,4349°` ; `2angle(…)` de même.
- **C7-L4** une mesure dans une commande : selon Q-C7-1 ; une liste dans une autre commande :
  selon Q-C7-2.

**Erreurs**

- **C7-E1** point ou courbe cités dans un calcul (`A + 1`, `f(A)`, `d + 1`, `.dériver A x`),
  point absent (`AZ`, `distance(A, Z)`), `aire(A, B)`, polygone croisé, mot hors catalogue
  (`mediatrice`), `A(1 ; 2)`, `(1 ; 2)` : les refus d'aujourd'hui, mot pour mot.
- **C7-E2** `I = 5`, `d = 3` (le genre est gardé), construction circulaire, `m2 = milieu(A, B)`
  (nom refusé comme nom) : les refus d'aujourd'hui.
- **C7-E3** liste citée comme un nombre (`L + 1`, `f(L)`, `b = L`), fonction de la grille
  (`somme(L)`) : les refus d'aujourd'hui, et le registre avec contexte dit le premier lui-même.

**Tests (rouges d'abord)** : la table de la sonde rejouée sur l'Atelier (identique) et, pour la
grille, sur le registre avec contexte ; garde : plus aucun des noms listés dans « Sortent de
`calcul.ts` ». « Identique » : `mesures*.test.ts`, `figure-*.test.ts`, `construction-*.test.ts`,
`geometrie-*.test.ts`, `liste-dans-calcul.test.ts`, `listes-qualitatives.test.ts`, les tests
navigateur de l'Atelier. Revue : `code-reviewer` en Opus (gros diff, géométrie). Pas de données
d'élèves.

### Questions à David

- **Q-C7-1** — A et C sont deux points, à 5 de distance. La ligne `AC` répond 5. Mais dans une
  commande, `AC` est lu « A fois C » : `.résoudre AC x = 10` répond « Le résultat dépend de A et
  C ». (a) dans une commande, une mesure vaut sa valeur comme sur une ligne : `.résoudre AC x =
10` → `S = {2}`, `.simplifier aire(A, B, C) + 1` → 7 ; un angle seulement approché y est
  refusé (reco) ; (b) refuser d'une phrase : « On ne calcule pas encore avec des points. »,
  comme `.dériver A x` ; (c) laisser.
- **Q-C7-2** — L est la liste `1 ; 2 ; 3 ; 4`. `.simplifier L` répond « « ; » inattendu ici »,
  et `.stats 2L` une moyenne fausse (7,5). (a) hors de `.stats` et `.ajustement`, et pour une
  liste prise dans un calcul (`2L`, `L + 1`), le refus de la ligne de calcul : « L est une
  liste : utilise .stats L » (reco) ; (b) laisser, et inscrire `.stats 2L` comme écart.
- **Q-C7-3** — `pnpm math` refuse aujourd'hui `A = (0;0)` (« Les points : pas encore »), mais
  `d = (AB)` y crée une valeur en attente et `I = milieu(A, C)` un objet en erreur. (a) en C7,
  `pnpm math` reste comme il est, et l'étape D le branche sur la conduite commune d'un coup —
  points, courbes, listes, « sur », morceaux, récurrences (reco : c'est ce qui a été dit pour
  C5 et C6) ; (b) le brancher dès C7 pour la figure et la grille.
- **Q-C7-4** — taille : deux familles sans code commun (la grille touche le registre, la figure
  déplace ~600 lignes de `calcul.ts`). (a) deux PR dans l'ordre, **C7a** la grille puis **C7b**
  la figure (reco, comme C6) ; (b) une seule PR.
- **Dits, sans question** : `.stats a ; 3 ; 4` et `.stats L ; a` (a une valeur) restent refusées
  jusqu'à C8 (statistiques) ; `Q = rouge ; vert ; bleu` tapé dans Calcul crée une valeur en
  erreur (une liste de mots ne se crée que par la carte) ; `L_2` répond `L_2` ; `.tabuler f de
0 à AC` répond la phrase d'usage ; `.domaine 1/(x - AC)` → « Je ne sais pas encore déterminer
  ce domaine » (suit Q-C7-1).

### Réponses de David (2026-12-03 : « go », puis « Oui, les quatre (a) ») — NE PAS reposer

- **Q-C7-1** (a) : dans une commande, une mesure vaut sa valeur ; un angle approché y est refusé.
- **Q-C7-2** (a) : une liste hors de `.stats` / `.ajustement`, ou prise dans un calcul, est
  refusée : « L est une liste : utilise .stats L ».
- **Q-C7-3** (a) : `pnpm math` reste comme il est jusqu'à l'étape D.
- **Q-C7-4** (a) : deux PR, C7a (la grille) puis C7b (la figure).

## PR C7a — la grille : les listes lues par le registre (2026-12-03)

Worktree `ubumaths-wt-registre-reference-c7`, branche `feat/registre-reference-c7`.

### Écriture

- **Le contexte grossit** (`calculation-context.ts`) : `lists()`, un ACCÈS relu à chaque demande
  (`listsOf`, `engine.ts`) — par nom, les nombres de la liste, la ligne de la grille de chacun,
  `numeric`. Pas gardé avec le contexte : une liste suit des cellules que `atelierMark` ne voit
  pas. Une liste vide n'y est pas (ceux qui la citent l'attendent).
- **Module neuf du registre** : `mathAST/cli/core/context-lists.ts` — `seriesWithLists`
  (l'argument de `.stats` / `.linreg` : une liste citée seule entre deux séparateurs remplacée
  par ses nombres, `L : M` appariées par ligne, la note, le refus « aucune ligne remplie en
  commun »), `listCitedRefusal` (texte d'une commande), `commonRows`, `valuesOn`, `droppedNote`.
- **Branchements** : `executeCommand` (`.stats`, `.linreg`) ; `withContextCalls` (ligne de
  calcul, sur l'arbre) ; `withContextArgument` (commandes d'expression ; l'option `prepare`
  retirée). La note revient par `result.note` ; le registre seul l'écrit aussi sous sa réponse.
- **Une seule implémentation** : `atelier/pairs.ts` et `atelier/list-cited.ts` délèguent.
- **Sortis de `calcul.ts`** : `withListsByRow`, `listValuesIn`, `prepared`, `listCitedAsNumber`.
- **`pnpm math`** : inchangé (Q-C7-3).

### Écarts à la phase 0, à dire à David

- Le refus « L est une liste : utilise .stats L » vaut aussi pour `.stats L + 1` (avant :
  « certaines valeurs ne sont pas des nombres valides ») et `.stats L(2)` : la phrase renvoie à
  la commande que l'élève tape déjà. Conforme à Q-C7-2, mais la phrase n'est pas idéale là.
- `.développer L` : un test de `developper-commande.test.ts` récrit (avant : « « L » n'est pas
  une expression qu'on sait développer. »).
- `.limite x en L` (L à une valeur) répondait `lim x→5 x = 5` : refusée comme les autres
  (ajouté à la revue).
- Changent aussi, quand une lettre courante est le nom d'une liste : `.résoudre a x = 1` (a
  liste), `.résoudre … dans R` (R liste) → le refus de la liste.
- Mieux, sans demande : `.simplifier 3[L]` (litres) se calcule ; avant, le L de l'unité était
  remplacé par les valeurs de la liste L (« « [ » inattendu ici »).
- `calcul.ts` appelle `listCitedRefusal` à sa porte pour `.limite` (sa lecture passe avant le
  registre), comme les deux lectures de la réciproque (C6b).

### Tests et mesures

- `listes-dans-le-contexte.test.ts` (54 tests, rouges d'abord : 42 échouaient avant le code) ;
  suite serveur entière verte après fusion de `origin/main` (deux tests chronométrés de
  `scripts/__tests__` tombés en machine chargée, verts seuls) ; `check:incremental` 0 erreur ;
  cliquet tenu ; lint rapide propre.
- Sonde « avant / après » (135 lignes) : aucune réponse de la figure ni de `pnpm math` ne
  change ; dans la grille, seules les lignes de la phase 0.
- À l'écran : `e2e/verifs/atelier-listes-contexte.spec.ts` (Chrome) — `.stats L`, `.stats L :
M`, `.ajustement L : M`, les refus de `L + 1`, `.simplifier L`, `.résoudre x = L`, `.stats 2L`.

### Revue `code-reviewer` Opus (2026-12-03) : 0 bloquant, 0 important, 4 mineurs

Elle a comparé la base et la branche sur ~1 700 lignes de sonde (cases vides, liste de mots,
vide, en erreur, `L_1`, listes nommées `a`, `d`, `t`, `R`, `N`…, saisie LaTeX, boutons des
cartes, commandes de données, `pnpm math`).

- Corrigés avec leur test : `.limite x en L` ; une mise en forme LaTeX autour d'une liste
  (`.stats L\colon M`, `\mathrm{L}`) n'est plus prise pour un calcul (le refus disait de taper
  ce qui venait de l'être).
- Laissés : le test « la liste change » passe par `atelier.update`, qui change aussi la marque
  du contexte — il ne prouve pas l'utilité de la relecture à chaque demande.
- Trouvé sain : commandes de données (`.filtrer`, `.croiser`, `.tabuler`, `.relever`,
  simulations) et boutons identiques ; aucune note ajoutée ni doublée sur 150 commandes ; aucun
  import de l'Atelier dans `mathAST/cli/core`.

### Vus, non touchés, à dire à David (antérieurs)

- Une liste qui contient un nombre très petit ou très grand (`1e-7`, `1e21`) ou une fraction
  comme `1/3` : `.stats L` / `.ajustement L : M` répondent « « 1e-7 » n'est pas un nombre » ou
  « au plus 15 chiffres » (la valeur est écrite par `String()`). Pareil avant.
- `Q = rouge ; vert ; bleu` tapé dans Calcul crée une valeur en erreur ; `L = 1 ; 2 ;  ; 4`
  (case vide) y est refusée : une case vide ne se fait que dans la grille.
- `.stats a ; 3 ; 4`, `.stats L ; a` (a une valeur) refusées — C8.

## PR C7b — la figure dans une ligne (2026-12-03)

Worktree `ubumaths-wt-registre-reference-c7b`, branche `feat/registre-reference-c7b`.

### Écriture

- **Module neuf, sans écran, à côté de la mémoire** : `object-memory/figure-line.ts`. L'outil lui
  passe un `FigureDesk` : qui range (`holder` — l'`Atelier`, pour son historique, ou la mémoire
  seule), la mémoire qui calcule la géométrie, et son calcul d'une ligne (`calculate`, pour écrire
  un nombre comme partout). Entrées : `constructionAnswer`, `storeCurve`, `storePoint`,
  `figureAnswer`, `pointNotationRefusal`, `measuredLine`, `measuredArgument`. Il rend une réponse
  sans carte (`FigureAnswer` : refus, objet rangé, réponse avec ce que « Garder » créerait).
- **`calcul.ts`** garde l'ORDRE des contrôles d'une ligne et l'habillage : `figureDeskOf`,
  `figureResult`, « ≈ », « Garder » d'une mesure, étapes retirées. −400 lignes.
- **Sortis de `calcul.ts`** : `constructionLine`, `countsAsConstruction`, `defineConstruction`,
  `definePoint`, `defineCurve`, `builtLine`, `figureLine`, `pointLine`, `curveLine`,
  `pointCallRefusal`, l'appel à `measuredText`, `bracketedListRefusal`, `shownNumber`,
  `equationText`, `equationCitesXOrY`.
- **Q-C7-1 (a)** : `runCommand` appelle `measuredArgument` sur l'argument tapé, AVANT le refus d'un
  point cité (P9) — sauf commandes de données (`SIMULATIONS`) et de séries (`.stats`,
  `.ajustement`, C8). L'écho reste la commande tapée.
- **`pnpm math`** : inchangé (Q-C7-3).

### Écarts à la phase 0, à dire à David

- La phrase du refus d'un angle approché dans une commande n'était pas écrite à la phase 0 : « Cet
  angle n’a qu’une valeur approchée : une commande demande une valeur exacte. »
- Les étapes d'une commande écrivent la valeur entre parenthèses : `.résoudre AC x = 10` →
  « (5)x = 10 », « On divise les deux membres par (5) » ; `.limite AC x en 1` → `lim x→1 (5)x = 5`.
  Sur une ligne de calcul les étapes sont retirées ; dans une commande elles sont gardées (la
  commande EST ses étapes).
- Un angle exact passe : `.simplifier angle(A, B, C)` → `90°`.
- Changent aussi, conformes à Q-C7-1 : `.factoriser AC x^2 - AC` → `5(x-1)(x+1)` (avant : `AC(…)`,
  A fois C), `.variations AC x^2`, `.intégrer AC x de 0 à 1` → `5/2`, `.simplifier AB + BC` → 7,
  `.évaluer f en x=AC` → `f(5) = 25`, `.domaine 1/(x - AC)` → `ℝ \ {5}`, `.simplifier (AB)` → 4 (la longueur ; sur une ligne,
  `(AB)` seule répond la droite).
- `.tabuler f de 0 à AC` : toujours la phrase d'usage (dit à la phase 0).

### Tests et mesures

- `atelier/__tests__/figure-dans-une-ligne.test.ts` (138 tests) : 98 lignes relevées sur le code
  d'avant (`origin/main`, 38d6d1ecaf ; texte et champ de maths), rejouées telles quelles ; Q-C7-1
  (17 tests, rouges avant le code) ; le module seul sur une mémoire sans `Atelier` ; garde : plus
  aucun des noms sortis dans `calcul.ts`.
- Suites `atelier`, `object-memory`, `math-terminal` : 8 952 tests verts ; `check:incremental`
  0 erreur ; cliquet tenu.
- Sonde « avant / après » (137 lignes) : seules les commandes de Q-C7-1 changent.
- À l'écran : `e2e/verifs/atelier-figure-ligne.spec.ts` (Chrome) — constructions, `I`, `AC`,
  `aire`, angle approché, `[AB]`, refus `A + 1` et `I = 5`, `.résoudre AC x = 10`,
  `.dériver AC x^2`, `.simplifier aire(A, B, C) + 1`, refus de l'angle approché, `.dériver A x`.

### Revue `code-reviewer` Opus (2026-12-03) : 0 bloquant, 1 important, 4 mineurs

Elle a comparé le code déplacé à l'original fonction par fonction, et rejoué 36 lignes de figure
(texte et champ de maths) sur l'ancien `calcul.ts` copié à côté : réponse et mémoire identiques.

- Corrigé avec son test : une commande d'ÉCRITURE (`.latex`, `.texte`…) ne lit pas de mesure,
  elle montre l'expression telle quelle, comme avant (`.latex AC + 1` → `A C + 1`) — même règle
  que pour les degrés (`WRITING_COMMANDS`). Le choix qui ne change rien, Q-C7-1 n'en disait rien.
- Tests ajoutés : `.stats AC ; 3` ne lit pas la mesure, un angle exact dans une commande, un
  point en attente (`.simplifier AW` → « En attente de « W » »).
- Laissés, à dire à David : `.simplifier (AB)` → 4 ; les parenthèses de la valeur dans les échos
  (`d/dx((sqrt(5))x^2)`, « Taylor series of (5)sin(x) ») ; `.simplifier angle(A, B, C) + 1` →
  `90[°]+1`, alors que la ligne `90° + 1` est refusée (« On ne peut pas ajouter un angle et un
  nombre sans unité »).
- Suite serveur entière : 76 651 verts ; deux tests chronométrés de `scripts/__tests__` tombés
  en machine chargée, verts seuls.

### Vus, non touchés, à dire à David (antérieurs)

- Champ de maths : `A\left(1;2\right)` (la notation des manuels) répond « Il manque \right pour
  fermer la parenthèse », rendu comme un RÉSULTAT ; en texte, `A(1 ; 2)` dit bien comment définir
  un point.
- `.simplifier sqrt(AE^2)` répond `(sqrt(5))`, parenthèses gardées — comme
  `.simplifier sqrt((sqrt(5))^2)` sans figure.
- `.simplifier [AB]` → « « [ » inattendu ici » rendu comme un résultat ; `.simplifier AC cm` → `5cm`
  lu c fois m (comme `.simplifier 5 cm`).
- `x : 2 = 4` répond `false` en anglais dans le texte (LaTeX « faux ») — déjà dit (comparaisons).
- `.résoudre AZ x = 1` (Z absent) : « Le résultat dépend de A et Z », alors que la ligne `AZ` dit
  « On ne calcule pas encore avec des points. »

## PR C7b bis — retouches de la mesure dans une commande (2026-12-03)

Worktree `ubumaths-wt-registre-reference-c7b-retouches`, branche
`fix/registre-reference-c7b-retouches`. Demandé par David après le merge de C7b (« des défauts à
corriger ? » — « je te suis » sur : une petite PR pour les suites de C7b, `A(1 ; 2)` du champ de
maths au registre des écarts).

- **Parenthèses** : dans l'argument d'une commande, la valeur d'une mesure s'écrit nue quand c'est
  un nombre simple que rien ne colle (`measuredText`, option `bare` ; `measures.ts`) :
  `.résoudre AC x = 10` → « 5x = 10 », « On divise les deux membres par 5 ». Gardées : `2AC`,
  `2 AC`, `x AC` (un chiffre ou une lettre devant), `AE` (`(sqrt(5))`), le champ de maths, et
  toute ligne de calcul (inchangée : ses étapes sont retirées).
- **`(AB)` seule dans une commande** : refusée, « On ne calcule pas avec une courbe. »
  (`measuredArgument`). Prise dans un calcul (`.simplifier (AB) + 1` → 5), la paire reste la
  longueur — comme la ligne `(AB) + 1`, qui répond déjà 5.
- **Pas corrigé ici, inscrit** : `.simplifier angle(A, B, C) + 1` → `90[°]+1` ne vient pas de
  C7b — `.simplifier 90° + 1` répond pareil sans figure ; c'est toute commande qui ne refuse pas
  « un angle et un nombre sans unité » (écart **V184**). `A(1 ; 2)` du champ de maths : **V183**.
- Tests : `figure-dans-une-ligne.test.ts` (152, dont 5 rouges avant le code) ; suites `atelier`
  et `object-memory` vertes (8 895) ; à l'écran : `atelier-figure-ligne.spec.ts` complété.
- Revue `code-reviewer` (2026-12-03) : 0 bloquant, 0 important ; 45 commandes comparées entre la
  valeur nue et `(5)` écrit à la main — mêmes réponses, seul le texte des étapes change. Mieux,
  sans demande : `.résoudre x^AC = 32` → `S = {2}` (avec `x^(5)` le moteur ne sait pas résoudre).
  Test ajouté pour l'exposant. Vu, non touché : `.simplifier AC(x+1)` et `AC_1` ne lisent pas la
  mesure (la paire suivie de « ( » ou « _ » n'en est pas une, `PAIR`).

## PR C8 — phase 0 : statistiques, lois, `.tabuler` (2026-12-03, VALIDÉE par David : « je suis tes recos », les six (a))

Worktree `ubumaths-wt-registre-reference-c8`, branche `feat/registre-reference-c8`. Rien n'est codé.

### Sonde (jetable, non commitée) : 265 lignes, quatre décors, quatre lectures

`runInput` (Atelier), `executeTyped` avec le contexte de l'Atelier (le registre seul),
`executeTyped` sans contexte, `runLine` (`pnpm math`). Décors : « nombres » (`L`, `M`, `a = 2`,
`p = 0,3`, `f(x) = x^2`, `u(n) = 2n+1`, récurrence `v`, `A`, `C`, `g(x) = a x + 1`, `b` en
attente), « loi » (valeurs et probabilités d'un dé, d'une pièce truquée), « mots » (deux listes
de mots, une de nombres), « aire » (`AREA_PROBLEM_SETUP`).

**Pareil partout, rien à faire** : `.stats 1 ; 2 ; 3`, `.stats 1 ; 2 ; 3 : 2 ; 1 ; 4`,
`.stats 1,5 ; 2`, `.stats 5`, `.stats`, `.ajustement 1 ; 2 ; 3 : 2 ; 4 ; 7` (et `en x = 10`,
`; z = ln(y)`), `5!`, `25!`, `a!` → 2, `binom(10 ; 3)` → 120.

**Refusé partout, Atelier compris** (« certaines valeurs ne sont pas des nombres valides ») :
`.stats a ; 3 ; 4`, `.stats L ; a`, `.stats AC ; 3`, `.stats L : a`, `.stats 2a ; 3`,
`.stats f(2) ; 3`, `.stats u(1) ; u(2)`, `.stats 1/2 ; 3`, `.stats sqrt(2) ; 3`, `.stats π ; 3`,
`.stats 10^3 ; 2` ; `.ajustement L : M en x = a` → « « a » n'est pas un nombre »,
`.ajustement a ; 2 ; 3 : 2 ; 4 ; 7` — Q-C8-1.

**L'Atelier sait, le registre ne sait pas** (« Commande inconnue : .binomial ») :

- les cinq lois : `.binomiale X 10 0,3` → « X suit B(10 ; 0,3) » **et un dessin** ; tout le
  reste (`E(X) = 3`, `V(X) = 2,1`, `σ(X) ≈ 1,45`, `P(X ⩽ 4) ≈ 0,850`, l'intervalle, le seuil
  « plus petit k tel que P(X ⩽ k) ⩾ 0,95 : k = 5 ») n'est écrit QUE dans le dessin (ses
  `indicators`) — Q-C8-2 ; refus : `.binomiale X n p` (n, p des valeurs) → « n est un entier de
  1 à 1 000 », `X 10 a`, `x 10 0,3` → « La variable s'écrit en majuscule », `P(Y ⩽ 4)` → « parle
  de Y, la variable est X », `.binomiale X 100000 0,3` ;
- la loi retenue : après `.binomiale X 10 0,3`, `P(X ⩽ 3)` tapé seul → `P(X ⩽ 3) ≈ 0,650` ;
  sans loi → « X n'a pas de loi : définis-la avec une commande de loi… » ; le registre lit
  « Nombre « 3 » écrit après un facteur » — Q-C8-3 ;
- `.tabuler f`, `.tabuler f de -2 à 3 pas 0,5`, `pas 1/3` → « Tableau de f écrit dans la
  grille, colonnes C et D (11 lignes). » (la grille reçoit des formules `=f(A1)`) ; refus :
  `.tabuler f de -2 à 3` (sans pas), `f de 0 à a`, `f de 0 à π`, `.tabuler x^2 de 0 à 3` → « On
  tabule une fonction nommée… », **`.tabuler u` → « On tabule une fonction : « u » n'en est pas
  une »**, `.tabuler h`, `pas 0`, plus de 200 lignes — Q-C8-4 ;
- `.relever`, `.simuler`, `.fréquence`, `.échantillons`, `.croiser`, `.filtrer`, `.comparer` :
  listes créées, dessins, comptages ; aucune divergence à mesurer (le registre ne les a pas).

**Écarts d'écriture, l'Atelier fait foi (pas de question)** : le registre répond « X values are
constant » (Atelier : « les valeurs X sont toutes identiques »), « Commande incomplète » sans la
forme attendue, et sans « Erreur: » devant les refus d'effectifs.

**Vus, non touchés, à dire à David** : `C(10 ; 3)` → « Pour définir un point, écris C = (10 ; 3) » ; `3 parmi 10`, `C(10, 3)`, `nCr(10 ; 3)` non lus (seul `binom(10 ; 3)` l'est) ; `2,5!` →
`factorial(5/2)` ; `.stats 1 2 3` refusée mais `.stats 1, 2, 3` lue comme trois valeurs ;
`.stats 1 ; 2 : 1,5 ; 3` accepte un effectif décimal (« Effectif : 4,5 ») ; `.binomiale L 10
0,3` accepte le nom d'une liste comme variable ; `E(X)` répond `EX` ; `.simuler dé 100` refusée.

### Ce qui est construit

- **Statistiques** : le registre lit, dans une série (`.stats`, `.ajustement`, et après `en`),
  ce qui a une valeur d'après le contexte — Q-C8-1. `SERIES_COMMANDS` et l'habillage des refus
  quittent `calcul.ts` ; les phrases françaises de l'Atelier deviennent celles du registre.
- **Lois** : cinq commandes au registre (`binomial`, `geometric`, `uniform`, `exponential`,
  `gaussian`), calcul inchangé (`statistics/`, textes du bloc ```loi). La réponse porte le
  TEXTE (lignes du dessin) et, pour l'outil qui dessine, la scène. `binomial.ts` et
  `law-commands.ts` ne reçoivent plus l'`Atelier`. La loi retenue : Q-C8-3.
- **`.tabuler`** : le registre calcule le tableau (abscisses, images) et le répond en texte ;
  l'Atelier garde son geste (formules dans la grille, titres). `planTabulation` garde la
  grille ; la lecture de la commande et les refus passent au registre.
- **Commandes de données** (`.relever`, simulations, `.croiser`, `.filtrer`, `.comparer`) :
  elles créent des listes ou lisent des listes de mots — des gestes de la mémoire, pas du
  calcul. Elles reçoivent la mémoire (plus l'`Atelier`), sans changement de réponse, et restent
  hors du registre (« calc », décision 17 : le tirage reste à la calculatrice).

### Comportements

**Nominal**

- **C8-N1** toutes les lignes « pareil partout » et « l'Atelier sait » : mêmes réponses dans
  l'Atelier (texte, dessin, grille, listes créées), à la lettre.
- **C8-N2** `.stats a ; 3 ; 4` (a = 2) répond comme `.stats 2 ; 3 ; 4` ; `.stats L ; a`,
  `.stats AC ; 3` (AC = 5), `.ajustement L : M en x = a` de même (selon Q-C8-1).
- **C8-N3** registre, `.binomiale X 10 0,3 P(X ⩽ 4)` : « X suit B(10 ; 0,3) », puis une ligne
  par indicateur (`E(X) = 3`, `V(X) = 2,1`, `σ(X) ≈ 1,45`, `P(X ⩽ 4) ≈ 0,850`). Pareil pour les
  quatre autres lois, l'intervalle et le seuil.
- **C8-N4** registre, `.tabuler f de 0 à 2 pas 0,5` (f(x) = x²) : cinq lignes `x`, `f(x)`
  (0 → 0 ; 0,5 → 0,25 ; … ; 2 → 4), valeurs écrites comme `f(0,5)` tapé seul.

**Limites**

- **C8-L1** `.tabuler f` sans bornes : celles de l'Atelier (de −5 à 5, pas 1, ou l'ensemble de
  la fonction) ; fin non atteinte par le pas : la note de l'Atelier.
- **C8-L2** une valeur interdite dans le tableau (`1/x` en 0) : la ligne dit « pas de valeur »,
  le tableau continue.
- **C8-L3** B(1000 ; 0,3) répond ; au-delà de 1 000, le refus de l'Atelier.

**Erreurs**

- **C8-E1** une lettre sans valeur dans une série (`.stats z ; 3`, `b` en attente) : « « z »
  n'a pas de valeur. » ; une liste de mots : le refus d'aujourd'hui.
- **C8-E2** tous les refus des lois et de `.tabuler` relevés par la sonde : mêmes phrases, dans
  l'Atelier comme au registre.
- **C8-E3** sans contexte (corpus, `/dev/saisie-naturelle`) : `.binomiale X 10 0,3` répond ;
  `.tabuler f` → « « f » n'existe pas… ».

### Questions

- **Q-C8-1 — qu'est-ce qui compte comme un nombre dans une série ?** (a) tout ce qui a une
  valeur : `a`, `AC`, mais aussi `1/2`, `sqrt(2)`, `2a`, `f(2)`, `u(3)`, et `n`, `p` dans
  `.binomiale X n p` ; (b) seulement un nom seul (`a`, `AC`), le reste refusé comme aujourd'hui.
  Reco : (a).
- **Q-C8-2 — la réponse d'une loi en texte.** Dans l'Atelier, rien ne change (une ligne et le
  dessin). Pour `pnpm math` et la calculatrice : (a) les mêmes lignes que le dessin, en texte
  (C8-N3) ; (b) seulement les probabilités demandées, sans E, V, σ (« calc », décision 19 : pas
  d'espérance automatique). Reco : (a), la calculatrice choisit ce qu'elle montre.
- **Q-C8-3 — la loi retenue.** `.binomiale X 10 0,3` puis `P(X ⩽ 3)` tapé seul : (a) marche
  aussi dans `pnpm math` et la calculatrice — la loi est gardée à côté des objets (ni carte, ni
  ligne dans `.objets`, remplacée par une nouvelle loi de X) et passe dans le contexte de
  calcul ; (b) Atelier seul, ailleurs on réécrit la commande entière. Reco : (a).
- **Q-C8-4 — tabuler une suite.** `.tabuler u de 0 à 5` est refusé dans l'Atelier ; la
  calculatrice en a besoin (tableau des termes). (a) le registre le fait (`pnpm math`,
  calculatrice), l'Atelier continue de refuser ; (b) l'Atelier aussi, en texte sous la ligne
  (pas dans la grille) ; (c) plus tard, avec la PR « Suites » de la calculatrice. Reco : (a).
- **Q-C8-5 — découpage.** (a) trois PR : **C8a** statistiques, **C8b** lois, **C8c** `.tabuler`
  et les commandes de données ; (b) une seule. Reco : (a).

- **Q-C8-6 — une réponse rangée, demandée par « calc » (message du 2026-12-03).** La
  calculatrice copie une valeur dans le champ réponse d'une question (sa décision 7) : il lui
  faut chaque grandeur à part (`P(X ⩽ 4)` : valeur exacte s'il y en a une, valeur approchée),
  et les lignes d'un tableau en données, pas un texte à redécouper. (a) le registre rend, À
  CÔTÉ du texte inchangé, les grandeurs rangées pour `.stats`, `.ajustement`, les lois et
  `.tabuler` ; (b) texte seul dans C8, le rangement dans une PR à part quand la calculatrice
  y arrive (K11). Reco : (a), tant que le calcul est ouvert.

**Tests (rouges d'abord)** : la table de la sonde rejouée sur l'Atelier (identique) et sur le
registre avec contexte ; `binomiale.test.ts`, `tabuler.test.ts`, `simulation-golden.test.ts`,
tests navigateur de l'Atelier ; sonde « avant / après ». Revue : `code-reviewer` en Opus
(mathAST). Pas de migration. Session « calc » prévenue de la forme des réponses (message du
2026-12-03) ; l'écriture de `.résoudre` ne change pas.

## PR C8a — statistiques : une série lit ce qui a une valeur (2026-12-03)

Branche `feat/registre-reference-c8`. Phase 0 : C8-N2, C8-E1, Q-C8-1 (a), Q-C8-6 (a).

- **Le registre** (`mathAST/cli/core/series-values.ts`, `seriesWithValues`) : dans `.stats`,
  `.linreg` et après `en`, chaque élément qui n'est pas un nombre écrit est calculé comme la
  ligne qu'il ferait tapé seul, à pleine précision (`seriesItemValue` du moteur), puis remplacé
  par son écriture décimale ; `.linreg` garde une fraction exacte. Avec ou sans contexte.
  L'ancienne écriture à virgules (`.stats 12,15,9`) ne lit que des nombres.
- **Refus** : une lettre seule sans valeur → « « z » n’a pas de valeur. » ; un mot, un calcul
  sans valeur, une liste de mots, une grandeur avec unité, un nombre au-delà de 10²¹ → le refus
  d'avant.
- **L'Atelier** (`calcul.ts`) : `measuredArgument` vaut aussi pour une série (`.stats AC ; 3`) ;
  une récurrence n'y est plus refusée (`.stats v(1) ; 3`, un terme est une valeur).
- **Réponse rangée** (`quantities`, `AnswerQuantity` dans `cli/web/types.ts`) : `.stats` rend
  `count`, `mean`, `median`, `q1`, `q3`, `iqr`, `d1`, `d9`, `min`, `max`, `range`, `variance`,
  `deviation` ; `.linreg` rend `slope`, `intercept`, `meanX`, `meanY`, `correlation`. Chacune :
  `id`, `label`, `value` (flottant), `text` (écrit comme `output`), `exact`, `fraction` quand le
  calcul est exact. `output` n'a pas changé.
- **Phrase** : le registre dit « les valeurs X sont toutes identiques » (plus « X values are
  constant »).
- **Tests** : `atelier/__tests__/series-avec-valeurs.test.ts` (44, rouges avant le code : 33 sur 42) ; deux attendus changés (`figure-dans-une-ligne` : une série lit une mesure ;
  `listes-dans-le-contexte` : sans contexte, `.stats L` → « « L » n’a pas de valeur. »).
- **Revue** (`code-reviewer`, Opus) : deux importants corrigés avec leur test — une commande
  glissée dans une série (`.stats .decimal ; 1`, `.stats .unset a ; 1`) changeait le mode ou
  vidait le sac ; une valeur très petite, très grande ou avec unité était dite « sans valeur ».
  Mineur corrigé : `−b` (moins typographique).
- **Rendu à l'écran** : aucun écran ne change ; la réponse passe par le même chemin que
  `.stats 2 ; 3 ; 4`, et les tests comparent les deux réponses de l'Atelier à la lettre.

### Écarts à la phase 0

- « `SERIES_COMMANDS` et l'habillage des refus quittent `calcul.ts` » : NON fait. La table sert
  encore à la lecture de la saisie (`12,15,9` → proposer « ; ») ; les phrases françaises étaient
  déjà dans `output` du registre, seul `error.message` de « X constantes » était en anglais.
- Les prévisions de `.linreg` (`en x = 10`) ne sont pas dans `quantities`.

### Vus, non touchés, à dire à David

- `.stats v` (v récurrence) et `.stats f ; 3` (f fonction) répondent « « v » n’a pas de
  valeur. » : juste, moins précis que l'ancien refus propre aux récurrences.
- `.stats A ; 3` (A un point) : « On ne calcule pas encore avec des points. » dans l'Atelier,
  « « A » n’a pas de valeur. » au registre seul (il ne connaît pas la figure).
- `quantities` de `.linreg` avec un changement de variable : les `id` ne disent pas que la
  droite est en z ou en t — à voir avec « calc » quand K11 y arrive.
- `value` est un flottant (`0,1 ; 0,2` : moyenne `0.15000000000000002`, `text` « 0,15 ») :
  l'outil recopie `text` ou `fraction`, écrit dans le type.

## PR C8b — les lois au registre (2026-12-03)

Branche `feat/registre-reference-c8b`. Phase 0 : C8-N1, C8-N3, C8-L3, C8-E2, C8-E3, Q-C8-1 (a),
Q-C8-2 (a), Q-C8-3 (a), Q-C8-6 (a).

- **Le registre** (`mathAST/cli/core/law-commands.ts`, venu de `atelier/law-commands.ts` et
  `atelier/binomial.ts`, qui n'existent plus) : `lawCommand` sert `.binomial`, `.geometric`,
  `.uniform`, `.exponential`, `.gaussian`. Calcul inchangé : le bloc ```loi et sa scène. Le
  moteur (`executeLawLine`) répond la phrase puis les lignes du dessin en texte (`output`), la
  scène (`chart`), la ligne de tête à retenir (`law`), les grandeurs rangées (`quantities`).
  `law-lines.ts` (léger) reconnaît une ligne de loi et porte `typedLawRefusal`.
- **La porte** : une ligne de loi (commande, ou `P(X ⩽ 3)` seul) est déjà dans la langue de
  saisie du bloc ; `readTyped` ne la traduit pas, le moteur ne lui cherche ni hypothèse ni degrés.
- **La loi retenue** : `ObjectMemory` la garde (`rememberLaw`, `lawOf`, `laws`, `setLaws`), à
  côté des objets ; le contexte la rend (`lawOf`, lue au moment de la ligne). L'`Atelier`
  délègue (mêmes règles : gardée par une annulation, oubliée par `restore()`), `pnpm math` la
  retient après chaque commande de loi. Le registre ne retient rien.
- **Un paramètre valué** (Q-C8-1) : tout paramètre qui n'est pas un nombre écrit est calculé
  comme un élément de série (`m`, `2a`, `1/a`, `f(3)+1`, `u(2)`, un terme de récurrence, les
  bornes de `.uniforme X [0 ; m]`) ; sans valeur il reste tel quel, et le bloc dit son refus
  d'avant.
- **L'Atelier** (`calcul.ts`) : `lawLine` appelle le registre, montre la phrase et la scène,
  retient la ligne de tête ; `P(X ⩽ 3)` seul repasse par le registre. Mêmes réponses qu'avant à
  la lettre (sonde de 76 lignes, avant / après : seules changent les lignes à paramètre valué).
- **Les séries** (demandé le 2026-12-03) : `.stats f ; 3` → « f est une fonction : écris une
  image, comme f(2) » ; `.stats v`, `.stats u ; 3` → « v est une suite : écris un terme, comme
  v(5) ».
- **Tests** : `atelier/__tests__/lois-au-registre.test.ts` (80). Rouge avant le code, par la
  sonde : le registre et `pnpm math` répondaient « Commande inconnue : .binomial » (27 lignes)
  et « Nombre « 3 » écrit après un facteur » pour `P(X ⩽ 3)` (10 lignes).

- **Revue `code-reviewer` (Opus), quatre défauts corrigés** (tests rouges sans la correction,
  12 sur 91) : un paramètre seulement approché (`1/sqrt(2)`, `ln(2)/5`, π, `sqrt(2)`) s'écrivait
  comme exact (`E(X) = 7,07106781187`) et `.normale Y 0 sqrt(2)` disait « σ² est un nombre
  strictement positif » → refusé : « « ln(2)/5 » n’est ni un décimal ni une fraction : écris une
  valeur approchée, par exemple 0,1386 » ; la virgule d'un paramètre calculé n'était pas lue
  (`1-0,7`, `2,5a`, `0,1*3`) ; une mesure (`.binomiale X AC 0,5`) ne comptait pas dans l'Atelier ;
  `.binomiale X 10 1 - p` dit « Écris chaque paramètre sans espace, par exemple 1-p ».
- **Vu à l'écran** (Playwright sur le serveur de dev, Chrome de l'extension instable) :
  `a = 0,3` puis `.binomiale X 10 a P(X <= 4)` → `X suit B(10 ; 0,3)`, `P(X ⩽ 4) ≈ 0,850` ;
  `.normale Y 0 1 P(Y < 1,96)` → courbe hachurée, `≈ 0,975` ; 0 erreur de console.

### Écarts à la phase 0

- **Un paramètre seulement approché est refusé** (revue) : Q-C8-1 compte `sqrt(2)` dans une
  série, mais une loi écrirait ses valeurs comme exactes. Refus avec la valeur approchée à
  taper ; `.normale Y 0 sqrt(2)` (σ² = 2) est refusée aussi.
- **`.binomiale X n p` reste refusée** : `n` est une lettre réservée (« « n » est réservé »),
  elle n'a jamais de valeur. `.binomiale X m p` répond. L'exemple de Q-C8-1 ne pouvait pas marcher.
- **`value` d'une grandeur de loi est la valeur MONTRÉE** (arrondie quand `exact` est faux :
  `P(X ⩽ 4)` → `0.85`) : le bloc ```loi ne rend que ses lignes écrites. La valeur exacte est
  dans `fraction` quand le dessin l'écrit (`E(X) = 10/3 ≈ 3,33`). Une valeur sans arrondi
  demanderait de toucher la scène du bloc — à voir avec « calc » (K11).
- Sans contexte, `P(X ⩽ 3)` répond « X n’a pas de loi… » (avant : « Nombre « 3 » écrit après
  un facteur »), et `X suit B(10 ; 0,5)` la commande à taper : les phrases de l'Atelier.

### Vus, non touchés, à dire à David

- La calculatrice ne retient pas encore la loi (`calculs.ts` ne lit pas `result.law`) : une
  ligne, à la session « calc ».
- Le moteur du registre charge maintenant le bloc ```loi et sa scène (gros modules) : la page
  de la calculatrice les embarque.
- `E(X)` tapé seul répond toujours `EX` (V187), `.binomiale L 10 0,3` accepte un nom de liste.
- `.binomiale X 10 0,3 P(X ⩽ 3) ; P(X ⩽ 4)` marche, mais `P(X ⩽ 3) ; P(X ⩽ 4)` tapé seul
  répond « Nombre « 3 » écrit après un facteur » (antérieur).

## Sonde « une réponse par question » : vue Graphe et grille contre le registre (2026-12-03)

Sonde sans code (tests jetables supprimés), worktree `ubumaths-wt-registre-reference-sonde`.
Grapheur : `atelier.create` → `parseFunction` → `analyzeAllFunctions`, `findAllIntersections`,
`tangentAt`, `integralUnder`, fenêtre [−10 ; 10] en x et en y. Registre : `runInput`, et
`executeTyped` pour V189. Grille : `computeGrid`.

### Vue Graphe — ce qu'elle calcule

- **Zéros, extremums** : `critical-points.ts` (`solve` de f = 0, f′ = 0, puis balayage
  numérique, fusion) ; exact quand `solve` le marque, approché sinon. Registre : `.résoudre`,
  `.variations`.
- **Intersections, antécédents de k** : `findAllIntersections` sur f − g, **approché seul**.
  Registre : `.résoudre f(x) = g(x)`.
- **Tangente** : `tangentAt`, pente en flottant seul. Registre : `f'(a)` (exact).
- **Intégrale** : `integrateDefinite`, la même que `.intégrer` ; l'exacte est calculée mais
  aucun composant ne lit `area.exact` (carte : approché sur 4 chiffres).
- **Asymptotes** : verticales approchées seules (π/2 → 1,570796) ; horizontales et obliques
  exactes pour une fraction rationnelle, numérique maison sinon (le numérique gagne en cas de
  désaccord avec `evaluateLimit`). Registre : `.limite`, `.domaine` ; **pas de commande pour une
  asymptote oblique**.
- **Longueur d'arc, courbure, cercle osculateur** : numérique (`geometry-core`), aucune commande.
- **Lecture d'image** : flottant, « = » ou « ≈ » au centième. Registre : `f(a)`.
- Appelants : `SpecialPoints`, `AsymptoteLines`, `IntersectionPoints`, `CurveHover`,
  `GraphSVG`, `CurveSettings`, `ReadingSliders`, `ImageReadings` ; `critical-points.ts` sert aussi
  le DSL de géométrie (`geometry-core/dsl/builtins.ts`).
- **La fenêtre change la réponse** : points hors de la fenêtre EN Y écartés (intersection de
  x² − 4x + 1 et 2x + 1 : seulement (0 ; 1) en y ∈ [−10 ; 10], (6 ; 13) manque).

### Vue Graphe — divergences avec le registre

- **Registre faux** : V189 (porte `executeTyped` sans réponse ; `runInput` répond par les étapes
  `S = {2 − √6 ; 2 + √6}` avec un texte vide) ; V190, et **aussi `x^4 − 2x^2 = 0`** →
  `S = {−1767766953/1250000000 ; 0 ; …}` (cas de lycée ; `x^2 − 2 = 0` répond bien ±√2) et
  `x^3 − 3x + 1 = x`.
- **Grapheur faux** : |x − 2| → aucun minimum, « asymptote oblique » y = x − 2 qui est la
  courbe elle-même ; même défaut sur un morceau affine d'une fonction par morceaux.
- **Registre en refus** : `.variations |x-2|` (« Je n'ai pas su lire »), `.variations` d'une
  fonction par morceaux, `.variations sin(x) sur [-10;10]` (avec `dans` : répond).
- **Écriture seule** : zéros de sin et tan dépliés en flottants (sauf 0 et π) au grapheur,
  exacts au registre ; pente e en flottant ; intégrale exacte non montrée.
- **Accords** (valeurs et exactes) : x² − 4x + 1, x ln x, eˣ − 3, 1/x, (2x+1)/(x−1),
  (x²+1)/x, √x, ln(x)/x, x e^(−x), extremums de x³ − 3x + 1 et x⁴ − 2x², antécédents de 3,
  intégrales (−2/3, e − 4, 1 − cos 1, −1/4, même refus pour 1/x sur [−1 ; 1]).

### Grille — ce qu'elle calcule

Aucun calcul propre : tout passe par `evaluate` de mathAST après remplacement des cellules et
du contexte (f, a, suites). Code propre seulement pour `ARRONDI(x ; n)`, `RESTE`, les plages,
`SI`/`ET`/`OU`, `NB.SI`, `NBVAL`, `ALEA` (graine), `SOMME`, `ECARTYPE` (n − 1), les formats.

### Grille — divergences avec le registre

- **Grille fausse ou moins juste** : `sin(30°)` → `≈ 0,5` (0,4999999…, marqué exact), registre
  `1/2` ; idem `cos(60°)`, `tan(45°)`, `sin(45°)` ; `2^100`, `100!`, `10^20` approchés, registre
  entier exact ; `=5 km + 300 m` → « k n'est pas défini » (registre `5,3 km`).
- **Registre sans refus** : `ln(0)`, `ln(-1)`, `sqrt(-1)`, `arcsin(2)`, `tan(π/2)` répondus
  tels quels ; la grille refuse d'une phrase. `7 mod -3` → `7dmo-3` au registre.
- **Écriture seule** : décimal fini en décimal à la grille (`0,5`), fraction au registre
  (`1/2`) ; irrationnels `≈ 2,8284` / `2√2` ; `.stats` arrondi à 2 décimales, grille exacte.
- **Messages différents** : `1/0`, fonction inconnue, parenthèse manquante, mauvaise arité.
- **Propre à chacun** : grille seule — plages, `SI`, `NB.SI`, `ECARTYPE` n − 1, `SOMME`,
  `ARRONDI` à n décimales, `ALEA` ; registre seul — quartiles, déciles, variance, étendue.
- **Accords** : `1/3`, `0,1 + 0,2`, `ln(e^2)`, `f(2)`, `f(√2)`, `a + 1`, `u(3)`, `floor`, `round`,
  `mod`, statistiques sur entiers, `MOYENNE(L)` = `.stats L`.

Sorties brutes (non versées) : scratchpad de la session, `sonde-grapheur-brut.txt`,
`sonde-grille-brut.txt`.

### Phase 0 — compléter l'ADR 0049 (validée par David le 2026-12-03, « je valide » : (a) partout)

- **Q-P1 — La règle.** (a) « une seule RÉPONSE par question » : la même question reçoit la même
  réponse partout, calculée au registre ; chaque outil l'habille (le dessin marque les points, la
  grille écrit `0,5`) ; une question qu'un seul outil pose (longueur d'arc, `NB.SI`) reste à cet
  outil. (b) « une seule porte » : tout calcul passe par le registre, géométrie et tableur
  compris. Reco (a).
- **Q-P2 — La vue Graphe.** (a) zéros, extremums, antécédents, intersections, nombre dérivé,
  intégrale, asymptotes (oblique comprise) demandés au registre, réponse en points rangés
  (exacte et approchée) ; le grapheur garde le tracé et choisit lesquels montrer dans la fenêtre ;
  longueur d'arc et courbure restent au grapheur. (b) même chose, longueur et courbure comprises.
  Reco (a).
- **Q-P3 — La grille.** (a) la grille demande au registre la valeur d'une formule, une fois
  cellules et plages remplacées, et garde ses fonctions de tableur et son affichage (`sin(30°)` →
  `1/2`, montré `0,5`). (b) la grille reste un calculateur à part, on corrige seulement les
  degrés et les grands entiers. Reco (a).
- **Q-P4 — Le découpage.** (a) étape **C10** tout de suite, avant C8c (K8 attend C10) : C10a
  V189 + V190 (x⁴ − 2x² compris) ; C10b questions du dessin au registre, la vue Graphe passe par
  lui ; C10c la grille ; puis C8c, puis C9. (b) C8c d'abord (K12 et les tableaux de valeurs
  l'attendent), puis C10. Reco (a), l'ordre déjà recommandé avant la sonde.
- **Écarts à inscrire** (hors de ce chantier) : registre sans refus pour `ln(0)`, `sqrt(-1)`,
  `arcsin(2)`, `tan(π/2)` ; `7 mod -3` → `7dmo-3` ; `.variations |x-2|` refusé ; grapheur |x − 2|
  (minimum absent, fausse asymptote) ; grille `5 km + 300 m` ; x⁴ − 2x² ajouté à V190.

## PR C10a — phase 0 (2026-12-03, à valider)

Worktree `ubumaths-wt-registre-reference-c10a`, branche `feat/registre-reference-c10a`. Sonde
par `executeTyped` et `runInput` (tests jetables supprimés).

### Sonde

- **V189, cause** : les étapes du second degré (`extractQuadraticCoeffsForDisplay`,
  `solve.command.ts`) écrivent le coefficient c en TEXTE, `1+-3`, puis le relisent : la lecture
  échoue, l'exception remonte en « Écriture non reconnue ». Le calcul était juste. Tombent :
  `x^2-4x+1=3`, `x^2+1=3`, `x^2-4x+1=2x+1` (membre de droite non nul). Passent : `= -3`, `= 0`,
  `x^2=2x+1`. Avec `-q` (sans étapes) tout répond. L'Atelier répond par ses propres étapes.
- **V190, deux causes** :
  1. Le solveur marque bien les racines approchées (`exact: false`, 10 décimales), mais l'écriture
     de la réponse l'ignore : `−1,8793852416` devient la fraction `−36706743/19531250`, écrite
     comme exacte. Touche tout le degré 3 sans racine simple (`x^3-3x+1=0`, `x^3-3x^2+1=0`), le
     degré 4 général (`x^4-x-1=0`) et les inéquations (`x^3-3x+1>0`).
  2. Les équations bicarrées (`x^4 + b x^2 + c = 0`) et `a x^4 + b x^3 + c x^2 = 0` sont résolues
     en flottants : `x^4-2x^2=0`, `2x^4-4x^2=0`, `x^4-x^2-2=0`, `x^4-2x^2-3=0`, `x^4-3x^2+1=0`
     sortent en fractions géantes au lieu de `±√2`, `±√3`… Alors que `x^2(x^2-2)=0`,
     `x^5-2x^3=0`, `x^4-5x^2+4=0` répondent juste.
- **Justes, non touchés** : `x^3-x`, `x^3-6x^2+11x-6`, `x^3=2`, `x^4+1`, `x^3-3x+2`.
  `x^3+x-1=0` répond la formule de Cardano (exacte, illisible au lycée) : laissée.
  `x^5-x-1=0`, `e^x=x+2`, `cos(x)=x` : « Je ne sais pas encore résoudre » (le grapheur, lui,
  trouve une valeur approchée : C10b).

### Comportements

- **C10a-N1** : `.résoudre x^2-4x+1=3` → `S = {2 − √6 ; 2 + √6}`, avec ses étapes (c = −2).
  Même chose pour `x^2+1=3` (`±√2`), `x^2-4x+1=2x+1` (`{0 ; 6}`), et dans le registre avec un
  contexte : `f(x) = 3`, `f(x) = g(x)`.
- **C10a-N2** : bicarrée exacte. `x^4-2x^2=0` → `S = {−√2 ; 0 ; √2}` ; `x^4-x^2-2=0` →
  `{−√2 ; √2}` ; `x^4-3x^2+1=0` → quatre racines écrites avec des radicaux (`√((3+√5)/2)` ou
  une forme plus simple si le moteur la trouve), jamais une fraction géante.
- **C10a-N3** : une racine que le moteur ne trouve qu'approchée s'écrit avec « ≈ », jamais en
  fraction : `x^3-3x+1=0` → voir Q-C10a-1.
- **C10a-L1** : une inéquation dont les bornes sont approchées suit la même règle :
  `x^3-3x+1>0` → `S ≈ ]−1,8794 ; 0,3473[ ∪ ]1,5321 ; +∞[`.
- **C10a-L2** : l'Atelier montre déjà un bouton « Valeur approchée » ; quand la réponse est
  elle-même approchée, le bouton disparaît (il redirait la même chose).
- **C10a-E1** : rien de neuf en refus. Une équation que le moteur ne sait pas résoudre garde
  « Je ne sais pas encore résoudre cette équation » (la recherche approchée vient en C10b).
- **C10a-N4 (demande de « calc », 2026-12-03)** : à côté du texte, `.résoudre` rend ses
  solutions RANGÉES, dans l'ordre : pour chacune, la valeur exacte quand elle existe, la valeur
  approchée à pleine précision (nombre JavaScript, comme `quantities`) et un drapeau « exacte ».
  Respecte Q5 (le registre calcule au plus précis, l'outil arrondit) : la calculatrice écrit
  `x ≈ −1,879385` sans relire le texte. Les inéquations ne sont pas concernées dans C10a.
- **Contrat « calc »** : l'écriture `S ≈ {…}` est NOUVELLE dans `answer` de `.résoudre`.
  `parseStudentDomainPieces` (habillage du collège de la calculatrice) relit `answer` après
  « S = » : un test vérifiera ce qu'il fait de `S ≈`. La calculatrice s'appuiera sur le champ
  rangé de C10a-N4 plutôt que sur le texte. À prévenir avant le merge.

### Questions

- **Q-C10a-1 — Écrire des solutions approchées.** Exemple : `x^3-3x+1=0`.
  (a) `S ≈ {−1,8794 ; 0,3473 ; 1,5321}` : tout l'ensemble précédé de « ≈ », 4 décimales comme
  le bouton actuel ; une solution exacte au milieu reste écrite telle quelle
  (`x(x^3-3x+1)=0` → `S ≈ {−1,8794 ; 0 ; 0,3473 ; 1,5321}`).
  (b) chaque solution marquée à part : `S = {x₁ ≈ −1,8794 ; …}`.
  (c) refuser (« pas de valeur exacte : utilise le graphique »).
  Reco (a) : c'est ce qu'écrit un élève, et la calculatrice lit déjà « ≈ » ailleurs.
- **Q-C10a-2 — Où placer les demandes de « calc » pour K11a** (reçues pendant cette phase 0) :
  `.stats` dit si chaque grandeur est exacte, avec sa valeur pleine (`83/7`), et range valeur /
  effectif / fréquence / effectif cumulé. (a) une petite PR **C8a bis**, juste après C10a, avant
  C10b ; (b) dans C8c, après C10 ; (c) dans C10a. Reco (a) : petit, indépendant, et K11a attend ;
  C10a reste centrée sur `.résoudre`. V188 reste pour plus tard (K11b), comme demandé.

**Phase 0 de C10a validée le 2026-12-03 (« je te suis ») — NE PAS reposer** : Q-C10a-1 (a)
`S ≈ {…}` à 4 décimales, solutions rangées à pleine précision à côté (C10a-N4) ; Q-C10a-2 (a)
PR **C8a bis** (`.stats` : exactitude et valeur pleine par grandeur, tableau valeur / effectif /
fréquence / effectif cumulé) juste après C10a, avant C10b. V188 reste pour K11b.

### PR C10a — fait (2026-12-03)

- V189 : coefficients des étapes du second degré ajoutés entre parenthèses
  (`extractQuadraticCoeffsForDisplay`). V190 : bicarrées et `x²(ax² + bx + c)` exactes
  (`exactQuadraticRoots`, `squareRootsOf`, `quartic.ts`) ; racines `exact: false` écrites
  `S ≈ {…}` (`solve-latex.ts`), inéquations `S ≈ ]…[` d'après les zéros inexacts du tableau de
  signes, chemins `dans [a ; b]` compris (revue) ; bouton ≈ retiré quand la réponse est approchée ;
  solutions rangées `quantities` (`solution1`, `x₁`, pleine précision, `exact`, `fraction`).
- Vu à l'écran (Playwright, ordi-chrome, port 5178) : `x^3-3x+1=0`, `x^4-2x^2=0`, `x^2-4x+1=3`,
  `x^3-3x+1>0` justes ; Claude dans Chrome n'ouvrait pas le lien du tailnet.
- **Changé sans demande (en mieux)** : la réciproque de `x^5-5x^3` LISTE ses trois morceaux
  (bornes ±√3 exactes), au lieu de les compter ; test mis à jour.
- **Vus, non touchés, à dire à David** : valeur interdite seulement approchée écrite à 16 chiffres
  (`.résoudre 1/(x^3-3x+1)>0`, antérieur, même famille que V190 : écart proposé) ;
  `x^4-sqrt(2)x^2=0` → `√(√2)` au lieu de `⁴√2` (exotique, laissé) ; solutions rangées absentes
  avec `dans [a ; b]` et pour une inéquation.

## PR C8a bis — phase 0 (2026-12-03, À VALIDER par David)

Demande de « calc » pour K11a (validée, Q-C10a-2 (a)) : `.stats` dit, pour chaque grandeur, sa
valeur exacte quand elle existe ; il range le tableau valeur / effectif / fréquence / effectif
cumulé.

**Sonde** (`executeTyped`, test supprimé) :

- `.stats 12 ; 15 ; 9 ; 10 ; 13 ; 12 ; 12` → `Moyenne ≈ 11,86`, rangée `value: 11.857…`,
  `exact: false`, **pas de `fraction`** : rien ne dit que c'est 83/7.
- `.stats 1/3 ; 1` → `1/3` arrondi à 12 chiffres AVANT le calcul : moyenne rangée
  `0.6666666666665` (fausse au 13e chiffre), jamais 2/3.
- `.stats 1 ; 2 ; 3 : 4 ; 5 ; 1` → indicateurs justes ; ni fréquences ni effectifs cumulés
  rangés (`statistics/describe` les calcule déjà pour la vue Données : `frequencyRows`).
- `.stats sqrt(2) ; 1` → valeurs approchées, lues à 12 chiffres.

**Comportements proposés** :

- **C8a bis-N1** Toute grandeur de `.stats` dont la valeur est rationnelle porte `fraction` :
  moyenne de `12 ; 15 ; 9 ; 10 ; 13 ; 12 ; 12` → `fraction: '83/7'`, `value` = 83/7 en flottant ;
  `1 ; 2 ; 3 : 4 ; 5 ; 1` → moyenne `17/10`, variance `41/100`. Calcul en fractions exactes
  (même règle des quartiles que `statistics/describe`), seulement quand toutes les valeurs (ou
  tous les effectifs, pour ce qui ne dépend que d'eux) sont exactes.
- **C8a bis-N2** `1/3`, `a` (valeur 1/3) dans une série restent exacts : `.stats 1/3 ; 1` →
  moyenne `2/3`. Le texte reste `≈ 0,67`.
- **C8a bis-N3** Tableau rangé (`frequencyRows`), une ligne par valeur, triées, valeurs égales
  réunies, aussi pour une liste simple (effectif 1 chacune). Quatre grandeurs par ligne, de la
  même forme que `quantities` : valeur, effectif, fréquence (`value: 0.4`, `text: '40 %'`,
  `fraction: '2/5'`), effectif cumulé. `.stats 1 ; 2 ; 3 : 4 ; 5 ; 1` → 1 : 4, 40 %, 4 ;
  2 : 5, 50 %, 9 ; 3 : 1, 10 %, 10. Fréquence non décimale : `text: '33,33 %'`, `exact: false`,
  `fraction: '1/3'`.
- **C8a bis-L1** Une valeur seulement approchée (`sqrt(2)`) : pas de `fraction` pour ce qui
  dépend des valeurs (moyenne, médiane…) ; effectif, fréquences, effectifs cumulés gardent la
  leur.
- **C8a bis-L2** Écart type : `fraction` seulement si la variance est un carré (`.stats 1 ; 3`
  → `1`) ; sinon rien, et `value` à pleine précision.
- **C8a bis-E1** Refus inchangés (effectif négatif, total nul, nombres différents).
- Texte `output` de `.stats` inchangé (Atelier, `pnpm math`) : voir Q-C8a bis-1.

**Questions** :

- **Q-C8a bis-1 — Le tableau dans le texte ?** (a) Non : rangé seulement, pour la calculatrice ;
  le texte de l'Atelier et de `pnpm math` ne change pas (reco : la demande vient de « calc »,
  l'Atelier a déjà son tableau dans la vue Données). (b) Oui : lignes « 1 : 4 (40 %), cumulé 4 »
  sous les indicateurs.
- **Q-C8a bis-2 — Écart type de variance non carrée** (`.stats 1 ; 2 ; 3` : √(2/3)).
  (a) Pas de valeur exacte rangée (la calculatrice écrit `≈ 0,8164966`, décision Q-K11-1 (a))
  (reco). (b) Ranger aussi l'écriture `sqrt(6)/3`.

**Changé sans demande (à dire)** : `value` de `1/3 ; 1` passe de `0.6666666666665` à 2/3 exact
en flottant (C8a bis-N2).

**Phase 0 de C8a bis validée le 2026-12-03 (« je valide », après « tes recos ? ») — NE PAS
reposer** : Q-C8a bis-1 (a) tableau rangé seulement, texte inchangé ; Q-C8a bis-2 (a) pas
d'écriture exacte d'un écart type de variance non carrée.

### PR C8a bis — fait (2026-12-03)

- `statistics/exact-summary.ts` (`exactSummary`) : indicateurs et lignes du tableau en
  fractions, mêmes règles que `describe`, alignés sur son tri et son regroupement ; une valeur
  sans fraction n'en donne pas à ce qui en dépend (médiane de `√2 ; 1 : 1 ; 3` = 1, exacte).
  `Fraction.div` ajoutée.
- `.stats` lit les fractions (`seriesItemValue(item, true)`, `parseStatsNumbers` accepte
  `a/b`) ; `seriesWithValues` rend les rangs des valeurs approchées par côté (`approximate`).
- `quantities` de `.stats` portent `fraction` ; `frequencyRows` (`FrequencyRowQuantities`,
  quatre `AnswerQuantity` : value, count, frequency `40 %` / `2/5`, cumulativeCount), virgule
  posée par la porte (`writeTyped`).
- Tests : `atelier/__tests__/stats-valeurs-exactes.test.ts` (rouges avant, 11 sur 16),
  `statistics/__tests__/exact-summary.test.ts` (accord avec `describe` sur 8 séries tirées au
  sort) ; `series-avec-valeurs.test.ts` : `fraction` ajoutée aux deux grandeurs attendues.
- Doc : `docs/systeme/atelier.md` (§ valeurs d'une série).
- **Revue `code-reviewer` Opus** : aucun bloquant, trois corrigés (tests rouges vérifiés avant) :
  médiane choisie par `describe` à sa tolérance (effectifs `1 ; 0,99999999999999 ; 2`) → pas de
  fraction qui contredit le flottant (`keptFraction`) ; fractions géantes (100 valeurs `1/p`) →
  `value` NaN : fraction bornée à 40 caractères, flottant gardé ; `.stats 1/2, 3` (forme à
  virgules) redevenait accepté sans borne → refusé de nouveau. Mineur laissé :
  `1/3 ; 0.333333333333333333` (même flottant) n'a pas de fraction, prudent.

## PR C10b — phase 0 : les questions du dessin au registre (2026-12-04, VALIDÉE par David : « je te suis », les cinq (a))

Worktree `ubumaths-wt-registre-reference-c10b`, branche `feat/registre-reference-c10b`.

### Sonde (jetable, supprimée) : `executeTyped` avec le contexte d'un Atelier, 60 lignes

- **Le registre répond déjà juste et exact** : zéros et antécédents des polynômes (`2 ± √3`,
  `2 ± √6`), intersections (`0 ; 6`, `±√5 ; 0`), zéros de sin et tan `dans [−10 ; 10]` (kπ,
  π/6 + …), `f'(1)` (−2, e), intégrales (−2/3, e − 4, sin 1 − 1/2, refus du pôle de
  (2x+1)/(x−1)), extremums de `.variations` (x ln x, x e^(−x), ln x / x, sin x + x/5), domaine,
  limites. Temps : 1 à 40 ms par question.
- **Ce qui manque au registre** :
  - **Aucune méthode approchée** : `e^x − x − 2 = 0`, `cos x = x`, `x^5 − x + 1 = 0` → « Je ne
    sais pas encore résoudre cette équation », même avec `dans [−10 ; 10]`. Le grapheur les
    trouve par balayage (`critical-points.ts`, `findRoots`).
  - **Points rangés** : `quantities` seulement pour `.résoudre` à solutions finies sans `dans`
    (x seul) ; rien pour `.résoudre … dans`, `.variations`, `f'(a)`, `.intégrer`.
  - **Écriture** : ordonnée d'extremum non réduite (`1+∜(1/5)-sqrt[4](1/5)^5`), le grapheur la
    réduit (`simplifyExact`).
  - **Pas de commande** pour la tangente (`.tangente` inconnue) ni les asymptotes (`.asymptotes`
    inconnue ; `.limite` donne les horizontales, rien pour l'oblique).
  - `.variations |x−2|` refusé (dérivée) ; le grapheur n'y voit pas non plus le minimum (V195).
  - `.variations f dans [−3 ; 3]` compte les bornes comme extremums globaux ; avec `]−3 ; 3[`,
    non : la vue Graphe demandera avec l'intervalle ouvert de sa fenêtre.
- **Qui appelle l'analyse du grapheur** : `SpecialPoints`, `CurveHover`, `AsymptoteLines`
  (`analyzeAllFunctions`), `IntersectionPoints`, `CurveHover` (`findAllIntersections`),
  `GraphSVG`, `CurveSettings` (`tangentAt`, `integralUnder`) ; le DSL de géométrie
  (`zeros`, `extrema`, `inflections` → `critical-points.ts`). `/grapheur?f=` construit un
  Atelier éphémère : toute courbe tracée a une mémoire, donc un contexte de calcul.

### Comportements proposés

- **C10b-N1** Zéros, antécédents de k, intersections : la vue Graphe demande
  `.résoudre f(x) = 0 dans ]xMin ; xMax[` (`= k`, `= g(x)`) ; le registre répond `S = {…}`
  exact quand il sait, sinon `S ≈ {…}` par la méthode approchée descendue dans `mathAST`, et
  range des **points** (abscisse et ordonnée, chacune exacte et approchée, LaTeX compris).
- **C10b-N2** Extremums : `.variations f dans ]xMin ; xMax[`, points rangés min / max,
  ordonnée réduite ; repli approché quand la dérivée ne se calcule pas (|x − 2| → minimum 0 en 2).
- **C10b-N3** Tangente : `.tangente f en 1` → `y = −2x` (pente exacte, point rangé) ; intégrale :
  `.intégrer f de 0 à 1` range sa valeur (exacte et approchée) ; la carte montre l'exacte.
- **C10b-N4** Asymptotes : `.asymptotes f` → verticales, horizontales, obliques, courbes,
  exactes quand elles existent ; |x − 2| n'en a pas (V195).
- **C10b-L1** Le grapheur garde le tracé, la longueur d'arc, la courbure, et choisit ce qu'il
  montre dans la fenêtre (comme aujourd'hui, un point hors de la fenêtre en y n'est pas marqué).
- **C10b-L2** Infinité de solutions sans intervalle (`.résoudre sin(x) = 0`) : réponse inchangée
  (`kπ`) ; la vue Graphe pose toujours sa fenêtre.
- **C10b-E1** Le registre refuse → la vue Graphe ne marque rien pour cette question (une seule
  réponse) ; refus de l'intégrale sur un pôle : le même mot pour mot.
- Mesure : le temps de la vue Graphe pendant un panoramique et un curseur, avant / après.

### Questions

- **Q-C10b-1 — Comment la vue Graphe pose sa question.** (a) Elle tape la même ligne qu'un élève
  (`.résoudre f(x) = 0 dans ]−10 ; 10[`) par la porte du registre : un élève qui tape cette ligne
  voit la même réponse que le dessin. (b) Un appel à part du registre, sans texte. Reco (a).
- **Q-C10b-2 — Équation qu'on ne sait résoudre qu'en approché, sans intervalle**
  (`.résoudre e^x = x + 2`). (a) Refus qui dit quoi faire : « Je ne la résous qu'en approché :
  donne un intervalle, comme .résoudre e^x = x + 2 dans [−10 ; 10] » (une recherche sur une
  fenêtre choisie en douce oublierait les solutions hors d'elle). (b) Recherche sur [−10 ; 10]
  par défaut, en le disant. Reco (a).
- **Q-C10b-3 — Deux commandes neuves, `.tangente f en a` et `.asymptotes f`.** (a) Commandes
  du registre, qu'un élève peut taper aussi (Atelier, calculatrice, `pnpm math`). (b) Questions
  internes, sans commande. Reco (a).
- **Q-C10b-4 — Le DSL de géométrie** (`zeros(f)`, `extrema(f)`), qui pose la même question.
  (a) Il appelle la même méthode de `mathAST` que le registre (même réponse). (b) Laissé tel
  quel. Reco (a).
- **Q-C10b-5 — Découpage.** (a) QUATRE PR : **C10b-1** points rangés, méthode approchée, zéros /
  antécédents / intersections (K8 peut commencer) ; **C10b-2** extremums (DSL compris) ;
  **C10b-3** tangente et intégrale ; **C10b-4** asymptotes, puis retrait du code mort de
  `grapheur/analysis.ts`. (b) Une seule PR. Reco (a).

### Réponses de David (2026-12-04, « je te suis ») — NE PAS reposer

Q-C10b-1 (a) la vue Graphe tape la même ligne qu'un élève ; Q-C10b-2 (a) sans intervalle,
refus qui dit d'en donner un ; Q-C10b-3 (a) `.tangente` et `.asymptotes`, commandes du
registre ; Q-C10b-4 (a) le DSL de géométrie appelle la même méthode ; Q-C10b-5 (a) quatre PR,
C10b-1 (zéros, antécédents, intersections, points rangés, méthode approchée) d'abord.

### PR C10b-1 — fait (2026-12-04)

- **Registre** : `.résoudre … dans I` (I borné) complète TOUJOURS l'exact par le balayage de
  `critical-points` / `roots.ts` (candidat gardé seulement s'il annule l'expression,
  `annulsFunction`) ; un zéro ajouté par le balayage, ou l'exact en échec → `S ≈ {…}`, chaque
  point garde son exactitude (produit nul résolu facteur par facteur). Rien trouvé → refus
  `EQUATION_UNSOLVED` « Je n’ai trouvé aucune solution dans cet intervalle. » (jamais « Pas de
  solution » : le balayage ne le garantit pas). Sans intervalle, non résolue → « Je ne sais pas la
  résoudre exactement : donne un intervalle pour des valeurs approchées, comme .résoudre …
  dans [-10 ; 10]. » Lettre libre avec `dans` : le refus du paramètre.
- **Points rangés** : `points` (`AnswerPoint { id, x, y }`, `AnswerCoordinate { value, exact,
text, latex, node? }`), triés, ordonnée = membre de droite s'il est sans inconnue, sinon membre
  de gauche en la solution ; absents pour inéquation, famille sans intervalle, condition,
  paramètre, degrés. `writeTyped` les écrit à la française.
- **Vue Graphe** : zéros et intersections demandés au registre (`grapheur/registry-questions.ts`,
  ligne en langue interne, bornes élargies d'un pas, nombres sans exposant), caches plafonnés.
  Mesure : ≈ 143 ms pour 3 courbes × 20 fenêtres contre ≈ 106 ms sur `main` (× 1,3).
- **Revue `code-reviewer` Opus** : 2 bloquants (zéros perdus de sin(x²), sin(eˣ), cos(1/x) ;
  sauts de `floor` pris pour des solutions), 2 importants (`1e-7` relu e ; lettre libre avec
  `dans`), 2 mineurs (bords de fenêtre ; exacte rendue approchée) : tous corrigés, tests rouges
  d'abord.
- **Changé sans demande, à dire à David** : refus « aucune solution trouvée » au lieu de « Pas
  de solution » ; `S ≈` dès que le balayage ajoute un zéro ; `x^5+x+1=0 dans [0;2π]` répond ce
  refus au lieu de l'ancien.
- **Vus, non touchés, à dire à David** : `floor(x)=0 dans ]-2;2[` → « aucune solution trouvée »
  (l'ensemble est [0 ; 1[) ; racine double hors des échantillons (`e^x-x-1`) parfois manquée,
  limite déjà présente au grapheur ; pas de méthode approchée ni de points en degrés.
- Vérifié à l'écran (`pnpm voir /grapheur?f=…`, 0 erreur) : zéros et intersections de
  x² − 4x + 1, 2x + 1, e^x − x − 2 marqués ; sin(x²) au-delà du plafond de 12 marques (inchangé).

## PR C10b-2 — extremums : sonde et questions (2026-12-04, TRANCHÉES par David : « je te suis », les trois (a))

Worktree `ubumaths-wt-registre-reference-c10b-2`, branche `feat/registre-reference-c10b-2`.
Sonde jetable (supprimée) : `.variations f dans ]-10,1 ; 10,1[` sur 22 fonctions, contre les
extremums marqués par la vue Graphe.

- Le registre répond juste, exact et vite (1 à 40 ms) pour les polynômes, x ln x, x e^(−x),
  ln x / x, sin x, sin x + x/5, cos x e^(−x/5), x + sin 2x, (x²+1)/(x−1), √x (3 − x) : souvent
  MIEUX que le grapheur (exact sur toute la fenêtre, le grapheur ne l'est que sur une période).
- Ordonnées non réduites : `1+∜(1/5)-sqrt[4](1/5)^5`, `sin(-2π-arccos(-1/5))-…` (prévu, N2).
- `|x − 2|`, `floor(x)` : refus « Je ne sais pas encore dériver » ; le grapheur ne marque rien
  non plus (prévu : repli approché, N2).
- `cos(x²) + x dans ]-3 ; 3[` : « f'(x) = 0 n'a pas pu être résolue », rien.
- ⚠️ **`sin(x²)` : étude FAUSSE** — 3 points critiques sur ℝ (au lieu d'une infinité),
  « décroissante sur ]-∞ ; -√(2π)/2[ » ; sur ]-10 ; 10[ la vue Graphe marque 63 extremums, le
  registre 1. Sur [0 ; 3] : « sens indéterminé » (honnête).

### Réponses de David (2026-12-04, « je te suis ») — NE PAS reposer

- **Q-C10b2-1 (a)** Avec un intervalle, l'étude exacte est comparée à un balayage (comme
  `.résoudre` en C10b-1) : un extremum trouvé par le balayage et absent de l'étude → pas de
  tableau faux, réponse en extremums APPROCHÉS (« minimum local : f(-2,1708) ≈ -1 ; … »).
  Écart à inscrire sur `main` : `.variations sin(x^2)` sans intervalle, étude fausse (3 points
  critiques, « décroissante sur ]-∞ ; -√(2π)/2[ »).
- **Q-C10b2-2 (a)** Repli approché (dérivée non calculable, `|x − 2|`) : avec un intervalle,
  « Je ne sais pas étudier le signe de la dérivée ; extremums approchés : minimum local
  f(2) ≈ 0 » ; sans intervalle, refus qui dit d'en donner un (comme `.résoudre`).
- **Q-C10b2-3 (a)** Même repli quand f'(x) = 0 n'est pas résolue (`cos(x²) + x`).
- Rappel du plan : points rangés min / max (local / global) dans `points`, ordonnée réduite
  (`simplifyExact` / `exactValueToShow`), vue Graphe par `.variations f dans ]xMin ; xMax[`
  (comme `registry-questions.ts`), DSL `extrema(f)` par la même méthode de `mathAST`.

### PR C10b-2 — fait (2026-12-04)

- **Méthode commune** `mathAST/variations/extrema-on-interval.ts` : `extremaOnInterval` (étude
  contrôlée par un balayage de f, 2 000 échantillons, section dorée, contrôle de continuité :
  ni pôle ni saut), `crowdedExtrema` (garde de coût : > 40 extremums → pas d'étude exacte ;
  `1/cos(x)` sur ]-580 ; 600[ coûtait 6 s), `extremaBetween` (DSL `extrema(f)`), `studyExtrema`.
- **Registre** (`variations.command.ts`, `variations-points.ts`) : `points` avec `extremum`
  (local / global, min / max), avec ou sans `dans` ; réponse approchée `approached: true`,
  `answer` en LaTeX (« Extremums approchés : maximum local : f(-2,8025) ≈ 1 ; … », exacts gardés
  quand l'étude ou un point critique exact est au même endroit) ; repli « Je ne sais pas
  étudier le signe de la dérivée ; … » (|x − 2| : f(2) ≈ 0) et « Je ne sais pas résoudre
  f'(x) = 0 ; … » ; rien trouvé → refus ; sans intervalle, dérivée non calculable → refus qui
  demande un intervalle.
- **Atelier** : la réponse approchée s'affiche sans tableau (`calcul.ts`) ; V194 réglé avec un
  intervalle (plus « Je n'ai pas su lire »).
- **Vue Graphe** : extremums par `.variations <f> dans ]a ; b[` (`extremaPoints`) ;
  `findCriticalExtrema` et `simplifyExact` retirés d'`analysis.ts`. sin(x²) : 65 extremums sur
  ]-10 ; 10[ (l'ancien chemin en marquait 63) ; |x − 2| : minimum en 2 (moitié de V195).
- **Ordonnée réduite** (agent `mathast-expert`) : `normalize.ts` (`splitRationalBaseRoot`,
  `rationalizeNthRootOfFraction`, `reduceTrigOfInverseTrig`) et `exact-value.ts` :
  `1 + 4∜125/25`, `2√6/5`.
- **Écart à la réponse de David, à lui dire** : Q-C10b2-3 sans intervalle — la réponse d'avant
  (dérivée, limites) plus « Pour des extremums approchés, donne un intervalle, comme … », PAS un
  refus : `.variations x^x` (f'(x) = 0 non résolue) aurait perdu lim en 0⁺ = 1 (test revue-963).
- **Changé sans demande, à dire à David** : réponses du registre réduites partout (`∛2⁴` → `2∛2`,
  `∜(1/5)` → `∜125/5`, `x³ = cos 60°` → `S = {∛4/2}`, `sin(arccos(-1/5))` → `2√6/5`) ;
  au-delà de 40 extremums, réponse approchée « Trop d’extremums pour une étude exacte » ; refus
  de `.variations |x²-1|` sans intervalle reformulé (demande un intervalle) ; zéros de fin
  retirés des extremums approchés (`≈ 1`, pas `≈ 1,0000`).
- **Vus, non touchés, à dire à David** : le bouton « Variations » d'une carte passe encore par
  `variationsRendering` (tableau même quand la commande répondrait approché) ; `x^x` : f'(x) = 0
  non résolue (x = 1/e attendu) ; la fausse asymptote y = x − 2 de |x − 2| (C10b-4) ; le DSL
  lit sin en degrés (`extrema` de `courbe("y = sin(x^2)")` : 3 points, juste en degrés).
- Vérifié à l'écran (`pnpm voir --chrome --ordi`, 0 erreur) : |x − 2| minimum marqué en 2,
  x³ − 3x maximum et minimum, sin(x²) sans marque (plafond de 12, inchangé).

### PR C10b-2 — revue (2026-12-04)

Deux revues `code-reviewer` Opus (une relancée après un `/clear`, l'autre en double), mêmes
constats principaux. **Corrigé** (`extrema-on-interval.ts`, `variations.command.ts`) :

- Bornes FERMÉES absentes de la réponse approchée (`abs(x-2) dans [0 ; 5]` : maximums f(0), f(5)
  manquaient ; `sin(x²) dans [-3 ; 3]` : f(±3) = sin 9) → `boundExtremum`.
- Bruit relatif à la plus grande |f| de l'intervalle : balayage aveugle (`abs(x-1)*exp(x) dans
]-5 ; 40[`, `abs(x-2)+1/(x-0,3)` : « aucun extremum ») → bruit relatif aux deux valeurs.
- Pointe raide refusée par le contrôle de continuité (`abs(x)^0.2`) → saut qui diminue avec le pas.
- Abscisse / ordonnée en notation scientifique (`f(-7,4506 × 10⁻⁹) ≈ 1`) → ramenées à 0.
- **Repliement** : pas plus grand que les oscillations, liste partielle donnée pour complète
  (`sin(100x) dans ]0 ; 1000[` : 169 points au lieu de ~31 800) → balayage refait (pas ÷ 1,618
  puis ÷ 2,414 ; avec 2 et 4 la même fausse oscillation revenait) ; instable → refus « Trop
  d’extremums pour les lister dans cet intervalle : choisis un intervalle plus petit. », aucun
  point (nouveau, **changé sans demande, à dire à David**).
- Repli mort `?? 'max'` (vue Graphe), durées testées à 300 ms (retirée) et 500 ms (3 s).

**Vus, non touchés, à dire à David** :

- `abs(x-1) + 10¹²` : aucun extremum (pas sous la précision des flottants à cette taille).
- palier `|x+1| + |x-1|` : un seul minimum dit en −1 ; `x − floor(x)` : minimums aux sauts non
  dits (test renommé « refus honnête »).
- `x³ − 3x dans [-2 ; 3]` : f(−2) = −2 pas dit minimum global (étude, antérieur).
- `tan(x) dans ]-1000 ; 1000[` : 1,3 s (étude du domaine sur 636 pôles ; la vue Graphe en
  dézoom fort ; résultat en cache par ligne).
- Équivalence : `∛(1/2)` réduit en `∛4/2` mais `1/∛2`, `2^(-1/3)` non : `∛(1/2) ≡ 1/∛2` répond
  faux (pas comparé à `main`, sonde bloquée) — à vérifier, écart probable.
- `7^(47/12)` → `343·¹²√1977326743` (juste, illisible) ; le repli « dérivée non calculable » se
  reconnaît au texte du message `Cannot compute derivative` (un code serait plus sûr).

## PR C10b-3 — tangente et intégrale : sonde et questions (2026-12-04, TRANCHÉES par David : « je valide », les trois (a))

Worktree `ubumaths-wt-registre-reference-c10b-3`, branche `feat/registre-reference-c10b-3`.
Sonde jetable (supprimée) : `tangentAt` / `integralUnder` du grapheur contre `f'(a)`, `f(a)` et
`.integrate f a b` du registre, 12 tangentes et 12 intégrales.

- **Tangente** : le registre donne le nombre dérivé EXACT (`f'(2) = 4cos(4)` pour sin(x²)), le
  grapheur un flottant ; mêmes valeurs partout où les deux répondent. Aucun des deux pour
  |x − 2| en 3 ni la partie entière en 0,5 (dérivée non calculable) ; le registre dit alors
  « Dérivée g' sans définition : définis d'abord g » — FAUX, g est définie (écart à inscrire).
  √x en 0, 1/x en 0 : les deux refusent (« Division par zéro » côté registre).
- **Intégrale** : mêmes valeurs exactes (−2/3, e − 2, sin 1, 13/2, −1, 2) et même refus du
  pôle mot pour mot. ⚠️ **Deux réponses** pour e^(−x²) sur [0 ; 1], sin(x²) sur [0 ; 3],
  x^x sur [0,5 ; 2] : le dessin dit « aire ≈ 0,7468 » (approximation numérique de
  `integrateDefinite`), la commande refuse « Impossible d'intégrer cette expression » (elle
  n'autorise l'approché qu'avec `--numeric`). Partie entière sur [0 ; 2,5] : les deux refusent,
  le grapheur avec « singularité en x ≈ 1 » (l'aire vaut 2 ; écart à inscrire).
- Temps : 1 à 4 ms par question.

### Comportements proposés (retouches et N3, déjà tranchés)

- **R1** Le bouton « Variations » d'une carte répond comme `.variations` tapé : réponse
  approchée sans tableau quand le registre répond approché ; refus du registre → son refus,
  jamais un tableau (aujourd'hui le bouton dessine le tableau sans regarder la réponse).
- **R2** Le repli « dérivée non calculable » se reconnaît à une classe d'erreur à part
  (`DerivativeFailureError`), plus au texte `Cannot compute derivative`.
- **N3-1** `.tangente f en 1` (ou `.tangente x^2 - 4x + 1 en 1`) → `y = -2x`, réduite et exacte,
  avec le point de contact rangé ; refus du registre → pas de tangente sur le dessin.
- **N3-2** `.intégrer f de 0 à 1` range sa valeur (exacte et approchée).
- **N3-3** La vue Graphe et le panneau de la courbe demandent tangente et aire au registre ; le
  panneau montre l'exacte puis l'approchée quand elles diffèrent (« f′(1,2) = −sin(1,2) ≈ −0,932 »,
  « aire = e − 2 ≈ 0,718 ») et l'équation de la tangente. Le tracé (droite, surface hachurée),
  la longueur d'arc et le cercle osculateur restent au grapheur (C10b-L1).

### Questions

- **Q-C10b3-1 — Dérivée que le registre ne sait pas calculer** (|x − 2| en 3, partie entière
  en 0,5). (a) Repli approché, comme les extremums : pentes à gauche et à droite mesurées ;
  égales → « Tangente approchée : y ≈ x − 2 » ; différentes → « Pas de tangente en 2 : la
  courbe fait un angle (pente −1 à gauche, 1 à droite) ». (b) Refus « Je ne sais pas dériver
  cette fonction ». Reco (a).
- **Q-C10b3-2 — Tangente verticale** (√x en 0). (a) Dite : « Tangente verticale en 0 : x = 0 »,
  pas tracée (le tracé ne sait dessiner que y = …). (b) Dite et tracée. (c) Refus comme
  aujourd'hui. Reco (a).
- **Q-C10b3-3 — Intégrale sans primitive connue** (e^(−x²) de 0 à 1). (a) `.intégrer` répond
  « ≈ 0,7468 » par la même approximation que le dessin (une seule réponse). (b) Le dessin
  refuse aussi. Reco (a).

### Réponses de David (2026-12-04, « je valide ») — NE PAS reposer

Q-C10b3-1 (a) repli approché, pentes à gauche et à droite (angle → pas de tangente, dit) ;
Q-C10b3-2 (a) tangente verticale dite, pas tracée ; Q-C10b3-3 (a) `.intégrer` répond ≈ par la
même approximation que le dessin. Écarts inscrits sur `main` : **V204** (« Dérivée g' sans
définition » pour |x − 2|), **V205** (aire de la partie entière refusée).

### PR C10b-3 — fait (2026-12-04)

- **R1** Bouton « Variations » d'une carte = `.variations` tapé : réponse approchée du registre sans
  tableau, refus sans tableau, tableau seulement quand le registre a répondu (`computeAction`).
  Le bouton d'une fonction « sur [0 ; +∞[ » était en fait refusé par le registre (`dans [0 ; +∞[ ; x`
  illisible : crochets déséquilibrés dans `splitVariableArgument`), le tableau le cachait ; lecture
  corrigée (antérieur, **changé sans demande**).
- **R2** `DerivativeFailureError` (`variations/types.ts`) au lieu du texte `Cannot compute derivative`.
- **`.tangente`** (agent `mathast-expert`) : `mathAST/analysis/tangent.ts`, `tangent.command.ts` ;
  `y = -2 x` exacte, réduite en m x + p ; repli par pentes à gauche et à droite (Q-C10b3-1) ;
  tangente verticale `x = 0`, aussi pour un point de rebroussement (`x^(2/3)`, `sqrt(|x|)` en 0 :
  **changé sans demande**) ; champs `AnswerPoint.slope`, `verticalTangent`, `approached`. La carte de
  l'Atelier montre la réponse en LaTeX (`calcul.ts`).
- **`.intégrer`** : sans primitive, bornes numériques, sans paramètre → `≈ 0,7468` (Q-C10b3-3) ;
  champ `integral` ; `--numeric` sans effet. **Changé sans demande** : `1/((x-1)cos x) de 0 à 1`
  refuse par « diverge… en x = 1 » au lieu de « Impossible d'intégrer » ; V205 (partie entière)
  refuse maintenant par « diverge », comme le dessin.
- **Vue Graphe et panneau** : `tangentQuestion`, `tangentAt`, `integralUnder`, `integralRefusal`
  demandent au registre (`tangentLine`, `integralLine`, `askRegistryAnswer`) ; `integrateDefinite`
  et l'ancien calcul de pente retirés d'`analysis.ts`. Panneau : équation (approchée au-delà de 60
  caractères de LaTeX : cos x en 1,2), pente et aire exactes puis approchées, « tangente
  verticale : x = 0 », refus de l'angle.
- Vérifié à l'écran (`pnpm voir --chrome --ordi`, liens `/grapheur?a=…`, 0 erreur) : x² − 4x + 1,
  cos x, e^(−x²), |x − 2| en 3 et en 2, √x en 0.
- Tests : 28 + 8 (registre, Atelier), 3 (bouton), 9 (vue Graphe), 3 (`splitVariableArgument`),
  rouges d'abord ; lot large 17 899 verts ; `check:incremental` 0 ; cliquet tenu.
- **Vus, non touchés** : Simpson adaptatif d'`integrateDefinite` juste à ~10⁻⁴ (sin(x²) sur
  [0 ; 3] : 0,77362 au lieu de 0,77356, l'arrondi affiché reste juste) ; valeurs figées fausses de
  `pole-irrationnel.test.ts` (≈ 1,2037 pour ≈ 1,2054) ; fausse asymptote y = x − 2 de |x − 2|
  toujours là (C10b-4).

### PR C10b-3 — revue `code-reviewer` Opus (2026-12-04) : 1 bloquant, 3 importants, 3 mineurs — À CORRIGER

Constats (sonde jetable de ~75 lignes, supprimée), tous dans `mathAST/analysis/tangent.ts` /
`cli/commands/tangent.command.ts` ; tests rouges d'abord pour chacun :

1. **Bloquant** `tangentLine` (`tangent.ts:200-202`) : ordonnée à l'origine exacte négative et non
   numérique → double négation : `.tangente ln(x) en 2` → `y = x/2-(-(ln(2)-1))` (attendu
   `y = x/2 + ln(2) - 1`) ; aussi `ln(x) en 0.5`, `cos(x) en 3`, `sin(x) en 5`.
   `tidy(opposite(intercept))` ne distribue pas le moins. Visible dans l'Atelier et le panneau.
2. **Important** pente mesurée « infinie » qui l'emporte sur une dérivée exacte finie près d'un
   bord (`tangent.ts:150-154`, `:236`) : `sqrt(x) en 0.0000001` → « verticale » (pente ≈ 1581) ;
   `sqrt(x-3) en 3.0000001`, `sqrt(1-x^2) en 0.9999999`. Piste : l'exacte d'abord, ou exiger les
   deux côtés.
3. **Important** pentes mesurées aux grandes / petites abscisses (`sideOf`) : `abs(x) en 100000000`
   → `y ≈ x-202.6558` (bruit flottant ; attendu y = x) ; `abs(x) en 0.0000001` → « Je ne sais pas
   calculer la pente » (attendu y = x). Pas relatif à |a|.
4. **Important** lettre libre : `.tangente a x^2 en 1` → « la fonction n'est pas définie en 1 »
   (faux) ; dire qu'il manque la valeur de a (comme `.intégrer`, `PARAMETER_DEPENDS`). La vue
   Graphe lie les paramètres avant : non touchée.
5. Mineur : `x^(1/20) en 0` → « pas continue en 0 » (racine très plate prise pour un saut ;
   attendu verticale). Exotique : refus honnête acceptable.
6. Mineur : `x^3 en 0.30000000000000004` → équation à 50 décimales dite exacte (ligne tapée
   seulement ; le curseur arrondit).
7. Mineur : tangente approchée, pente et ordonnée à l'origine arrondies chacune à 4 décimales
   (`tangent.command.ts:186-190`) → la droite tracée (`result.ast`) ne passe plus exactement par le
   point de contact ; une pente < 0,00005 devient 0. Tracer depuis les valeurs pleines (`value`).

**Vérifié juste par la revue** : tangentes `x^2 en 1/3`, `cos x en 1.2`, `1/x en 2`, `x e^x en 1` ;
angles `abs(x-2) en 2`, `sqrt(x^2) en 0` ; approchées `abs(x-2) en 3`, `x abs(x) en 0`, `floor(x)
en 0.5`, `abs(sin(1000x)) en 1` ; verticales `cbrt`, `x^(2/3)`, `sqrt(1-x^2)` au bord ; `.intégrer`
(1/√x de 0 à 1 = 2 exact, approchées, pôles, paramètres) ; `splitVariableArgument` sans régression ;
curseur ≈ 2,7 ms par cran ; R1, R2, règles du dépôt.

**Vus, antérieurs, hors PR** : `.integrate floor(x) de 0 à 3` refusé (V205) ; `.integrate
e^(-x^2)/sqrt(x) de 0 à 1` → « diverge » alors qu'elle converge (≈ 1,49) — **écart à inscrire** ;
avertissement `toFixed` de `pnpm lint:fast` à `web-repl-engine.ts:2688` (hors diff).

### PR C10b-3 — corrections de la revue (2026-12-04) : faites, 2e revue Opus sans bloquant

- Points 1-5 et 7 corrigés (agent `mathast-expert`, 14 tests rouges d'abord, aucun test existant
  modifié) : `y = x/2+ln(2)-1` ; dérivée exacte finie = elle répond (√x en 0,0000001 → droite
  exacte), seul un angle net (deux pentes mesurées en désaccord) la récuse ; pas de mesure ×
  max(1, |a|) (|x| en 1e8 et 1e-7 → y ≈ x) ; lettre libre → `PARAMETER_DEPENDS` (« Le résultat
  dépend de a… ») ; x^(1/20) en 0 → « Je ne sais pas calculer la pente… » (floor en 1 garde « pas
  continue ») ; droite approchée tracée depuis les valeurs pleines. Point 6 laissé.
- 2e revue `code-reviewer` Opus : aucun bloquant ; angles cachés cherchés (`abs(x^2-1) en 1`,
  `sqrt((x-1)^2) en 1`, `max(x,0) en 0`…) tous refusés à juste titre ; pas de régression.
- **Vus, non touchés** : `x^(1/3) en -8` → `y = {x(-8)^{-2/3}}/3+…` (juste, non simplifié ; hors
  lycée, x^(1/3) seulement pour x > 0) ; accolades de `toCustom` dans le texte
  (`{29999999sqrt(10)}/20000`) ; `abs(x)^(3/2) en 0` refusé (pente 0, refus honnête) ;
  `abs(x) en -3` approchée au lieu d'exacte ; point écrit avec π / e / `sqrt(2)` refusé par
  `.tangente` ; `x^3 en 0.30000000000000004` (point 6). Écart V206 inscrit (`e^(-x^2)/sqrt(x)`).

### PR V207 — fait (2026-12-04)

- **`.tangente` en un point exact** (validé par David) : `en \pi/4`, `en 2\pi/3`, `en -π/6`,
  `en e`, `en sqrt(2)`, `en ln(2)`, `en -sqrt(3)/3`, une valeur de l'Atelier (`en a`), une
  fonction (`en f(2)`, `en g(1)` dans l'Atelier) → équation exacte (`y = √2x/2 + √2/2 − π√2/8`).
  `variable-argument.ts` : pour `tangent` seul, `en` garde une expression dans `centerText`
  (`center` = `null`) ; `.taylor` inchangé (π refusé). `pi` en lettres : refus habituel
  (décision du 2026-10-06, **non rouverte** ; le constat V207 disait `pi/4`). Refus : point qui
  contient la variable, illisible, avec unité (`45°`), infini, sans valeur réelle (`1/0`). π et °
  écrits tels quels dans les phrases.
- **`pole-irrationnel.test.ts`** : il passait encore par le calcul (registre `.intégrer`) et
  figeait les valeurs FAUSSES que l'élève voyait : ∫₁² 1/√|x³−2| ≈ 1,2037 (vrai 1,205405) et
  l'ordre 0,6 ≈ 1,3792 (vrai 1,386697 ; références par changement de variable x = ∛2 ∓ t^k,
  Simpson composé 400 000 / 800 000 pas). Cause : Simpson adaptatif borné à la profondeur 15
  près d'une singularité intégrable intérieure. **Changé** : le repli d'`integrateDefinite` est
  un Gauss-Kronrod G7-K15 adaptatif global (`adaptiveGaussKronrod`, `numeric.ts`), qui rend son
  erreur estimée ; au-delà de 5·10⁻⁶ → refus « Je ne sais pas calculer cette intégrale avec
  assez de précision… » (**changé sans demande** : ordre 0,7 à 0,85 comme 1/|x−1|^0,8, et
  ∫₀²⁰⁰ sin(x²), qui rendaient une valeur fausse). Effet de bord voulu : sin(x²) sur [0 ; 3]
  juste à 10⁻¹⁰ (0,77362 avant). `improper.ts` et la géométrie gardent Simpson.
- Revue `code-reviewer` Opus : 1 bloquant (lint `no-loss-of-precision` des constantes), 2
  importants (précision trompeuse pour un ordre 0,6 à 0,85 ; `en 45°` lu `cos(45°)x + …`), 4
  mineurs ; tous corrigés sauf le 7 (`en \sqrt{0.5}` : mode décimal déclenché par le `.`,
  √2 exact mêlé à 0,5 décimal, laissé). Rien de divergent rendu fini trouvé.
- Vérifié à l'écran (Claude dans Chrome, lien du tailnet, Atelier) : `sin(x) en π/4`,
  `cos(x) en 2\pi/3` → équations exactes en LaTeX ; `en pi/4` → « Écris π avec \pi… ».
- Tests rouges d'abord (V207 : 16 + 3 Atelier ; intégrale : 3 ; revue : 6 + 3) ; lot large
  49 711 verts ; `check:incremental` 0 ; cliquet tenu ; `lint:fast` propre.
- Écart **V210** inscrit : `.intégrer 1/sqrt(abs(x-1.3)) de 1 à 2` refusé (f = ∞ exactement en un
  point de la grille), alors qu'elle converge ; même famille que V206.

## PR C10b-4 — asymptotes : sonde et questions (2026-12-04, TRANCHÉES par David : « je te suis », les trois (a))

Worktree `ubumaths-wt-registre-reference-c10b-4`, branche `feat/registre-reference-c10b-4`.
Sonde jetable (supprimée) : `analyzeFunction` de la vue Graphe (fenêtre [−10 ; 10]) contre
`.limit … en ±∞`, `.limit … en a à gauche / à droite` et `.dom` du registre, 29 fonctions et
36 limites. `.asymptotes` : « Commande inconnue » (prévu, N4).

- **Vue Graphe** : verticales approchées seules (tan : ±1,5708…) ; horizontales et obliques
  exactes pour une fraction rationnelle (division euclidienne, courbe x² + x + 1 de x³/(x − 1)
  comprise), sondage numérique sinon (sigmoïde y = 1, arctan ±1,5708, √(x² + 1) → y = x en +∞ et
  y = −x en −∞, x + e^(−x), 2x − 1 + ln x / x : justes, sans écriture exacte). (x² − 1)/(x − 1),
  √x, x ln x, sin x : aucune (juste). ⚠️ |x − 2| → « oblique y = x − 2 en +∞ » : la courbe
  elle-même (V195).
- **Registre** : limites justes et immédiates (0 à 1 ms) pour les fractions rationnelles, e^x,
  ln, √(x² + 1)/x et √(x² + 1) − x, √(x² + x) − x = 1/2, limites à gauche / à droite (ln en 0⁺,
  1/ln x en 1⁻, tan en π/2⁻, e^(1/x) en 0⁺ et 0⁻) ; domaine exact, tan compris
  (`ℝ \ {π/2 + kπ}`). **Ne sait pas** : arctan en ±∞, 1/(1 + e^(−x)) en +∞ (mais 0 en −∞),
  |x − 2| en +∞, (2x − 1 + ln x / x)/x, x e^(1/x) − x (= 1, exercice classique de Tle),
  ln(1 + eˣ) − x, (x − ln x)/x.

### Comportements proposés

- **C10b-4-N1** `.asymptotes f` (alias `.asymptotes`, langue interne `.asymptotes`) répond une
  ligne par asymptote, exacte quand les limites le sont :
  `.asymptotes (2x+1)/(x-1)` → « Asymptote verticale : x = 1. Asymptote horizontale : y = 2 en
  −∞ et en +∞. » ; `(x²+3x)/(x−2)` → « … oblique : y = x + 5 en −∞ et en +∞ » ; `x³/(x−1)` →
  « Courbe asymptote : y = x² + x + 1 … » ; `ln x` → « Asymptote verticale : x = 0 (à droite) » ;
  `eˣ` → « Asymptote horizontale : y = 0 en −∞ » ; aucune → « Aucune asymptote. »
- **C10b-4-N2** Verticales : points exclus du domaine et bornes finies du domaine, gardés quand
  une limite à gauche ou à droite est infinie ((x² − 1)/(x − 1) en 1 : limite 2, pas
  d'asymptote). Horizontales / obliques / courbes : division euclidienne pour une fraction
  rationnelle ; sinon m = lim f(x)/x, p = lim f(x) − mx de chaque côté.
- **C10b-4-N3** Une courbe qui SE CONFOND avec une droite n'a pas cette droite pour asymptote
  (|x − 2| : aucune ; décidé, V195).
- **C10b-4-N4** Points rangés : chaque asymptote rangée (genre, côté, coefficients, écriture
  exacte et LaTeX) ; la vue Graphe pose `.asymptotes f dans ]xMin ; xMax[` (l'intervalle ne
  limite que les verticales) et trace ce qu'elle lit ; refus → rien de tracé (C10b-E1).
- **C10b-4-N5** Retrait du code mort de `grapheur/analysis.ts` (sondages d'asymptotes,
  `findRoots` / `findExtrema` s'ils ne servent plus qu'au repli sans AST — à mesurer).

### Questions

- **Q-C10b4-1 — Le registre ne sait pas calculer la limite** (arctan en +∞, 1/(1 + e^(−x)) en
  +∞, x e^(1/x) − x). (a) Asymptote APPROCHÉE, dite comme telle : « Asymptote horizontale
  (approchée) : y ≈ 1 en +∞ », par le sondage du dessin descendu dans `mathAST` (comme les
  extremums et l'intégrale approchés) ; le moteur de limites reçoit un écart à part (lot
  mathAST). (b) Pas d'asymptote dite ni tracée tant que la limite n'est pas calculée (le dessin
  perd la sigmoïde et arctan). Reco (a).
- **Q-C10b4-2 — Une infinité de verticales** (tan x). (a) Sans intervalle, la famille exacte
  « x = π/2 + kπ, k ∈ ℤ », comme `.résoudre sin(x) = 0` ; avec `dans`, la liste. (b) Sans
  intervalle, refus qui demande un intervalle. Reco (a).
- **Q-C10b4-3 — L'écriture de la réponse** (exemples de N1 : une phrase par asymptote, son genre,
  son côté « en −∞ et en +∞ » / « à droite »). (a) Comme N1. (b) Seulement les équations, sans
  genre ni côté (« x = 1 ; y = 2 »). Reco (a).

### Réponses de David (2026-12-04, « je te suis ») — NE PAS reposer

Q-C10b4-1 (a) limite non calculée → asymptote APPROCHÉE, dite comme telle, sondage descendu dans
`mathAST` ; écart à inscrire pour le moteur de limites. Q-C10b4-2 (a) tan sans intervalle →
famille exacte `x = π/2 + kπ, k ∈ ℤ`, liste avec `dans`. Q-C10b4-3 (a) une phrase par
asymptote, genre et côté (exemples de N1).

### PR C10b-4 — fait (2026-12-04)

- **`.asymptotes f [dans I]`** (agent `mathast-expert`) : `mathAST/analysis/asymptotes.ts`
  (`asymptotesOf`), `cli/commands/asymptotes.command.ts` (alias `asymptote`) ; une phrase par
  asymptote, genre et côté (Q-C10b4-3) ; fraction rationnelle → division euclidienne ; sinon L,
  m, p par les limites (`safeLimit` / `knownValue` exportés de `limit-answer.ts`) ; verticales :
  `getAllDiscontinuities` + bornes du domaine ; famille `x = π/2 + kπ` sans intervalle, liste
  avec (Q-C10b4-2) ; limite non conclue → asymptote APPROCHÉE (Q-C10b4-1) ; champ rangé
  `asymptotes` (`AnswerAsymptote`) ; carte de l'Atelier en LaTeX comme `.tangente`.
- **Sondage descendu** dans `mathAST/analysis/asymptotes-numeric.ts` ; `find*Asymptotes`
  d'`analysis.ts` en sont des enveloppes (chemin sans AST). **V195 (moitié asymptote) réglé** :
  `differsFromPolynomial` refuse une courbe qui rejoint sa droite d'un coup (|x − 2|).
- **Vue Graphe** : `.asymptotes <f> dans ]xMin ; xMax[` (`asymptotesLine`, `registryAsymptotes`,
  `asymptotesFromRegistry`) ; étiquettes verticales exactes (`x = \dfrac{\pi}{2}`, `x = √2`) ;
  `asymptotes-exactes.ts` retiré ; ligne non relue (`PARSE_ERROR`, fonction par morceaux) →
  sondage d'avant (pas un refus).
- **Revue `code-reviewer` Opus** : 4 importants (abscisse approchée dite exacte pour
  1/(x³ − 2) ; `ln(x) dans ]0;+∞[` sans verticale ; fonction par morceaux sans asymptote dans
  la vue Graphe ; ln(1 + eˣ) sans y = x en +∞), 3 mineurs (texte « y = -1/2x » ambigu,
  commentaires en anglais, raccord C¹ par morceaux) : tous corrigés sauf le raccord C¹
  (exotique, comme sur `main`), tests rouges d'abord.
- **Changé sans demande, à dire à David** : étiquette verticale exacte au lieu de l'arrondi
  (`x = 7 + e`, `x = ∛2`, et `x = 3/10` pour un paramètre lié à 0,3) ; ordre des asymptotes
  d'un même genre : −∞ avant +∞ ; `1/(x^3+x+1)` : verticale « (approchée) : x ≈ -0,6823 »
  (Cardan refusé) ; un intervalle ouvert garde une verticale posée sur sa borne.
- **Vus, non touchés** : étiquette d'une horizontale APPROCHÉE écrite « y = 1,571 » (pas ≈),
  comme avant ; texte brut `cbrt(2)` (le LaTeX ∛2 est montré) ; `0,5x` gardé décimal alors
  qu'une fraction rationnelle écrit `x/2`. Écart **V212** inscrit sur `main` (limites que le
  moteur ne conclut pas : arctan, sigmoïde en +∞, x e^(1/x) − x, ln(1 + eˣ) − x…).
- Vérifié à l'écran (`pnpm voir --chrome --ordi`, `/grapheur?f=…`, 0 erreur) : (2x+1)/(x−1),
  tan x, |x − 2| (plus de fausse oblique), arctan ; carte de l'Atelier vérifiée par `runInput`
  (Claude dans Chrome déconnecté). Tests : 37 073 serveur, 114 client du grapheur ;
  `check:incremental` 0 ; cliquet tenu ; `lint:fast` propre.

## PR C10c — phase 0 : la grille demande sa valeur au registre (2026-12-04, À VALIDER par David)

Worktree `ubumaths-wt-registre-reference-c10c`, branche `feat/registre-reference-c10c`.

### Sonde (jetable, supprimée) : 60 formules, `computeGrid` contre `executeTyped` avec le contexte

Atelier : `f(x) = x^2-4x+1`, `a = 2`, `u(n+1) = 2u(n)+1`, `u(0) = 1`, `L = 12 ; 15 ; 9 ; 14`.

- **Le chemin de la grille** (`formula.ts`) : sa propre lecture (`A1`, plages, `;`, `1e-7`,
  `PI()`, fonctions du tableur), remplacement des cases, des appels, des termes de suite et des
  objets (`context.expand`), puis `evaluate` de mathAST **directement**, et sa mise en forme
  (`numberValue`, `shownValue`, `inDegrees`). Le registre (`executeExpression` →
  `createAutoEvaluationResult`) appelle aussi `evaluate`, avec ses gardes (résultat trop long,
  produit de puissances, factorielles) : ce sont deux chemins, pas deux moteurs.
- **Accords** (≈ 40 formules) : fractions, décimaux, `sqrt(8)`, `ln(e^2)`, `exp(1)`, `cos(1)`,
  `floor`, `round`, `abs`, `max`, `f(2)`, `f(√2)`, `f'(1)`, `a + 1`, `a/3`, `1/0`, refus de `pi`.
- **La grille moins juste** : `sin(30°)`, `cos(60°)` → `≈ 0,5`, `tan(45°)` → `≈ 1`,
  `sin(45°)` → `≈ 0,7071` (registre : 1/2, 1, √2/2) ; `u(3)`, `u(10)` → `≈ 15`, `≈ 2047` (la
  grille lit les termes de récurrence en décimaux, le registre exacts) ; `2^100` →
  `≈ 1,2676506002282294e+30` (texte de `String()`), `100!` → `≈ 9,33…e+157` ;
  `(1+sqrt(5))/2` → `≈ 1,618` sans écriture exacte (registre : (1 + √5)/2).
- **Le registre sans refus** (V192) : `ln(0)`, `ln(-1)`, `sqrt(-1)`, `arcsin(2)` recopiés ; la
  grille refuse d'une phrase.
- **Unités** (V196) : `=5 km + 300 m` → « k n'est pas défini dans l'atelier » ; la grille a une
  règle écrite (« d est une grandeur (12 km) : une cellule calcule sans unités »), mais elle ne
  voit pas une unité tapée.
- **Propre à la grille, inchangé** : sa lecture (`1e-7` → 0,0000001, que le registre lit
  e − 7 ; `PI()`), ses fonctions (`SI`, `NB.SI`, plages, `ARRONDI`, `ALEA`, `SOMME`,
  `MOYENNE`…), ses refus de case (vide, mot, cycle), le budget (case trop chère → ses
  dépendantes en ≈), l'écriture `60°`.
- **Temps** : 0,1 à 3 ms par formule de chaque côté (27 ms grille, 19 ms registre pour les 60).

### Comportements proposés

- **C10c-N1** Une formule calcule par le registre, une fois cases, plages, appels et objets
  remplacés : `=sin(30°)` → `0,5`, valeur exacte 1/2 ; `=tan(45°)` → `1` ; `=sin(45°)` →
  `≈ 0,7071`, valeur exacte √2/2.
- **C10c-N2** `=u(3)` → `15` exact (termes exacts du registre, V159) ; `=(1+sqrt(5))/2` → valeur
  exacte (1 + √5)/2 sous la barre.
- **C10c-N3** La grille garde sa lecture, ses fonctions de tableur, ses refus de case, son budget
  et son affichage (décimal fini écrit en décimal : `=2/4` → `0,5`, Q-P3 (a)).
- **C10c-L1** Une case citée qui vaut une écriture exacte (`=sqrt(8)` en A1, `=A1^2` en A2) :
  A2 = 8 exact, comme aujourd'hui.
- **C10c-E1** Refus du registre → la case est en erreur avec sa phrase (`=ln(0)` → « Le
  logarithme n'est défini que pour un nombre strictement positif. »).
- **Mesure** : `computeGrid` sur une grille de 300 formules, avant / après.

### Questions

- **Q-C10c-1 — Comment la grille pose sa question.** Une formule de la grille n'est pas une
  ligne de Calcul : elle cite des cases (`A1`), écrit `1e-7`, `MOYENNE(A1:A5)`. (a) La grille
  lit sa formule comme aujourd'hui, remplace les cases par leurs valeurs, puis donne le calcul
  (déjà lu) au registre, qui le calcule par **la même fonction** que la ligne tapée dans Calcul.
  (b) Comme la vue Graphe : la grille réécrit sa formule en ligne de Calcul et la tape (il faut
  réécrire en texte la valeur exacte de chaque case citée, `2√2`, puis la relire). Reco (a).
- **Q-C10c-2 — `=ln(0)`, `=sqrt(-1)`, `=arcsin(2)`** (V192, lot `mathast-refus-valeurs`) : la
  grille refuse, le registre recopie. Exemple : `ln(0)` tapé dans Calcul répond aujourd'hui
  « ln(0) ». (a) C10c apprend ces refus au registre, avec les phrases de la grille : Calcul
  refusera aussi `ln(0)` ; V192 sort de son lot. (b) La grille garde son refus à part, V192
  reste au lot. Reco (a) : sinon les deux outils répondent différemment à la même question.
- **Q-C10c-3 — `=5 km + 300 m`** (V196). La grille calcule sans unités (règle déjà écrite).
  (a) Garder la règle, avec la bonne phrase : « Une cellule calcule sans unités : écris
  5,3 (km) dans le titre de la colonne. » au lieu de « k n'est pas défini ». (b) La case
  accepte les grandeurs et montre `5,3 km`. Reco (a).
- **Q-C10c-4 — Un très grand nombre** (`=2^100`). La case montre
  `≈ 1,2676506002282294e+30`. (a) La case prend l'écriture approchée du registre, la même que
  Calcul : `≈ 1,2677 × 10^30`, l'entier exact sous la barre. (b) Garder. Reco (a).
- **Q-C10c-5 — Découpage.** (a) Une seule PR (le calcul, V192, la phrase des unités, l'écriture
  des grands nombres). (b) Deux : le calcul d'abord, V192 et les phrases ensuite. Reco (a).

### Réponses de David (2026-12-04, « je valide ») — NE PAS reposer

Q-C10c-1 (a) la grille lit sa formule, remplace les cases, puis le registre calcule par la même
fonction que la ligne de Calcul ; Q-C10c-2 (a) le registre apprend les refus de V192 avec les
phrases de la grille (V192 sort du lot `mathast-refus-valeurs`) ; Q-C10c-3 (a) une cellule
calcule sans unités, la phrase juste ; Q-C10c-4 (a) un grand nombre écrit comme Calcul
(`≈ 1,2677 × 10^30`) ; Q-C10c-5 (a) une seule PR.

### PR C10c — fait (2026-12-04)

- **Registre** : `WebReplEngine.calculateRead(ast, context)` — un calcul déjà lu, par la même
  fonction que la ligne tapée (`calculation`, extraite d'`executeExpression` : appels du contexte,
  termes de suite, valeur). V192 : `cli/core/value-refusal.ts` (`valueRefusalOf`) refuse
  `ln(0)`, `log(0)`, `sqrt(-1)`, `(-8)^(1/2)`, `arcsin(2)`, `arccos(-3)`, `tan(π/2)` d'une phrase,
  quand le calcul décimal le dit et qu'aucune valeur approchée n'existe ; les nombres complexes
  (`2i`, `(1+i)^2`) restent des calculs.
- **Grille** (`formula.ts`) : cases, plages, fonctions du tableur, objets remplacés, puis
  `registry.calculateRead` (`registryValue`) ; le moteur seul (`engineValue`) pour une case déjà
  approchée, un angle (`=60°`) et une écriture exacte trop longue gardée. Écriture `≈` du registre
  (`approximateText` : `≈ 1,2677 × 10^30`, `1 × 10^20` sans ≈) ; un décimal fini reste celui de la
  grille (`=1/1024`). Unité tapée (`typedUnitMessage`, V196). Phrases des refus communes.
- **Changé sans demande, à dire à David** : `arcsin(2)` dit « arcsin n’est défini que pour un
  nombre entre -1 et 1. » (la grille disait « Je n’ai pas su calculer cette formule. ») ;
  la valeur approchée garde ses 4 décimales (`(1+sqrt(5))/2` : `≈ 1,6180`, avant `≈ 1,618`) ;
  la phrase des unités ne recopie pas la valeur (« écris le nombre seul, et l’unité (km) dans le
  titre de la colonne »).
- **Vus, non touchés** : `ln(i)` répond `0` au registre (faux, i n'est pas réel) ; `0^(-1)` est
  écrit `1/0` par Calcul avant son refus.
- **Mesure** (300 formules, 10 genres × 30 lignes, `computeGrid` sans état précédent, médiane de
  7 passes, alterné avec `origin/main` sous la même charge) : ≈ 25-30 ms avant, ≈ 43 ms après
  (× 1,5 à 1,7) ; le surcoût vient des écritures exactes (`(1+√5)/2·A`, `ln(A)`), que le registre
  calcule désormais. Moins de 0,2 ms par formule ; la grille ne refait que les cases touchées.
- **Revue `code-reviewer` Opus** — corrigé : rang d'une suite récurrente pris dans une case
  (`=u(D1)`, `=u(D1+1)` refusés : bloquant, `withRanks`) ; raison anglaise du moteur dans la case
  (`=100000!` → « Le résultat est trop grand pour être calculé. ») ; écriture exacte trop longue
  recalculée par la grille (`=(1+1/10000)^10000`, 5 s) → la valeur approchée du registre
  (`≈ 2,7181`) ; `=1000!`, `=2^3000` → « Le résultat est trop grand pour être calculé par la
  grille (≈ 4,0239 × 10^2567). » ; V192 ne refuse plus un résultat qui garde un `i`
  (`sqrt(-1)*i`, `sqrt(-1)+i` : calculs de complexes dans Calcul, comme `2i+sqrt(-1)`) ; `=D1 km`
  → la phrase des unités ; `=D1+1` avec D1 = `=60°` refusé (angle + nombre), testé. Écarts
  inscrits : V213 (fonction d'un complexe qui perd sa partie imaginaire, `exp(i)` → e, preuve
  dans `tests/ecarts/mathast.test.ts`), V214 (refus manqué après simplification, `=0*ln(0)` → 0).
- **Session** : ~5 h perdues le 2026-12-04 (18 h 30 → 23 h 35) sur une demande d'autorisation
  (`rm` + `git worktree remove --force` pour ranger la mesure), David à distance.

## PR C8c — phase 0 : `.tabuler` au registre (2026-12-05, À VALIDER par David)

Worktree `ubumaths-wt-registre-reference-c8c`, branche `feat/registre-reference-c8c`. Déjà
validé dans la phase 0 de C8 (NE PAS reposer) : C8-N4, C8-L1, C8-L2, C8-E2, C8-E3, Q-C8-4 (a)
le registre tabule une suite, l'Atelier continue de refuser ; Q-C8-6 (a) réponse rangée.

### Sonde (`src/lib/atelier/__tests__/tabuler-au-registre.test.ts`, non suivie, deviendra le test) : 48 lignes

Atelier (`runInput` + cases de la grille), registre avec le contexte, registre seul, `pnpm math`.
Décor : `a = 2`, `f(x) = x^2`, `g(x) = 1/x`, `r(x) = sqrt(x)`, `h(x) = k x` (en attente),
`q` et `m` sur un intervalle fermé, `t(x) = sin(x)`, `w(x) = a x + 1`, `p` par morceaux,
`u(n) = 2n+1`, récurrence `v`, listes `L`, `M`.

- **Le registre ne connaît aucune des huit commandes** (`.tabulate`, `.survey`, `.simulate`,
  `.frequency`, `.samples`, `.cross`, `.filter`, `.compare`) : « Commande inconnue », avec ou
  sans contexte, et dans `pnpm math`. Aucune divergence à mesurer : tout est neuf.
- **L'Atelier** : tableau dans la grille, juste partout (défauts −5 à 5 ; intervalle fermé `q`
  de 0 à 30 pas 3, `m` de −1 à 1 ; `1/3` en fractions ; pas qui ne tombe pas juste → la note ;
  morceaux ; paramètre valué `w`). Depuis C10c chaque case est déjà calculée par le registre.
  Refus : sans pas (`de -2 à 3`), borne `a` ou `π` (« n'est pas un nombre »), pas 0, plus de
  200 lignes, expression, en attente (`h`), suite, inconnue, `f'` (« « f' » n'existe pas… »),
  `f^-1` (même phrase, la réciproque n'existant pas).
- **Une case sans valeur** : grille `1/x` en 0 → « Division par zéro. », `sqrt(x)` en −1 →
  « Le résultat n'est pas un nombre réel. » ; le tableau continue.
- **Écriture** : tapé seul, `t(1)` → `sin(1)` et `r(2)` → `sqrt(2)` (exact, sans valeur
  approchée) ; la grille montre `≈ 0,8415`, `≈ 1,4142`.
- **Commandes de données** : elles prennent l'`Atelier` pour créer leurs listes par une étape
  qu'on annule (`atelier.create`), `.relever` touche aussi la figure, les titres et les objets.
  Les passer à la mémoire seule perdrait l'annulation, ou la referait à côté.

### Ce qui est construit

- Le registre sert `.tabuler` (fonction ou suite, d'après le contexte) : il lit la commande,
  dit ses refus, calcule les lignes et les répond en texte, plus les lignes rangées (`rows`).
- L'Atelier lui demande la lecture et les refus (défauts compris), puis garde son geste :
  formules dans la grille, titres, la phrase « Tableau de f écrit dans la grille… ».

### Comportements proposés

- **C8c-N1** registre, `.tabuler f de 0 à 2 pas 0,5` : une ligne de tête « Tableau de f, de 0 à 2
  pas 0,5 (5 lignes) », puis `f(0) = 0`, `f(0,5) = 0,25`, `f(1) = 1`, `f(1,5) = 2,25`,
  `f(2) = 4` : chaque valeur écrite comme `f(0,5)` tapé seul (Q-C8c-1 pour `sin(1)`).
- **C8c-N2** registre, `.tabuler u de 0 à 5` (pas 1) : `u(0) = 1` … `u(5) = 11` ; récurrence
  `v` : termes exacts (`v(30) = 4294967295`). Atelier : refus d'aujourd'hui (Q-C8-4).
- **C8c-N3** lignes rangées : pour chaque ligne, l'abscisse (texte, valeur), l'image (texte,
  valeur, exacte ou non, fraction s'il y en a une), ou la raison de son absence.
- **C8c-L1** défauts : fonction comme l'Atelier (−5 à 5 pas 1, intervalle fermé) ; suite selon
  Q-C8c-3.
- **C8c-L2** une image sans valeur : `g(0) : pas de valeur (division par zéro)` ; le tableau continue.
- **C8c-L3** plus de 200 lignes : « Ce tableau aurait 1001 lignes, au plus 200 : agrandis le
  pas. » au registre ; l'Atelier garde sa phrase (« la grille en a 200 »).
- **C8c-E1** les refus de l'Atelier relevés ci-dessus, mêmes phrases dans les deux.
- **C8c-E2** sans contexte : `.tabuler f` → « « f » n'existe pas… ».

### Questions

- **Q-C8c-1 — Une image qui n'est pas un décimal.** Tapé seul, `t(1)` répond `sin(1)` ; la grille
  montre `≈ 0,8415`. Dans le tableau en texte : (a) les deux, `t(1) = sin(1) ≈ 0,8415`,
  `r(2) = sqrt(2) ≈ 1,4142` ; (b) la valeur approchée seule, comme la grille. Une fraction reste
  exacte (`f(1/3) = 1/9`) dans les deux cas. Reco : (a), la calculatrice choisit dans les lignes
  rangées.
- **Q-C8c-2 — Le pas oublié.** `.tabuler f de -2 à 3` est refusé aujourd'hui (« Écris par
  exemple … pas 0,5 »). Pour une suite, on écrira souvent `.tabuler u de 0 à 10`. (a) Sans pas,
  le pas vaut 1, partout (Atelier compris) ; (b) pas 1 pour une suite seulement, la fonction garde
  son refus ; (c) le pas reste obligatoire. Reco : (a).
- **Q-C8c-3 — Une suite sans bornes, et son pas.** `.tabuler u` : (a) du premier rang (u₀ ou u₁,
  celui de la définition) aux dix rangs suivants, pas 1 ; un pas non entier (`pas 0,5`) est
  refusé : « Le rang avance d'un nombre entier : écris par exemple pas 1. » ; (b) bornes
  obligatoires pour une suite. Reco : (a).
- **Q-C8c-4 — Une borne qui a une valeur.** `.tabuler f de 0 à a pas 1` (a = 2) et `de 0 à π
pas π/4` sont refusés (« « a » n'est pas un nombre »), alors que C8a et C8b comptent ce qui a
  une valeur. (a) Les bornes et le pas comptent ce qui a une valeur, partout ; la grille écrit
  la valeur exacte (`=π/4`) ; (b) des nombres seulement, comme aujourd'hui. Reco : (a).
- **Q-C8c-5 — Les commandes de données** (`.relever`, `.simuler`, `.fréquence`, `.échantillons`,
  `.croiser`, `.filtrer`, `.comparer`). La phase 0 de C8 disait « elles reçoivent la mémoire au
  lieu de l'Atelier, sans changement de réponse ». La sonde montre qu'elles créent leurs listes
  par une étape qu'on annule : sans l'Atelier, l'annulation serait à refaire. Personne d'autre ne
  les appelle (le tirage reste à la calculatrice, décision 17). (a) Les laisser à l'Atelier,
  hors du chantier (l'ADR le dira) ; (b) les passer à la mémoire quand même, dans C8c. Reco : (a).
- **Q-C8c-6 — Découpage.** (a) Une seule PR (registre, Atelier, réponses des questions 1 à 4) ;
  (b) deux : le registre d'abord, l'Atelier ensuite. Reco : (a).

**Vus, non touchés** : `.tabuler f'` refusé (« « f' » n'existe pas dans l'atelier… », alors que
`f'(1)` se calcule) et `.tabuler f^-1` répond la même phrase sans dire qu'il faut d'abord
`.réciproque f` — pas de cas réel connu, non proposés.

### Réponses de David (2026-12-05, « je valide ») — NE PAS reposer

Q-C8c-1 (a) `t(1) = sin(1) ≈ 0,8415` ; Q-C8c-2 (a) sans pas, pas 1 partout ; Q-C8c-3 (a) suite
sans bornes : premier rang et dix suivants, pas entier ; Q-C8c-4 (a) bornes et pas valués,
partout ; Q-C8c-5 (a) commandes de données laissées à l'Atelier, hors du chantier ; Q-C8c-6 (a)
une PR. **Et « corrige aussi les vus »** : `.tabuler f'` se tabule (grille `=f'(C1)`), `.tabuler
f^-1` sans réciproque dit de faire `.réciproque f` d'abord.

**Tests (rouges d'abord)** : la sonde devient `tabuler-au-registre.test.ts` (registre avec et sans
contexte, `pnpm math`, Atelier à la lettre, grille) ; `tabuler.test.ts`, `morceaux-tabuler.test.ts`
inchangés sauf réponses de Q-C8c-2 et 4. Revue : `code-reviewer` Opus. Pas de migration. Session
« calc » prévenue de la forme des lignes rangées avant le merge.

### PR C8c — fait (2026-12-05)

- **Registre** (`cli/core/tabulation.ts`, `executeTabulate` de `web-repl-engine.ts`) : `.tabulate`
  tabule une fonction, sa dérivée `f'` (et `f''`), une suite explicite ou récurrente. Lecture
  `NOM [de A à B [pas S]]`, pas 1 s'il manque ; bornes et pas calculés comme une ligne tapée seule
  (`a`, `π/4`) ; chaque abscisse calculée exactement (`(A)+k*(S)`), chaque image comme `f(x₀)`
  tapé seul (`quietLine` : ni mode ni dernière expression ne bougent). Texte : tête, une ligne par
  abscisse (`t(1) = sin(1) ≈ 0,8415`, fraction et décimal sans arrondi, `g(0) : pas de valeur
(division par zéro)`), la note du pas. Rangé : `tabulation` (`AnswerTabulation`, `TabulationRow`,
  `TabulationCell`), écrit à la française par la porte. Au plus 200 lignes (`TOO_MANY_ROWS`).
- **Atelier** (`tabulate.ts`, `Atelier.tabulate`) : la ligne et la fenêtre de la carte demandent
  au registre (`askTabulation`) puis écrivent leurs formules (`=a`, `=A1+(π/4)`, `=f'(A1)`) ; une
  suite refusée avant tout ; une mesure (`AC`) lue borne par borne, la note et la case gardent la
  saisie ; « la grille en a 200 ». Défauts de la carte : ceux du registre.
- **Tests** : `tabuler-au-registre.test.ts` (38) ; rouge par la sonde (« Commande inconnue »
  partout ; refus de l'Atelier pour `de -2 à 3`, `à a`, `à π`, `f'`). `figure-dans-une-ligne` :
  `.tabuler f de 0 à AC` écrit 6 lignes (pas 1, mesure valuée). Vu à l'écran (Chrome, Playwright) :
  `e2e/verifs/atelier-tabuler-registre.spec.ts`, plus les trois vérifications d'avant ; 0 erreur.
- **Mesure** : 200 lignes en 33 à 124 ms dans l'Atelier (grille comprise), 200 termes d'une
  récurrence en 117 ms.
- **Revue `code-reviewer` Opus** — corrigés avec leur test : une suite refusée par le registre
  avant le refus « suite » de l'Atelier (`pas 0,5`, 300 lignes, rang de départ) ; une espace dans
  un champ de la carte (`1 / 2`) donnait la phrase d'usage ; une mesure refusée dans la carte ;
  la note et la grille montraient `(2sqrt(5))` au lieu de `AE` ; une borne qui définit (`g(x)=7`)
  restait dans le sac sans contexte. Non corrigés, notés : sans contexte, la lettre et le genre
  sont devinés (`f(n) = n^2` lue suite, `g(t)` lettre x) — aucun appel sans contexte dans `src` ;
  `f(π/2)` s'écrit `{π^2}/4` comme la ligne tapée seule ; un PAS mesuré s'écrit `=A1+((2sqrt(5))/4)`
  (juste, pas vivant).
- **Limite** : une borne valuée suit sa valeur (`=a`) mais le nombre de lignes reste celui du geste.
- **Q-C8c-5** : commandes de données laissées à l'Atelier (rien changé).
- **Demande de « calc »** (2026-12-05) : `TabulationCell.latex`, la valeur exacte en LaTeX comme
  `answer` (absente pour un décimal) ; ajoutée avant la PR.

## PR C9 — phase 0 : le dernier état caché, et la clôture de l'étape C (2026-12-05, À VALIDER par David)

Worktree `ubumaths-wt-registre-reference-c9`, branche `refactor/registre-reference-c9`. Déjà
écrit (NE PAS reposer) : ADR 0048, « le mode exact ou approché » est dans le contexte de calcul ;
les commandes qui écrivent un état (`.def`, `.let`, `.undef`, `.unset`, `.clear`, `.inv`, `.def'`)
« deviennent des gestes de la mémoire » ; règle par défaut, la réponse de l'Atelier fait foi.

### Sonde (`src/lib/atelier/__tests__/dernier-etat-cache.test.ts`, non suivie, deviendra le test)

Atelier (`runInput`), `pnpm math` (`runLine`), registre avec contexte, registre sans contexte.

- **Mode.** Tenu à TROIS endroits : le moteur de la console (`evalState.mode`), une copie dans
  l'Atelier (`#calcMode`, posée par le pupitre après chaque saisie, pour la carte d'une mesure),
  recopiée à son tour dans le moteur des cartes (`cardSessions`). Atelier : `.mode décimal` puis
  `1/3` → `≈ 0,3333`, phrases en français. `pnpm math` : `.mode décimal` → « Mode inconnu :
  « décimal » » (l'accent n'est pas lu), `.mode` → « Current mode: exact », `.exact` → « Mode:
  exact » (anglais). Ni enregistré dans le fichier, ni annulé (comme l'unité d'angle).
- **Dernière expression** (une commande sans expression reprend le dernier calcul). Atelier :
  `.arbre`, `.simplifier`, `.normal`, `.hash`, `.parse` la reprennent ; `.latex`, `.texte` nus
  et `.équivalent (x+1)^2` (un seul membre) sont REFUSÉS. `pnpm math` : ces trois-là la
  reprennent (`.texte` → `x^2+2x+1`, `.équivalent` → « Equivalent: true … (previous) »). Les
  autres commandes nues refusent partout (`.factoriser`, `.dériver`, `.résoudre`…). Définir
  (`a = 3`, `f(x) = x^3`) ne l'efface pas.
- **Dernière grandeur** (`.convertir`). Atelier : `3 km`, `.convertir m` → `3 km = 3000 m` ;
  après `2` → « Il n'y a pas de grandeur à convertir… » ; `2 h 30 min`, `.convertir min` →
  `150 min` (l'écriture vue est gardée à côté, `lastWritten`). Une ligne refusée ne change rien :
  l'Atelier essaie d'abord `3 km en m` sur un moteur à part (`probeEngine`). `pnpm math` : pareil
  avec `3[km]`.
- **Le sac et ses commandes.** Sans contexte, le registre garde ce qu'on lui écrit : `a := 2`
  puis `a + 1` → `3`, `.def f(x) = x^2` puis `f(3)` → `9`, `.vars`, `.undef f`, `.clear`… Avec
  contexte, ces lignes répondent (« a = 2 », « Defined: c = 4 ») et ne gardent rien. Personne ne
  les sert : l'Atelier les a sorties de son catalogue (« elles ne sont pas censées exister »,
  David le 2026-10-13 : « n'est pas une commande ») et refuse `a := 2` (« écris a = 2 ») ;
  `pnpm math` les refuse d'une phrase (Q-B5). Les gestes existent déjà : `f(x) = …`, `a = 2`,
  `.supprimer f`, `.objets`. Appels sans contexte dans `src` : les questions du Grapheur
  (`registry-questions.ts`, un moteur gardé, une ligne à la fois) ; le corpus (un moteur neuf par
  ligne). Aucun n'enchaîne deux lignes.
- **La calculatrice** ne lit ni le mode ni la dernière expression : elle a son `Ans` à elle et
  montre l'exacte et l'approchée.

### Ce qui est construit

- **Le mode** passe dans la mémoire des objets, comme l'unité d'angle (`setAngleUnit`, A6) : le
  rangement prêté le porte (la carte d'une mesure le suit), le contexte de calcul le donne.
  `.mode`, `.exact`, `.décimal` deviennent un geste de la mémoire : le registre lit la ligne et
  répond « ceci règle le mode » (comme « ceci définit f », C2) ; la mémoire le règle. Les copies
  de l'Atelier et du pupitre disparaissent.
- **La dernière réponse** (expression et grandeur) : selon Q-C9-1, rendue par le registre,
  gardée hors de lui, donnée par le contexte.
- **Le registre ne retient plus rien** : sans contexte, il calcule sur un contexte vide.
  `quietLine` et les sauvegardes qui l'entourent disparaissent.
- **Gardes** et **doc versée** (fin de l'étape C ; le chantier continue avec l'étape D).

### Comportements proposés

**Nominal**

- **C9-N1** Atelier, `.mode décimal`, `1/3` → `≈ 0,3333` ; `.mode` → « Mode actuel : décimal… » ;
  la carte d'une mesure dit la valeur approchée. Comme aujourd'hui.
- **C9-N2** `pnpm math`, mêmes phrases que l'Atelier : `.mode décimal` accepté, `.mode` →
  « Mode actuel : exact. … Pour changer : .mode décimal. », `.exact` → « Mode exact : … ».
- **C9-N3** Atelier, `x^2 + 2x + 1` puis `.arbre` (ou `.simplifier`, `.normal`, `.hash`,
  `.parse`) → l'arbre de `x^2+2x+1`, comme aujourd'hui, même après `a = 3`.
- **C9-N4** `3 km`, `.convertir m` → `3 km = 3000 m` ; `2 h 30 min`, `.convertir min` →
  `2 h 30 min = 150 min` ; `3 km en m` → `3 km = 3000 m`. Comme aujourd'hui.
- **C9-N5** `pnpm math` suit l'Atelier (la règle) : `.latex` et `.texte` nus → « Écris
  l'expression après la commande… » ; `.équivalent (x+1)^2` → « Écris « et » entre les deux
  expressions… ».
- **C9-N6** Le registre ne retient rien : le même moteur, appelé deux fois avec deux contextes
  différents (mode, dernière réponse), répond d'après le contexte seul.

**Limites**

- **C9-L1** Seule une ligne de la console change la dernière réponse : ni une carte, ni une case
  de la grille, ni une valeur d'un tableau, ni une ligne refusée (`3 en m` refusé : `.convertir m`
  retrouve encore les `5 km` d'avant). Comme aujourd'hui (moteurs à part).
- **C9-L2** Mode et dernière réponse : pas dans le fichier enregistré, pas dans l'annulation,
  remis à zéro au rechargement. Comme aujourd'hui.
- **C9-L3** Calculatrice : rien ne change (son `Ans`, mode absent du contexte = exact).

**Erreurs**

- **C9-E1** `.mode bidule` → « Écris « .mode exact » ou « .mode décimal ». » partout.
- **C9-E2** `.convertir m` sans grandeur avant → la phrase d'aujourd'hui, partout.
- **C9-E3** Les lignes du sac selon Q-C9-2.

### Questions

- **Q-C9-1 — Qui garde la dernière réponse ?** C'est ce que reprennent `.arbre` tapé seul et
  `.convertir m`. Ce n'est pas un objet. (a) La mémoire des objets, comme le mode : la console
  la lui donne après chaque ligne, le contexte la rend ; un seul code pour l'Atelier et
  `pnpm math`. (b) Chaque outil la garde à côté de sa mémoire et la met dans le contexte : deux
  codes, l'Atelier et `pnpm math`. (c) Plus de dernière réponse : une commande sans expression
  est refusée partout, `.convertir` s'écrit avec sa grandeur (`3 km en m`). Reco : (a).
- **Q-C9-2 — Les sept commandes, `:=`, `<-`, `.vars`, `.fns` du moteur.** Personne ne les sert
  (Atelier : « n'existent pas » ; `pnpm math` : refus de Q-B5). (a) Retirées du registre, code et
  tests (dix fichiers de tests de commandes) ; les gestes de la mémoire existent déjà
  (`f(x) = …`, `.supprimer f`, `.objets`) ; l'ADR 0048 le dit au lieu de « deviennent des
  gestes » ; l'Atelier et `pnpm math` gardent leurs phrases ; `a := 2` répond la phrase de
  l'Atelier (« Pour définir « a », écris a = 2. ») au registre aussi. (b) Les garder comme autres
  écritures des gestes (`.def f(x) = x^2` = `f(x) = x^2`, `.undef f` = `.supprimer f`), dans
  l'Atelier et `pnpm math`. Reco : (a).
- **Q-C9-3 — Découpage.** (a) Une PR ; (b) deux : **C9a** mode et dernière réponse (ce qui se
  voit), **C9b** retrait du sac et des commandes, gardes, doc versée (rien ne se voit). Reco :
  (b), deux revues lisibles.

**Vus, non touchés** : `pnpm math` ne lit pas `3 km` sans crochets (« 3km (variables : k, m) »)
ni `3[km] en m` : l'Atelier les lit dans `calcul.ts` — étape D. V188 attend K11b (session
calculatrice).

**Tests (rouges d'abord)** : la sonde devient `dernier-etat-cache.test.ts` (Atelier, `pnpm math`,
registre avec deux contextes) ; gardes : plus aucun champ du moteur qui survive à un appel
(`lastAst`, `lastQuantity`, `lastWritten`), plus de `getState` / `getEvalState` / `setCalcMode`
dans `src`. Revue : `code-reviewer` Opus. Pas de migration, pas de données d'élèves.

### Réponses de David (2026-12-05, « je valide ») — NE PAS reposer

Q-C9-1 (a) la dernière réponse est gardée par la mémoire des objets ; Q-C9-2 (a) les sept
commandes, `:=`, `<-`, `.vars`, `.fns` du moteur retirés du registre ; Q-C9-3 (b) deux PR,
**C9a** mode et dernière réponse, **C9b** retrait du sac et des commandes, gardes, doc versée.

### PR C9a — fait (2026-12-05)

- **Registre** : avec un contexte, le mode (`context.mode`, absent = exact) et la dernière réponse
  (`context.previous`, `LastAnswer` : expression, grandeur, écriture vue) sont posés au début de
  l'appel et remis ensuite (`withContext`) ; la porte rend `mode` quand la ligne le règle et
  `lastAnswer` quand elle change (`withAnswerState`). `.mode`, `.exact`, `.decimal` : phrases de
  l'Atelier, `décimal` avec ou sans accent (`cli/core/calculation-mode.ts`). `.latex` / `.texte`
  nus et `.équivalent` à un membre refusés par le registre ; les deux refus de `calcul.ts` retirés.
  Sans contexte, le sac d'avant (C9b).
- **Mémoire** : `calcMode` dans le rangement prêté (comme `angleUnit`, la carte d'une mesure le
  suit), `lastAnswer` à côté (ni rangée, ni enregistrée, ni annulée). `consoleContextOf(memory)`
  (`engine.ts`) : le contexte des objets plus ces deux-là, en lecture directe ;
  `calculationContextOf` reste sans eux (grille, tableau de valeurs, calculatrice).
- **Atelier** : `calculate` range ce que rend le registre, sauf une session `quiet` (carte d'une
  mesure, essai de `convertNaturally`) ; plus de recopie du mode par le pupitre ni dans le moteur
  des cartes ; `Atelier.setCalcMode` retiré. **`pnpm math`** range pareil (`session.ts`).
- **Tests** : `dernier-etat-cache.test.ts` (19) ; rouge par la sonde (10 sur 17 avant le code,
  les 7 verts gardent le comportement d'aujourd'hui). `calculation-context.test.ts` et
  `series-avec-valeurs.test.ts` remis d'accord (ils vérifiaient que le moteur gardait l'état).
  Vu à l'écran : `e2e/verifs/atelier-mode-derniere-reponse.spec.ts` + `atelier-console` +
  `atelier-calcul`, Chrome et iPhone : tout vert sauf #1333 grapheur (E100, connu, antérieur).
  Une commande tapée SEULE dans le champ (`.mode`, `.hash`) est complétée par Entrée : vérifiée
  par les tests unitaires seulement.
- **Revue `code-reviewer` Opus** — corrigé avec son test : le mode passait par le contexte commun,
  donc la grille (`=1/3` → `0,3333` selon l'heure de la saisie) et le tableau de valeurs (`.tabuler
f de 1/3 à 1 pas 1/3` cassé en décimal, défaut déjà là avant pour `.tabuler` tapé) le lisaient →
  `consoleContextOf` pour la console seule. Commentaire déplacé, `setCalcMode` mort : corrigés.
  **Changé sans demande** : la calculatrice ne reprend plus la dernière expression (`simplifier`
  tapé seul → « Rien à simplifier… ») ; elle a son `Ans`, et personne ne tapait une commande
  nue (dit à David).

### PR C9b — fait (2026-12-05, #3674)

- **Registre** : `execute(input, context = NO_CONTEXT)`, tout passe par `withContext` ; branches
  `this.context === null` retirées ; `quietLine` (et `seriesItemValue`) s'emboîte dans
  `withContext`. Retirés : commandes du sac et leurs tests, `:=`/`<-` (refus,
  `assignment-refusal.ts`, partagé avec `calcul.ts`), définition rangée dans le sac, fonctions mortes
  d'`eval-state.ts`, `session-functions.ts`, `session-sequences.ts` (reste `orderOneRefusal`),
  `WebFunctionInfo`. `ModeCommand` reste enregistrée (catalogue), son `execute` n'est plus atteint.
- **Atelier** : `vars`/`fns` → `ATELIER_ONLY_COMMANDS` (trouvé par les tests : le catalogue exigeait
  la commande au registre) ; `ENGINE_COMMANDS_LEFT_OUT` retiré. **`pnpm math`** : `SACK_COMMANDS`
  garde ses phrases, raccourcis ajoutés (`.fn`, `.delete`, `.variables`…).
- **Tests** : garde `registre-sans-sac.test.ts` (22) ; `valeur-posee-trois-outils.test.ts`
  (registre = Atelier = `pnpm math`) ; ~40 fichiers migrés vers `consoleSession`. Où le sac
  différait de l'Atelier, l'attendu suit l'Atelier : texte `d/dx(2*x+1)`, `f⁻¹(x) = (x-1)/a`,
  messages de suites, formule en erreur rangée en erreur. Supprimés (sans lecteur) : fonctions de
  plusieurs variables définies (Q-D3, Q-R7), `x := 2`, `f := 3`, « sur/pour pas encore lus ».
- **Changé sans demande** : sans contexte, `f'(2)` → « « f » n'existe pas : sa dérivée non plus. »,
  `.taylor sin(x)` → « Il manque l'ordre… » (les phrases de l'Atelier).
- **Revue `code-reviewer` Opus (2026-12-05)**, aucun bloquant, tout corrigé : `.help` montrait encore
  `x := 5`, `.let`, `.def`… (catégories et « Syntaxe directe » récrites) ; `selfCitingExplicitRefusal`
  plus jamais atteint (`u(n) = u(n-1)+2` est lue comme définition, comme l'Atelier) → retiré, doc
  `mathast/README.md` corrigée ; raccourcis `.v`, `.variables`, `.functions`, `.funcs` perdus dans
  l'Atelier → `ATELIER_ONLY_ALIASES` (`atelier/commands.ts`) + test ; commentaire orphelin ;
  `consoleSession` lève une erreur sur une ligne de préparation refusée.

## Étape C — recomptage avant clôture (2026-12-05)

Grep de `src` (hors `__tests__`) de chaque nom de la colonne « ce qui sort » du découpage (§ « Étape
C — découpage fin »), après #3674 :

- **Absents** : `defineObject`, `defineCurve`, `definePoint`, `typedDefinition`,
  `executeSequenceLine`, `recurrenceTermsIn`, `withListsByRow`, `getEvalState`, `syncEngine`
  (cité seulement dans deux commentaires « retirée » d'`engine.ts`), `substituteNames` dans
  `calcul.ts` (un commentaire).
- **Passés au registre** (`mathAST/cli/core/`) : `parameterizedLine`, `expandedCalls`,
  `expandInput`, `indexedTermsAsCalls` (`context-calls.ts`) ; `substituteNames`, `replaceCalls`,
  `substituteArguments` (`context-arguments.ts`) ; `startsAt` ne vit plus que dans le registre
  (`integer-ranks.ts`, `solve`, `sequence-variations.ts`) ; `measuredText` dans la mémoire
  (`object-memory/figure-line.ts`).
- **Restes, tous écrits comme écarts** : `solvePiecewiseEquation`, `intervalDomainOf`,
  `reciprocalLine` dans `calcul.ts` (étapes et boutons, écarts de C6a / C6b) ; `SIMULATIONS`
  reçoit encore l'`Atelier` (Q-C8c-5 (a) : commandes de données laissées à l'Atelier) ;
  `constructionLine` dans `figure-tools.svelte.ts` (outil de figure) ; `#calcMode` de l'Atelier =
  rangement prêté (C9a) ; `lastAst` / `lastQuantity` / `lastWritten` du moteur posés par
  `withContext` à chaque appel puis remis (C9a) ; `EvalState` = état d'UN appel ; `probeEngine`
  et `cardSessions` = moteurs à part (essai de `3 km en m`, cartes), sans sac depuis C9b.
- **Gardes** : `registre-sans-sac.test.ts`, `dernier-etat-cache.test.ts`. **Doc versée** (C9b) :
  `docs/systeme/contexte-de-calcul.md`, `atelier.md`, `pnpm-math.md`, `mathast/README.md`.
- **Corrigé** : ADR 0048 disait encore « statistiques, lois, `.tabuler` restent à l'Atelier » ;
  précisée (calcul au registre depuis C8a-c, commandes de données à l'Atelier, Q-C8c-5).

Étape C close. Prochaine : phase 0 de l'étape D.

**Étape D redéfinie (2026-12-05, David : « je valide »)** : `pnpm math` complet seul — le brancher
sur la conduite commune d'une ligne et retirer ses « pas encore » (récurrences, « sur », morceaux,
`3 km` sans crochets…). La calculatrice sort du chantier : session « calc ».

## Étape D — phase 0 (2026-12-05, À VALIDER par David, rien n'est codé)

### Ce que `pnpm math` refuse ou lit de travers aujourd'hui

Sonde jetable (vitest, 36 enchaînements de lignes, réponse de l'Atelier `runInput` contre
`runLine` de `pnpm math`, supprimée) :

1. **Genres refusés « pas encore »** : suites récurrentes, « sur », morceaux, points, courbes,
   listes, grandeurs (`d = 5 km`).
2. **Lus de travers, sans refus** : `u(0) = 3` répond `false` ; `u_0 = 4` crée un objet `u_0` ;
   `d = (AB)` crée une valeur en attente de A et B ; `I = milieu(A, B)` un objet en erreur ; `AC`
   → `AC (variables: A, C)` ; `aire(A, B, C)` → fonction inconnue.
3. **Grandeurs tapées** : `3 km` → `3km (variables: k, m)` ; `3 km en m` → `3ekm^2n` ;
   `2 h 30 min` refusé (« Nombre « 30 » écrit après un facteur ») ; `3[km] en m` → `3[km]enm`.
4. **Garde-fous de lecture que seul l'Atelier pose** : `ln x` → `lnx` (Atelier : « écris ln(x)
   avec des parenthèses ») ; `mediane(L)` → produit de lettres ; `(1 ; 2)`, `A(1 ; 2)` → « Il
   manque « ) » » ; `milieu(A, B)` → fonction inconnue.
5. **Commandes de données** (`.simuler`, `.relever`, `.fréquences`, `.échantillons`, `.croiser`,
   `.filtrer`, `.comparer`, laissées à l'Atelier par Q-C8c-5) : « Commande inconnue : .simulate »,
   le nom anglais. `.tabuler f de 0 à 3` répond déjà le tableau en texte.
6. **Mots** : « « z » n'existe pas dans l'atelier. » (5 phrases du registre portent « dans
   l'atelier ») ; `.aide` commence par « MathAST CAS - Commandes disponibles ».

Déjà pareils : lois et `P(X = 2)`, `cos(60°)`, `pi`, `.mode décimal`, virgule décimale, `avec` /
`dans`, `X suit B(…)` recopié, suite explicite à paramètre, `.réciproque z`.

### Pourquoi : la ligne est conduite deux fois

Dans l'Atelier, une ligne passe par `computeInput` (`calcul.ts`, ~300 lignes avant le registre) :
une vingtaine de contrôles et d'aiguillages dans un ordre précis (construction, loi, réciproque,
fonction de la grille, conversion, courbe, premier terme, point, liste, mesure, couple,
grandeur…), puis le registre, puis l'habillage (LaTeX, « ≈ », étapes, « Garder »). `pnpm math` a
sa propre conduite, courte (`session.ts`), qui refuse ce qu'elle ne sait pas aiguiller. Les
briques sont presque toutes déjà hors de l'écran (`object-memory/definition.ts`,
`figure-line.ts`, `atelier/piecewise.ts`, `natural-quantities.ts`…) : c'est l'ORDRE des
contrôles qui n'est écrit que pour l'Atelier.

### Ce qui est construit (selon Q-D1)

Une **conduite d'une ligne**, sans écran, à côté de la mémoire : elle reçoit la mémoire et la
ligne, fait les contrôles et les aiguillages de `computeInput` dans le même ordre, range ce qui
définit, appelle le registre, et rend une réponse nue (texte, refus, ou « rangé : f ») sans
LaTeX ni étapes. L'Atelier l'appelle puis habille ; `pnpm math` l'appelle puis écrit. Les
« pas encore » de `session.ts` disparaissent.

### Comportements proposés

**Nominal** (la règle : la réponse de l'Atelier fait foi, mot pour mot)

- **D-N1** Récurrences : `u(n+1) = 2u(n)`, `u(0) = 3`, `u(5)` → `96` ; `u_{n+1} = 0,5u_n + 3`,
  `u_0 = 4`, `u_3` → `5,75` ; `.variations u` → le refus de l'Atelier (« « u » est une suite
  récurrente : les commandes ne s'en servent pas… »).
- **D-N2** « sur » et morceaux : `f(x) = x^2 sur [0;5]`, `f(7)` → « 7 n'est pas dans l'ensemble
  de définition de f, [0 ; 5]. » ; sur `[0;+∞[`, `.réciproque f` → `f⁻¹(x) = sqrt(x), [0 ; +∞[ →
[0 ; +∞[` ; `f(x) = x pour x < 0 ; x^2 pour x >= 0`, `f(-2)` → `-2`.
- **D-N3** Figure : `A = (0;0)`, `B = (4;0)`, `C = (4;3)`, `AC` → `5`, `aire(A, B, C)` → `6` ;
  `I = milieu(A, B)`, `I` → `I(2 ; 3/2)` ; `d : y = 3x - 2`, `d` → `d : y = 3x - 2` ; `s = AC`
  puis A déplacé : `s` suit.
- **D-N4** Listes : `L = 1 ; 2 ; 3 ; 4`, `.stats L` → effectif, moyenne… comme l'Atelier ;
  `2L` → « L est une liste : utilise .stats L ».
- **D-N5** Grandeurs : `d = 5 km`, `d` → `5 km` ; `3 km` → `3 km` ; `3 km en m` et `3[km] en m`
  → `3 km = 3000 m` ; `2 h 30 min` puis `.convertir min` → `2 h 30 min = 150 min`.
- **D-N6** Garde-fous : `ln x`, `mediane(L)`, `(1 ; 2)`, `A(1 ; 2)`, `milieu(A, B)` sans
  points → les phrases de l'Atelier.
- **D-N7** `.objets` montre les nouveaux genres avec leur ligne (`A = (0 ; 0)`,
  `L = 1 ; 2 ; 3 ; 4`, `d : y = 3x - 2`) ; `.supprimer A` emporte ce qui en dépend.
- **D-N8** Atelier : rien ne change (toute sa suite, le corpus du registre).

**Limites**

- **D-L1** Pas d'écran, donc rien de ce qui se voit : ni tracé, ni curseur, ni « Garder », ni
  étapes, ni « ≈ » cliquable ; une valeur seulement approchée s'écrit `≈ …` comme dans
  l'Atelier.
- **D-L2** Pas de grille : `B2+1` se lit comme un calcul (refus du registre), sans la phrase
  « B2 est une cellule de la grille ».
- **D-L3** Commandes de données : selon Q-D2.

**Erreurs**

- **D-E1** Tous les refus de l'Atelier, mot pour mot, sauf les mots d'écran (Q-D3).

### Questions à David

- **Q-D1 — une conduite ou deux.** Exemple : `ln x` est refusé par l'Atelier (« écris ln(x) »)
  et lu l·n·x par `pnpm math`, parce que ce contrôle n'est écrit que sur le chemin de l'Atelier.
  (a) une seule conduite sans écran, appelée par les deux outils ; `calcul.ts` maigrit d'environ
  300 lignes (reco : plus jamais deux réponses à la même ligne, c'est le but du chantier) ;
  (b) `pnpm math` recopie dans `session.ts` les contrôles qui lui manquent (plus court, mais deux
  codes qui divergeront encore).
- **Q-D2 — commandes de données dans `pnpm math`** (`.simuler`, `.relever`, `.fréquences`,
  `.échantillons`, `.croiser`, `.filtrer`, `.comparer`). (a) refus d'une phrase en français :
  « .simuler : seulement dans l'Atelier. » (reco : Q-C8c-5 les a laissées à l'Atelier) ;
  (b) les servir en texte — c'est les descendre de l'Atelier, un chantier à part.
- **Q-D3 — « dans l'atelier » dans les phrases communes** (`.réciproque z` → « « z » n'existe
  pas dans l'atelier. », `.dériver a^2 pour a` → « a vaut déjà 2 dans l'atelier… »).
  (a) la phrase sans lieu, la même partout, Atelier compris : « « z » n'existe pas. » (reco :
  une phrase, un code) ; (b) chaque outil dit son lieu (« dans la session ») ; (c) laisser.
- **Q-D4 — sous-commandes à un coup** (`pnpm math tree "x^2"`, `parse`, `latex`…, en anglais,
  pour le développement). (a) les garder telles quelles (reco : personne d'autre ne les voit,
  rien ne casse) ; (b) les retirer (`pnpm math ".arbre x^2"` fait la même chose).
- **Q-D5 — `.aide`.** (a) l'aide de l'Atelier (le catalogue en français), sans les commandes de
  l'Atelier seul, précédée des mots de la session (reco : la règle) ; (b) garder l'aide du
  registre (« MathAST CAS »).
- **Q-D6 — découpage.** (a) deux PR : **D1** la conduite commune sortie de `calcul.ts` (Atelier
  à l'identique) et `pnpm math` branché dessus (D-N1 à D-N7) ; **D2** mots, aide, commandes de
  données, gardes (plus aucun « pas encore » dans `math-terminal/`), doc versée, clôture du
  chantier (reco) ; (b) une seule PR.

**Tests (rouges d'abord)** : la sonde devient `pnpm-math-complet.test.ts` (une ligne → la
réponse de l'Atelier, les mêmes enchaînements des deux côtés) ; garde : `session.ts` ne contient
plus « pas encore ». Revue : `code-reviewer` Opus (mathAST, correction des réponses). Pas de
migration, pas de données d'élèves.

### Réponses de David (2026-12-05, « je valide ») — NE PAS reposer

Q-D1 (a) une seule conduite sans écran, appelée par l'Atelier et `pnpm math` ; Q-D2 (a) commandes
de données refusées d'une phrase dans `pnpm math` ; Q-D3 (a) les phrases sans « dans l'atelier »,
partout ; Q-D4 (a) sous-commandes à un coup gardées ; Q-D5 (a) `.aide` de l'Atelier ; Q-D6 (a)
deux PR, **D1** (conduite commune, `pnpm math` branché, D-N1 à D-N7) puis **D2** (mots, aide,
données, gardes, doc versée, clôture).

## PR D1 — la conduite commune d'une ligne (2026-12-05)

Worktree `ubumaths-wt-registre-reference-d1`, branche `feat/registre-reference-d1`.

### Écriture

- **Trouvé en lisant le code** : la conduite (`runInput`, `calcul.ts`) se charge déjà sous `tsx`
  (essai réel) ; elle ne dépendait de la classe `Atelier` que par son TYPE. Donc pas de module
  neuf ni de déplacement : la conduite reçoit l'outil par un type, `calcul.ts` ne maigrit PAS de
  300 lignes (annoncé en phase 0, faux) — l'essentiel de Q-D1 (a), une seule conduite, est tenu.
- **`CalcHolder`** (`atelier/calc-holder.ts`, un type seul) : ce que la conduite demande à
  l'outil, sur le modèle de `DefinitionHolder` / `FigureHolder` ; `setPlotted` et
  `createDerivative` facultatifs (sans écran, rien) ; `screen` = l'Atelier lui-même (getter
  `Atelier.screen`), pour `.tabuler`, `.relever` (grille) et la carte `f⁻¹`. Sans `screen` :
  « .tabuler : seulement dans l'Atelier. », `.réciproque f` sans carte.
- **`LineSession`** (la session de la conduite, `atelier: CalcHolder`) ; `CalcSession` (la vue
  Calcul) l'étend avec `atelier: Atelier` : les 327 fichiers de tests ne bougent pas. Types
  élargis à `CalcHolder` dans `simulate`, `cross`, `compare`, `filter`, `listing`, `limit`,
  `piecewise-solve` (aucun changement de comportement).
- **`pnpm math`** : `runLine` → `runInput` pour toute ligne qui n'est pas une commande ;
  `holderOf(memory)` ; `describe` écrit l'objet comme sa carte (`u(n+1) = … avec u(0) = …`,
  `d : y = …`, `sur [0 ; 5]`). Retirés de `session.ts` : `RECURRENCE`, `CURVE_DEFINITION`,
  `SACK_ASSIGNMENT`, `notYet`, `defineStored`, la lecture des définitions. Les commandes passent
  encore par le registre seul (D2).
- **Changé sans demande** (la règle : l'Atelier fait foi) : `g(2)` → `2b` (avant
  `2b  (variables: b)`), `x^2 + 2x + 1` → `x^2+2x+1` ; `b <- 5` → « Pour définir « b », écris
  b = 5. » (avant : la phrase générale de `pnpm math`).
- **Tests** : `pnpm-math-complet.test.ts` (31, chaque ligne jouée des deux côtés, comparée mot pour
  mot), rouges avant le code (31 sur 31) ; `session.test.ts` B8 réécrit (les genres se
  définissent), B7/B10 suivent l'Atelier ; gardes `une-seule-lecture` (`pnpm math` passe par
  `runInput`, ne lit plus rien lui-même) et `dernier-etat-cache` remises d'accord. Suites
  `atelier`, `object-memory`, `math-terminal`, `mathAST/cli`, `differentiation` (11 756) et client
  `atelier` + `routes` (899) vertes ; `check:incremental` 0, cliquet tenu.
- **Revue `code-reviewer` Opus (2026-12-05)** : aucun bloquant, Atelier vérifié inchangé, `holderOf`
  essayé sous `tsx` (lois, mode, réciproque). Trois nits corrigés : la ligne d'une définition
  assertée (D-N1, D-N2), les phrases exactes de `ln x` et `(1 ; 2)` (D-N6). Reste pour D2 : la
  branche « seulement dans l'Atelier » (`screenOnly`) sans test, injoignable tant que les
  commandes contournent la conduite.
- `statistiques.md` couvre `simulate`, `compare`, `filter` : seuls leurs types ont changé
  (`CalcHolder`), ligne `Doc-inchangée:` dans le commit.

### Après D1 — défauts relevés, ajoutés à D2 (David, 2026-12-05 : « je te suis »)

Ce que `pnpm math` écrit d'un objet défini (`describe`, `math-terminal/session.ts`) :

1. `u(n+1) = 2u(n)` répond `… avec u(0) = 0` : le 0 est la valeur par défaut de la mémoire, pas
   une saisie → écrire « premier terme à donner : u(0) = … » (vérifier d'abord ce que dit la carte
   de l'Atelier).
2. `d = 5 km` répond `d = 5[km]` (écriture interne) → `d = 5 km`.
3. `A = (0;0)` répond `(0;0)` tel que tapé, mais `A` répond `A(0 ; 0)` → la même écriture.

Plus : tester la branche « seulement dans l'Atelier » (`screenOnly`, `calcul.ts`) dès que D2 rend
les commandes joignables par la conduite (nit de la revue de D1).

## PR D2 — les commandes par la conduite (2026-12-05)

Worktree `ubumaths-wt-registre-reference-d2`, branche `feat/registre-reference-d2`.

- **Commandes** : `runCommand` (`math-terminal/session.ts`) garde les mots de la session
  (`.objets`, `.supprimer`, `.renommer`, `.quit`) et les mots de l'ancien sac (`.def`, `.clear`…,
  Q-B5) ; tout le reste → `runInput`. Plus d'appel au registre dans `session.ts` (garde dans
  `une-seule-lecture.test.ts` : ni `execute`, ni `consoleContextOf`, ni « pas encore »).
  Changé, l'Atelier faisant foi : `.s` simplifie et `.h` est l'aide (raccourcis du catalogue, le
  registre les donnait à `solve` et `hash`) ; `.valeurs`, `.fonctions`, `.vars`, `.fns` → les
  listes de l'Atelier (avant : « Dans pnpm math, la liste des objets : .objets ») ; `.parse` sans
  sa ligne « LaTeX: » ; `.résoudre 2+2` → la phrase de l'Atelier.
- **Q-D2** : `SCREEN_COMMANDS` (`calcul.ts`) — `simulate`, `frequency`, `samples`, `cross`,
  `filter`, `compare`, `survey`, `export` ; sans `screen`, refus « .simuler : seulement dans
  l'Atelier. » AVANT tout contrôle d'argument. **Trouvé** : depuis D1, les simulations marchaient
  déjà sans écran (types élargis à `CalcHolder`) ; la décision (a) est appliquée telle quelle,
  le point est rapporté à David. `.exporter` ajouté (« il télécharge l'historique », faux sans
  écran). `.tabuler` sans grille : le tableau du registre en texte (`tabulationText`, par
  `executeTyped` pour la virgule de `pas 0,5`), comme avant D1. Une loi sans écran : la phrase
  puis E, V, σ (`result.output`), comme avant.
- **Q-D5** : `studentHelpText(engine, hidden)` ; la conduite passe `SCREEN_COMMANDS` quand il n'y
  a pas d'écran ; `session.ts` y met devant les mots de la session (`.aide` seule).
- **Q-D3** : sans lieu, Atelier compris — `vaut déjà 2 : efface a avant.` / `: retire « a=1 »…`
  (`context-arguments.ts`), couples et ensembles (`decimal-comma.ts`), `.tabuler` d'un nom
  absent (`tabulation.ts`), `« z » n'existe pas.` (`context-reciprocals.ts`, `reciprocal.ts`,
  `engine.ts`), la phrase de l'ensemble d'une réciproque (`context-sets.ts`). Gardent « dans
  l'atelier » : la grille (`formula.ts`), `.relever` (`survey.ts`), Python (`to-python.ts`),
  les constructions (« pas encore dans l'atelier »).
- **Défauts de `describe`** : (2) une grandeur s'écrit comme sa réponse, `d = 5 km`,
  `t = 2 h 30 min`, `w = 90°` ; (3) un point à coordonnées `A(0 ; 0)` à la définition et dans
  `.objets` ; un point construit garde `I = milieu(A, B)`. Vu en essayant `pnpm math` pour de
  bon : `.valeurs` de l'Atelier écrivait aussi `d = 5[km]` → `unitsWritten` (`listing.ts`),
  commun aux deux. (1) **Non changé, vérifié** : la carte
  de l'Atelier montre `u(0) = 0` dans son champ et le calcul s'en sert (`u(5)` → `0`) ; écrire
  « premier terme à donner » serait faux. Rapporté à David.
- **Tests** : `commandes-par-la-conduite.test.ts` (37) ; rouges sur `origin/main` : 26 sur 37 (les
  11 verts étaient déjà pareils : sac, `.mode`, lois, construction, récurrence…). Neuf tests
  de `session.test.ts` / `pnpm-math-complet.test.ts` remis d'accord avec l'Atelier ; phrases
  Q-D3 dans dix fichiers de tests. Suites `atelier`, `object-memory`, `mathAST/cli`,
  `math-terminal`, `differentiation` : 11 793 verts.
- **Doc** : `docs/systeme/pnpm-math.md` (commandes, écran seul, phrases sans lieu ; la section
  « ce qui reste à l'étape D » retirée), `atelier.md` (`calcul.ts`, phrases), `atelier-syntaxe.md`,
  `mathast/README.md` (phrase).
- **Clôture du chantier — recomptage** : étapes A, B, C, D toutes mergées (D2 une fois mergée).
  **Reste une promesse hors découpage** : « retirer l'arrondi du registre (Q5), qui revient à ce
  chantier, plus tard » (2026-12-02, après K0 de « calc » ; défauts de `decimal` vus par sa
  revue, non inscrits). Question posée à David avant d'archiver le journal.

### PR D2 — revue `code-reviewer` Opus et réponses de David (2026-12-05)

- **Revue** : aucun bloquant. Corrigés : test Atelier de `.valeurs` (`5 km`, `2 h 30 min`, `90°`,
  `(3/4) km`) ; phrases « pas encore dans l'atelier » des constructions, que `pnpm math` atteint
  → sans lieu (« « médiatrice » ne se construit pas encore. », « L'intersection d'une fonction et
  d'un cercle ne se calcule pas encore. », point_sur d'une conique, argument nommé inconnu,
  courbe implicite) ; coordonnées coupées sur le « ; » hors parenthèses (`C(sqrt(2) ; 1)`) ;
  `.limite`, `.signe`, `mediatrice` ajoutés aux tests joués des deux côtés ; refus
  `SCREEN_COMMANDS` placé sous `const name`. `.résoudre 2+2` (phrase de lecture trompeuse) →
  **V216** au registre des écarts.
- **Réponses de David (« je valide » mes recos) — NE PAS reposer** : commandes de données
  refusées sans écran (Q-D2 tenue, même si elles marcheraient) ; `avec u(0) = 0` laissé (valeur
  de la carte, le calcul s'en sert ; un « en attente » serait un écart de l'Atelier) ; le retrait
  de l'arrondi du registre (Q5) sort du chantier, futur chantier ; chantier clos avec D2, journal
  archivé ; fichiers de sonde et worktree jetable retirés.
