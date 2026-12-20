---
couvre:
  - scripts/check-incremental.sh
verifie: 2026-12-08
---

# `svelte-check` warnings — état et dette technique

Ce document recense l'usage de `svelte-ignore` dans le code source et catégorise ce qui est **légitime** (pattern Svelte recommandé) vs ce qui est **dette technique à rembourser**.

État actuel : **0 warnings** dans le périmètre projet (`pnpm check:incremental` : 0 erreur, 0 warning le 2026-12-08). Les erreurs de `extern/` (présent en local, absent en CI) sont filtrées par `check:incremental`. Revérifiée en entier le 2026-12-08 (`verifie:`).

_Vérifié le 2026-12-08._

---

## En clair

### Ce que ça fait

Quand Claude vérifie le code, l'outil de Svelte (le cadre dans lequel les pages sont écrites)
signale des **avertissements** : pas des erreurs, des endroits qu'il juge douteux. Le code peut
faire taire un avertissement précis, à un endroit précis, par une petite mention. Cette doc
recense ces mentions et dit, pour chaque sorte, si elle est justifiée ou si elle cache une dette.

Aujourd'hui, la vérification ne donne **aucun avertissement**. Les mentions sont de trois sortes :

1. **Justifiées, et nombreuses** (environ 120 fichiers) : un formulaire de modification qui
   reprend une fois les valeurs de départ, puis laisse le prof les changer librement. L'outil
   croit à un oubli ; c'est voulu.
2. **Une vraie dette, l'accessibilité** (une quarantaine de fichiers) : les figures de
   géométrie, le tableau blanc, la roue, le jeu 2048, certaines briques de l'Atelier se manient
   à la souris ou au doigt, pas au clavier, et un lecteur d'écran ne les annonce pas. L'outil le
   signalait ; on l'a fait taire sans le corriger.
3. **Inévitables** (deux éditeurs de code) : une construction que l'outil voudrait ailleurs,
   mais qui ne peut être faite qu'après le chargement de l'éditeur.

Exemple : un élève qui ne peut pas utiliser de souris ne peut pas déplacer un point d'une figure
de géométrie, ni redimensionner une forme sur le tableau blanc.

### Comment s'en servir

**David** :

- décide si et quand l'accessibilité devient une priorité : un élève qui en a besoin, ou une
  certification (RGAA, la norme française), en seraient les déclencheurs.

**Claude** :

- garde la vérification à zéro avertissement ;
- ne fait taire un avertissement que s'il entre dans une des sortes justifiées, jamais pour
  avancer plus vite ;
- quand il retouche un écran qui a un menu déroulant, lui donne un nom lu par le lecteur d'écran
  (sinon celui-ci annonce « Choisir… » au lieu de ce que le menu règle) ;
- relit toutes ces mentions avant chaque mise à jour majeure de Svelte.

### Les décisions et pourquoi

- **Zéro avertissement** : quand il n'y en a aucun, le premier nouveau se voit.
- **Les menus déroulants nommés au fil des retouches**, pas d'un coup : un grand balayage
  toucherait une centaine d'écrans pour un gain modeste ; le lecteur d'écran dit déjà quelque
  chose.
- **Les erreurs du dossier des sources extérieures sont écartées** : il n'existe que sur le Mac
  mini, la CI ne le voit pas ; la vérification locale imite la CI.

### Ce qu'on pourrait améliorer

- **L'accessibilité des figures et du tableau blanc**, en trois marches : dire au lecteur
  d'écran que la zone se manie à la souris ; ajouter un maniement au clavier (passer d'un point
  à l'autre, le déplacer avec les flèches) ; décrire à voix haute ce qui change (« sommet A
  déplacé »).
- **Les menus déroulants** : environ 100 écrans sur 160 n'ont pas encore de nom pour le lecteur
  d'écran.

---

## 1. `state_referenced_locally` — pattern snapshot (LÉGITIME ✅)

### Contexte

Svelte 5 émet `state_referenced_locally` quand on lit une variable réactive (prop, `$state`, etc.) dans un contexte qui ne capture que la valeur initiale, par exemple :

```ts
let { template } = $props();
let title = $state(template?.title ?? ''); // ⚠️ warning state_referenced_locally
```

