# Futurs chantiers

> La liste des chantiers **décidés ou voulus par David, pas encore ouverts**. Une ligne par
> chantier : ce qu'il faut faire, d'où il vient, où lire le détail.
>
> - Un chantier noté « plus tard » pendant une session s'écrit **ici**, dans la même session.
> - Un chantier ouvert quitte la liste (son journal `docs/wip/<sujet>-progress.md` prend le relais).
> - Liste faite le 2026-12-14 à partir des notes de Claude ; les relevés chiffrés datent du jour indiqué.

## ⚠️ Important

- **Citer les documents de chapitre dans le cahier de texte** (David, 2026-12-14 : « important à
  faire »). Exemple : « Pour jeudi : relire le PDF du cours » avec un lien direct vers le PDF dans
  « Mon travail » ; l'élève coche lui-même. Aujourd'hui les documents de chapitre (PDF, Drive) ne se
  citent pas. À faire : les ajouter aux ressources citables (migration), leur adresse (stockage ou
  Drive), la question d'accès (une ligne qui cite un document non publié l'ouvre-t-elle aux élèves ?),
  le bouton « Ajouter au cahier de texte » sur le document. Modèle : PR 11 de `mon-travail`
  (constructions, #4073). Détail : [mon-travail](../archive/wip/mon-travail-progress.md) § Clôture.
- **Consentement parental vérifié par la base** (2026-12-10, sujet RGPD, élèves mineurs). Seul le
  serveur (`requireConsent`) vérifie le consentement ; aucune règle de la base ne le lit, donc un élève
  qui écrit directement à la base le contourne (prouvé pour les essais Python, étendue non mesurée).
  Phase 0 : lister les tables écrites par un élève, puis question d'accès.
- **Sauvegardes de nuit : les faire survivre à la perte du Mac mini** (David, 2026-12-31, suite du
  lot B de `sauvegarde`). Le mot de passe du chiffrement ne vit que dans le trousseau du Mac mini :
  vol ou panne = sauvegardes illisibles. À faire : une copie du mot de passe hors du Mac mini, et une
  copie des sauvegardes ailleurs. Détail : [sauvegarde](sauvegarde-progress.md) § Questions ouvertes.

## Élèves : travail et révision

- **« Préparer le contrôle » dans « Aujourd'hui »** (reporté le 2026-12-15, Q5 du chantier
  `aujourd-hui`) : la base ne connaît pas de contrôle à venir (une séance future est un brouillon
  caché). Piste retenue si on y revient : le prof **annonce** un contrôle (date + chapitre) dans le
  cahier de texte, l'élève le voit tout de suite et « Aujourd'hui » propose de le préparer (donnée
  neuve, migration, question d'accès à part). Le reste d'« Aujourd'hui » est fait (#4159, #4163,
  #4164, #4200) : `docs/systeme/messagerie-et-moderation.md` § Hors sujet malgré le nom. Journal :
  [aujourd-hui](../archive/wip/aujourd-hui-progress.md).
- **Indices et rappels du Palotin** (2026-11-11) : indices pendant une question, rappels (devoirs à
  rendre, révisions dues). Ouvrable. Journal : [palotins](../archive/palotins-progress.md).
- **Tenues des Palotins** (2026-12-19, lot d'écarts `morts-2`, M63) : la table `buddy_skins` (18
  emplacements en prod, 6 par Palotin, de « Base » à « Royal », débloqués par niveau ; images jamais
  faites) et la colonne `student_buddies.equipped_skin_id` sont gardées par décision de David pour
  de futures tenues. Aucun code ne les lit. Contexte : `docs/systeme/buddy-palotins.md`.
- **Répliques écrites des Palotins, jamais jouées** (2026-12-19, lot d'écarts `morts-2`, M78) : les
  10 anecdotes par Palotin (`buddyAnecdotes`, `src/lib/config/buddy-messages.ts`), par exemple une au
  passage d'un Tour de panse ; les répliques de présentation au-delà de la première (`onboarding`,
  `PalotinResult` ne lit que `[0]`). Gardées par décision de David. Contexte :
  `docs/systeme/buddy-palotins.md`.
- **Refaire la page de choix du Palotin** (2026-12-08) : l'élève neuf reçoit un Palotin au hasard et
  un bandeau l'envoie choisir le sien. Contexte : `docs/systeme/buddy-palotins.md`,
  [palotin-par-defaut](../archive/wip/palotin-par-defaut-progress.md).
- **Révision espacée en QCM** (2026-11-21) : la saisie est faite (#4196, 2026-12-16, choix
  « Lancer en flash-cards » / « Lancer en mode saisie ») ; le QCM reste à décider. Journal :
  [revision-saisie](../archive/wip/revision-saisie-progress.md).
- **« Ta dernière réponse » sur la carte de révision** et **type d'erreur** deviné par le moteur
  (2026-11-14). Journal : [erreurs-frequentes](../archive/wip/erreurs-frequentes-progress.md) § Suites.
- **Progression de l'élève colorée sur la roue du travail libre** (2026-11-30) : quelle mesure,
  quelles couleurs face au « vu en classe ». Journal : [travail-libre](../archive/wip/travail-libre-progress.md).
- _Possible :_ **listes préparées du travail libre** (2026-12-01) : seulement une « Ma série » de
  modèles choisis à la main sur une notion, si le besoin se présente. Même journal.
- **Limite de temps sur les jeux** (2026-11-16) : aucune limite aujourd'hui. Journal :
  [presentation-parents](../archive/wip/presentation-parents-progress.md).
- **Outils d'organisation pour les élèves** (réflexion, 2026-11-20, rien de tranché) : 40 idées
  classées dans [outils-organisation-idees.md](outils-organisation-idees.md). Y joindre le **rangement
  de leurs docs** sur l'accueil de la Documentation (« à réfléchir », David, 2026-12-21) : « Les
  outils de classe du prof » (tableau blanc, diaporamas, kanban) et « Le pomodoro et les documents
  du prof » sont dans « Élèves et classes », faute de mieux ; une rubrique « organisation » est une
  piste. Contexte : [accueil-doc](../archive/wip/accueil-doc-progress.md).
- **Jeux mathématiques inspirés d'ailleurs** (réflexion, 2026-12-19, rien de tranché) : recherche
  sur le web, 9 pistes détaillées (lore, moteurs, outils à créer, intérêt, attrait) et 3 questions dans
  [jeux-mathematiques-idees.md](jeux-mathematiques-idees.md).
- **Deuxième campagne des Épures d'Achras** (David, 2026-12-25 : plus tard) : rejouables à volonté, les 7 constructions
  des lots 2 et 3 (centre d'un cercle, tangentes, hexagone, triangle et carrés), qui ne tombent aujourd'hui que dans
  l'épure du jour. À rouvrir si des élèves finissent les 20 épures et en redemandent ; regarder d'abord, après la
  rentrée de janvier, combien jouent l'épure du jour et s'ils réussissent les figures longues. À trancher : ordre,
  déblocage, gidouilles. Journal : [epures-achras](../archive/wip/epures-achras-progress.md).
- **Un « coup défi » dans la Descente** (2026-12-19, à reparler après l'ouverture de la
  Descente) : un coup à part, plus long (une grille à rayer…), qui ferait beaucoup de dégâts (par
  exemple la moitié des points de vie de la Bête) ; variante : un défi réservé à la grosse Bête.
  Aujourd'hui les défis sont écartés des combats. Détail :
  [comptes-mere-ubu](../archive/wip/comptes-mere-ubu-progress.md) § Étape 2 : Descente.
- **Jeu de classe grisé pour une série de défis seuls** (2026-12-19, suite possible de
  `comptes-mere-ubu`, non demandée) : aujourd'hui le prof apprend au lancement que la série n'a
  que des défis (refus nommé) ; on pourrait griser la carte du Czar et du Grand Prix avant, comme
  pour les cartes de cours (`classGameDisabledReason`).

## Prof : contenus et suivi

- **Création des modèles de questions par le prof** (2026-10-26) : aujourd'hui l'admin seul.
- **Grille élève × exercice dans « Avancement » d'une distribution** (2026-12-11) : repérer
  l'exercice où la classe se dit « à retravailler ». Phase 0 : onglet ou remplacement, téléphone.
- **Éditeur riche : garder les couleurs de texte** (2026-11-20) : l'éditeur sait colorer mais perd
  la couleur à l'enregistrement. Journal : [texte-colore](../archive/wip/texte-colore-progress.md).
- **Blocs ubumark qui se trompent sans message au prof** (`erreurs-blocs`, 2026-10-25) : tableau de
  variations, arbre de probabilités, droite, trigonométrie.
- **LaTeX dans les étiquettes de figure** (2026-10-24) : `texte("$\sqrt{2}$")` dans un bloc figure.
- **Blockly** (2026-11-16) : blocs imposés ; nombre maximal de blocs pour les programmes de calcul
  (si un modèle le demande).
- **Robot dessiné → bloc robot** (2026-11-15) : 3 modèles QCM de CP-CE1. Journal :
  [suite-fleches](../archive/wip/suite-fleches-progress.md) (Q8).
- **Formes de série** (2026-11-12) : saisie dans les séries de chapitre (si l'usage la demande) ;
  retirer `with_help` / `phase_blocage`. Journal : [formes-de-serie](../archive/wip/formes-de-serie-progress.md) § Suites.
- **Doublons de l'arbre des notions** (David, 2026-12-21) : un même contenu rangeable à deux nœuds
  (second degré à trois endroits, x² = k, division euclidienne, contraposée…). Sans effet sur les
  thèmes (la table de correspondance les absorbe) ; gêne seulement le filtre Notion. À reprendre si
  ce filtre le demande. Revue complète : journal [annales-bac](../archive/wip/annales-bac-progress.md) § « Doublons : revue
  complète ».
- **Points du programme mal placés dans l'arbre** (David, 2026-12-21, ex-Q8.3 du chantier `annales-bac`) :
  ~13 points accrochés au mauvais nœud (point de 1re sur la notion parente, sous-notion qui ne porte que le
  point de Terminale ; cas « suite auxiliaire » en 1re). Ne sert plus au niveau des exercices (lu sur leurs
  points) ; sert encore aux points proposés à la saisie et au repli par les nœuds. Constat : journal
  [annales-bac](../archive/wip/annales-bac-progress.md) § Q8.
- **Thèmes d'exercice du collège et du primaire** (ADR 0058, 2026-12-21) : les 59 thèmes couvrent le lycée ;
  ceux du collège et du primaire sont à écrire, avec leurs nœuds. Table validée du lycée :
  [annales-bac-table-themes](../archive/wip/annales-bac-table-themes.md).
- **Sujets de l'épreuve anticipée** (2026-12-23) : pour un même centre et un même mois, il y a trois sujets
  (spécialité, hors spécialité, technologique) que `exam_papers` ne distingue pas. À régler avant de les importer.
- **Écrire les sources dans les « Grands classiques » déjà en base** (David, 2026-12-26). Données réelles
  ou fait historique → une ligne « Source : … » sous les données, dans chaque énoncé (guidé, autonome,
  deux langues). Fait d'office depuis `1gen-ajustement` (#4674) ; restent les fiches d'avant, soit 50
  chapitres le 2026-12-26, dont 2 seulement citent une source sous cette forme (`tcomp-ajustement`,
  `tcomp-convexite`). À faire : relever les exercices concernés, **retrouver et vérifier** chaque source
  (les journaux archivés `docs/archive/wip/classiques-<lot>-progress.md` en gardent une partie), corriger
  `data/fiches/classiques-<lot>/`, puis les exercices en base : `classiques:creer` ne fait que créer, il
  faut un script de retouche, lancé par David. Règle : skill `/classiques-chapitre` § 3.

## Modèles de questions et programmes

- **Modèles qui peuvent se servir du bloc « nombre aléatoire entre a et b »** (David, 2026-12-24 ;
  outil 125, #4522). L'élève peut maintenant **écrire** une simulation dans ` ```calcul ` (`niveau: 3e`) ;
  aucun modèle ne le demande encore, on fait seulement choisir, lire ou compléter. Relevé vérifié
  en prod le 2026-12-24 (tous publiés) ; les programmes ci-dessous passent le contrôle du bloc.
  - **À compléter d'une variation « écris le programme »** :
    - `c7928fc7` « Simuler deux épreuves indépendantes » (3-034) : somme de deux dés
      (`afficher nombre aléatoire entre 1 et 6 + nombre aléatoire entre 1 et 6`) ; nombre de Pile sur deux pièces. La v0
      fait déjà choisir entre ces tirages et « un nombre entre 2 et 12 », que le bloc compte faux.
    - `6e99d291` « Écrire un programme pour résoudre un problème (3e) » (3-051) : compter les 6 sur
      un nombre de lancers choisi (`répéter nombre [ … ]`, `essais: 1 ; 2`).
  - **À doubler d'un modèle neuf « écrire »** (3-051, série « Simuler avec un programme · Algorithmes »
    de 3e, faite en Scratch à lire faute de l'outil) :
    - `9f4ddef8` « Scratch : que simule ce programme ? » → simuler un dé, une pièce, deux dés ;
    - `2e131398` « Scratch : compléter une simulation de deux dés » → compter les sommes égales à 7,
      les doubles ;
    - `10e7dfde` « Scratch : la fréquence affichée par une simulation » → afficher `compteur ÷ nombre` ;
    - `57d6c759` « Méthode : quel tirage au hasard pour simuler l'expérience ? » (3-034, à choix) →
      écrire le tirage au lieu de le choisir.
  - **Bloqués par le niveau** : `982e0271`, `f5fad2c2`, `017bb29c` (simulations Scratch de 4e, 4-068).
    Le bloc est réservé à la 3e ; l'ouvrir en 4e est à décider par David.
  - **Avant d'écrire** : l'outil doit être en production (`deploy:prod`) avant de publier ou de
    retoucher un modèle ; jamais un grand nombre de lancers imposé (refusé : trop de cas). Règles :
    [blockly.md](../systeme/blockly.md) § Nombre aléatoire.
- **Revoir la lecture en syntaxe custom des formules `$…$` des modèles** (David, 2026-12-25, écart V392).
  Entre dollars, c'est censé être du LaTeX, lu par le seul parseur LaTeX, comme dans les fiches. Dans un
  modèle, le site relit d'abord toute la formule en syntaxe custom et ne la garde en LaTeX que s'il
  n'y arrive pas : la même écriture change donc de sens selon ce qui l'entoure (`$4!=24$` s'affichait
  « 4 ≠ 24 », `$6!=6\times5!$` était juste). Origine : les valeurs tirées s'insèrent en syntaxe custom
  (`e8731b6cd`, 2026-02-03). Piste : ne convertir que la valeur insérée. À mesurer d'abord : les modèles
  qui comptent sur cette lecture (`$a/b$` rendu en fraction), et ce qui s'y est greffé (coefficients
  nettoyés `1x` → `x`, sens de `AB`, cases `?`, grandeurs). Code : `convertMathZonesToLatex`,
  `src/lib/questions/generator/content-resolver.ts`.
- **Préparations de 2de à compléter** (2026-12-17) : le chantier `seconde` est clos, mais son tableau
  « Préparations à revoir » attend des Cours du collège (règle des signes, moyenne pondérée, fréquence,
  multiples et critères, résolution d'équation). À relire à chaque chapitre de 4e ou
  de 5e fait par `/series-chapitre`. Journal : [seconde](../archive/wip/seconde-progress.md).
- **Programmes Python à écrire** (2026-12-01) : 1re et Tle techno n'ont que des modèles « lire »
  alors que le programme demande « écrire » ; Tle complémentaires : points 284 et 317 sans modèle
  « écrire » ; Tle expertes : aucun modèle publié. Avant la phase 0, relire les journaux
  `questions-1techno` / `questions-ttechno` (une décision « lire seulement » y est peut-être).
- **Vérifier les niveaux des modèles face à leurs points du programme** (2026-11-26) : 109 modèles
  publiés sans aucun point ; années en trop non vérifiées. À faire avec le chantier suivant.
- **Étiquettes (tags) sur les modèles de questions** (2026-11-26) : aucun sur les ~2 700 modèles ;
  servirait les recherches transversales (« lecture graphique »).
- **Tags : chantier à reprendre entièrement** (David, 2026-12-20, pendant la phase 0 d'`annales-bac`) :
  les tags d'exercices font doublon avec le classement (les plus employés sont des notions :
  « polynômes du second degré » 34, « dérivée » 21, « intégration » 13). Important, à revoir
  complètement, hors du chantier `annales-bac`. Mesures : journal
  [annales-bac](../archive/wip/annales-bac-progress.md). Le point précédent (tags des modèles)
  s'y rattache.
- **Retirer l'arrondi du registre** (2026-12-05) : rendre la valeur pleine. Défauts vus, à inscrire
  au registre des écarts à l'ouverture. Journal : [registre-reference](../archive/wip/registre-reference-progress.md).
- **« Comment ? » de `.dériver (e^x)^2` ne s'ouvre pas** (2026-10-25) : étapes de même identifiant.
- **`evaluation-numerique` : la ligne de calcul de l'Atelier** (ouvert le 2026-10-27, **en pause en
  phase 0** depuis le 2026-10-28, rien codé). Après `a = 3`, `x + a` reste `x + a` (remplacé
  seulement si toutes les lettres ont une valeur) ; calculs numériques : étapes, `0/0`, `sqrt(-4)`,
  `3×10^20`. D1-D3 déjà validées. Reprendre : `/reprendre evaluation-numerique` (worktree
  `ubumaths-wt-evaluation-numerique`, journal sur la branche `feat/evaluation-numerique`, très en
  retard sur `main`).

- **Modèles de vocabulaire avec mots proposés** (David, 2026-12-28, suite de `mots-proposes`) : « cette droite est la
  ____ du segment » (médiatrice, médiane, hauteur, bissectrice…), case de texte à `pool`. Phase 0 d'abord : notions,
  niveaux.

## Royaume, social

- **Avatar : image personnelle payée en gidouilles, validée par le prof** (David, 2026-12-28 ; son idée de
  départ : acheter le droit de montrer son avatar Google ou celui d'un autre service). Piste proposée :
  l'élève envoie une image depuis son appareil ; le prof l'accepte ou la refuse **avant** que quiconque la
  voie, un refus rend les gidouilles ; Chiphre garde sa copie. Pas de lien vers un service extérieur :
  l'image y change sans contrôle après validation (vu avec les photos Google, retirées de l'affichage par
  #4774). À trancher en phase 0 : « pas de photo de soi », consentement parental, qui voit l'image,
  effacement, prix. Avant, plus simple : le catalogue de la boutique d'avatars est **vide** en prod (0
  avatar au 2026-12-28), il manque les images et les prix ([boutique-avatars](boutique-avatars-progress.md)).
- **Le code de l'Ordre** (2026-11-17) : calcul du grade et des galons, affichage, cérémonie. Règle :
  `docs/Chiphres/lore-pataphysique.md` § VII. À trancher : qui voit le grade, galons au plus, points
  de l'année d'avant. Journal : [ordre-grande-passoire](../archive/wip/ordre-grande-passoire-progress.md).
- **Cache-cache : le pack des polyèdres** (2026-12-21, clôture de `qui-est-ce`) : dernier pack de
  l'ordre de D6 (entiers, fractions, figures, courbes faits). Phase 0 d'abord : niveau, ce que montre
  la carte, liste des questions. Point de départ : `src/lib/utils/guess-who/polyhedron-properties.ts`
  sur la branche `origin/claude/guess-who-math-game-hOQCl` (à relire, pas à copier tel quel), et
  les autres packs qu'elle propose (expressions…). Détail :
  [qui-est-ce](../archive/wip/qui-est-ce-progress.md).
- **Messagerie privée** (2026-11-22, « délicat avec le RGPD », pas urgent) : cassée et sans lien qui
  y mène. Question d'abord : la réparer, la réparer et l'ouvrir, ou la retirer. Écarts :
  `docs/systeme/messagerie-et-moderation.md`.
- **Tuteur : remplacer Groq par Mistral** (2026-11-16, reporté : pas d'API gratuite chez Mistral).
- _Réflexion :_ **visio pour les cours particuliers** (2026-10-05) : rien décidé.

## Sécurité et outillage

- **Failles `glob` et `minimatch`** (David, 2026-12-31 : PR à préparer **à partir du 2027-01-02**, quand les
  correctifs auront 3 jours). 12 alertes Dependabot modérées ou faibles, non exploitables : aucun import
  dans `src/`, seulement un script, ESLint et le build Vercel. Une seule PR : `glob` 15 en dépendance de
  développement, planchers `glob@13` (≥ 15.0.14) et `minimatch` (≥ 11.0.25) relevés dans
  `pnpm-workspace.yaml`, build Vercel vérifié avant le merge. Elle remplace la PR Dependabot #4942, à
  fermer alors : seule, elle laisse l'ancien `glob` de `@vercel/nft`.
- **`max_attempts` des exercices Python contournable** (2026-12-10, quand un prof s'en servira) :
  un essai sans distribution échappe à la limite ; compter tous les essais de l'élève sur
  l'exercice. Noté dans `docs/systeme/python/README.md` § Lacunes connues.
- **Outillage** (2026-11-22, issu d'`environnement-workflow`) : `pnpm pret` (avis : ne pas la faire),
  tsgo en CI, pistes à distance jamais retenues. Journal :
  [environnement-workflow](../archive/environnement-workflow-progress.md).
- **Étude `etude-rust-wasm` : un moteur de calcul Rust/WASM pour l'Atelier ?** (2026-12-06, **prête à
  reprendre** : `lois-post-bac` est clos depuis le 2026-12-09). Conclusion provisoire : non. Reste à refaire les
  mesures machine au repos, par la tâche de nuit (relevé nocturne du corpus à poser d'abord, petite
  PR), puis à mesurer sur iPhone et à appliquer le critère chiffré du rapport (§ 7). Reprendre :
  `/reprendre etude-rust-wasm`. Journal : [etude-rust-wasm](etude-rust-wasm-progress.md) ; rapport :
  [etude-moteur-rust-wasm.md](etude-moteur-rust-wasm.md).
- **`rsvelte`, outils Svelte en Rust : à réévaluer quand le projet aura mûri** (David, 2026-12-26 :
  « on laisse le projet mûrir »). [Dépôt](https://github.com/baseballyama/rsvelte), « expérimental »,
  presque un seul mainteneur. Essai de la 0.10.0 sur une copie de notre code :
  - **types** (`rsvelte typecheck` + `tsrs`) : 9 s et 1,5 Go pour tout le projet, erreurs injectées
    bien signalées ; pas comparé à `svelte-check` erreur par erreur. **Le premier à reprendre** :
    un `pnpm check:rapide` au quotidien, `pnpm check` faisant foi en CI ;
  - **lint** : 0,8 s, mais nos règles ESLint maison seraient à porter ; **format** : 546 fichiers
    à reformater, sans bénéfice ;
  - **compilateur** : 1 392 composants compilés, sorties identiques à 97 % (mode runes, hors mise en
    forme), gain d'environ 4 s par build. Exige Node 26, une version exacte de Svelte (5.62.0) et
    `vite-plugin-svelte` 7.4.

  Reprendre quand : version stable annoncée, ou `pnpm check` devenu trop lent. Piège de l'essai :
  copier `node_modules/$app` au lieu de le lier, sinon des milliers de fausses erreurs `./$types`.

- **Écritures Svelte dépassées et reformatage `prettier`** (David, 2026-12-26, suite de #4670). Rien
  n'est cassé, mais Svelte 5.63 signale environ 1 900 avertissements. À faire **quand peu de
  worktrees sont ouverts** (des centaines de fichiers touchés), une PR par étape :
  1. **`prettier` 3.10 et `prettier-plugin-svelte` 4.2**, écartés de #4670 : environ 330 fichiers à
     reformater. D'ici là, la PR Dependabot qui les contient reste rouge au lint, et retient
     les autres paquets du même groupe (`vite` dans #4747, 2026-12-28) ;
  2. **`{@const x = …}` → `{const x = $derived(…)}`** : 1 343 dans 283 fichiers, conversion
     automatique `npx sv migrate const`. Vérifier d'abord que `prettier` met bien en forme la
     nouvelle écriture ;
  3. **`class:nom={…}` → attribut `class` avec un objet ou un tableau** : 457 ;
  4. **`use:` → `{@attach …}`** : 127, à la main. Surtout `use:enhance` : étendre d'abord notre
     enveloppe (`src/lib/utils/enhance.ts`) à cette forme, et vérifier les formulaires de près.
     `use:dndzone` (bibliothèque) par `fromAction`. Nos propres fonctions une par une : un
     attachement est relancé en entier quand une donnée réactive qu'il lit change.
