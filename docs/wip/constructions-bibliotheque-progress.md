# Chantier « constructions-bibliotheque » — `/constructions`, bibliothèque de constructions classiques

## Reprendre ici

_Mis à jour le 2026-12-10, après #3849 et `db:migrate`._

- **État** : lots 1 à 4 en prod, **86 constructions publiées** sur chiph.re/constructions (14 sous « Pour aller plus loin »). Vérifié en prod (lecture) : 86 publiées et rangées, 14 sans niveau, md5 des 21 scripts du lot 4 = source.
- **Prochaine action** : tout l'inventaire est fait sauf J7 (règle marquée) et F1 (quadrillage), écartés par David (§ 2, § 8) → proposer à David la clôture du chantier (versement dans `docs/systeme/`, journal archivé) ; le retrait du convertisseur `/constructions/conversion` reste une décision à part (§ 2).
- **En attente de David** : go de clôture.
- **Pièges en cours** : L184, L185, L186 au registre (moteur de constructions) ; remplissage entre arcs = outil n° 120.
- **Worktree / branche** : aucun.

## 1. Origine

Chantier `constructions-publiques` clos le 2026-12-09 (journal : `docs/archive/wip/constructions-publiques-progress.md`) :
`/constructions` se lit sans compte, mais ne montre que 8 anciennes constructions converties de
l'ancien moteur, dont 3 en erreur. David : `/constructions` doit être une bibliothèque de
constructions classiques, de la plus simple à la plus complexe, à la manière d'instrumenpoche.

## 2. Décisions (David, « je valide », 2026-12-09)

- **Réécrire de zéro** dans notre langage, avec les chorégraphies du moteur ; s'inspirer
  d'instrumenpoche (site), **ne pas convertir** ses scripts (règle d'`extern/` : s'inspirer,
  réimplémenter, jamais copier ni traduire). Le convertisseur `/constructions/conversion` deviendra
  inutile ; son retrait sera une décision à part.
- **Contenu** : tout l'inventaire sauf J7 (trisection à la règle marquée : un instrument neuf pour
  une seule page), remise à plus tard.
- **Ordre** : simple → complexe, **un filtre par niveau** au-dessus (pas de parcours séparés).
- **Lots** : lot 1 = les 18 constructions à chorégraphie existante + les incontournables de 6e–5e
  composables avec l'existant (carré, rectangle, symétriques, hauteurs, médianes, centre d'un
  cercle) ; lot 2 = gestes manquants (report de longueur, triangle par trois longueurs, règle
  graduée, rapporteur) et les constructions qui en dépendent ; lot 3 = art, curiosités, rares.
- **Plusieurs manières = une page par manière** (« Médiatrice au compas », « Médiatrice à
  l'équerre »), groupées côte à côte dans la liste.
- **Les 8 publiées** : les 3 en erreur sont dépubliées par David tout de suite (les deux calcul
  mental restent en brouillon, à recaser plus tard) ; les 4 de géométrie (parallélogramme par ses
  diagonales, partage en trois, symétrique au compas, axes de symétrie et carré) sont dépubliées
  quand leur réécriture est en ligne ; « Segment avec marque » est dépubliée à la sortie du lot 1.

## 3. Question d'accès (à trancher par David)

Filtre par niveau, famille, rang et regroupement des manières demandent des informations neuves sur
chaque construction (famille, niveau, rang, groupe), donc une migration. Question : **qui pourra
lire quoi, qu'il ne pouvait pas lire avant ?** Proposition : personne de plus ; ces informations
sont lues comme le reste d'une construction publiée (fonctions `get_public_constructions` /
`get_public_construction`, tout le monde, sans compte), et seul le prof les écrit.

## 4. Phase 0 du lot 1 — proposition (2026-12-09, à valider par David)

### Liste exacte : 25 pages

Une page par manière (§ 2). Les chorégraphies du moteur ont 17 manières
(`core/choreographies/*.ts`, champ `id` des voies) ; elles font 17 pages. Les incontournables
composables de 6e–5e en font 8 de plus.

| Groupe            | Page (titre proposé)                               | Niveau | Inventaire | Moteur                                     |
| ----------------- | -------------------------------------------------- | ------ | ---------- | ------------------------------------------ |
| Milieu            | Milieu d'un segment à la règle graduée             | CE2    | A2         | `milieu @mesure`                           |
| Perpendiculaire   | Perpendiculaire à l'équerre                        | CM1    | A5, D1     | `perpendiculaire @equerre`                 |
| Perpendiculaire   | Perpendiculaire au compas (arcs égaux)             | 5e     | D2         | `perpendiculaire @euclide`                 |
| Perpendiculaire   | Perpendiculaire au compas (rayon libre)            | 5e     | D2         | `perpendiculaire @euclide`                 |
| Parallèle         | Parallèle à l'équerre (en faisant glisser)         | 6e     | D3         | `parallele @equerre`                       |
| Parallèle         | Parallèle par deux perpendiculaires, à l'équerre   | 6e     | D4         | `parallele @equerre`                       |
| Parallèle         | Parallèle par deux perpendiculaires, au compas     | 5e     | D4         | `parallele @euclide`                       |
| Parallèle         | Parallèle au compas (parallélogramme)              | 5e     | B10        | `parallele @euclide`                       |
| Médiatrice        | Médiatrice à la règle graduée et à l'équerre       | 6e     | D5         | `mediatrice @mesure`                       |
| Médiatrice        | Médiatrice au compas (arcs égaux)                  | 6e     | D6         | `mediatrice @euclide`                      |
| Médiatrice        | Médiatrice au compas (cercles de rayon AB)         | 5e     | D6         | `mediatrice @euclide`                      |
| Bissectrice       | Bissectrice au rapporteur                          | 6e     | C2         | `bissectrice @mesure`                      |
| Bissectrice       | Bissectrice au compas (arcs égaux)                 | 5e     | C3         | `bissectrice @euclide`                     |
| Bissectrice       | Bissectrice au compas (arc et milieu)              | 5e     | C3         | `bissectrice @euclide`                     |
| Angle             | Reporter un angle au compas                        | 5e     | C4         | `transporte @euclide`                      |
| Triangles         | Triangle équilatéral au compas                     | 6e     | B5         | `triangle_equilateral @euclide`            |
| Cercle            | Cercle circonscrit à un triangle                   | 5e     | E1         | `cercle_circonscrit @euclide`              |
| Carré             | Carré de côté donné                                | CM1    | B1         | composé                                    |
| Rectangle         | Rectangle de dimensions données                    | CM1    | B2         | composé                                    |
| Symétrie axiale   | Symétrique d'un point à l'équerre                  | 6e     | F2         | composé (report au compas, pas à la règle) |
| Symétrie axiale   | Symétrique d'un point au compas                    | 6e     | F3         | composé                                    |
| Symétrie centrale | Symétrique d'un point par rapport à un point       | 5e     | F5         | composé                                    |
| Triangle          | Hauteur d'un triangle (dont la hauteur extérieure) | 5e     | D8         | composé                                    |
| Triangle          | Médiane d'un triangle                              | 5e     | D9         | composé                                    |
| Cercle            | Retrouver le centre d'un cercle                    | 5e     | E2         | composé                                    |