Le compilateur suppose que tu voulais probablement `$derived(template?.title)`. Mais pour un **formulaire d'édition**, on veut justement l'inverse : initialiser une fois, puis laisser l'utilisateur éditer indépendamment de la prop.

### Solution appliquée

Capture explicite dans une `const` non réactive :

```ts
let { template } = $props();
// svelte-ignore state_referenced_locally
const initialTemplate = template;

let title = $state(initialTemplate?.title ?? '');
```

Le `svelte-ignore` est **nécessaire** car la lecture de `template` (réactif) dans `const initialTemplate = template` déclenche le warning. C'est documenté par Svelte comme la solution recommandée pour un snapshot intentionnel.

### Fichiers concernés

~120 fichiers (2026-12-20), surtout des composants d'édition de formulaire (`*Form.svelte`, `*Editor.svelte`, `+page.svelte` initialisant des filtres depuis URL). La liste est trouvable avec :

```bash
grep -rln "svelte-ignore state_referenced_locally" src/ --include="*.svelte"
```

**Pas d'action future requise** sauf si Svelte introduit une syntaxe dédiée snapshot (ex: `$state.snapshot()` à l'init).

_Vérifié le 2026-12-08._

---

## 2. `a11y_*` sur SVG canvases & éléments interactifs custom — DETTE TECHNIQUE ⚠️

### Le problème honnête

Quand on a des éléments SVG interactifs (handles de redimensionnement, points draggables sur figures géométriques, hit areas sur tableau blanc, cellules de tableur), Svelte demande légitimement :

- `role="button"` ou autre rôle ARIA
- Handlers clavier en plus des handlers pointer (`onkeydown`)
- `tabindex` cohérent
- `aria-label` descriptif

**On a suppressé ces warnings sans implémenter l'accessibilité réelle.** Concrètement :

- Un utilisateur au clavier ne peut pas redimensionner une forme dans le whiteboard
- Les screen readers n'annoncent pas les éléments géométriques interactifs
- Les figures dans `GeometryCanvas` ne sont pas explorables sans souris

### Fichiers avec dette a11y suppressée

| Fichier                                                    | Type d'éléments                     |
| ---------------------------------------------------------- | ----------------------------------- |
| `src/lib/components/geometry/GeometryCanvas.svelte`        | 11 SVG handles draggables           |
| `src/lib/whiteboard/components/SelectionLayer.svelte`      | 7 hit areas resize/rotate           |
| `src/lib/whiteboard/components/AnnotationLayer.svelte`     | Resize/rotate handles               |
| `src/lib/whiteboard/components/ImageLayer.svelte`          | Image + handles                     |
| `src/lib/whiteboard/components/WhiteboardCanvas.svelte`    | SVG racine                          |
| `src/lib/whiteboard/components/InstrumentLayer.svelte`     | `<g>` pointer events                |
| `src/lib/whiteboard/components/PageThumbnails.svelte`      | Drag-to-reorder                     |
| `src/lib/whiteboard/components/DraggablePanel.svelte`      | Drag handle                         |
| `src/lib/components/markdown/nodes/ProbabilityTree.svelte` | Click sur SVG / labels              |
| `src/lib/components/Wheel.svelte`                          | Texte cliquable SVG                 |
| `src/lib/components/rich-text/RichTextEditor.svelte`       | TipTap container + resize separator |
| `src/lib/slides/core/Deck.svelte`                          | Wrapper deck tabindex               |
| `src/lib/slides/components/SlideAnnotationToolbar.svelte`  | Color palette                       |
| `src/lib/games/evoland/components/EvolandGame.svelte`      | Container `role="application"`      |
| `src/routes/(public)/games/2048/Game2048.svelte`           | Game board touch handlers           |
| `src/routes/(public)/games/2048/Tile2048.svelte`           | Tile tabindex                       |

