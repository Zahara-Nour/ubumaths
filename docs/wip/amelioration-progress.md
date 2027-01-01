# amelioration — pistes d'amélioration du site

## Reprendre ici

_Mis à jour le 2026-12-31, piste 6 (`/cours/[token]` lent sur mobile) en PR._

- **État** : PR 1, 2 et 3 en prod ; workflow `web-vitals.yml` réactivé le 2026-12-20, premier relevé #4362 (3 409 mesures, 28 j) : LCP p75 3,1 s, FCP 2,3 s, INP 104 ms, CLS 0,026, TTFB 274 ms ; #2094 (Speed Insights) fermée par le relevé
- **`NAV`** (temps des changements de page) : #4366 mergée le 2026-12-20, migration appliquée en prod ; en prod depuis la 0.175.0 ; relevé #4947 (2026-12-31) : `NAV` p75 922 ms, vert ; chantier clos (journal `docs/archive/wip/web-vitals-nav-progress.md`)
- **Piste 6** (choisie par David le 2026-12-31) : `/cours/[token]` FCP mobile 3,9 s ; cause mesurée : liens de série de 3 400 car. écrits deux fois (page de 209 Ko) ; adresse courte `/cours/<jeton>/serie/<id>` validée, phase 0 validée, branche `perf/cours-liens-series`
- **Prochaine action** : merger la PR de la piste 6 ; après `deploy:prod` (David), relevé de `/cours/[token]` sur mobile ; puis pages suivantes de #4362 : `/automaths/test` (LCP 4,1 s), `/grand-prix/[id]` (6,0 s), `/dashboard` (4,8 s), `worksheets/[id]` (INP 852 ms), INP de `/auth/login` et `/auth/register`
- **En attente de David** : ouvrir le site dans Safari et Firefox pour voir si des lignes arrivent (la table n'enregistre pas le navigateur)
- **Lié** : écart L213 (Web Vitals par `POST /api/errors/log`, ~5 appels à la base par envoi), lot `erreurs-charge`, autre session
- **Tranché** : ne rien payer à Vercel ; table anonyme chez nous, lecture admin seul, 90 jours, Q1 à Q4 validées ; une ligne par visite et par indicateur, envoyée au premier passage en arrière-plan (David, 2026-11-21) ; le reste inchangé, cf. sections ci-dessous
- **Pièges en cours** : pour lire la table en PR 3 : l'accueil est `/(public)`, pas `/` ; lire sans ordre d'arrivée ; TTFB et CLS suivent la définition de Google (pas celle du journal des erreurs) ; pas de CLS sous Safari ; le CLS est rattaché à la page affichée à l'envoi ; pages d'admin et `/dev` absentes ; page de moins de 10 mesures = « peu fiable » ; le serveur ne peut insérer que `route`, `metric`, `value`, `device_type` ; le projet Vercel s'appelle `chiphre` (`.vercel/project.json` garde l'ancien nom)
- **Worktree / branche** : `ubumaths-wt-amelioration-liens-series` · `perf/cours-liens-series` ; jeton d'essai local `LocalEssaiSerie2` (classe `4444…`, base locale) à retirer au merge

## Temps des changements de page (`NAV`) : phase 0 (2026-12-20, validée)

**Validé par David le 2026-12-20** (« je te suis », en réponse à « Valides-tu Q2 (b), Q3 1 s / 3 s et Q4 (a) ? ») : Q2 (b), **une seule mesure `NAV` par visite, tirée au hasard** parmi les changements de page de la visite (pas de parcours reconstituable, cf. registre : « ni identifiant de visite ») ; Q1 sans objet ; Q3 bon ≤ 1 s, mauvais > 3 s ; Q4 (a), fin = page montée avec ses données du serveur. Chantier : worktree `web-vitals-nav`, journal `docs/wip/web-vitals-nav-progress.md`.

**Constat** (vérifié dans `web-vitals-mesures.ts` et `+layout.svelte`) : LCP, FCP et TTFB ne
mesurent que la page d'arrivée d'une visite ; une page ouverte par un clic dans le site n'est
jamais chronométrée. INP couvre les clics, mais une seule valeur (la pire) par visite ; le CLS
est rattaché à la page affichée à l'envoi.

**Proposition** : un indicateur à nous, `NAV`, dans la même table : le temps entre le début d'un
changement de page interne (`beforeNavigate`) et l'affichage de la nouvelle page (`afterNavigate`
puis le rendu suivant), rattaché à la page d'arrivée. Ce n'est pas un indicateur de Google.

### Comportements

- **Nominal** : un élève sur son tableau de bord clique « Mon travail » ; la page s'affiche
  1,2 s plus tard → une mesure `NAV` = 1 200 ms sur la route de « Mon travail », envoyée avec
  les autres au premier passage de l'onglet en arrière-plan.
- **Préchargement au survol** (`data-sveltekit-preload-data="hover"`) : données déjà là, `NAV`
  très court ; on le garde, c'est ce que vit l'élève.
- **Limites** :
  - navigation annulée (rechargement après une mise à jour du site, `cancel()`) : rien ;
  - deux clics rapides : seule la dernière navigation compte, depuis son propre début ;
  - seule l'adresse change, pas la page (`?onglet=…`, `#ancre`) : rien (même route et même
    chemin) ; même route avec un autre identifiant (`/grand-prix/A` → `/grand-prix/B`) : compté ;
  - onglet passé en arrière-plan pendant la navigation : écarté (comme le LCP) ;
  - pages d'admin et `/dev` : non comptées ; plus de 10 minutes : écarté ;
  - page qui affiche un squelette puis charge ses données elle-même (`onMount`) : `NAV` s'arrête
    au squelette (cf. Q4).