### Comportements

- **Nominal** : `/constructions`, sans compte, liste les pages publiées de la plus simple à la plus
  complexe ; les manières d'un même groupe sont côte à côte (« Médiatrice » : trois cartes). Au-dessus,
  un filtre par niveau (Tous, CE–CM, 6e, 5e, 4e, 3e, 2de, Pour aller plus loin).
- **Limite** : un niveau sans construction → « Aucune construction pour ce niveau pour l'instant. »
  Un groupe dont une seule manière est publiée → une carte seule, sans titre de groupe.
- **Erreur** : une construction dont le script ne se lit plus n'est jamais montrée en erreur à un
  visiteur. Le prof la voit marquée dans l'éditeur.
- **Écriture** : le prof donne niveau, groupe et rang dans l'éditeur de constructions ; personne
  d'autre.

### Questions ouvertes

1. Filtre « 5e » : les seules constructions de 5e, ou celles de 5e **et des niveaux d'avant** ?
2. Les 25 pages ci-dessus : garder, retirer, ajouter ?

### Décisions (David, « ok pour les recos », 2026-12-09)

- **Accès** : personne de plus. Niveau, groupe et rang se lisent comme le reste d'une construction
  publiée (`get_public_constructions` / `get_public_construction`) ; seul le prof les écrit.