(Plus d'autres fichiers : `StatChart`, `MarkdownRaw`, `TrigCircle`, `PythonSplitter`, `VipCard`, `ElementPopover`, `FencedDslNodeView`, les blocs `Solide`, `Cubes`, `Collection`, `Monnaie`…, `AssocierRelier`, `AtelierContainer` et d'autres composants de l'atelier, ceux de la calculatrice. Liste complète : `git grep -l "svelte-ignore a11y" src`.)

### Ce qu'il faudrait vraiment faire (à terme)

Trois niveaux de remédiation, du moins au plus ambitieux :

#### Niveau 1 — Marquer le scope explicitement

- Mettre les SVG canvases avec `role="application"` + un `aria-label` descriptif global
- Documenter dans le composant que les interactions sont pointer-only
- Garder le `svelte-ignore` mais avec un commentaire explicatif

#### Niveau 2 — Clavier alternatif

- Sur `GeometryCanvas`, ajouter raccourcis clavier pour sélectionner / déplacer points (ex: Tab pour cycler entre éléments, flèches pour bouger un point sélectionné)
- Sur `WhiteboardCanvas` : sélection clavier des éléments + Delete pour supprimer
- Sur `2048` : déjà fait pour les flèches, mais les power-ups VIP ne sont pas accessibles au clavier (non vérifié le 2026-12-08 : ce sont des `<button>`)

#### Niveau 3 — Vraie a11y screen reader

- ARIA live regions pour les changements de sélection
- Descriptions textuelles dynamiques des figures géométriques (ex: « Triangle ABC, sommet A déplacé »)
- Trad braille / audio pour les graphiques mathématiques

### Critère de priorité

À traiter en priorité quand :

- L'app vise une accessibilité réelle (pas juste « passe la CI »)
- Un utilisateur réel demande l'accès clavier
- Le projet vise une certification (RGAA / WCAG AA en France)

### Dette voisine, sans warning : le nom accessible des `MySelect`

Sans `triggerAriaLabel` (prop ajoutée par #615), le bouton d'un `MySelect` prend son texte
d'invite (`placeholder`) comme nom accessible : le lecteur d'écran annonce « Choisir… » au lieu
de ce que le menu règle. Imparfait, pas muet. Au 2026-12-20 : 96 fichiers sur 160 qui utilisent `MySelect` sans `triggerAriaLabel`.
Décision Q53 : pas de balayage ; on ajoute `triggerAriaLabel` quand un écran est retouché.

_Vérifié le 2026-12-08._

---

## 3. `perf_avoid_nested_class` — INÉVITABLE ⚠️

### Contexte

`JsonEditor.svelte` et `ScriptEditor.svelte` utilisent CodeMirror, dont les modules sont **importés dynamiquement** (pour réduire le bundle initial). On définit des sous-classes (ex: `class ErrorMarker extends GutterMarker`) à l'intérieur du callback async qui charge CodeMirror.

Svelte préfère que les classes soient déclarées au top-level pour éviter de les recréer à chaque render. Mais ici la classe parente n'est disponible qu'après l'import dynamique → on ne peut pas la déclarer top-level.

### Solution appliquée

```ts
// eslint-disable-next-line svelte/no-unused-svelte-ignore
// svelte-ignore perf_avoid_nested_class
class ErrorMarker extends GutterMarker { ... }
```

Le double-disable est nécessaire car ESLint ne « voit » pas le warning émis par svelte-check (rule `svelte/no-unused-svelte-ignore` mal calibrée).

**Pas d'action future** sauf changement architectural majeur (déplacer toute l'instantiation CodeMirror dans un module séparé chargé une fois).

_Vérifié le 2026-12-08._

---

## 4. Filtre `extern/` (CONFIG ✅)

`scripts/check-incremental.sh` filtre les erreurs provenant de `extern/` (dépendances tierces) : le dossier existe en local mais est absent en CI, qui ne peut donc pas les voir — le filtre reproduit la CI en local.

Si on veut vraiment passer à 0 erreur brute : sortir `extern/` du workspace ou ajouter un `tsconfig.json` racine plus strict en `exclude`.

_Vérifié le 2026-12-08._

---

## Maintenance

À refaire **avant chaque mise à jour majeure de Svelte** :

```bash
pnpm check:incremental                 # Doit retourner ✓
grep -rn "svelte-ignore" src/          # Inspecter visuellement
```

Si Svelte 6+ change la sémantique d'un warning, certains `svelte-ignore` peuvent devenir invalides (ESLint le signalera via `svelte/no-unused-svelte-ignore`).

_Vérifié le 2026-12-08._
