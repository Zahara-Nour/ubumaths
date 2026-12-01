---
title: Lot d'outils `solide-repere` (outils 73, puis 74)
date: 2026-11-30
status: outil 73 livré (#3502, 2026-12-01) ; outil 74 codé sur sa branche, PR à ouvrir
---

# Lot `solide-repere` — repère de l'espace sans solide (73), vecteur à tracer avec droites, plans, repère (74)

## Reprendre ici

_Mis à jour le 2026-12-01, outil 74 commité sur sa branche, PR pas encore ouverte._

- **État** : outil 74 codé, testé, vu à l'écran (§ 4) ; commit `4c19fe5f10` + fusion d'origin/main sur
  `feat/outil-solide-repere-74`, revue corrigée, PR ouverte. Tests verts (1 466 serveur, 56 navigateur), `check:incremental`
  0 erreur, cliquet tenu.
- **Prochaine action** : revue faite et corrigée (§ 4) ; PR ouverte, `pnpm pr:merger <n>` à suivre. Après merge, sur
  `main` : ligne 74 d'`outils-manquants.md` → « Livré » avec le n° de PR, et ce bloc.
- **En attente de David** : avis sur les couleurs (§ 4, dernier point) — flèche de l'élève bleue comme les
  droites, flèche juste verte comme le premier plan. Captures : `.captures/outil74/` du worktree.
- **Pièges en cours** : la ligne « Vérifié contre le code » de `docs/systeme/ubumark.md` est en conflit à chaque
  merge : reprendre celle de `main` et y rajouter la sienne. Serveur de dev du worktree sur le port 5178.
- **Worktree / branche** : `../ubumaths-wt-outil-solide-repere` · `feat/outil-solide-repere-74`.

Sources : `outils-manquants.md` lignes 73 et 74 ; journal archivé
[`solides-3d`](../archive/wip/solides-3d-progress.md) § 17 (comportements 69 à 83, dont le 72 : repère sans
solide), § 21 (lot 7c, repère du solide), § 23-24 (lot 7e, point d'intersection). David, 2026-11-30 : tous
les outils restants se font, même « le jour où un modèle en a besoin ».

## 1. Outil 73 — repère de l'espace sans solide : phase 0

Exemple suivi (Terminale spécialité) : « Dans le repère (O ; I, J, K), on donne A(2 ; 0 ; 0), B(0 ; 3 ; 0),
C(0 ; 0 ; 2). Le point M(1 ; 1 ; 1) est-il dans le plan (ABC) ? ». L'élève voit les axes, les trois points,
le plan (ABC) teinté, le point M ; il fait tourner la figure pour voir si M est devant, dans ou derrière le
plan, puis répond dans la case.

```solide
forme: repere 4 4 4
points: A (2 ; 0 ; 0), B (0 ; 3 ; 0), C (0 ; 0 ; 2), M (1 ; 1 ; 1)
plans: (ABC)
tourner: oui
```

### Nominal

1. `forme: repere 4 4 4` : trois axes qui partent de O, gradués de 1 en 1 jusqu'à 4 (un nombre par axe :
   `repere 3 5 2` est permis). Dessin des manuels : axe des abscisses en fuyante (vers le bas à gauche), des
   ordonnées vers la droite, des cotes vers le haut ; même perspective que les solides.
2. Les premiers traits de graduation portent les noms I, J, K ; O est nommé. Les autres graduations sont de
   petits traits sans nombre.
3. `points:` donne des points par leurs coordonnées (comme le lot 7c), et aussi des milieux et des points
   d'intersection d'un point déjà déclaré (`J milieu AB`, `K intersection …`). O, I, J, K servent comme des
   points déclarés (`droites: (OM)`, `vecteurs: OI`).
4. `droites:`, `plans:`, `vecteurs:`, `segments:` s'écrivent comme sur un solide. Un plan est montré par sa
   partie dans la boîte du repère (de 0 au bout de chaque axe) ; une droite s'arrête au bord de la boîte.
5. `tourner: oui` : axes, graduations, points, droites, plans et noms suivent ; PDF : la vue de départ.

### Limites

6. Pas de solide, donc pas de face qui cache : tout est en trait plein.
7. Un point peut être sur le bord de la boîte (A(4 ; 0 ; 0) avec `repere 4 4 4`).
8. Au plus 8 points déclarés, 4 droites, 2 plans, comme sur un solide.
9. Lecteur d'écran : « repère de l'espace (O ; I, J, K), axes gradués jusqu'à 4, 4 et 4 », puis les points
   et leurs coordonnées, les droites, les plans ; jamais la réponse.
10. Une figure sans `forme: repere` reste strictement celle d'aujourd'hui.

### Erreurs (message pour l'auteur, jamais de figure fausse)

11. Graduations : entier de 1 à 10 par axe ; trois nombres.
12. Point hors de la boîte, coordonnée négative.
13. Nom O, I, J ou K pris par un point (« I est déjà le point de l'axe des abscisses »).
14. `sommets:`, `repere:`, `marquer:`, `cotes:`, `section:`, `cachees:`, `graduer:` avec `forme: repere`
    (rien à quoi s'appliquer). `tracer:` : refusé dans cette PR, ouvert par l'outil 74.

### Questions pour David (réponse du 2026-11-30 : « je te suis » — (a) 1, (b) 1, (c) 1, (d) 1)

- **(a) Coordonnées négatives.** (1) Non : boîte de 0 au bout de chaque axe, c'est la figure des manuels et
  des exercices de Terminale ; (2) oui, avec une écriture `repere -2..4 …`. Recommandation : (1).
- **(b) Noms des axes.** (1) O, I, J, K seulement ; (2) en plus x, y, z au bout des axes. Recommandation :
  (1), c'est le repère du programme « (O ; I, J, K) » et (2) charge le dessin.
- **(c) Boîte du repère.** (1) Invisible (on voit seulement les axes, les plans s'y arrêtent) ; (2) arêtes de
  la boîte en gris pâle. Recommandation : (1) ; (2) aide à lire la profondeur, mais ressemble à un cube.
- **(d) Nombres sur les graduations.** (1) Aucun (I, J, K suffisent) ; (2) le dernier nombre de chaque axe.
  Recommandation : (1).

## 2. Outil 74 — vecteur à tracer avec droites, plans, repère, intersection : phase 0

Exemple suivi : cube ABCDEFGH, I milieu de [AE], K où (IG) perce (BDE). Énoncé : « Trace le vecteur
$\vec{AK}$ ». Aujourd'hui, `tracer:` est refusé dès qu'il y a `droites:`, `plans:`, `repere:` ou un point
`intersection` : c'est ce refus qu'on lève.

```solide
forme: cube 4
sommets: A B C D E F G H
points: I milieu AE, K intersection (IG) (BDE)
droites: (IG)
plans: (BDE)
tracer: vecteur AK depuis A
tourner: oui
```

### Nominal

15. L'élève touche les points comme aujourd'hui (sommets nommés, puis points déclarés, K compris) : origine
    puis extrémité, ou l'extrémité seule si l'origine est imposée. Droites et plans sont dessinés sous les
    points et ne prennent pas le toucher.
16. `repere:` + `tracer:` : les vecteurs du repère sont dessinés ; « Trace le vecteur $\vec{AM}$ » avec
    M(1 ; 0,5 ; 1) marche. Sur `forme: repere` (outil 73), O, I, J, K et les points déclarés se touchent.
17. Correction : comme aujourd'hui (phrase, flèche juste en vert sur un second dessin, droites et plans
    redessinés).

### Limites

18. Une figure à geste sans ces lignes reste celle d'aujourd'hui.
19. Le vecteur attendu doit toujours finir sur un point qu'on peut toucher (refus actuel inchangé).

### Erreurs

20. `section:` + `tracer:` reste refusé (rien ne change). Le reste des refus de `tracer:` est inchangé.

### Questions pour David (réponse du 2026-11-30 : « je te suis » — (a) 1, (b) 1)

- **(a) `segments:` et `angles-droits:`** sont refusés aussi avec `tracer:`, pour la même raison. (1) Les
  ouvrir dans la même PR ; (2) les laisser. Recommandation : (1), c'est le même refus de deux lignes.
- **(b) Ordre.** (1) 73 puis 74 (ordre du lot), le 74 couvrant aussi `forme: repere` ; (2) 74 d'abord, plus
  petit. Recommandation : (1).

## 3. Outil 73 — ce qui est fait (2026-11-30)

- **Écriture** `forme: repere 4 4 4` (forme `repere` de `SOLIDE_FORMS`, `readRepereAxes`) : trois entiers de 1 à
  `SOLIDE_REPERE_MAX` (10). O, I, J, K sont les quatre « sommets » de la forme (`SOLIDE_REPERE_NAMES`, nommés
  d'office) ; les points à coordonnées se lisent dans (O ; I, J, K) sans `repere:`.
- **Boîte du repère** : `solideHull` (`espace-solides.ts`), de 0 au bout de chaque axe ; elle sert aux droites
  et aux plans (`chordInSolid`, `planeInSolid`, sans dépassement), au centre et au cadre de rotation, et au
  refus d'un point hors du repère (`readPoints`, sans marge). Pour un polyèdre, `solideHull` rend le polyèdre :
  rien ne change.
- **Scène** : trois axes jusqu'à 0,6 unité après la dernière graduation (`repereAxes`), un petit trait à chaque
  unité (les `graduations` de la scène), I, J, K en travers de leur axe (`besideAxis`) ; aucune face, tout en
  trait plein. Rien de neuf dans `Solide.svelte` ni dans le PDF.
- **Erreurs** : graduations, coordonnée négative, point hors du repère (coordonnées ou intersection), nom O, I,
  J, K pris ; lignes sans objet (`NOT_ON_REPERE`), une erreur chacune ; `tracer:` refusé jusqu'à l'outil 74.
- Catalogue (réglage `forme`, exemple « Un repère de l'espace sans solide », erreur « Un point hors du
  repère »), doc `docs/systeme/ubumark.md` (paragraphe « Repère de l'espace sans solide »).
- Tests : `solide-repere-espace.test.ts` (21, rouges avant le code : 21 sur 21) ; 930 tests espace verts.
- **Vu à l'écran par la session** (Chromium, page d'aide du bloc, compte prof local) : l'exemple à la vue de
  départ et tourné au clavier (axes, graduations, plan, droite, noms suivent). **Pas vu** : la fiche PDF
  imprimée (le Typst est testé, pas compilé), le thème sombre, le doigt sur un vrai téléphone.
- **Revue** (`code-reviewer`, opus) : témoin indépendant sur 540 droites et 392 plans tirés au hasard (bouts
  au bord à 1e-6, polygones identiques), cadre fixe sous 24 × 13 angles, 73 scènes de polyèdres identiques
  octet pour octet avant et après. **Corrigé** (test rouge avant) : `segments: [OI]` disait « est une arête :
  marquer: arete OI » (accepté maintenant, comme [OA]) ; `centre` sur un repère renvoie aux coordonnées.
  **Laissés** : `repere 04 4 4` lu comme 4 ; `repere 4 4 4 cm` dit « trois axes » sans nommer le mot de trop.
- **À montrer à David** : en cavalière la fuyante est réduite de moitié, la graduation I est donc tout près de
  O et les noms O, I, A s'y serrent ; la figure à tourner est petite dans son cadre (le cadre contient la
  boîte sous tous les angles).

## 4. Outil 74 — ce qui est fait (2026-12-01)

- **Lecteur** (`solide-parser.ts`) : `tracer:` va avec `droites:`, `plans:`, `segments:`, `angles-droits:`,
  `repere:`, un point `intersection` et `forme: repere` (retiré de `NOT_ON_REPERE`). `section:` reste refusé
  avec ces lignes. **Correction de la phase 0 (comportement 20)** : `section:` + `tracer:` seuls étaient déjà
  permis avant cette PR (rien ne change là non plus).
- **Calcul du geste** (`solide-gestes.ts`) : rien à changer, `solidePoints3` place déjà coordonnées et
  intersections ; points cliquables = sommets nommés (O, I, J, K sur un repère) puis points déclarés.
- **Écran** (`SolideGeste.svelte`) : plans (teinte, puis bord), droites, segments dessinés comme sur
  `Solide.svelte`, sur la figure de l'élève et sur celle de la correction, sans toucher.
- Catalogue : sept phrases « pas encore … tracer: » réécrites, exemple « Un vecteur à tracer vers le point où
  une droite perce un plan ». Doc `docs/systeme/ubumark.md` (paragraphe « Vecteur à tracer avec droites… »).
- Tests : `solide-tracer-avec.test.ts` (13 ; 9 rouges avant le code, les 2 de refus inchangés verts), 4 de
  plus dans `SolideGeste.svelte.test.ts` (2 rouges avant : dessin) ; six tests qui assertaient l'ancien refus
  réécrits.
- **Vu à l'écran par la session** (capture du composant, Chromium) : l'exemple suivi, élève qui touche I, puis
  correction (A → K en vert, droite et plan redessinés). **À montrer à David** : la flèche de l'élève est bleue
  comme les droites (plus épaisse, avec ses points pleins), la flèche juste est verte comme le premier plan.
- **Revue** (`code-reviewer`, sonnet) : aucun bloquant. **Corrigé** (test rouge avant) : deux points cliquables au
  même endroit (A(1 ; 0 ; 0) et I) donnaient des zones de toucher de rayon 0 sur une figure fixe (`hitRadius`
  ignore maintenant les paires confondues, `SAME_SPOT`). **Tests renforcés** : segments seuls et angles droits
  seuls dessinés, corrigé PDF avec un repère (flèche juste en couleur, celles du repère en noir), clic sur un
  repère sans solide (O/A) ; commentaire faux d'`espace-typst.ts` (« la juste est la dernière ») corrigé.