- **Filtre** : le niveau choisi seul (pas les niveaux d'avant) ; « Tous » garde tout, dans l'ordre.
- **Liste** : les 25 pages du tableau, sauf « Symétrique d'un point à l'équerre » (F2), qui passe au
  lot 2 (report à la règle graduée, comme en classe), remplacée par « Cercle de centre O passant par
  A » (A4, CM1, groupe Cercle, composé). Toujours 25 pages.

## 5. PR 1 du lot 1 — rangement (2026-12-09)

- Migration `20261209171930_constructions_bibliotheque_niveau_groupe_rang.sql` : colonnes
  `grade` (CP…2, contrainte), `group_label` (≤ 80), `rank` (0–100 000) ; `get_public_constructions`
  recréée (drop + create : son type de retour change) avec ces colonnes, triée par rang puis titre.
  Additive, rollback en tête.
- Preuve rouge : `tests/integration/constructions-lecture-publique.test.ts`, 4 rouges sans la
  migration (colonnes, rangement, ordre, élève sans écriture), 14/14 avec. Le test « niveau inconnu »
  attend le nom de la contrainte (sans migration il passait pour une autre raison).
- Code : `src/lib/constructions-library/` (filtre, groupes, champs → API ; `LibraryFields.svelte`),
  API (`librarySchema` dans POST et PUT, 400 sur niveau de lycée, rang décimal ou négatif, groupe
  trop long), liste `/constructions` (filtre en boutons, groupes encadrés, badge de niveau, titres sur
  deux lignes), éditeur (création et modification ; case native remplacée par `MyCheckbox`).
- Vu à l'écran (base locale, 6 constructions « zz-démo » retirées après) : ordi et iPhone, 0 erreur ;
  Chrome : filtres 5e / CE–CM / 3e (message vide), PUT 200 puis 400 sur `T_SPE`.
- Revue `code-reviewer` : aucun bloquant. Corrigés : un rang décimal saisi part tel quel (l'API
  répond 400 au lieu d'effacer le rang en silence) ; filtres cachés quand rien n'est publié. Laissé :
  les brouillons du prof ne sont pas filtrés par niveau (voulu, la section « Publiées » seule l'est).
- Audit `security-auditor` : aucun finding bloquant (fonction, droits sans PUBLIC, policies
  inchangées, Zod aligné sur les contraintes, additive). Corrigés : rollback qui dit perdre le
  rangement saisi ; test « élève » rendu indépendant de l'ordre. Les 4 conditions de `db:migrate`
  sont réunies (accès tranché, rouge vérifié, audit sans bloquant, additive + rollback).
- #3813 mergée le 2026-12-09 (CI verte, `pr:merger`) ; `db:migrate` : une seule migration en
  attente (la nôtre, vérifié par `migration list --linked`), jouée.

## 6. PR 2 du lot 1 — les 25 constructions (2026-12-09)

### Décision (David, « je te suis », 2026-12-09)

- **Arrivée en prod : migration de contenu**, comme les modèles de questions. Les scripts vivent
  dans le dépôt (`src/lib/constructions-library/classiques.ts`), un test joue chacun jusqu'au bout ;
  la migration est générée depuis ce fichier.
- **En brouillon** (`is_public = false`) : David relit dans l'éditeur et coche « publiée » une par une.
  Rien n'apparaît sur `/constructions` sans lui.

### Comportements

- **Nominal** : après `db:migrate`, le prof voit 25 brouillons neufs, chacun avec titre, description,
  niveau, groupe et rang ; chaque script se joue jusqu'au bout sans « ⚠ Arrêt ».
- **Limite** : la migration rejouée n'ajoute rien de plus (identifiants fixes, conflit ignoré) ;
  une construction déjà retouchée par le prof n'est pas écrasée.
- **Erreur** : un script qui ne se joue plus (moteur changé) fait rougir le test, pas la prod.
- **Accès** : aucun changement (brouillons lus par le prof seul ; publiées comme avant).

### Rangs (simple → complexe : niveau, puis groupe)

10 Milieu à la règle graduée (CE2) · 20 Cercle de centre O passant par A (CM1) · 30 Perpendiculaire
à l'équerre (CM1) · 40 Carré · 50 Rectangle (CM1) · 60–70 Parallèles à l'équerre (6e) · 80–90
Médiatrice règle + équerre, compas arcs égaux (6e) · 100 Bissectrice au rapporteur (6e) · 110
Triangle équilatéral (6e) · 120 Symétrique au compas (6e) · 130–140 Perpendiculaires au compas (5e) ·
150–160 Parallèles au compas (5e) · 170 Médiatrice cercles de rayon AB (5e) · 180–190 Bissectrices au
compas (5e) · 200 Reporter un angle · 210 Symétrique par rapport à un point · 220 Hauteur · 230
Médiane · 240 Cercle circonscrit · 250 Centre d'un cercle (5e). Groupes : ceux du tableau du § 4.

### Fait (2026-12-09)

- Scripts écrits de zéro par `geometry-expert` (`classiques.ts`) ; migration générée
  (`scripts/constructions-bibliotheque/migration-contenu.ts`), test qui la compare au générateur.
- Tests : `classiques.test.ts` 84 (joué jusqu'au bout, voie de chorégraphie jouée = liste attendue
  entière, chaque arc écrit en dur passe par un point de la figure — rouge vérifié en faussant un
  rayon) ; intégration 3 (brouillons rangés avec description, invisibles d'un visiteur, rejouée sans
  effet) — **rouge vérifié sans la migration** (fichier vidé : 2 rouges).
- Vu à l'écran (Chromium, prof, base locale, lecteur amené à la fin) : 25/25 sans « ⚠ Arrêt » ni
  erreur de console, figures justes. Remarques : axes et grille du lecteur gênent (droites
  collées à l'axe des ordonnées) → question à David ; prime « ′ » peu lisible dans la police
  de la toile (moteur, préexistant) ; noms des droites coupés au bord droit.
- Revue `code-reviewer` (Opus) : aucun bloquant. Corrigés : bissectrices tracées en droite alors
  que la consigne dit demi-droite (droite masquée, demi-droite d'origine O tracée) ; test de
  chorégraphie en `toEqual` ; test des arcs ; description vérifiée en intégration ; identifiants
  en anglais.
- Accès : aucune policy changée, brouillons (prof seul). Pas de `security-auditor` : ni auth, ni
  RLS, ni API, ni données d'élèves touchées (contenu seul).
- Contournements du moteur notés dans `docs/systeme/geometrie/constructions.md` (arc de 1° pour
  prendre un écartement, rayons d'arc en nombres, `_m` + `texte` pour les primes).
- CI : motif `src/lib/constructions-library/classiques.ts` ajouté au filtre `paths` de
  `nightly-integration.yml` (le test d'intégration le lit ; refus du pre-push sinon).
- #3815 mergée le 2026-12-09 (CI verte au 2e passage : cliquet des types du test des arcs corrigé).
  `security-auditor` : aucun finding bloquant. `migration list --linked` : une seule en attente (la
  nôtre) ; `db:migrate` joué ; vérifié en prod : 25 brouillons, 0 publiée.

## 7. PR d'affichage — repère sur demande, barre latérale (2026-12-09)

Worktree `ubumaths-wt-constructions-bibliotheque-affichage`, branche
`feat/constructions-bibliotheque-affichage`.

- **`@repere`** : `core/repere.ts` (`scriptWantsRepere`, directive de premier niveau). Le lecteur
  affiche grille, axes et projections si `showGrid` **ou** `@repere` ; la toile ne dessine les
  projections d'un point libre qu'avec le repère. Page publique : `showGrid={false}`. Éditeur et
  conversion : `true`, inchangés. Démo (`/demo/constructions`) : `false` déjà, elle perd ses
  projections sans `@repere` (conforme à « rien par défaut »).
- **Barre latérale** : `w-20` → `w-24`, liens `w-16` → `w-22`. Mesuré dans Chromium : avant,
  « Constructions » (80,6 px) allait de −0,8 à 79,8 px dans une barre de 80 ; après, 7,2 à 87,8 px
  dans une barre de 96, à l'intérieur de son lien (4 à 92). Calculatrice, Chiffrement, Zygomatics
  débordaient aussi de leur lien de 64 px : tous tiennent désormais.
- **Vu à l'écran** (Chromium, 1440 px) : les 31 constructions de la base locale, chaque étape animée
  sondée pendant l'animation : 0 grille, 0 projection ; une construction d'essai `@repere` (ligne
  locale, effacée après) : grille, axes, 4 projections. iPhone (`pnpm voir`, WebKit) : une classique
  sans repère, l'essai avec. 0 erreur de console.
- **Défaut préexistant vu sur iPhone** (pas corrigé ici) : la toile du lecteur fait 800 px de large
  et dépasse à droite de l'écran sur `/constructions/[id]` → à ranger au lot 2 avec la prime et les
  noms de droites coupés.
- Tests : `core/__tests__/repere.test.ts` (7), `components/__tests__/ConstructionPlayer-repere.svelte.test.ts`
  (5, rouges sans le correctif : 2 sur 5).

- Revue `code-reviewer` Opus : aucun finding bloquant ; `@repere` ignoré hors premier niveau → précisé dans la doc.

## 8. Phase 0 du lot 2 — proposition (2026-12-10, à valider par David)

### Ce que le moteur sait déjà (vérifié dans le code)

- Le langage sait déjà **écrire** chaque objet du lot 2 : `segment(A, longueur=L, direction=B)`,
  `point(A, longueur=L, direction=B)`, `cercle(O, rayon=r)`, `arc(O, rayon=r, debut=…, fin=…)`,
  `intersection(c1, c2, k)`. Il ne sait pas les **animer avec le bon geste** : un segment de
  longueur donnée se trace comme un segment quelconque (règle posée, aucune graduation lue), et le
  lot 1 prend un écartement de compas par un « arc de 1° » (§ 6).
- Le rapporteur ne s'anime que dans `bissectrice @mesure` ; aucun objet ne sait « une demi-droite
  qui fait 50° avec [OA) ».

### Gestes proposés : 4 chorégraphies, 1 forme neuve

| Geste                         | Écriture dans le script                                   | Ce qu'on voit                                                                      |
| ----------------------------- | --------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| G1 Règle graduée              | `segment(A, longueur=5, direction=B) @mesure`             | règle posée, 0 en A ; crayon à la graduation 5 ; point, puis trait                 |
| G2 Compas ouvert sur la règle | `cercle(O, rayon=3) @mesure` (et `arc(…) @mesure`)        | règle posée à part ; pointe sur 0, mine sur 3 ; compas piqué en O ; tracé          |
| G3 Report au compas           | `point(A, longueur=distance(B, C), direction=D) @euclide` | compas pris sur [BC] ; piqué en A ; arc qui coupe [AD) ; point                     |
| G4 Rapporteur                 | `demidroite(O, A, angle=50) @mesure` (**forme neuve**)    | rapporteur centré en O, 0 sur [OA) ; point à la graduation 50 ; demi-droite tracée |

Le **triangle par trois longueurs** n'a pas besoin d'un geste à lui : [AB] par G1, deux arcs par G2,
C à leur intersection. Idem pour l'isocèle.

### Liste : 13 pages

| Groupe            | Page (titre proposé)                                     | Niveau | Inv. | Gestes       |
| ----------------- | -------------------------------------------------------- | ------ | ---- | ------------ |
| Segment           | Segment de longueur donnée                               | CE1    | A1   | G1           |
| Cercle            | Cercle de centre et de rayon donnés                      | CE2    | A3   | G2           |
| Longueur          | Reporter une longueur au compas                          | CM1    | A6   | G3           |
| Longueur          | Reporter les côtés d'un polygone bout à bout (périmètre) | CM2    | A7   | G3           |
| Triangle          | Triangle rectangle (côtés de l'angle droit donnés)       | CM1    | B3   | G1 + équerre |
| Triangle          | Triangle connaissant ses trois longueurs                 | 6e     | B4   | G1, G2       |
| Triangle          | Triangle isocèle (base et côtés égaux donnés)            | 6e     | B6   | G1, G2       |
| Angle             | Angle de mesure donnée au rapporteur                     | 6e     | C1   | G4           |
| Symétrie axiale   | Symétrique d'un point à l'équerre                        | 6e     | F2   | équerre, G1  |
| Triangle          | Triangle : un angle et les deux côtés qui l'encadrent    | 5e     | B7   | G1, G4       |
| Triangle          | Triangle : un côté et les deux angles adjacents          | 5e     | B7   | G1, G4       |
| Polygone régulier | Polygone régulier au rapporteur (angle 360°/n)           | 5e     | H5   | G2, G4       |
| Rotation          | Image d'un point par une rotation                        | 3e     | F8   | G3, G4       |

Hors lot 2 : F1 (symétrique sur quadrillage, demande un fond quadrillé, 4e geste de l'inventaire
non retenu au § 2).

### Découpage en PR

1. **PR A, affichage** (défauts déjà vus) : toile du lecteur à la largeur de l'écran sur iPhone
   (aujourd'hui 800 px fixes, `ConstructionPlayer.svelte:55`), noms de droites gardés dans la toile,
   prime « ′ » lisible.
2. **PR B, gestes** : G1 à G4 avec leurs tests (moteur seul, rien de neuf sur `/constructions`).
3. **PR C, les 13 pages** : scripts, migration de contenu en brouillon, puis publication par
   migration comme au lot 1.

### Comportements

- **Nominal** : sur `/constructions/[id]` de « Segment de longueur donnée », on voit la règle se
  poser, son 0 sur A, le crayon aller à 5 et le trait se tracer ; la consigne dit « On place le 0 de
  la règle sur A ; on marque la graduation 5 cm ».
- **Limite** : longueur plus grande que la règle (15 cm), angle de 0° ou de plus de 180° → le
  script s'arrête avec un message clair dans l'éditeur (jamais montré au visiteur : brouillon).
  Longueur non entière (3,5 cm) : lue au millimètre.
- **Erreur** : `@mesure` sur un segment sans `longueur=` → la voie ne s'applique pas, le segment
  se trace comme aujourd'hui.

### Questions ouvertes

1. Les 13 pages : garder, retirer, ajouter ?
2. Les pages du lot 1 qui « font semblant » (rectangle : « on pose la règle graduée » sans la
   montrer ; carré : arc de 1° pour le compas) : les refaire avec G1 / G3 dans le lot 2 (nouvelle
   migration, elles sont en prod), ou les laisser ?
3. Forme neuve `demidroite(O, A, angle=50)` : d'accord pour l'ajouter au langage ?

### Décisions (David, « je valide » les recos, 2026-12-10)

- **Liste** : les 13 pages telles quelles ; F1 (quadrillage) hors lot.
- **Lot 1 refait** : carré, rectangle et toute page du lot 1 qui prend un écartement par l'« arc de 1° »
  sont refaits avec les vrais gestes, dans la PR des 13 pages (migration de plus) ; liste comptée avant
  de coder.
- **Forme neuve** `demidroite(O, A, angle=50)` : oui. Angle positif = sens inverse des aiguilles
  d'une montre ; `angle=-50` pour l'autre côté.
- **Ordre** : PR A (affichage) d'abord.

## 9. PR A du lot 2 — affichage (2026-12-10)

Worktree `ubumaths-wt-constructions-bibliotheque-affichage2`, branche `fix/constructions-affichage-iphone`.

- **Toile à la largeur de l'écran** : le lecteur mesure sa largeur ; plus étroite que la toile
  (800 px), la toile prend cette largeur et l'échelle baisse d'autant (`core/fit-canvas.ts`,
  ratio au centième vers le bas, toile remontée par `{#key}` car GeometryCanvas ne lit son
  échelle qu'au montage). Même fenêtre mathématique, noms et traits à leur taille (une réduction
  CSS les aurait mis à 7 px). Page `/constructions/[id]` : carte `w-fit max-w-full`.
- **Noms coupés au bord droit** : c'étaient les 800 px qui dépassaient de la carte sur iPhone ;
  vu à 1440 px, aucun nom coupé sur les 25. Réglé par le point précédent.
- **Prime** : `M'` s'écrivait avec l'apostrophe de KaTeX_Main. Les primes de fin de nom
  deviennent un vrai « ′ », 0,8 em, remonté de 35 % (`label-primes.ts`, `PrimedLabel.svelte`),
  partout où GeometryCanvas écrit un nom (constructions, Atelier, figures des exercices) et dans
  l'export SVG. TikZ et Typst inchangés (`$M'$` y est déjà juste). Le nom stocké ne change pas.
- Tests : `fit-canvas.test.ts` (4), `label-primes.test.ts` (5), export SVG (1),
  `ConstructionPlayer-ecran-etroit.svelte.test.ts` (3, **rouges sans le correctif : 2 sur 3**,
  le 3e est la non-régression grand écran). `ConstructionPlayer-instruments-fin-etape` mesurait
  en pixels à 40 px/unité : mesure passée en unités de la figure.
- **Vu à l'écran** (Chromium, serveur du worktree, port 5178, visiteur, lecteur amené à la fin) :
  390 px de large, les 25 constructions tiennent dans l'écran (`scrollWidth` = 390), noms entiers,
  primes lisibles (d′, A′, A″, B′, M′), 0 erreur de console ; 1440 px : toile de 800 px inchangée.
- Tests de la zone : `test:client` constructions-v2 + geometry + 3 suites Atelier (FigureView,
  outils) verts ; `test:server` atelier + rendering + constructions-v2 : 10 708 verts ;
  `check:incremental` 0 erreur.

### Revue `code-reviewer` (Sonnet, 2026-12-10)

- **Carte `w-fit` de `/constructions/[id]`** (corrigé) : la carte prenait la largeur de la toile, le
  lecteur ne mesurait donc jamais plus que sa toile, et la toile ne regrandissait plus après une
  rotation. Carte `w-full max-w-[850px]`. Mesuré dans Chromium en élargissant la fenêtre : avant,
  304 → 496 → 496 px (bloquée) ; après, 304 → 704 → 800 → 304 px.
- **Ratio nul pour une largeur de 1 à 7 px** (corrigé) : plancher à 0,1.
- **Arrondi en flottants** (corrigé) : 456 px donnait 0,56 au lieu de 0,57 ; calcul en entiers.
- **Bloc « Script non parsable »** (corrigé) : `width: 100%` → `width: {width}px; max-width: 100%`.
- **Remontage de la toile au changement de ratio** (gardé) : voulu, la figure et l'animation
  viennent des props ; seul un zoom de l'utilisateur est perdu au redimensionnement.
- Tests ajoutés : `fit-canvas` (2, rouges sans le correctif), lecteur qui regrandit quand l'écran
  s'élargit (1). `pnpm voir` iPhone et ordi : 0 erreur de console. `check:incremental` 0 erreur,
  `types:cliquet` tenu, `lint:fast` propre.

## 10. PR B du lot 2 — les 4 gestes (2026-12-10)

Worktree `ubumaths-wt-constructions-bibliotheque-gestes`, branche `feat/constructions-gestes`.
Code écrit par l'agent `geometry-expert`, relu et vu à l'écran par la session.

- **G1** (`regle-graduee.ts`) : `segment(A, longueur=L, direction=B) @mesure` et `point(A, longueur=L, …) @mesure`
  (`angle=` et `vecteur=` aussi). Règle posée 0 sur A ; crayon à la graduation ; point ; trait (segment seul).
- **G2** (`compas-regle.ts`) : `cercle(O, rayon=r) @mesure`, `arc(O, rayon=r, …) @mesure`. Règle posée
  à l'horizontale 1 cm sous le cercle ; compas ouvert dessus (pointe sur 0) ; piqué en O, tracé.
- **G3** (`report-compas.ts`) : `point(A, longueur=distance(B, C), direction=D) @euclide`. Compas pris sur
  [BC] ; arc de 30° autour du point, rangé avec les arcs ; point. B ou C = A marche (carré).
- **G4** (`demidroite.ts` + langage) : forme neuve `demidroite(O, A, angle=a)` (sens trigo, `-a` horaire,
  réactive, aussi sans décorateur) ; `@mesure` : rapporteur centré en O, 0 sur [OA) (retourné si a < 0) ;
  crayon à la graduation ; repère P ; trait à la règle.
- **Décisions prises sans David** (à lui signaler) : `longueur=distance(B, C)` accepté par `point`/`segment`
  (lu à la création, non réactif) ; forme hors voie (`segment(A, B) @mesure`…) = tracé ordinaire sans
  erreur ; 15 cm acceptés, plus refusé ; 180° accepté ; règle de G1 vers la gauche = tournée de 180°,
  chiffres à l'envers (geste réel de l'élève) ; règle de G2 peut sortir de la fenêtre si le cercle est en bas.
- **Tests** : 67 (4 fichiers moteur, `demidroite-angle`, lecteur) ; 61 sur 63 serveur rouges sans le code.
- **Vu à l'écran** (Chromium 1440 px, `/constructions/essais`, prof local, étape par étape) : G1 vers la
  droite et vers la gauche, G2, G3, G4 à 50° et à −120° ; positions lues sur les graduations justes ;
  0 erreur de console.

### Revue `code-reviewer` (Opus, 2026-12-10)

- **Arc à l'envers** (corrigé) : `arc(O, rayon=3, debut=80, fin=20)` animait 60° au lieu des 300° tracés ;
  balayage ramené dans [0, 2π) comme `buildArcSVGPath`.
- **Rayon négatif** (corrigé) : `cercle(O, rayon=-3) @mesure` passait (« graduation -3 cm ») ; erreur claire.
- **Angle de ±360°** (corrigé) : le message proposait `angle=0`, lui-même refusé ; message à part.
- **« confondues »** (corrigé) : noms de repli au masculin en G3.
- **Test du curseur** (corrigé) : il bouge maintenant le curseur (30° → 120°).
- **Gardé** : un angle donné par un curseur se sérialise avec un nom interne (`angle=_el1`), défaut
  déjà présent pour `rotation` ; hors de ce chantier.
- 3 tests ajoutés, rouges sans le correctif (3 sur 3). Zone verte : 2 661 tests ; `check:incremental` 0 erreur ;
  `types:cliquet` tenu.

## 11. PR C du lot 2 — les 13 pages et le lot 1 refait (2026-12-10)

Worktree `ubumaths-wt-constructions-bibliotheque-pages`, branche `feat/constructions-lot2-pages`.

- **Lot 1 refait, liste comptée** (grep des « arc de 1° » et des gestes simulés dans `classiques.ts`) :
  5 pages. Cercle de centre O passant par A (arc de 1° retiré : le compas du tracé ordinaire
  s'ouvre déjà de O jusqu'à A) ; Carré (AB par G1, D et C par G3) ; Rectangle (AB, AD, BC par G1 ;
  il disait « on pose la règle graduée » sans la montrer) ; Symétrique d'un point au compas (deux
  G3, le premier sur un point caché) ; Symétrique par rapport à un point (G3). Aucune autre page
  n'utilisait l'arc de 1°.
- **13 pages** dans `classiques-lot2.ts`, liste et groupes du § 8. Rangs intercalés dans ceux du
  lot 1 (simple → complexe) : 5 Segment (CE1), 15 Cercle de rayon donné (CE2), 25 Reporter une
  longueur (CM1), 55 Triangle rectangle (CM1), 58 Périmètre (CM2), 95 Angle au rapporteur, 112
  Trois longueurs, 114 Isocèle, 118 Symétrique à l'équerre (6e), 202 Angle et deux côtés, 204 Côté
  et deux angles, 206 Pentagone régulier (5e), 260 Rotation (3e).
- **Moteur, G3** : un point déclaré `visible=faux` n'est pas marqué (pas de « On marque le point ») et
  reste caché (`principalHidden`, `visibility.ts`) : premier arc d'un croisement (symétrique au compas).
- **Migrations** (générées, `migration-contenu.ts lot2 | retouches`) : arrivée du lot 2 en brouillon
  (`…054755`), retouche des 5 scripts (`…054756`, `update` gardé par `and dsl_script = <script d'avant>` :
  un script modifié par le prof n'est pas écrasé), publication du lot 2 (`…054757`, écrite à la main
  comme celle du lot 1). L'arrivée du lot 1 est figée ; le test unitaire simule les migrations dans
  l'ordre et compare à la source.
- **Décisions prises sans David** (à lui signaler) : publication du lot 2 dans la même PR (comme le
  lot 1, publié d'un coup) ; pentagone pour le polygone régulier (72°) ; rotation de 60° ; triangle
  6-5-4 et isocèle 5-4-4 ; second arc de l'isocèle sans règle (« sans changer l'écartement »).
- **Tests** : `classiques.test.ts` (38 constructions, chorégraphies attendues) ; migrations 7 ;
  intégration 7 — **rouges sans les 3 migrations : 6 sur 7** ; G3 caché 2.
- **Vu à l'écran** (Chromium, serveur du worktree port 5176, base locale à jour, visiteur, lecteur
  amené à la fin) : les 18 pages (13 + 5 refaites) à 1440 et 390 px, 0 arrêt, 0 erreur de console,
  pas de débordement ; étapes vues pour le triangle 6-5-4 (règle de G2 remontée dans la toile), le
  pentagone, le côté et deux angles, la rotation. Corrigés après coup : repères P de G4 laissés sur la
  figure (`@epure` sur les demi-droites au rapporteur) ; noms internes affichés (`r1`, `_ray` : le
  `_` ne masque que l'étiquette d'un point) → demi-droites nommées `d`, `d'`.
- **Revue `code-reviewer` (Opus)** : aucun bloquant ; maths et consignes justes (sonde des
  coordonnées). Corrigé : test G3 caché qui ne prouvait rien sur la consigne. Documenté : G1 ignore
  `visible=faux` ; G3 caché sans `+arcs` ne laisse rien. Gardé : HM = 4,025 lu « 4 cm » ; sous-étapes
  qui ne nomment pas M′ (convention `_m`) ; une seconde retouche demandera un autre suffixe.
  **Vérifié en prod en lecture seule par la revue** : les 5 scripts d'avant sont identiques octet pour
  octet (la garde jouera), les 13 identifiants absents.
- **`security-auditor`** : aucun finding bloquant (aucune policy ni fonction, lignes ciblées par
  identifiant, rollback écrit ; remarques : retouche silencieuse si la garde ne trouve rien → compter
  les 5 lignes en prod après `db:migrate`).

## 12. Phase 0 du lot 3 — proposition (2026-12-10, à valider par David)

### Ce qui reste de l'inventaire (compté)

Lots 1 et 2 : 38 pages. Hors bibliothèque : J7 (§ 2), F1 (§ 8). Reste **46 constructions**, dont
**26 du programme** (5e–3e) que le § 2 ne range dans aucun lot, et 20 d'art, curiosités et rares.

En prod, **3 anciennes constructions sont encore publiées** sans niveau ni rang (lu en prod le
2026-12-10) : « Construction d'un parallélogramme », « Partage d'un segment en trois parts égales »,
« Axes de symétrie et construction d'un carré ». Le § 2 les dépublie quand leur réécriture est en
ligne : ce sont B9, G1 et H1, toutes trois dans les 26.

### Proposition : deux lots

- **Lot 3 (programme, 26 pages)** : B8 losange, B9 parallélogramme par ses diagonales, B11 rectangle
  sans équerre, B12 hexagone inscrit, C5 somme de deux angles, C6 angles de 60°, 30°, 45°… sans
  rapporteur, D7 milieu au compas, D10 distance d'un point à une droite, E3 cercle inscrit, E4 centre
  de gravité, E5 orthocentre, E6 tangente en un point, E7 tangentes depuis un point extérieur, E8
  triangle rectangle dans un demi-cercle, F4 symétrique d'un triangle, F6 translation, F7 somme de
  deux vecteurs, F9 homothétie, G1 partage en n parts (Thalès), G2 rapport donné, G3 quatrième
  proportionnelle, G4 longueur √2, H1 carré inscrit, H2 octogone, H3 dodécagone, H4 pentagone du
  programme de 3e. Puis dépublier les 3 anciennes.
- **Lot 4 (art, curiosités, rares, 20 pages)** : E9 droite d'Euler, E10 cercle des neuf points, G5
  spirale de Théodore, G6 racine carrée d'une longueur, G7 section dorée, H6 heptagone de Dürer,
  I1–I7 (rosace, Reuleaux, trilobe, ogive, ovale, spirale d'or, entrelacs), J1–J6 et J8.

### Moteur

Aucun geste neuf attendu : tout est 🧩 dans l'inventaire, et les gestes du lot 2 (règle graduée,
compas sur la règle, report, rapporteur) couvrent les longueurs et angles donnés. À vérifier page par
page en écrivant ; un geste qui manque → s'arrêter et le dire, pas de contournement muet.
Limite connue : le moteur remplit un polygone, pas une zone bordée d'arcs → les rosaces du lot 4
seraient en traits seuls (question pour le lot 4, pas maintenant).

### Comportements (lot 3)

- **Nominal** : 26 pages neuves sur `/constructions`, rangées parmi les 38 (simple → complexe), filtre
  par niveau ; chaque script se joue jusqu'au bout ; les 3 anciennes ne sont plus dans la liste.
- **Limite** : une construction retouchée par le prof n'est pas écrasée (garde des migrations) ;
  une ancienne page dépubliée garde son adresse, qui répond comme une construction non publiée.
- **Erreur** : un script qui ne se joue plus fait rougir le test, pas la prod.
- **Accès** : aucun changement (contenu seul).

### Questions

1. Lot 3 = les 26 du programme d'abord, l'art et les rares en lot 4 ? Ou l'art d'abord, comme le
   § 2 l'écrivait ?
2. Les 26 : garder, retirer, ajouter ? (Une page par manière : losange par côté et diagonale, et par
   ses deux diagonales = 2 pages ; sinon 1 page par numéro.)
3. Les 3 anciennes : dépubliées dans la même migration que la publication des pages qui les
   remplacent ?

### Décisions (David, « je valide » les recos, 2026-12-10)

- **Ordre** : lot 3 = les 26 du programme ; art, curiosités et rares = lot 4.
- **Liste** : les 26, losange en 2 pages (un côté et une diagonale ; ses deux diagonales) → **27 pages**.
- **Les 3 anciennes** : dépubliées dans la migration qui publie leurs remplaçantes (B9, G1, H1).
- **Décisions du lot 2 prises seul** (§ 10, § 11) : gardées.
- **Découpage** : une PR, trois migrations (arrivée en brouillon, publication, dépublication).
- `probe-wt` : retiré.

## 13. PR du lot 3 — les 27 pages du programme (2026-12-10)

Worktree `ubumaths-wt-constructions-bibliotheque-lot3`, branche `feat/constructions-lot3-programme`.
Scripts écrits par `geometry-expert`, vus à l'écran et retouchés par la session.

- **27 pages** dans `classiques-lot3.ts` (6e : 3, 5e : 10, 4e : 7, 3e : 7). Rangs intercalés ; groupes
  neufs : Losange, Parallélogramme, Tangente, Translation, Thalès, Agrandissement.
- **Migrations** : arrivée en brouillon `…124511` (générée, `migration-contenu.ts lot3`) ; publication
  `…124536` (écrite à la main) : publie les 27, dépublie les 3 anciennes (parallélogramme, partage en
  trois, axes de symétrie et carré), passe la Rotation de 260 à 400 (garde `and rank = 260`).
- **Décisions prises sans David** (à lui signaler) : Rotation au rang 400 (les 7 pages de 4e ne tenaient
  pas entre 250 et 260) ; pentagone en 5e (prolongements de 5e, `5-espace.md:114`), pas en 3e ;
  niveaux absents des programmes actuels gardés de l'inventaire (cercle inscrit 4e, tangente 4e,
  distance point-droite 6e, homothétie 3e), tangentes depuis un point en 4e (l'inventaire disait 2de) ;
  √5 seul (√2 trop petit à l'écran) ; partage en 3 parts, rapport 2/5, homothétie de rapport 2.
- **Défaut du moteur vu** (contourné, pas corrigé) : `perpendiculaire(P, …) @euclide` avec P sur la
  droite trace une droite sans direction (Q′ = P), sans erreur → à inscrire au registre des écarts.
- **Vu à l'écran** (Chromium, serveur du worktree port 5176, base locale, visiteur, lecteur amené à la
  fin, 1440 et 390 px) : 27/27 sans arrêt ni erreur de console, `scrollWidth` = largeur. Corrigés après
  coup : points sans nom restés sur 7 figures (charnières de `@squelette` dont la droite est masquée →
  `@epure`), règle ajoutée en test sur les 65 pages ; « Milieu au compas » sans le trait qui donne I ;
  « Somme de deux angles » (angles donnés en demi-droites qui traversaient la construction, second
  « Y » sur U).
- **Tests** : zone 314 verts ; intégration 9/9, **rouges sans les 2 migrations : 7 sur 9** ;
  `check:incremental` 0 erreur.
- **Revue `code-reviewer` (Opus)** : aucun bloquant, maths sondées page par page. Corrigés : M annoncé
  dans la consigne des angles sans rapporteur ; « Image d'un point par une translation » en **3e**
  (rang 405 : définition par le parallélogramme, `cycle-4/3-espace.md:64`) ; « six fois » du
  dodécagone ; en-tête qui présentait le défaut de `perpendiculaire @euclide` comme un usage. Gardé :
  A′, B′, A″, B″ de `transporte` sur les angles donnés (convention du moteur ; `@epure` effaçait aussi
  U, Y, K, vu à l'écran). À signaler à David : hexagone et carré inscrits en 5e alors que les
  « polygones réguliers à la règle et au compas » sont aux prolongements de 3e (`3-espace.md:54,74`).
- **`security-auditor`** : aucun finding bloquant. Suggestion suivie : aucun contenu en prod (chapitres,
  séries, fiches, cartes, documents, modèles) ne renvoie aux 3 anciennes (grep en lecture seule).
- **#3843 mergée le 2026-12-10** (CI verte, `pr:merger`). `migration list --linked` : nos 2 migrations
  seules en attente ; `db:migrate` joué. Vérifié en prod : 65 publiées et rangées, 0 ancienne publiée,
  Rotation au rang 400, md5 des 27 scripts égal à la base locale ; chiph.re/constructions liste 65 pages.

## 14. Phase 0 du lot 4 — proposition (2026-12-10, à valider par David)

### Liste : 20 numéros de l'inventaire, 21 pages proposées

| Page (titre proposé)                              | Inv. | Niveau proposé       | Source du niveau                                   |
| ------------------------------------------------- | ---- | -------------------- | -------------------------------------------------- |
| Rosace à six pétales                              | I1   | 6e                   | inventaire (aucun texte du programme)              |
| Ogive (arc en tiers-point)                        | I4   | 5e                   | `cycle-4/5-espace.md:115` (l'inventaire disait 4e) |
| Rosace trilobée                                   | I3   | 5e                   | `cycle-4/5-espace.md:116` (idem)                   |
| Triangle de Reuleaux                              | I2   | 5e                   | `cycle-4/5-espace.md:116` (idem)                   |
| Entrelacs : pavage de rosaces hexagonales         | I7   | 5e                   | `cycle-4/5-espace.md:63` (rosaces et pavages)      |
| Racine carrée d'une longueur (demi-cercle)        | G6   | Pour aller plus loin | hors programme                                     |
| Spirale de Théodore (jusqu'à √17)                 | G5   | Pour aller plus loin | hors programme                                     |
| Section dorée d'un segment, rectangle d'or        | G7   | Pour aller plus loin | hors programme                                     |
| Spirale d'or                                      | I6   | Pour aller plus loin | hors programme                                     |
| Spirale à quatre centres                          | I5   | Pour aller plus loin | hors programme                                     |
| Ovale à quatre centres                            | I5   | Pour aller plus loin | hors programme                                     |
| Heptagone approché de Dürer                       | H6   | Pour aller plus loin | hors programme                                     |
| Pentagone dans un cercle (Ptolémée)               | J8   | Pour aller plus loin | hors programme                                     |
| Droite d'Euler                                    | E9   | Pour aller plus loin | hors programme                                     |
| Cercle des neuf points                            | E10  | Pour aller plus loin | hors programme                                     |
| Reporter une longueur avec un compas qui se ferme | J1   | Pour aller plus loin | hors programme                                     |
| Milieu d'un segment au compas seul                | J2   | Pour aller plus loin | hors programme                                     |
| Point de Fermat et triangles de Napoléon          | J3   | Pour aller plus loin | hors programme                                     |
| Tangentes communes à deux cercles                 | J4   | Pour aller plus loin | hors programme                                     |
| Arc capable                                       | J5   | Pour aller plus loin | hors programme                                     |
| Cercle d'Apollonius                               | J6   | Pour aller plus loin | hors programme                                     |

« Pour aller plus loin » = niveau vide ; le filtre existe déjà (`library.ts`, `plus-loin`). Pages
du programme : rangs intercalés parmi leur niveau ; les autres après le rang 470 (le plus grand
aujourd'hui), du plus simple au plus complexe.

### Moteur

Aucun geste neuf attendu (tout est 🧩). Limite connue : le moteur remplit un polygone, pas une zone
bordée d'arcs → rosaces, Reuleaux, ogive en traits seuls. Un geste qui manque en écrivant → s'arrêter
et le dire.

### Comportements

- **Nominal** : 21 pages neuves sur `/constructions` ; les 5 du programme sous leur niveau, les 16
  autres sous « Pour aller plus loin » ; chaque script se joue jusqu'au bout.
- **Limite** : une construction retouchée par le prof n'est pas écrasée (garde des migrations).
- **Erreur** : un script qui ne se joue plus fait rougir le test, pas la prod.
- **Accès** : aucun changement (contenu seul).

### Découpage

Une PR, deux migrations (arrivée en brouillon, publication), comme le lot 3 ; rien à dépublier.

### Questions

1. La liste : garder, retirer, ajouter ? (I5 en 2 pages, spirale et ovale ; G7 et J3 en 1 page.)
2. Rosaces, Reuleaux, ogive en traits seuls (reco), ou d'abord un geste de remplissage entre arcs ?
3. Ogive, trilobe, Reuleaux et entrelacs en 5e (le programme les cite en 5e) plutôt qu'en 4e ?

### Décisions (David, « je valide », 2026-12-10)

- **Lot 4** : les 21 pages telles quelles ; rosaces, Reuleaux et ogive en traits seuls (remplissage
  entre arcs → `outils-manquants.md`) ; ogive, trilobe, Reuleaux et entrelacs en 5e.
- **Décisions du lot 3 prises seul** (§ 13) : validées.

## 15. PR du lot 4 — art, curiosités, constructions rares (2026-12-10)

Worktree `ubumaths-wt-constructions-bibliotheque-lot4`, branche `feat/constructions-lot4-art`.
Scripts écrits par `geometry-expert`.

- **21 pages** dans `classiques-lot4.ts` : rosace (6e, rang 126) ; ogive, trilobe, Reuleaux,
  entrelacs, droite d'Euler, cercle des neuf points (5e, 251 à 259) ; 14 hors programme, niveau
  `null`, rangs 500 à 575.
- **Erreur de phase 0 corrigée** (vue par la revue) : `cycle-4/5-espace.md:113` cite « Droite
  d'Euler, cercle des neufs points » aux prolongements de 5e, comme l'ogive et Reuleaux. David
  (2026-12-10) : **les deux en 5e** ; Ptolémée reste hors programme (le pentagone du programme est
  la page du lot 3).
- **Revue `code-reviewer` (Opus)** : maths justes page par page, aucun bloquant. Corrigés : tests
  qui ne lisaient pas les arcs `arc(X, rayon=…, debut=…, fin=…)` ; groupe d'Euclide I.2 (pas
  « compas seul » : la règle sert) ; « pavage » retiré de l'entrelacs (rosaces tangentes = trous) ;
  condition des angles < 120° pour le minimum de Fermat ; codages d'angles droits (Théodore,
  tangentes) ; codage des trois angles de 120° de Fermat (1, 2, 3 arcs → le même).
- **`security-auditor`** : aucun finding ; les 21 ids absents de la prod (lu en lecture seule).
- **Corrections après revue** (`geometry-expert`) faites ; vues à l'écran (Théodore, tangentes,
  entrelacs, Fermat) après remise à jour des 21 lignes de la base locale. 21/21 jouées sans erreur.
- **Socle** : `grade` d'une construction classique devient `LibraryGrade | null` ; générateur
  `migration-contenu.ts lot4` (écrit `null`) ; tests : hors programme rangé après tous les niveaux.
- **Migrations** : arrivée en brouillon `20261210152524` (générée) ; publication `20261210152540`
  (à la main, `is_public` seul).
- **Choix de l'agent** : ogive titrée « arc brisé équilatéral » (« tiers-point » gardé dans la
  consigne) ; entrelacs réduit à 4 rosaces (7 rosaces = 229 s, L186) ; tangentes intérieures sans
  chorégraphie des parallèles ; Ptolémée distinct du pentagone du lot 3 par le décagone ; Dürer
  annoncé approché ; centres de Napoléon posés sans geste.
- **Défauts du moteur** inscrits : L185, L186 ; troisième (charnière sans nom de `@equerre` en
  `@squelette`) contourné par `@epure`, noté dans `constructions.md`.
- **Tests** : bibliothèque et migrations 428 verts ; intégration 10/10, **rouges sans les 2
  migrations : 6 sur 10**.
- **#3849 mergée le 2026-12-10** (CI verte, `pr:merger`). `migration list --linked` : nos 2
  migrations seules en attente ; `db:migrate` joué. Vérifié en prod : 86 publiées, 14 hors
  programme, md5 des 21 scripts égal à la source ; chiph.re/constructions les affiche.