- **Erreur** : arrivée sur une page d'erreur (route inconnue) : rien ; envoi refusé ou perdu :
  perdu, pas de nouvel essai (comme aujourd'hui).

### Questions pour David

- **Q1, combien de mesures par visite ?** Un élève qui fait 15 changements de page en 20 min.
  (a) toutes, dans la limite de 20 par envoi ; (b) une par page, la première (s'il ouvre trois
  fois « Mon travail », une seule mesure) ; (c) seulement la plus lente de la visite.
  Recommandation : (b), qui ne surpondère pas l'élève qui fait des allers-retours.
- **Q2, question d'accès : qui pourra lire quoi, qu'il ne pouvait pas lire avant ?** L'admin
  seul, comme aujourd'hui. Mais les mesures d'une même visite partent ensemble : l'admin pourrait
  reconstituer « une visite anonyme, entre 10 h et 11 h, est passée par le tableau de bord, puis
  Mon travail, puis le Grand Prix ». Aujourd'hui, il ne voit au plus que la page d'arrivée et
  celle du pire clic. Dans une petite classe, à l'heure près, ce parcours peut désigner un
  élève. (a) on l'accepte (admin seul, 90 jours) ; (b) on ne garde qu'une mesure `NAV` par
  visite, tirée au hasard (pas de parcours, mais moins de mesures) ; (c) chaque mesure part seule,
  au moment de la navigation (pas de parcours dans un même envoi, mais beaucoup plus d'appels au
  serveur, cf. écart L213).
- **Q3, nos seuils**, puisque Google n'en donne pas : proposition « bon » ≤ 1 s, « mauvais »
  \> 3 s (au-delà d'une seconde, l'élève sent qu'il attend). Exemple : 1,2 s = 🟠.
- **Q4, quand la page est-elle « affichée » ?** (a) quand la nouvelle page est montée avec ses
  données du serveur (simple, et fiable sur toutes les pages) ; (b) quand son contenu final est là,
  données chargées après coup comprises (il faudrait qu'une page sur deux signale elle-même
  « j'ai fini »). Recommandation : (a), avec la limite écrite dans le relevé.

### Découpage proposé (une PR)

Migration additive (`NAV` ajouté à `web_vital_samples_metric_check`, rollback en commentaire) ;
`db:types` ; collecte (`web-vitals-mesures.ts`, `+layout.svelte`) ; réception (Zod, bornes) ;
relevé (colonne `NAV`, seuils de Q3) ; doc `core-web-vitals.md` (y compris la limite
« page d'arrivée seule » des indicateurs de Google). Tests d'abord : collecteur (nominal, limites
ci-dessus), réception (`NAV` accepté, bornes), intégration (insertion refusée sans la migration).
Agents : implémentation dans la session (Sonnet pour la revue), puis `code-reviewer` +
`security-auditor` (Opus) : données d'élèves et API.

## N° 26 — mesurer un segment en posant la règle : phase 0 (2026-11-12, validée)

Ligne n° 26 de `outils-manquants.md` (CP-035, CE1-044). Aucun début ailleurs (vérifié le 2026-11-12 :
branches, PR, journaux de `docs/wip`, `docs/archive/wip` et des worktrees). Aujourd'hui : modèles à règle
**dessinée** sous le segment (CP lot B2 « Mesure avec la règle », 0 au début ; CE1 `01-mesure-a-la-regle`,
départ 1 à 4, et « entre [_] et [_] cm »). Briques existantes : `mesure AOB` (angle tracé, l'élève pose le
rapporteur et tape la mesure, `construction/measure.ts`) et la règle graduée posée (outil `regle`,
`segment AB = 6 cm`, ADR 0036 : 1 unité de la figure = 1 cm).

**Comportements proposés** (sur le modèle de `mesure AOB`) :

- **Nominal** : `verifier: mesure AB` dans une ` ```figure-a-completer ` sur papier uni ; le segment [AB]
  est tracé. Palette : Règle graduée seule. L'élève pose la règle (0 et direction aimantés aux points,
  comme aujourd'hui) puis tape la longueur dans la case sous la figure (« Longueur du segment [AB] »,
  unité affichée à côté). Juste : la longueur exacte, calculée sur la figure. La règle posée entre
  dans la réponse mais n'est pas notée (comme les repères du rapporteur).
- **Limite** : règle non posée et longueur juste → juste (on ne note que le nombre) ; plusieurs règles
  posées → aucune incidence ; rien tapé → vide ; règle posée seule → « Tape la longueur du segment [AB]. »
- **Erreur de l'élève** : « Le segment mesure 6 cm, pas 7 cm. » ; si la dernière règle posée longe [AB]
  avec A sur une graduation autre que 0 et que le nombre tapé est la graduation lue en B → « Le 0 de la
  règle doit être sur A : le segment mesure 6 cm, pas 7 cm. » (l'erreur type du CP).
- **Erreurs de l'auteur** : quadrillage ; A ou B absent, invisible ou hors de la fenêtre ; [AB] non tracé ;
  longueur pas entière dans l'unité de la case ; plus longue que la règle (`rulerLengthOf`) ; `outils:`.
- **Correction** : la règle posée en A le long de [AB], 0 en A, et la longueur codée.

**Questions** :

- **Q1 — Écriture** : `mesure AB` (deux points = segment, trois = angle) ? Reco : oui.
- **Q2 — Unité** : `mesure AB` en cm entiers (CP, CE1) ; `mesure AB en mm` pour les mm entiers (CE2 et
  après) ? Reco : oui, cm entiers seuls d'abord, mm dans la même PR s'il ne coûte rien.
- **Q3 — Message « le 0 doit être sur A »** (règle mal posée détectée) ? Reco : oui.
- **Q4 — Énoncé PDF** : la figure imprimée a une largeur fixe (`FIGURE_WIDTH_CM`,
  `figure-typst.ts:130`), donc 1 unité ≠ 1 cm sur papier : une vraie règle lirait une autre longueur.
  (a) imprimer à l'échelle 1 unité = 1 cm quand la figure a un `mesure AB` (fenêtre ≤ largeur utile) ;
  (b) imprimer la règle posée, comme le rapporteur posé ; (c) rien, l'énoncé PDF ne sert pas à mesurer.
  Reco : (a) — c'est le geste réel ; risque : l'impression « ajuster à la page ».
- **Q5 — Pas de variante « règle posée »** (règle déjà posée, à lire) : les modèles à règle dessinée la
  couvrent déjà. Reco : pas de variante. Pas de « entre [_] et [_] cm » non plus (idem).
- **Q6 — Modèles** : l'outil ici ; les modèles (un par niveau, CP-035 et CE1-044) aux sessions
  `questions-*`, ligne dans « Contenu restant » de `outils-manquants.md`. Reco : oui.

**Décisions de David (« je te suis », 2026-11-12)** : recos suivies — Q1 `mesure AB` ; Q2 cm entiers,
`en mm` dans la même PR s'il ne coûte rien ; Q3 message « le 0 doit être sur A » ; Q4 (a) PDF à l'échelle
1 unité = 1 cm (PR 2) ; Q5 ni variante « règle posée » ni « entre … et … » ; Q6 modèles aux sessions
`questions-*`.

Découpage prévu : une PR (parseur, juge, case, correction, doc `questions.md`/`ubumark.md`, tests rouges
d'abord), une 2e si Q4 (a). Revue : `code-reviewer` en `model: opus` (correction des réponses).

**PR 1 (#2606, mergée le 2026-11-12, CI verte)** : `mesure AB` / `mesure AB en mm` →
`SegmentMeasureCheck` (kind `mesure_segment`, `verifier: mesure_segment` refusé) ; juge
`construction/segment-measure.ts` ; case « Longueur du segment [AB] » sous la figure (réponse `…|mesure(6)`,
comme l'angle) ; règle sans ‹ › ni clavier ; correction : règle posée en A + longueur écrite ; énoncé masqué :
`mesure AB` reste, points calculés en coordonnées ; fiche « Mesurer un segment » du catalogue ; doc
`questions.md`, `ubumark.md`. Tests rouges d'abord (juge, parseur ; masquage vérifié rouge sans le
changement), puis verts : serveur 19 947, composants figure 90. `mesure AO` (ancien cas refusé du test de
l'angle) est désormais un segment : remplacé par `mesure A`.

**PR 2 (#2611, mergée le 2026-11-13, CI verte)** : énoncé PDF à l'échelle 1 unité = 1 cm. **Décision de David du 2026-11-12** (question posée : la figure à 1 cm, souvent 10 à 12 cm, ne tient pas dans une colonne de fiche de ~8,7 cm, et le générateur ne connaît pas la place) : **1 cm si ça tient, sinon réduite comme les autres figures**, jamais de débordement (écartés : erreur d'auteur au-delà de 8 cm ; toujours 1 cm quitte à déborder). `figure-typst.ts` : deux canevas, `#layout` + `measure` choisissent à la compilation (`atRealScale`). Tests rouges d'abord (4 sur 6), verts ; compilation réelle par `scripts/fiches/compile-prod.mjs` (A4 : [AB] = barre témoin de 6 cm ; 2 colonnes et colonne de 8 cm : réduite). Ligne 26 de `outils-manquants.md` passée en « Livré », modèles CP-035 / CE1-044 dans « Contenu restant aux sessions questions ».

## Élèves actifs pour les mesures (#2598, mergée le 2026-11-12)

- Origine : les mesures faites à la main sur `profiles` entier comptaient 82 élèves dont 2 actifs
  (au passage d'année, l'archivage met les adhésions de 2025-2026 en `archived`).
- **Phase 0 validée par David** : élève actif = élève réel (`is_test` faux, ajouté en cours de route,
  validé) membre `active` d'au moins une classe ; élèves hors-classe **exclus** (cas réel : élève
  approuvé jamais placé dans une classe — marginal, et indiscernable en base d'un ancien élève).
  Fonction `active_student_ids()` (`security invoker`, réservée à `service_role`) ; question
  d'accès : personne ne gagne rien. Définition dans `CONTEXT.md`.
- Test `tests/integration/eleves-actifs.test.ts` : 7 rouges sans la migration (`PGRST202`), puis le
  cas « élève de test » rouge sur la première version ; 9 verts (cas « archivé ici, actif là » ajouté
  sur remarque de revue). Migration appliquée en local (psql sous verrou).
- `security-auditor` : aucun finding bloquant (ACL vérifiée en local : `service_role` et `postgres`
  seuls ; `security invoker`, `search_path` vide). `code-reviewer` : rien de bloquant.

## Élèves actifs : rôle de lecture seule et types (#2600, mergée le 2026-11-12)

- Après le `db:migrate` de #2598, l'outil Supabase en lecture seule (`supabase_read_only_user`) est
  refusé (42501) : la phase 0 le donnait pour usager, à tort (il n'est pas `service_role`).
  **David : ouvrir l'exécution à ce rôle** — il lit déjà toutes les tables, rien de gagné.
- Migration `20261112154105` (GRANT seul, rollback en commentaire). Test : `postgres` local ne peut
  pas `set role supabase_read_only_user` → on lit `has_function_privilege` ; rouge sans la
  migration, 10 verts avec. `db:types` depuis la prod (la fonction y est) ; cast `as never` retiré.

## Lot mineur de Dependabot (#2577, mergée le 2026-11-12)

- Reprend #2537 (53 montées), rebasé sur main (#2571 compris). **Hors du lot** : typst.ts (refus du
  2026-10-12, désormais `ignore` dans `.github/dependabot.yml`) ; typescript-eslint (épinglé 8.71.0),
  eslint-plugin-svelte, globals : leur montée change la config ESLint → cache entièrement invalidé →
  Lint à froid coupé à 30 min (vu sur #2537 et au 1er passage de #2577 ; dossier par dossier, ESLint
  n'est pas plus lent). Local : `pnpm lint` à froid meurt à court de mémoire (exit 134) à 15 min.
- **bits-ui 2.20** : le déclencheur d'un `Select` a le rôle `combobox` (15 fichiers de tests passés de
  `button` à `combobox`). Une combobox ne tire pas son nom de son contenu : `MySelect` sans
  `placeholder` ni `triggerAriaLabel` n'avait plus de nom (glossaire) → nom par défaut = valeur
  affichée. Doc : `docs/pratiques/composants-ui.md`.
- **svelte 5.57.3** refuse `$props<T>()` (6 fichiers) ; **MathLive 0.111.4** retire `url()` de
  `\htmlStyle` (témoin de la sonde d'historique : `color:zzevil`) ; lockfile dédoublonné
  (`@codemirror/view` en double cassait les types des éditeurs).
- `wrapDynamicImport` dans les logs des tests navigateur : bruit, sans échec associé.
- Reste : majeures #2075 (brevo 3 → 6), #2074 (blockly 12 → 13), #1667 (SvelteKit 3, alertes faibles
  96, 97, 100, 101) ; #2191 ouverte ; alerte 103 (deepmerge) sans correctif amont.

## Onglet resté ouvert pendant un déploiement (2026-11-11)

- **Erreur `/dev/modeles`** (`reading 'id'`, 5 fois le 2026-11-11, admin) : onglet chargé avant 0.81.0
  (clé `sheet.row.id`) ; #2533 a changé la forme des fiches (`{ key, sheet: { row } }`). Le
  rafraîchissement horaire du jeton (`invalidate('supabase:auth')`) rechargeait les données du NOUVEAU
  serveur dans l'ANCIEN code. Preuve : build local de v0.81.0, ligne 5 identique à la prod, colonne
  780 = clé du `{#each}` ; la version d'avant #2533 y lit `sheet.row.id`. Code actuel sain.
- **Mesure** (`error_logs`, 30 j, 113 lignes `client_js`) : prof 49, admin 20 (vos onglets), visiteurs
  33 (~12 imports ratés après déploiement), élève 11 (un compte, `ResizeObserver` seulement). **Aucun
  élève touché.** Rafales toutes les ~59 min : `invalidateAuth()` importe `$app/navigation` à la
  demande, fichier supprimé par le déploiement → « Unhandled Promise Rejection ».
- **Kit 2.70.3** : `updated.check()` seulement après un échec de chargement ; rien avant.
- **Phase 0 validée par David (« je te suis », sur mes deux recommandations)** : `version.pollInterval`
  5 min ; rafraîchissement horaire sauté si nouvelle version (`checkAppVersion`, `version.json` sans
  cache ; illisible → comme avant) ; `beforeNavigate` → chargement complet sur lien et
  Précédent / Suivant, jamais sur `goto` ni formulaire. Connexion / déconnexion : pas de garde de
  version (le compte change), import en échec → `location.reload()`.

## Piste 4 — CI instable : bilan (2026-11-11, aucune PR)

- Les 7 issues « Nightly CI triage » ouvertes (#1622, #1801, #1851, #2006, #2044, #2072, #2502)
  décrivaient surtout « Browser connection was closed » en fin de shard navigateur.
- Déjà corrigé par #2480 (chantier `ci-navigateur-plante`, mergée le 2026-11-08 à 19 h 59 UTC) :
  GC forcé de Chromium après chaque fichier. #2502 est un run de 19 h 50, d'avant le correctif.
- Depuis #2480 : 223 runs `Code Quality` (toutes branches), 20 échecs, **0** de cette signature.
  Les échecs : 3 DNS `apt-get` (corrigé par #2556), 4 bumps Dependabot, 7 Lint, et des tests
  réellement rouges sur leur branche, corrigés avant le merge.
- Les 7 issues ont été fermées avec ce bilan. À rouvrir si `expect.poll` (`page-demo-lexique`,
  `page-demo-editeur`) ou le timeout de `forfait-palotin` reviennent sur `main`.

## Pistes proposées au départ (2026-11-09)

David a demandé des idées d'amélioration du site ; il a choisi de commencer par la connexion (1).
Le reste n'est pas commencé. Sources : relevé Web Vitals #2094, issues ouvertes, `docs/wip/`.

1. **Ce que vivent les élèves en premier** : connexion lente (→ traitée, sections suivantes) ;
   Atelier affiché en 4,3 s (17 mesures, MathLive + moteur chargés d'un bloc) ; `/automaths`
   lent à répondre aux clics, 648 ms (2 mesures, à confirmer).
2. **« Mon cours »** (`/cours/[token]`, 85 mesures sur 210) : une fiche distribuée apparaît à trois
   endroits (Mon travail, onglet Fiches, cahier de texte), point mis de côté dans #1788 (ouverte)
   en attendant un vrai chapitre — il existe depuis le 2026-09-14. Même issue : objectif
   réinséré en double, pas d'unicité `chapter_id` (migration).
3. **Voir où les élèves bloquent** (réponses d'élèves) : gros chantier, RGPD ; phase 0 d'abord.
4. **Confort de développement** : test de CI qui échoue au hasard (navigateur qui plante en fin
   de lot) → 7 issues « Nightly CI triage » ouvertes ; #71 et #74 (mots de passe des comptes de
   prod à changer, David) ; #2191 (bumps risqués) ; tri des ~100 journaux de `docs/wip/`.
5. **Contenu** (`outils-manquants.md`) : n° 26 (règle graduée posée par l'élève), n° 24
   (corrigé PDF des gestes de tracé).

## Diagnostic de la connexion lente (2026-11-09)

Relevé #2094 : `/auth/login` LCP 5,8 s, TTFB 2,4 s au p75 (10 mesures).

- La page est légère (une vérification de session, aucune requête pour un visiteur).
- Mesuré en prod au `curl` : 1er appel 2,4 s, suivants 0,12-0,16 s ; `/dashboard` → 303 vers la
  connexion : 4,0 s au 1er appel, puis 0,07-0,17 s. → **démarrage à froid** de la fonction Vercel.
- Tout le site tient dans **une seule fonction** (~78 Mo sur une build locale du 19 octobre).
- Les connexions lentes de `error_logs` tombent à 7 h 11, 7 h 41, 8 h 06 (Paris) : le premier
  élève du matin paie le réveil, et la connexion est presque toujours la première page vue.
- Notre propre suivi (`initWebVitals`) enregistrait des valeurs absurdes pour un onglet ouvert
  en arrière-plan (« LCP 221 489 280 ms » le 2026-11-08) → PR 1.

## Pistes, dans l'ordre recommandé

1. **PR 1 (#2512, mergée)** : écarter FCP/LCP mesurés après le passage en arrière-plan.
2. **Fluid compute** sur Vercel : activé depuis longtemps (David, précisé le 2026-11-10 : rien à voir avec les gains de 0.80.0). Sur Hobby, le préchauffage garanti
   est réservé aux offres payantes : le réveil du matin reste probable.
3. **Alléger le démarrage du serveur** : build fraîche (`pnpm build`), mesurer ce que chargent
   `hooks.server.ts` et ses dix handles, ne charger les gros modules qu'à la demande.
4. Ping planifié à 7 h 30 en semaine : dernier recours (masque le symptôme).

## PR 2 — démarrage du serveur (2026-11-09)

Mesuré sur une build locale (`pnpm build`), fonction `catchall.func` lancée telle que Vercel la
lance (`new Server(manifest)`, `init`, puis `respond`), Mac mini M6 : les durées sont à
multiplier sur Vercel (CPU plus lent, disque froid), le nombre de fichiers lus ne change pas.

| Mesure                                       | Avant                | Après              |
| -------------------------------------------- | -------------------- | ------------------ |
| Modules chargés par `init` (hooks)           | 826 (7,5 Mo)         | 217                |
| Durée import + `init` (médiane de 7)         | ~155 ms              | ~48 ms             |
| `/dashboard` sans session (303), 1re requête | 854 modules, ~637 ms | 30 modules, ~20 ms |
| `/auth/login`, 1re requête                   | ~70 ms               | ~58 ms             |
| Taille de la fonction                        | 88 Mo                | 83 Mo              |

- **jsdom** (~650 modules, ~110 ms sur 155) : `hooks.server` → `errorMonitoring` →
  `notifications` → `sanitization` → `isomorphic-dompurify`. Désormais `notifications.ts` importe
  `./sanitization` à l'écriture d'une notification seulement. Test :
  `notifications-chargement-paresseux.test.ts` (rouge sans le changement).
- **date-fns** : laissé externe en SSR, Node chargeait les barrels `date-fns` et `date-fns/locale`
  (826 fichiers). `ssr.noExternal: ['date-fns']` dans `vite.config.ts` : élagué comme côté client.
- **Reste, hors PR** : les composants markdown assainissent en SSR avec `isomorphic-dompurify`
  (`$lib/utils/sanitize.ts`, synchrone) : jsdom se charge à la première page qui en rend. Le
  remplacer côté serveur par un DOM plus léger serait un autre chantier. Pages connectées non
  mesurées (il faut une session).

## Après le déploiement 0.80.0 (2026-11-09)

Mesure au `curl`, 17 h 36, 43 min après le déploiement (instance froide non garantie) :

| Appel                    | Avant (même méthode) | Après                                                                            |
| ------------------------ | -------------------- | -------------------------------------------------------------------------------- |
| `/auth/login`, 1er appel | 2,4 s                | 1,71 s                                                                           |
| `/auth/login`, suivants  | 0,12-0,16 s          | 0,12 s                                                                           |
| `/dashboard` (303)       | 4,0 s (1er appel)    | 0,69 s, mais juste après `/auth/login` : instance déjà réveillée, pas comparable |

Un seul échantillon : à confirmer par un réveil du matin et par le TTFB p75 des web vitals.

Réveil du matin, 2026-11-10 à 5 h 41 (nuit sans élèves) : `/auth/login` **0,31 s** au 1er appel,
puis 0,11 et 0,09 s ; `/dashboard` 0,23 s juste après. Avant : 2,4 s. On ne peut pas savoir au
`curl` si l'instance était vraiment froide.

2026-11-10 à 12 h 04, ni élèves ni David depuis plusieurs heures : `/auth/login` **0,73 s** au
1er appel (connexion TCP 0,01 s), puis 0,11 et 0,08 s ; `/dashboard` 0,23 s juste après. Le
1er appel est nettement plus lent que les suivants : c'est bien un réveil, et il coûte 0,7 s
au lieu de 2,4 s. Fluid compute était déjà activé lors de la mesure à 2,4 s : le gain vient du déploiement 0.80.0,
vraisemblablement de #2515.

## Piste 1 suite — Atelier et Automaths (diagnostic du 2026-11-10, rien de modifié)

Sources : Speed Insights #2094 (Atelier 17 mesures, Automaths 2), `error_logs` de prod (60 j),
`curl` et Playwright sur la prod (Mac mini, réseau rapide ; le bridage réseau n'a pas pris).

**Automaths : déjà traité par le chantier `automaths-apercus` (#2376, en prod 0.70.0 le
2026-11-04 à 12 h 29 ; journal : `docs/archive/wip/automaths-apercus-progress.md`).**

- ⚠️ Premier diagnostic faux : il mélangeait les logs d'avant et d'après 0.70.0. Relu après
  0.70.0 : **aucun** « Slow request » sur `/automaths`, **aucune** tâche longue ni INP lent.
- Les lenteurs restantes de `/api/questions/templates/all` et `/automaths/test` tombent toutes
  le 2026-11-06 vers 13 h, avec 41 requêtes lentes sur tout le site en une heure : incident
  général, pas Automaths.
- Reste mineur : la liste publique pèse 11 Mo bruts (1,7 Mo compressés, 2 131 modèles), dont
  `test_specs` = 31 % (3,5 Mo), a priori inutile au catalogue, au panier et au test (à vérifier).
- Les relevés Speed Insights de #2094 (2 mesures Automaths) datent en partie d'avant 0.70.0.

**Atelier : peu de données, cause probable le poids du JavaScript.**

- 1,7 Mo de JS en 199 fichiers (accueil : 0,3 Mo, 86 fichiers) ; la zone de l'atelier reste
  vide tant que tout n'est pas chargé (`opened` = null au rendu serveur).
- `error_logs` : ~6 visites lentes réelles en octobre (FCP 3,4-3,7 s, LCP 3,4-5,0 s), rien
  depuis le 2026-10-28. Les FCP/LCP absurdes (382 604 ms) = onglet en arrière-plan (#2512).
- ⚠️ Bug de notre suivi : le même INP est renvoyé plusieurs fois (616 ms ×15, 304 ms ×9) :
  les comptes d'INP de `error_logs` sont gonflés.

## PR 3 — liste des modèles sans `test_specs` (2026-11-10)

- Décision de David : retirer `test_specs` de la liste publique, avec un type dédié.
- `+server.ts` : colonnes listées (`TEMPLATE_COLUMN_LIST`) au lieu de `*`, garde de compilation
  (`ForgottenColumn`) vérifiée en retirant `delay` : `check:incremental` échoue en la nommant.
- `CatalogueTemplate = Omit<QuestionTemplate, 'testSpecs'>` pour `questionTemplatesCache` ;
  `check:incremental` = 0 erreur sans autre changement : aucun lecteur du cache ne lisait
  `testSpecs`. Test `@ts-expect-error` dans le test du cache.
- Vérifié en local avec la vraie liste de prod sans `test_specs` (8,45 Mo au lieu de 11,2 Mo),
  injectée à la place de l'API : catalogue rangé, rubrique « ordre » avec aperçus, panier.
- Vu au passage, sans lien (même rendu en prod) : les choix du QCM « Comparer deux nombres
  entiers » s'affichent `$$<$$` en brut dans le catalogue et le panier.
- Mergée le 2026-11-10 (#2532), revues sans bloquant.
- **Revue de code** : le cache garde les lignes brutes (snake_case) ; le type refuse `testSpecs` et
  `test_specs`, la vraie protection est la liste de colonnes (commentaire et doc corrigés).
- **Bug ancien découvert, non corrigé** : le générateur lit `template.exerciseInstruction`
  (`instance-generator.ts:1348`) mais le cache n'a que `exercise_instruction` : les 19 modèles
  publiés qui ont une consigne d'exercice la perdraient dans Automaths (panier, test). Correctif
  probable : `mapDbTemplateToForm` à la lecture du cache. Pas encore vu à l'écran.
- **Revue de sécurité** (hors PR, déjà vrai avant) : `created_by` sort publiquement (UUID du seul
  auteur, l'admin) ; la policy anon « Anon can view published templates » laisse lire toutes les
  colonnes des modèles publiés par PostgREST, `test_specs` compris : la PR allège la réponse,
  elle ne cache rien. Protéger des colonnes = migration à part.

## Consigne d'exercice (2026-11-10)

But du champ (David) : consigne partagée par toutes les variations, affichée **une seule fois**
dans un PDF pour les questions du même genre. Jamais fait : le seul PDF qui la lit
(`serie-automatismes.ts:452-456`, ajouté le 2026-09-28) la colle devant CHAQUE question ; le PDF
du panier Automaths n'existe pas (« Fonctionnalité à venir »).

- **PR 4** (#2534, mergée le 2026-11-10, revue sans bloquant) : cartes Automaths. Cause : le cache garde les lignes de la base
  (`exercise_instruction`), le générateur lit `exerciseInstruction`. Correctif :
  `mapDbTemplateToForm` dans `questionTemplatesCache`. Test de rendu
  `catalogue-consigne.svelte.test.ts` (rouge avant). Vu à l'écran avec la liste de prod :
  « Calcule. » sur les « Table d'addition' ».
- **PR 5, décisions de David** : (1a) dans une série qui mélange des modèles, chaque consigne une
  fois au début de chaque groupe de questions CONSÉCUTIVES qui la partagent ; placée **au début
  de l'exercice** (première ligne du groupe), le titre de l'exercice (donné par le prof) inchangé.
- **PR 5, phase 0 validée le 2026-11-10** (branche `feat/amelioration-consigne-serie`) : consigne
  en **paragraphe au-dessus du groupe**, hors numérotation (la liste reprend à « 3. ») ; **mêmes
  places au corrigé** ; groupe = même TEXTE de consigne (deux modèles, une consigne → un groupe) ;
  une question sans consigne coupe le groupe ; doublons comparés consigne comprise (inchangé).
  **Séries existantes non touchées** (figées en base, `buildSerie` n'est appelé que par les
  scripts `create-automatismes-*`) : les recréer se décidera série par série.
  Vérifié sans rien changer : `questionItems` (cadres de réponse) et `generateBody` numérotent
  d'une liste à l'autre ; un paragraphe reste collé à la liste qui le suit (`keepsWithNext`).
  Tests : `serie-automatismes.test.ts` § « consigne d'exercice, une fois par groupe » (6 rouges
  avant).

## Piste 2 — choix `$$<$$` affichés en brut (2026-11-10)

- **Cause** : un choix qui n'est qu'une formule `$$…$$` est lu comme un bloc de formule, pas comme
  un paragraphe ; `ChoiceList` (liste A, B, C du catalogue, du panier, et liste corrigée) le
  passait à `InlineMarkdown`, qui ne garde que le premier paragraphe et retombe sur le texte brut.
  Les 4 modèles publiés « Comparer deux nombres entiers » (niveaux 1 à 4) sont touchés ; la saisie
  (`MultipleChoiceInput`, `MarkdownRenderer`) ne l'était pas.
- **Correctif** (branche `fix/choix-formule-seule`) : un choix qui n'est pas un seul paragraphe
  passe par `MarkdownRenderer`, comme à la saisie (formule centrée, comme à la saisie). Tests :
  `ChoiceList.svelte.test.ts` § « choix qui ne sont qu'une formule » (2 rouges avant). Mergée le 2026-11-10 (#2536), sans revue (correctif d'affichage d'une douzaine de lignes).
- **(2b) Formule calée à gauche** (branche `fix/choix-formule-gauche`, 2026-11-10) : dans
  `ChoiceList` (catalogue, panier, corrigé), une formule seule était centrée au milieu de la ligne,
  à ~280 px de sa lettre ; elle est désormais contre la lettre, comme un choix de texte
  (`.choice-formula` : `justify-content: flex-start`). L'écran de réponse (`MultipleChoiceInput`)
  est inchangé. Test : « formule seule calée à gauche » (rouge avant : écart 278 px).

## Piste 3 — INP renvoyé plusieurs fois par notre suivi (2026-11-11)

- **Mesure** (`error_logs`, 60 j, messages INP reçus plus de 2 fois) : « INP 1688ms » ×28,
  « 616ms » ×18, « 408ms » ×14, « 1080ms » ×13, « 2024ms » ×12… chaque fois **un seul
  élève**, une ou deux pages, sur un à trois jours : un onglet laissé ouvert.
- **Cause** : `initWebVitals` envoyait INP et CLS à **chaque** passage en arrière-plan, avec la
  pire valeur depuis l'ouverture ; seule la fenêtre anti-doublon de 5 minutes les retenait.
- **Correctif** (branche `fix/inp-renvoye`, PR #2539) : une valeur ne repart que si elle a grandi
  depuis le dernier envoi (`reportedInp`, `reportedCls`), et n'est marquée envoyée que si
  `queueError` l'a prise (sinon, limite par minute atteinte, elle retente au passage suivant :
  `queueError` et `reportWebVital` rendent un booléen). Tests :
  `errorMonitoring-web-vitals.svelte.test.ts` (INP et CLS non renvoyés : rouges sans la garde ;
  INP abandonné renvoyé : rouge si on marque sans condition ; INP plus lent renvoyé). Piège :
  `vi.resetModules()` ne recharge pas le module en mode navigateur → valeurs distinctes par test.
- **Revue** (`code-reviewer`, Sonnet) : 2 points retenus. (1) valeur marquée envoyée alors que
  l'envoi a été abandonné → corrigé ; (2) un premier jet détachait les écouteurs au
  `beforeunload` (`AbortController`), ce qui coupait INP et CLS après un retour du bfcache
  ou un `beforeunload` annulé → retiré.
- **Non traité** (à proposer) : notre « INP » est la durée de l'événement le plus lent de toute
  la session, y compris les événements sans `interactionId` (pas des interactions) ; le vrai
  INP ne compte que les interactions. Et l'URL envoyée est celle de la page au moment du
  passage en arrière-plan, pas celle où l'interaction lente a eu lieu.

## Piste 4 — Atelier lent : mesures du 2026-11-11 (rien de modifié)

David ne se rappelait plus le geste lent → mesures larges. Banc Playwright sur la **prod**
(`/atelier`, public), processeur bridé ×1/×4/×6 (CDP), réseau rapide ou 4G simulée ; profil CPU
sur le serveur de dev (noms lisibles, la prod n'a pas de sourcemaps). Scripts jetables, non
versionnés. ⚠️ Un nom de fonction ne prend pas de chiffre (`g1(x)` refusé) : un premier
« 10 courbes » n'en traçait qu'une.

- **Calculs de la console : rapides.** Au ×6, toutes les commandes (`.dériver`, `.résoudre`,
  `.variations`, `.intégrer`, `.taylor`, `.binomiale`…) répondent en < 140 ms, la plupart
  < 70 ms. Frappe : 24 ms par touche, en mode texte comme en mode math (MathLive).
- **Chargement à froid** : console utilisable après 3,0-3,7 s (4G, ×4/×6), 0,9 s sur réseau
  rapide ; 199 fichiers JS, 1,7 Mo compressés (5,3 Mo décodés). À chaud : 0,3-0,7 s.
- **Le graphe avec 10 courbes (×6) — le vrai point lent :**
  - molette : **860 ms de gel pour 5 crans** (~150 ms par cran) ;
  - glisser : 173 ms au lâcher ; bouton zoom : 200 ms ; retour sur la vue Graphe : 144 ms ;
  - chaque fonction ajoutée coûte un peu plus (55 → 84 ms de la 2e à la 10e).
- **Cause (profil)** : à chaque changement de fenêtre, analyse de chaque fonction (points
  critiques, `solve` exact, racines — `analyzeAllFunctions`, ~280 ms sur 5 crans) et
  intersections de toutes les paires (`findAllIntersections`, 45 paires, ~290 ms).
  1. `handleWheel` (`GraphSVG.svelte:393`) ne pose pas `isInteracting` : le glisser saute ces
     calculs pendant le geste, la molette les refait à **chaque cran**.
  2. Les intersections sont calculées **deux fois** : `IntersectionPoints.svelte:71` et
     `CurveHover.svelte:131`, sans cache (l'analyse, elle, a `analyzeCached` : partagée entre
     `AsymptoteLines`, `SpecialPoints`, `CurveHover`).
- **À proposer à David** : (a) molette = interaction, calculs une fois ~150 ms après le dernier
  cran ; (b) intersections calculées une fois (cache comme `analyzeCached`) ; (c) chargement à
  froid, chantier plus gros (découpage du JS de l'atelier).
- Vu en passant : message d'erreur `g9(x)=…` en mode texte avec du LaTeX brut
  (« utilise \cdot (x\cdot 9) »).

## PR 4 — molette et intersections (#2540, mergée le 2026-11-11)

- David a suivi les recommandations (a) et (b) ; (c) reste à proposer.
- (a) `GraphSVG.svelte` : la molette pose `isInteracting`, retombé 150 ms après le dernier cran
  (`WHEEL_END_DELAY`) ; un glisser en cours garde la main ; un démontage pendant la molette clôt
  le geste (trouvé par la revue : le magasin survit au graphe).
- (b) `intersections.ts` : cache par paire d'expressions (WeakMap ×2) puis par fenêtre, vidé au-delà
  de 200 fenêtres par paire ; restriction après le cache.
- Profil (dev, ×6, 10 courbes) : 5 crans de molette 659 → 145 ms ; intersections au glisser 47 → 28 ms.
- Tests : `GraphSVGWheel.svelte.test.ts` en minuteurs simulés (en temps réel : 1 échec sur 4 sur
  machine chargée) ; `unmount()` doit être attendu (`lint:fast` au pre-push).
- Revue, non traité : zoom clavier (`KeyboardHandler.svelte`) et boutons (`ViewportControls`)
  recalculent tout à chaque appui ; pas de test `bindParameters` du cache.

## PR 6 — zoom au clavier et aux boutons en geste bref (2026-11-11)

- Suite de la revue de #2540 : boutons « Zoom avant/arrière » (`ViewportControls`), touches
  `+ = -` et flèches (`KeyboardHandler`) recalculaient tout à chaque appui.
- Le minuteur de la molette passe dans le magasin : `briefGesture()` (150 ms,
  `BRIEF_GESTURE_DELAY`), `endBriefGesture()` au démontage ; `setInteracting` tient le glisser
  (`held`), qu'un geste bref ne clôt pas. Réinitialiser (maison, Échap) et `0` restent un seul calcul.
- Tests : `grapheur-geste-bref.svelte.test.ts` (magasin), `zoom-clavier-boutons.svelte.test.ts`
  (6 tests, rouges sans le changement) ; les 4 tests de la molette inchangés et verts.

## Piste 4 (c) — chargement à froid de l'atelier : mesure du 2026-11-11 (rien de modifié)

`ANALYZE=1 pnpm build` sur `main`, graphe des imports statiques du manifeste (nœud 273 =
`/atelier`) ; tailles gzip -9 des fichiers.

- Commun (entrée + layout racine) : 69 fichiers, 0,16 Mo. **Propre à l'atelier : 120 fichiers,
  1,36 Mo** (total 1,53 Mo).
- Répartition par source (gzip module par module, donc surestimée — à lire en proportions) :
  MathLive ~250 Ko ; `lib/atelier` ~240 ; `components/markdown` ~180 et `ubumark` (parser, utils,
  generators) ~265 — graphiques stat, tableaux de variations, simulations ; mathAST ~600 en tout
  (cli, normal, integration, solve, parser, limits, pedagogical-*…) ; bits-ui ~75 ; geometry-core
  ~80 ; **grapheur ~50 seulement**.
- ⇒ découper « par vue » (grapheur, figures) ne gagne que ~0,1-0,15 Mo. Les vrais postes :
  ubumark/markdown (commandes de stats, variations, simulations), MathLive (inutile en mode
  texte ?), les modules lourds de mathAST attachés à des commandes précises.

## Piste 4 (c) — exploration du chargement à la demande (2026-11-11, rien de modifié)

Méthode : graphe des imports statiques depuis `routes/(public)/atelier/+page.svelte` (hors
`import type`) ; on simule « ce fichier devient `import()` » et on compte ce qui sort, en tailles
**réelles après tree-shaking** lues dans `stats.html` du build `ANALYZE=1` du matin (somme par
module = 2 346 Ko, ramenée aux 1 424 Ko réels de l'atelier). Scripts jetables dans le scratchpad.

- **Les barils ne sont pas élagués.** `GeometryCanvas.svelte:7` importe `parseMarkdown` depuis
  `$lib/ubumark` (index) : l'atelier embarque les générateurs Typst (`typst-generator` 16 Ko,
  `stat-chart-typst`, `courbe-typst`…), l'importeur LaTeX, `uqr` (QR code). Même chose côté
  `components/markdown/index.ts` (via `GeneratedStepsCorrection`) : `dompurify`, `ImageDisplay` →
  `exercises/types`. Et `chalk` (couleurs de terminal, 3 Ko) via `cli/commands/eval.command.ts`.
- **Gains mesurés** (Ko compressés retirés du chargement initial, sur 1 424) :
  | Changement                                                                                                    | Gain                       |
  | ------------------------------------------------------------------------------------------------------------- | -------------------------- |
  | `GeometryCanvas` → `ubumark/parser/markdown-parser` direct                                                    | ~49                        |
  | `GeneratedStepsCorrection` à la demande (`CalculView.svelte:744`, déjà dans un `{#if}` : les étapes dépliées) | ~108                       |
  | les deux                                                                                                      | ~164                       |
  | + `solve-steps`, `integrate-steps`, `limit` (`calcul.ts`) à la demande                                        | ~217                       |
  | MathLive hors du chargement initial                                                                           | ~146                       |
  | `VariationTable`, `StatChart`, `derive-/variations-/simplify-/factor-steps` seuls                             | < 20 chacun : ne vaut rien |
- **MathLive** : pas seulement le champ de saisie. `convertLatexToMarkup` affiche **chaque**
  formule (6 composants : `CalculView`, `ValueCard`, `FunctionCard`, `FormulaText`, `DataView`,
  `ObjectProperties`). Mode de saisie par défaut = `text` (`input-mode.ts:29`). Le sortir du
  chargement initial = charger MathLive juste après le premier affichage et faire attendre
  l'affichage des formules : refonte de ces 6 composants, PR plus grosse.
- **Silhouette** : la page ne rend rien côté serveur (`opened` n'est posé qu'après
  `openLink(…)`, asynchrone, dans un `$effect`) → écran vide jusqu'à la fin du JS. Une silhouette
  (onglets, barre de saisie inerte) rassure sans rendre la console utilisable plus tôt.
- Ordre de grandeur : 1,7 Mo → 3,0-3,7 s en 4G ×4/×6 ; −160 à −220 Ko ≈ −0,3 à −0,5 s.
- **Options proposées à David** : A = étapes à la demande + import ciblé du parseur (~164 Ko,
  petite PR, `CalculView` + `GeometryCanvas`) ; B = A + commandes à étapes lourdes (~217 Ko, il
  faut rendre `calcul.ts` asynchrone sur ces commandes) ; C = MathLive (~146 Ko, refonte de 6
  composants) ; D = silhouette (perçu seulement). `chalk` : à sortir du code client dans tous
  les cas (3 Ko, mais du code de terminal dans le navigateur).

## Piste 4 (c) — phase 0 validée et PR 7 (2026-11-11)

David : « la solution la plus propre même s'il y a plus de travail » → 4 volets, B et C écartés.
Comportements validés tels que proposés (volet 1 : rendre les barils élagables ; volet 2 :
« Chargement des étapes… », échec → message + « Réessayer » ; volet 3 : couleurs au seul REPL du
terminal ; volet 4 : silhouette inerte).

- **Volet 1, cause** : les barils n'y sont pour rien en soi. Rolldown garde un module entier dès
  qu'une constante de niveau module est construite par un appel (`P.add(…)`, `createRule`,
  `new Set`) : il ne prouve pas l'absence d'effet. Banc : `parseMarkdown` seul = 1 843 Ko non
  minifiés (220 modules), par `$lib/ubumark` = 2 318 Ko ; tout déclaré sans effet → 1 229 / 1 174.
- **Remède** : `treeshake.moduleSideEffects` du build client (`scripts/side-effect-modules.ts`) :
  `.ts` de `src/lib` sans effet sauf 22 modules qui agissent au chargement (enregistrements,
  `z.config`, imports nus de CSS, workers). Garde = test serveur qui relit `src/lib`.
- ⚠️ Premier essai : `utils/mathlive-styles.ts` (rien qu'un `import 'mathlive/static.css'`) élagué
  → polices de MathLive en 404. Vu au banc Playwright, pas par les tests. La détection compte
  depuis les imports nus (+7 modules).
- **Vérifié** : build complet avant / après, 334 routes ; 29 commandes de console identiques à la
  référence (16 « Comment ? » dépliés) ; 63 pages publiques sans erreur, mêmes textes (3 écarts =
  contenu tiré au hasard) ; CSS identique (689 842 / 689 843 octets, 75 `@font-face`).
- **Volet 2** : `StepsOnDemand.svelte` + `lazyLoader` ; 9 fichiers de tests préchargent dans un
  `beforeAll`. Atelier 1 409 → 1 308 Ko.
- **Revue** (code-reviewer) : 0 bloquant ; 2 mineurs corrigés — la garde lit aussi les imports nus
  des `.svelte` et des routes ; `loaded` réactif (`lazy-loader.svelte.ts`) : un « Réessayer »
  réussi rétablit toutes les lignes en échec. Rolldown vérifié : un module déclaré sans effet
  dont un export est utilisé GARDE ses instructions à effet ; seul un module atteint sans export
  utilisé (import nu, import nommé inutilisé) disparaît.
- **CI** : bloquée un temps par 2 tests d'intégration `palotin-boucle` rouges sur `main` depuis
  #2544 (réparés par la session palotins, #2546) ; puis la garde des imports nus dépassait 5 s en
  CI → tri par regex avant l'AST (161 ms) et délai de 30 s. Mergée le 2026-11-11.

## Piste 4 (c) — volet 3 : `chalk` hors du code client (PR 8, 2026-11-11)

- **Remède** : palette `mathAST/cli/core/terminal-colors.ts` (`colors.bold`, `colors.boldRed`…),
  texte brut par défaut ; `cli.ts` et `startRepl()` y branchent `chalk` (`useChalkColors()`,
  `cli/terminal-palette.ts`). Les 21 commandes et `output-formatter.ts` n'importent plus `chalk`.
- **Piège vu** : `colorFn.bold(…)` (chaîne de styles chalk) dans `eval.command.ts` levait une
  exception une fois `colorFn` devenu une palette → `.évaluer x>2 en x=3` refusé. Attrapé par
  `evaluer-formule.test.ts` et le typecheck ; remplacé par `boldGreen` / `boldRed`.
- **Garde** : `cli/__tests__/core/terminal-colors.test.ts` — `chalk` importé par les seuls `cli.ts`,
  `repl.ts`, `terminal-palette.ts` (rouge vérifié en remettant l'ancien `hash.command.ts`) ; aucune
  séquence ANSI dans ce que reçoit l'atelier.
- **Vérifié** : 9 750 tests serveur (cli, atelier, variations, garde des effets de bord) + test
  client `render-ansi` verts ; `pnpm math repl` colore toujours (`FORCE_COLOR=1`) ; build : plus
  de `chalk` dans `.svelte-kit/output/client` (`FORCE_COLOR`/`supportsColor` absents).
- `atelier/render.ts` retire toujours les séquences ANSI, par prudence (commentaire mis à jour).
- **Revue** (code-reviewer) : 0 bloquant ; pris : garde d'import sur tout `src` et toute mention
  de `'chalk'` (sous-chemins, `require`), 10 commandes au test ANSI, test du branchement chalk
  (rouge vérifié en câblant `boldGreen` sur `chalk.green`) ; laissé : double appel de
  `useChalkColors()` (`startRepl` est aussi exporté par l'index de `cli`).

## Piste 4 (c) — volet 4 : silhouette de l'atelier (#2553, mergée le 2026-11-11)

- **Remède** : `AtelierSilhouette.svelte`, dans le `{:else}` de `routes/(public)/atelier/+page.svelte`
  (rendu tant que `opened` est nul : au serveur, puis jusqu'à `openLink(…)`). « Mes objets »,
  barre d'outils en blocs, onglets en texte, « Chargement de l'atelier… » (`role="status"`),
  `<h1>` sr-only ; « Mes objets », la barre et les onglets `inert`, aucun bouton ni champ.
- **Test** : `silhouette-serveur.test.ts`, rendu serveur de la page (`svelte/server`, `page` de
  `$app/state` simulée) ; 3/3 rouges sans la silhouette, verts avec.
- **Mesuré au banc Playwright** (JS coupé contre JS actif, 1280×800 et 390×844) : en-tête, barre
  (49 px), onglets (44 px), pastilles (28 px) aux mêmes positions. Pièges : `ObjectPanel` met son
  titre dans un `<header>` (styles globaux des `header`, `strong` à 16 px) → même élément ; sur
  téléphone, pas de bouton « replier » quand l'atelier est vide (en-tête de 33 px).
- **Revue** (code-reviewer) : 0 bloquant ; pris : `aria-busy` retiré (il pouvait taire le titre),
  test qui situe chaque `inert` (contre-épreuve : scène inerte → rouge), titre en constante ;
  JS qui ne charge pas → la silhouette reste : limite écrite dans la doc. CI verte, mergée.
- **Défaut relevé (existant, non corrigé)** : à 1280×800, l'atelier chargé déborde de sa grille
  (panneau et zone 777 px pour 736) ; la 2e rangée « + Point / + Courbe » est sous l'écran.

## Débordement de l'atelier sur bureau (#2555, mergée le 2026-11-11)

- **Cause** : la grille de `.atelier` n'avait que des colonnes ; sa rangée implicite (`auto`)
  suivait le contenu de la zone (la `.zone` n'a pas de `min-height: 0`), 777 px pour 736.
- **Remède** : `grid-template-rows: minmax(0, 1fr)` sur `.atelier` et `.silhouette` (déjà là sur
  téléphone et pour le graphe agrandi).
- **Test** : `atelier-tient-dans-la-page.svelte.test.ts` (navigateur, 1280×800, conteneur de
  736 px) ; rouge sans le remède pour les vues graphe et données, vert avec ; vue figure et
  silhouette passent des deux façons (garde). Piège du décor : `render(…, { target })` monte
  quand même dans son propre conteneur → hauteur posée sur `container`.
- **Mesuré au banc Playwright** (vraie page, vue graphe) : bas de « + Courbe » à 793 / 800
  (1280×800), 761 / 768 (1366×768 et 1024×768), 1073 / 1080 (1920×1080) ; téléphone inchangé.
- **Laissé** : 1 px de trop sous la page (en-tête du site de 65 px, `.page` compte `4rem`),
  existant, invisible (`overflow: hidden` sur le `body`).

## CI : tests navigateur dans l'image Playwright (#2556, mergée le 2026-11-11)

- **Cause** : `playwright install chromium --with-deps` faisait un `apt-get` à chaque exécution ;
  `security.ubuntu.com` puis `archive.ubuntu.com` introuvables (DNS du runner) → #2555 rouge 3 fois,
  avant tout test (déjà vu le 2026-09-09 avec le dépôt Google Chrome).
- **Remède** : job `test-client` dans `mcr.microsoft.com/playwright:v1.64.0-noble` ;
  `playwright install chromium` sans `--with-deps` (rien à faire si les versions concordent).
  Écart de version → avertissement, pas échec : Dependabot monte `playwright` dans le groupe
  `minor-and-patch`, fusionné seul.
- **Mesuré** : 3 passages verts, shards de 4,8 à 6,2 min (avant : 4,3 à 6,1 sur 10 jobs) ; image
  tirée en 16 s ; aucun Chromium retéléchargé. `nightly-pyodide.yml` garde l'ancienne installation.

## Piste 5 — « Mon cours », #1788 (phase 0, 2026-11-11)

Relevé (code + prod en lecture seule) puis décisions de David :

- **Point 2** (objectif réinséré en double) : sans objet depuis l'ADR 0029 (lien vivant, plus de
  versions ni de recopie) → à fermer dans #1788.
- **Point 5** (pas de `UNIQUE (chapter_id)` sur `chapter_template_instantiations`) : toujours vrai ;
  `adoptChapterContent` vérifie puis insère (deux appels simultanés passent). Prod : 2 rattachements,
  0 chapitre en double. **Décidé : index UNIQUE (chapter_id)** — PR A, additive, personne ne gagne
  d'accès.
- **Point 3** (double clic « publier une fiche ») : **laissé** (David : point 5 seulement).
- **Point 4** (`students_can_leave`, DELETE sur `class_members`, toujours en prod, aucun usage dans
  `src`) : **décidé : la retirer** — PR B. Question en miroir : les élèves ne pourront plus se
  retirer seuls d'une classe par l'API ; aucun écran ne le permet. DROP POLICY : `db:migrate`
  seulement après accord explicite de David.
- **Point 1** (fiche visible à trois endroits) : **plus tard**, reste dans #1788.
- **Point 1, tranché le 2026-11-12 : rien à changer, #1788 fermée.** Relevé : ce ne sont pas des
  copies mais des entrées vers la même page `/dashboard/student/worksheets/<affectation>` — Mon
  travail (+ encart du tableau de bord) et « Toutes mes fiches » (automatiques), onglet Fiches du
  chapitre (si rangée), cahier de texte (si citée par `[[worksheet:…]]`). Chaque entrée répond à
  une question différente (à faire / dans le cours / quand). Écartés : situer la fiche sur sa page
  (B), fondre « Toutes mes fiches » dans les chapitres (C), attendre des élèves réels (D).

## PR 5 — `students_can_leave` retirée (#2541, mergée le 2026-11-11)

- **Correction du relevé** : le point 5 de #1788 était **déjà tenu** — index
  `unique_chapter_instantiation` (`CREATE UNIQUE INDEX`, vérifié en prod), gardé par
  `chapter-template-instantiation-unique.test.ts`. Pas de PR A.
- Migration `20261111081528_retrait_students_can_leave.sql` ; test
  `eleve-ne-quitte-pas-seul-sa-classe.test.ts` **rouge sans la migration** (l'élève effaçait sa
  ligne), vert avec ; contre-épreuve professeur. 10 fichiers d'intégration voisins : 168 verts.
- `security-auditor` : aucun finding bloquant (suppression de compte et cascades en service-role,
  aucun DELETE de `class_members` dans `src`). `code-reviewer` : rien de bloquant.
- Appliquée en **local** seulement (psql sous verrou). Prod : en attente de l'accord de David.

## Après 0.82.0 — atelier à froid (2026-11-11, rien de modifié)

Banc Playwright sur la prod (`https://www.chiph.re/atelier`), contexte neuf et cache coupé à chaque
essai, 1280×800, 3 essais par case. 4G = CDP `emulateNetworkConditions` 9 Mbit/s descendant,
1,5 Mbit/s montant, 165 ms de latence (« Fast 4G » de Chrome). « Console utilisable » = champ
« Calcul, définition ou commande » visible, cliqué et rempli. Script jetable (scratchpad).

| Réseau | CPU | Silhouette | Console utilisable | JS chargé                               |
| ------ | --- | ---------- | ------------------ | --------------------------------------- |
| 4G     | ×1  | 0,28 s     | 3,08 s             | 164 fichiers, 1 475 Kio (avec en-têtes) |
| 4G     | ×4  | 0,25-0,29  | 3,07-3,10          | idem                                    |
| 4G     | ×6  | 0,27-0,31  | 3,11-3,14          | idem                                    |
| rapide | ×1  | 0,10       | 0,89               | 166 fichiers, 1 482 Kio                 |
| rapide | ×4  | 0,15-0,17  | 1,0-1,5            | idem                                    |
| rapide | ×6  | 0,14-0,22  | 1,04-1,11          | idem                                    |

- (1er essai de la série 4G ×1 écarté : 5,4 s, démarrage à froid du serveur.)
- JS : 199 → 164 fichiers ; 1,7 Mo → 1,44 Mio. La silhouette apparaît dès 0,3 s en 4G (avant :
  écran vide jusqu'à la fin du JS).
- **En 4G, le bridage CPU ne change rien** (×1 = ×6 = 3,1 s) : c'est le réseau qui borne
  (octets et allers-retours), plus le calcul.
- ⚠️ Le temps de la console n'est **pas comparable** aux 3,0-3,7 s du premier banc : ses réglages
  4G n'avaient pas été notés, et les anciens déploiements Vercel sont protégés (SSO). Une vraie
  comparaison demanderait de construire l'ancien et le nouveau commit en local et de les servir
  au même banc.
- `error_logs` depuis le déploiement : aucune ligne INP (aucune depuis le 2026-11-08) ; seule
  erreur, `Cannot read properties of undefined (reading 'id')` sur `/dev/modeles?noeud=…&statut=draft`
  (admin, 4 fois, chunk `MLmtAr99` de l'ancien build) — hors de ce chantier.

## PR piste 3 — INP compté sur les seules interactions (2026-11-11)

- Phase 0 validée (10 comportements, option (a) : notre code corrigé). Point 5 révisé avec
  David : la cible ne porte **jamais d'`aria-label`** (`assign/+page.svelte:317`,
  `AssigneeAvatars.svelte:39`, `MarketplaceListingCard.svelte:102` y mettent un nom
  d'élève) → balise + `id` + `role`.
- `src/lib/utils/inp-tracker.ts` (pur) : interactions seules (`interactionId`), une valeur par
  interaction (son événement le plus lent), 10 plus lentes gardées, la plus lente écartée par
  tranche de 50 (`performance.interactionCount`, à défaut les ids vus) ; adresse = dernier
  `pointerdown`/`keydown` qui précède l'entrée (`event.timeStamp` et `startTime` partagent
  l'horloge).
- `errorMonitoring.ts` : `reportWebVital` prend l'adresse en paramètre ; `context` reçoit
  `event_name` et `target`. L'API (`logErrorSchema`) accepte déjà tout `context` ≤ 10 000 car.
- Tests : `inp-tracker.test.ts` (16, serveur) ; `errorMonitoring-web-vitals.svelte.test.ts`
  +3 (non-interaction ignorée, adresse du début, contexte) — **rouges avant le branchement**.
- **Revue** : `code-reviewer` (Sonnet) et `security-auditor` (Opus), rien de bloquant. Retenu :
  écouteurs `pointerdown`/`keydown` retirés au `beforeunload` (sinon empilés à la
  réinitialisation) ; tolérance de 1 ms dans l'appariement de l'adresse ; tests d'éviction
  (interaction sortie des 10 gardées puis revenue) et de réinitialisation (chemin `keydown`).
  `DataView.svelte` : les `id` d'aperçu et de diagramme reprenaient le nom de liste tapé
  (`atelier-apercu-${list.name}`) → `${$props.id()}-apercu-<numéro>`. Non retenu (notes) :
  `sanitizeUrl` ne masque pas les UUID du chemin (déjà le cas avant) ; Zod du `context` non typé
  (route ouverte : la garde est côté client).

## Mesures de performance : Vercel payant, jsdom (2026-11-21)

- **Vercel** : `vercel metrics vercel.speed_insights.*` répond 402 « Speed Insights Plus is required »
  pour toute fenêtre (7 j, 3 j, 24 h, 1 h), même CLI 63.1.0 et même projet que le relevé réussi du
  2026-11-01. L'onglet Speed Insights (offre Hobby) ne donne plus que le « Real Experience Score »
  sur 7 jours ; LCP, FCP, INP, CLS et TTFB sont « Available in Plus ». Speed Insights collecte
  toujours. Workflow `web-vitals.yml` désactivé par `gh workflow disable` (fichier intact).
- **Score gratuit du 2026-11-21** (7 j, ordinateurs, 124 mesures) : global 83 ; accueil 96 (33) ;
  `/automaths/test` 84 (24) ; tableau de bord 88 (15) ; Atelier 100 (11) ; `/automaths` 55 (7).
- **Notre suivi** : `reportWebVital` jette les valeurs « bonnes » ; `error_logs` ne contient que
  les mauvaises (30 j : 104 LCP, 132 FCP, 46 INP, 7 TTFB), donc pas de dénominateur. Une valeur
  absurde est encore passée sur l'accueil après #2512 (LCP 5 648 992 ms), non étudiée.
- **jsdom (#2969)** : `sanitizeUrl` sortie dans `sanitize-url.ts` ; journal archivé
  `docs/archive/wip/jsdom-sanitize-url-progress.md`. Chargent encore jsdom au rendu serveur :
  `ReportErrorDialog`, `CellOutputs`, les deux pages de modèles de messages, les notifications.

## Mesures chez nous : phase 0 (2026-11-21, validée)

**Tranché par David le 2026-11-21** (« je suis tes recos », en réponse aux deux questions posées) :
table anonyme dans notre base ; lisible par l'admin seul ; lignes gardées 90 jours.

**Comportements proposés**

- **Nominal** : à chaque page ouverte en prod, le navigateur envoie ses mesures, bonnes ou
  mauvaises (LCP, FCP, TTFB au chargement ; INP et CLS quand on quitte la page). Le serveur écrit
  une ligne par mesure : date, page sous sa forme générique (`/cours/[token]`), indicateur, valeur,
  type d'appareil. Ni identifiant, ni adresse IP, ni adresse réelle de la page. Les mauvaises
  mesures continuent d'aller aussi dans `error_logs`, comme aujourd'hui. Le relevé mensuel
  (`releve-web-vitals.ts`) lit notre base et publie la même issue qu'avant. La purge hebdomadaire
  existante (`run_cleanup_expired_data`) efface les lignes de plus de 90 jours.
- **Limites** : onglet ouvert en arrière-plan → écarté (déjà le cas) ; navigation interne sans
  rechargement → INP et CLS seulement ; navigateur qui ne fournit pas un indicateur → on garde ce
  qu'on reçoit ; page de moins de 10 mesures → signalée « peu fiable » dans le relevé.
- **Erreurs** : valeur absurde (au-delà d'une borne) ou page inconnue → refusée, rien d'écrit ;
  envoi raté → perdu, sans nouvel essai, invisible pour l'élève ; trop d'envois d'une même adresse
  → refusés (l'adresse sert à limiter, elle n'est pas enregistrée) ; hors prod → rien n'est envoyé.

**Questions** (posées une à une à David le 2026-11-21 avec « réponds oui aux quatre ou corrige » ;
réponse : « je te suis » → les quatre propositions sont retenues)

- **Q1 — Quelles visites compter ?** Retenu : toutes, sauf les pages d'admin et `/dev`.
- **Q2 — Où lire le résultat ?** Retenu : l'issue mensuelle comme avant, plus le script à
  la demande ; pas de page d'admin pour l'instant.
- **Q3 — Comment le relevé de GitHub lit-il notre base ?** Retenu : une route protégée par
  un jeton dédié, qui ne rend que les résultats déjà calculés (p75 par page), jamais les lignes ;
  pas de clé complète de la base dans GitHub.
- **Q4 — Speed Insights de Vercel** : retenu, le laisser branché (score gratuit à l'écran).

**Question d'accès de la migration (posée et tranchée)** : l'admin seul pourra lire les lignes ;
le relevé de GitHub ne lira que des résultats calculés, par jeton dédié ; l'issue reste publique.

**Découpage validé** : PR 1 migration (table, purge, lecture admin) + tests d'intégration +
`security-auditor` ; PR 2 envoi et réception des mesures ; PR 3 relevé et réactivation du workflow ;
registre des traitements (`docs/systeme/conformite/registre-traitements.md`) à compléter.

## Mesures chez nous : PR 1, la table (2026-11-21)

- Migration `20261121205833_mesures_web_vitals.sql` : `web_vital_samples` (`id`, `created_at`,
  `route`, `metric`, `value`, `device_type`), `purge_web_vital_samples()` (serveur seul,
  journalisée `web_vital_samples_purge`), bloc ajouté à `run_cleanup_expired_data` (corps de la
  prod vérifié par md5 le 2026-11-21, identique à `20261111224115`).
- Choix d'anonymat au-delà de la phase 0, tenus par la table : heure arrondie à l'heure (défaut
  de colonne, que le serveur ne peut pas fixer) ; identifiant de ligne en UUID au hasard, pas en
  compteur (finding de `security-auditor` : un numéro croissant garde l'ordre des envois, donc
  un parcours) ; page acceptée seulement sous la forme d'un identifiant de route (segments en
  minuscules, groupes `(…)`, paramètres `[…]`), début d'UUID refusé. Les 1 083 dossiers de
  `src/routes` passent ce filtre, hors dossiers de tests et fichiers (`sitemap.xml`).
- **À tenir en PR 2** (findings des deux revues) : envoyer `route.id`, jamais `url.pathname` ;
  à la réception, n'accepter que les routes connues (liste tirée du manifeste SvelteKit) : le
  filtre de la table laisserait passer un jeton écrit en minuscules ; lire sans ordre d'arrivée. Bornes : durées de 0 à 600 000 ms, CLS de 0 à 100 ; `FID` refusé (indicateur retiré
  par Google, absent du relevé).
- Le serveur n'a que `SELECT` et `INSERT` sur quatre colonnes : ni `UPDATE`, ni `DELETE` (la
  purge est `SECURITY DEFINER`). L'admin lit, n'écrit pas.
- Tests : `tests/integration/mesures-web-vitals.test.ts`, 35 tests, vus rouges sans la migration
  (table absente), verts avec (54 après les revues) ; garde `SECURITY DEFINER` verte.
- Revues sur la PR : `code-reviewer` sans finding bloquant ni important ; `security-auditor`
  sans finding bloquant, deux importants sur l'anonymat (compteur, filtre de page), corrigés.
- Pas de fonction de calcul du p75 dans cette migration : la forme du relevé se décide en PR 3.
- Registre des traitements (T8) : à compléter en PR 2, quand la collecte commence.
- #2973 mergée le 2026-11-21 ; `db:migrate` joué aussitôt (une seule migration en attente, vérifié
  par `migration list --linked`) ; en prod : droits de la table `authenticated=r`, `service_role=r`,
  RLS active, une policy `is_admin()`, purge exécutable par le serveur seul, 0 ligne. `db:types`
  dans une PR à part (types et `base-de-donnees-tables.md`).

## Mesures chez nous : PR 2, envoi et réception (#2976, mergée le 2026-11-21)

- **Navigateur** : `src/lib/utils/web-vitals-mesures.ts` (partagé avec le serveur : indicateurs,
  bornes, pages comptées, collecteur, CLS par rafales), branché dans `initWebVitals`
  (`errorMonitoring.ts`) ; le layout racine note la route (`afterNavigate` →
  `noteWebVitalsRoute`). Envoi par `sendBeacon` au passage en arrière-plan, rien en développement.
- **Serveur** : `POST /api/web-vitals` + `src/lib/server/web-vitals/reception.ts`. N'écrit qu'en
  prod (`VERCEL_ENV`), ne se sert pas de la session, 30 envois par minute et par adresse (clé = empreinte),
  enveloppe validée (400), mesures écartées une à une (bornes, route hors `KNOWN_ROUTES`, admin,
  `/dev`). Route ouverte ajoutée aux comptes en attente et au changement de mot de passe obligatoire.
- **Choix faits en codant, au-delà de la phase 0** (à connaître pour lire le relevé) :
  - l'accueil a pour identifiant de route `/(public)`, pas `/` ;
  - TTFB envoyé = depuis le début de la navigation (définition de Google, comparable aux seuils),
    alors que celui du journal des erreurs reste compté depuis l'envoi de la requête ;
  - CLS envoyé = pire rafale de décalages (définition de Google) ; celui du journal des erreurs
    reste le cumul de la visite ; sans prise en charge (Safari), aucun CLS ne part ;
  - **une ligne par visite et par indicateur** (tranché par David le 2026-11-21, « je te suis » sur
    la proposition B) : tout part une seule fois, au premier passage en arrière-plan ; ce qui se
    passe après le retour sur l'onglet n'est pas mesuré (pas d'identifiant de visite pour
    dédoublonner, par anonymat) ;
  - l'adresse IP passe dans le compteur de débit sous forme d'empreinte (un pseudonyme), gardée
    jusqu'à la purge quotidienne de `rate_limits` (au plus ~26 h), sans lien avec les mesures.
- **Revues sur la PR** : `code-reviewer` sans bloquant ; corrigés : chargement d'une 404 reporté
  sur la page suivante, collecteur perdu après un `beforeunload`, envoi sans test. `security-auditor`
  sans bloquant ; corrigés : limite par adresse 120 → 30 par minute, préfixe /64 en IPv6, plafond
  de 2 000 envois par heure pour tout le site, registre T8 inexact (empreinte gardée ~26 h et non
  une minute ; ordre d'écriture lisible en base, écrit comme risque résiduel). Laissé : empreinte
  sans secret (HMAC = une variable d'environnement de plus), limiteur qui échoue ouvert.
- **Vérifié en vrai** (serveur de dev du worktree, base locale, `VERCEL_ENV=production`) : un envoi
  de 5 mesures écrit les 2 valables (route inconnue, valeur absurde et page d'admin écartées) ;
  enveloppe fausse et corps illisible → 400. **Pas vérifié** : l'envoi par un vrai navigateur hors
  développement (le navigateur n'envoie rien en dev) ; à regarder après le prochain `deploy:prod`.
- Tests : `web-vitals-mesures.test.ts` (28), `reception.test.ts` et `web-vitals.test.ts` (36),
  `inp-tracker.test.ts` (+2), `errorMonitoring-web-vitals.svelte.test.ts` (+6, navigateur).
- Registre des traitements T8 complété ; docs : `surveillance-des-erreurs.md`, `core-web-vitals.md`,
  `auth.md`, `serveur.md`.

## Mesures chez nous : après le déploiement 0.100.0 (2026-11-22)

- `production` = 0.100.0 (2026-11-22, 00 h 45), #2976 comprise. Première visite mesurée dans
  l'heure de 5 h : 4 lignes (TTFB, FCP, LCP sur `/(public)`, CLS sur `/(public)/games/2048`), sur
  ordinateur. L'envoi par un vrai navigateur hors développement fonctionne donc.
- **Pas vérifié** : Safari et Firefox. La table n'enregistre pas le navigateur ; il faut une
  visite faite exprès par David, puis regarder si des lignes arrivent.
- **Recomptage des pages qui chargent jsdom : abandonné pour l'instant** (David, 2026-11-22 :
  pas de build refaite pour ça). Le test de garde de #2969 tient les composants de markdown ;
  le compte ne servirait qu'à chiffrer le reste (`ReportErrorDialog`, `CellOutputs`, les deux
  pages de modèles de messages, les notifications), à refaire si on traite ces pages.

## Mesures chez nous : PR 3, le relevé (2026-11-22)

- **Route** `GET /api/web-vitals/releve?days=28` (`src/lib/server/web-vitals/releve.ts`) : jeton
  dédié `WEB_VITALS_RELEVE_TOKEN` (32 caractères au moins, `Authorization: Bearer`, comparaison
  d'empreintes en temps constant ; variable absente = 503), 10 appels par minute et par adresse
  comptés avant le jeton, `days` de 1 à 90. Rend le p75 et le nombre de mesures par indicateur,
  pour tout le site et par page ; ni ligne, ni date, ni type d'appareil.
- **Choix fait en codant** : le p75 est calculé par le serveur à partir des lignes (même
  définition que `percentile_cont` de Postgres), **sans fonction SQL** : pas de migration, donc
  une seule PR. Lecture par pages de 1 000 dans l'ordre des identifiants (au hasard), 100 000
  lignes au plus ; au-delà, échantillon au hasard et le relevé le dit. Si le trafic grossit
  beaucoup, passer à une fonction SQL.
- **Script** `scripts/releve-web-vitals.ts` : n'appelle plus la CLI Vercel, lit la route
  (`https://www.chiph.re`, redirection refusée : `chiph.re` redirige et le jeton ne doit pas
  suivre). Une page est « à regarder » si un indicateur est au rouge sur 10+ mesures **de cet
  indicateur** (avant : 10+ mesures de la page). Colonne « Mesures » = l'indicateur le plus relevé.
- **Workflow** `web-vitals.yml` : plus de CLI Vercel ni de `VERCEL_TOKEN` ; secret
  `WEB_VITALS_RELEVE_TOKEN`. Toujours désactivé : à réactiver quand le jeton est posé et déployé.
- **Vérifié en vrai** (serveur de dev du worktree, base locale, 14 lignes écrites puis effacées) :
  sans jeton et faux jeton → 401 ; `days=0` → 400 ; bon jeton → relevé ; p75 de 12 LCP = 3 775,
  identique à `percentile_cont(0.75)` ; le script rend le tableau. Refait après les corrections des revues, avec des lignes datées de la veille et une du jour : celle du jour est bien exclue, la page à une seule mesure sort sans p75. **Pas vérifié** : la route en
  prod (il faut le jeton sur Vercel et un déploiement).
- **Revues sur la PR #2982** : `code-reviewer` sans bloquant ni important ; corrigé : relevé dit
  « échantillon » à tort pour exactement 100 000 lignes. `security-auditor` sans bloquant ;
  corrigés : un jeton vide ou trop court sur Vercel arrêtait **tout le site** au démarrage
  (validation de l'environnement) → il vaut maintenant « absent », la route répond 503 ; appeler
  la route en boucle donnait l'heure d'arrivée de chaque ligne à quelques secondes près →
  période en **jours entiers UTC, sans la journée en cours** (une mesure du jour n'apparaît que
  le lendemain) ; p75 d'une seule mesure = la mesure → **pas de p75 sous 5 mesures**, le nombre
  seul ; nom de page revalidé par le script avant d'entrer dans le Markdown.
- Tests : `releve.test.ts` (lib, 31), `releve/__tests__/releve.test.ts` (route, 15),
  `releve-web-vitals.test.ts` (script, 16), `env.test.ts` (+4).
- Docs : `core-web-vitals.md` (réécrite autour de notre table), `surveillance-des-erreurs.md`,
  `environnement-de-dev.md`, registre des traitements T8 (le relevé publié), `.env.example`.

## Piste 6 — `/cours/[token]` lent sur mobile (diagnostic, 2026-12-31)

Choisie par David le 2026-12-31 dans la liste du relevé #4362.

- Mesures, 30 jours, p75 : bureau FCP 1,7 s, TTFB 171 ms (106 mesures) ; **mobile FCP 3,9 s,
  TTFB 741 ms** (76 mesures). Seul le mobile est lent. Sur mobile, `/auth/login` a un FCP de
  1,4 s avec la même feuille de style : la page elle-même est en cause, ou ses visiteurs.
- Répartition du FCP mobile : deux groupes, ~40 mesures entre 0 et 2 s, ~25 entre 3,5 et 5 s ;
  le TTFB reste toujours sous 2 s. Une partie des visites perd ~3 s **après** la réponse du serveur.
- Labo (Playwright, iPhone, « Slow 4G » + CPU ×4, cache vide, prod) : `/auth/login` FCP 0,8 s,
  `/glossaire/nombre` 0,7 s. Feuille bloquante `0.*.css` 349 Ko (50 Ko compressés), polices en
  `swap` (ne bloquent pas). Le poids du site n'explique pas les 3,9 s.
- `chiph.re` → `www.chiph.re` : redirection 308, mais le lien du cours est construit sur
  `page.url.origin` (www) : pas de redirection, sauf si le lien est recopié à la main.
- Pas encore mesuré : la taille du HTML d'un vrai cours (le rôle MCP en lecture seule ne peut pas
  appeler `get_class_course_by_share_token`). Hypothèses restantes : HTML lourd d'un gros cours
  (tous les chapitres rendus en HTML, puis leurs données sérialisées pour le navigateur), navigateur intégré à une appli (ENT, messagerie)
  qui démarre à froid, téléphones lents.
- **Mesure d'une vraie page (2026-12-31, accord de David, une seule visite, `/api/**` bloqué)** :
  le cours le plus gros (3 chapitres, 58 séries) pèse **209 Ko de HTML (24 Ko compressés)**, contre
  41 Ko pour `/auth/login`. Labo mobile lent : HTML fini à 959 ms (262 ms pour la connexion), la
  feuille de style ne part qu'à 874 ms, **FCP 1 464 ms** (788 ms pour la connexion).
- Coupable principal : **le lien de lancement de chaque série** (`launchHref`, composition dans
  l'URL, JSON encodé **deux fois** : `%2522`), jusqu'à 3 432 caractères. Il est écrit deux fois :
  dans le `href` et dans les données envoyées au navigateur (`launchHref`). Liens remplacés par une
  adresse courte : 214 → 112 Ko, **33 → 18 Ko compressés**.
- Une vingtaine de modules JS se chargent après le premier affichage, sans le retarder.

### Piste 6 — décision et phase 0 (2026-12-31)

**Tranché par David le 2026-12-31** (« je valide », après mes recommandations) : chaque série de
« Mon cours » reçoit une adresse propre au cours, `/cours/<jeton>/serie/<id de la série>` ; au clic,
le serveur relit le cours et renvoie vers `/automaths/test?modeles=…` avec la composition du moment.
**Écarté** : les liens courts `/l/<code>` (création réservée au prof ; il aurait fallu des droits
pleins côté serveur ou une fonction ouverte aux visiteurs sans compte ; codes éternels et figés).

Comportements proposés (en attente de validation) :

- **Nominal** : le lien de la série mène à la même page d'entraînement qu'aujourd'hui, même
  composition, même mode. La page du cours ne contient plus la longue adresse.
- **Série modifiée par le prof** : le lien ouvre la composition du jour.
- **Limites** : série illisible → pas de bouton, comme aujourd'hui ; une même série présente deux
  fois dans le cours → la même adresse.
- **Erreurs** (toutes : même 404 « lien invalide » que la page du cours, sans dire pourquoi) : jeton
  mal formé, retiré ou expiré ; série dépubliée, d'un chapitre masqué, d'une autre classe ou
  inexistante ; identifiant qui n'est pas un UUID.
- **Inchangé** : les liens des séries chez l'élève connecté et chez le prof ; pas d'indexation
  (`noindex`) ; le renvoi n'est pas mis en cache.

**Phase 0 validée par David le 2026-12-31** (« oui »). Un écart au codage, à lui signaler : une
série présente deux fois dans le cours a **deux** adresses, une par emplacement (la ligne
`chapter_series`), car la forme (mode) est propre à chaque emplacement ; une adresse par série
aurait pu ouvrir le mauvais mode.

Codé sur `perf/cours-liens-series` : `courseSeriesHref`, `findCourseSeriesLaunchHref`, route
`serie/[id]/+server.ts`. Vu à l'écran en local (cours de 113 séries) : liens courts dans la page,
aucun `/automaths/test` dedans, clic → 303 → entraînement « Question 1 / 6 » ; id inconnu ou mal
formé → 404.
