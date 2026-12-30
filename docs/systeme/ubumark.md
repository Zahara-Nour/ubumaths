---
rubrique: contenus
couvre:
  - 'src/lib/ubumark/**'
  - 'src/lib/components/markdown/**'
  - 'src/lib/extensions/**'
  - 'src/lib/resources/**'
  - 'src/lib/components/rich-text/markdown-{import,export}.ts'
  - src/lib/components/exercises/LaTeXImportDialog.svelte
  - src/lib/utils/markdown-cache.ts
  - src/lib/utils/latex-break-points.ts
  - src/lib/utils/measured-frame-latex.ts
  - 'src/lib/utils/formula-speech/**'
  - scripts/check-ubumark.ts
verifie: 2026-12-08
---

# ubumark, la façon d'écrire les contenus

> Doc de référence du module `src/lib/ubumark/` et de son rendu `src/lib/components/markdown/`.
> Pratiques d'écriture (à ne pas dupliquer ici) : [notation-unites](../pratiques/notation-unites.md)
> (grandeurs), [fiches-exercices](../pratiques/fiches-exercices.md) (fiches, pièges PDF).
> Revérifiée en entier le 2026-12-08 (`verifie:`). Depuis le 2026-12-01, chaque section porte sa propre date (« _Vérifié le AAAA-MM-JJ._ » en fin de section).

## En clair

### Ce que ça fait

**ubumark** est la façon d'écrire **tout le contenu** de Chiphre : les énoncés et les corrections
des modèles de questions, les exercices, les cours, les fiches, le cahier de texte, les messages,
les articles du Shtam. C'est du texte simple, celui qu'on écrirait dans un courriel, avec quelques
signes en plus :

- `**gras**`, `*italique*`, des listes, des titres, des tableaux, comme dans tout markdown ;
- des **formules**, de deux façons : en LaTeX entre dollars (`$\dfrac{1}{2}x^2$`), ou dans la
  notation de Chiphre entre tildes (`~1/2x^2~`), celle qu'un élève tape dans une réponse ;
- des **grandeurs** avec leur unité (`~3[m.s^{-1}]~`), écrites correctement au rendu ;
- de la **couleur** dans le texte (`[le cône]{.orange}`, les 12 couleurs des figures), un **mot du
  lexique** rendu cliquable (`[nombre]{.def}`), un **rappel** ou une **méthode** en ligne
  (`[…]{.rappel}`) ;
- des **encadrés** : `> [!rappel]`, `> [!méthode]`, `> [!attention]` dans une correction ; dans
  le cahier de texte, `> [!cours]`, `> [!exercices]`, `> [!évaluation]`… pour ranger une séance ;
- une liste **en colonnes** (`:colonnes 2`), une image à la bonne taille, une vidéo.

Surtout, des **blocs qui dessinent** : quelques lignes entre trois accents graves, et l'élève voit
un dessin au lieu du texte. Par exemple :

````
```horloge
heure: 10 h 25
```
````

dessine une horloge à aiguilles qui marque 10 h 25. Il y en a une quarantaine, décrits dans 35
fiches d'aide (le QCM n'a pas la sienne). Rangés ici à titre indicatif :

- **lycée** : tableau de variations ou de signes, arbre de probabilités, cercle trigonométrique,
  courbe (avec tangente, points à placer, vecteurs…), lois de probabilité et simulations (dans
  la fiche des statistiques) ;
- **collège** : droite graduée (avec zooms), figure de géométrie (à regarder, à compléter, ou pour
  tracer librement), diagrammes (barres, circulaire, histogramme, nuage de points, boîte à
  moustaches, effectifs…), schéma en barres, solides et patrons, assemblages de cubes,
  programmes Scratch ou tortue, programme de calcul, Python, tableur, grille à traverser ;
- **primaire** : horloge, opération posée, collection à dénombrer, monnaie, figure partagée en
  parts égales, robot sur un quadrillage, labyrinthe de nombres, grille à rayer, échiquier, motif
  à continuer, engrenages, Yohaku ;
- **lycée** : tri animé (tri à bulles) ;
- **pour répondre** : un QCM (bloc `choix`), des étiquettes à ranger, à associer, un texte à
  trous, un QR code.

Beaucoup de ces blocs servent aussi de **réponse** : l'élève place un point sur la droite, règle
l'horloge, construit les barres, colorie les parts. C'est l'énoncé qui dit ce qui est à faire
(`placer: A=3`), et Chiphre juge le geste.

Pour les **modèles de questions**, ubumark sait aussi tirer des nombres au hasard et calculer :
`{{a}}` (une variable), `{{1..10}}` (un nombre tiré entre 1 et 10), `{{eval:a+b}}` (un calcul),
`{{blank:1}}` (une case à remplir). `{{eval:…}}` écrit le résultat comme un prof l'écrirait :
jamais de chiffre faux, une virgule, un zéro final seulement s'il dit quelque chose (un arrondi
demandé, des centimes : `3,70 €`), et sur demande un arrondi (`;a2`, deux décimales) ou une
notation scientifique (`;sci`).

**Une même source, deux sorties** : le texte s'affiche à l'écran, et donne aussi le **PDF** des
fiches. Pour la plupart des dessins, l'écran et le PDF partent de la même construction : même
graduation, point au même endroit. Quelques blocs (Scratch, tableur, Python…) ont deux rendus
écrits à part, et un bloc qu'on ne sait pas imprimer devient un cadre neutre dans le PDF. Les nombres s'écrivent à la française (`0,3`, des espaces
dans `30 000`) dans un contenu en français, à l'anglaise dans un contenu en anglais. Une formule
est lue en français par un lecteur d'écran (« x au carré »), pas en anglais.

**Un bloc mal écrit ne casse rien** : le prof voit le message d'erreur à sa place (« Ligne 2 :
… »), l'élève voit un cadre neutre, et le reste de la page s'affiche. Un bloc qu'on a oublié de
fermer s'arrête à la première ligne vide, au lieu d'avaler toute la fiche.

**Ce qu'écrit un élève** (message, chat, signalement d'erreur) passe par un **affichage restreint**
: texte, listes, formules simples, mais aucun bloc dessiné, ni vidéo, ni image venue d'ailleurs,
ni couleur, ni formule trop longue ou porteuse de commandes douteuses (écrite alors en texte) (voir [Éditeur riche](editeur-riche.md)).

<!-- capture: /demo/blocs format=ordi -->

![La vitrine des blocs : une horloge, une division posée, une droite graduée, chacun avec le texte qu'écrit le prof replié dessous](images/ubumark-vitrine.webp)

### Comment s'en servir

**Le prof** :

- **Écrire** : dans l'éditeur (cahier de texte, exercice, message), les boutons font le travail ;
  le bouton du mode markdown, en haut à droite de la zone de texte, montre le texte ubumark et
  permet de le retoucher à la main (voir [Éditeur riche](editeur-riche.md)). Un texte écrit en
  markdown ailleurs (par exemple par Claude) se colle tel quel.
- **Apprendre un bloc** : la page **« Aide à l'écriture »**, puis « Blocs » (adresse
  `/aide-ecriture/blocs`, prof seulement) : une fiche par bloc, avec ses exemples et une zone
  **« Essayer »** où l'on écrit et voit le dessin aussitôt. Une page à part pour les figures de
  géométrie et le cercle trigonométrique.
- **Montrer ce que Chiphre sait dessiner** : la vitrine **« Les blocs du prof »** (adresse
  `/demo/blocs`, ouverte à tous), dix blocs rangés par niveau, avec le texte du prof sous chacun.

<!-- capture: /aide-ecriture/blocs/horloge compte=prof zone="section:has(> h2:text-is('Essayer'))" -->

![La zone « Essayer » de la fiche du bloc horloge : à gauche le texte du bloc, à droite les deux horloges qu'il dessine, refaites à chaque frappe](images/ubumark-aide-horloge.webp)

**David, ou Claude pour lui** — avant d'enregistrer des énoncés ou des corrigés en base,
`pnpm check:ubumark <dossier>` relit chaque fichier : formule qui ne se lit pas, lettre grecque
sans antislash, `CM` lu comme `C × M`, courbe ou figure hors de sa fenêtre, et les erreurs d'une
douzaine de blocs (horloge, opération, monnaie, cubes, Scratch…), pas de tous. Il signale aussi une
commande que MathLive ne connaît pas, un bloc refusé (affiché en code brut) et un arbre de
probabilités écrit avec une virgule (`A:0,25` donne une probabilité 0 : écrire `A:0.25`).

**L'élève** ne voit jamais ubumark : il voit le texte mis en forme, les dessins, les cases.

### Les décisions et pourquoi

- **Du texte, pas du HTML** : un contenu se relit et se corrige à la main, Claude sait l'écrire,
  et l'écran et le PDF le lisent de la même façon. Le cahier de texte et les énigmes y sont passés
  en novembre 2026.
- **Le PDF par Typst, dans le navigateur** (ADR 0004, 2026-06-11) : de vraies fiches mises en
  page, sans serveur d'impression. Contrepartie : une seule erreur fait échouer toute la fiche ;
  d'où la règle, prise ensuite, qu'un bloc qu'on ne sait pas imprimer devient un cadre neutre.
- **Deux notations de formule** : le LaTeX pour tout ce qu'on sait déjà écrire, la notation de
  Chiphre (`~…~`) parce qu'elle est plus courte et que c'est celle des réponses des élèves. Elle
  est gardée telle quelle et traduite seulement à l'affichage.
- **Une correction concise, des détails à la demande** (ADR 0017, 2026-10-02) : les encadrés
  rappel / méthode / attention et les détails en ligne. Au PDF, l'encadré a un bord et un titre,
  pour rester lisible photocopié en noir et blanc.
- **Le QCM est une case comme une autre** (ADR 0033, 2026-10-26) : le bloc `choix` se place dans
  l'énoncé, à côté des autres cases, au lieu d'être un type de question à part.
- **La couleur dans le texte, avec les noms des couleurs des figures** (ADR 0042, 2026-11-20) :
  `{.orange}` plutôt qu'un code couleur, pour que le mot « le cône orange » et le cône de la
  figure aient la même teinte. Une couleur inconnue (`{.turquoise}`) laisse le texte normal ;
  le prof voit un message, l'élève rien.
- **Les lettres de fonction se déclarent par exercice** : par défaut f, g, h… ; déclarer C et P
  fait lire `C(x)` comme une fonction et pas comme un produit. Elles font partie de chaque version
  de l'exercice (ADR 0044, 2026-11-25).
- **Rien de dangereux dans ce qu'écrit un élève** : l'affichage restreint est une liste de ce qui
  est permis ; un nouveau bloc n'y entre pas sans décision de David.
- **Pendant une évaluation notée**, l'énoncé envoyé à l'élève ne contient pas la réponse : la
  valeur d'un point à placer, l'heure à régler, les barres à construire deviennent `?`, et l'élève
  ne peut pas les lire dans le code de la page. Les blocs sans valeur à cacher (opération posée,
  étiquettes à ranger…) ne sont pas touchés.

### Ce qu'on pourrait améliorer

- **Un QCM dont une option est un geste** (une horloge à régler dans un choix) n'est ni refusé ni
  jugé : à trancher par David.
- **Boîte à moustaches** : des choix faits en écrivant le geste attendent la confirmation de
  David (passer au trait suivant, phrases de correction) ; ni boîte verticale, ni moustaches aux
  déciles.
- **Des étiquettes à ranger écrites dans une liste** s'affichent dans un cours, mais une question
  les refuse (au premier niveau, elles marchent partout).
- La plupart des tests du PDF vérifient le texte produit, pas l'impression réelle : avant de
  publier une fiche, la compiler en entier.

## À quoi ça sert

**ubumark** ([CONTEXT.md](../../CONTEXT.md)) est la notation texte de tout le contenu rédigé :
énoncés et corrections des **modèles de question**, exercices, cours, fiches, messages du chat,
articles. C'est du Markdown augmenté de :

- formules en LaTeX (`$…$`, `$$…$$`) **ou** en notation « custom » (`~…~`, `~~…~~`), lue par le
  parseur de `mathAST` ;
- **blocs spéciaux** (fences nommées) qui dessinent : tableaux de variations / de signes, arbres de
  probabilités, cercle trigonométrique, droite graduée, courbes, figures géométriques, diagrammes
  et tableaux statistiques, simulations ;
- **paramétrage** (`{{a}}`, `{{random:1..10}}`, `{{eval:a+b}}`) et **cases** (`{{blank:N}}`)
  pour les modèles de question.

Une même source donne **deux sorties** : l'écran (composants Svelte) et le PDF (Typst, compilé dans
le navigateur — [ADR 0004](../adr/0004-pdf-typst-et-jspdf.md)).

Le QCM est une **case choix** (bloc ` ```choix `, `parser/choix-parser.ts`) : sa lecture est de
l'ubumark, sa notation (bonne réponse, mélange) vit dans `src/lib/questions/` (`choice-case.ts`).
Le type `multiple_choice` (choix hors de l'énoncé) n'existe plus ([ADR 0033](../adr/0033-le-qcm-est-une-case.md)).

_Vérifié le 2026-12-09._

## Carte du code

### `src/lib/ubumark/` (229 fichiers source, 346 fichiers de test)

| Dossier / fichier   | Rôle                                                                                                                                                                                                                                                                                                                                        |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `index.ts`          | Baril public (`parseMarkdown`, `resolveText`, `generateTypst`…). ⚠️ Importé par toutes les pages Markdown : n'y rien brancher de lourd.                                                                                                                                                                                                     |
| `types/`            | `ast.ts` (nœuds en ligne et de bloc, union `BlockNode`, `DocumentNode`), un fichier par bloc spécial (`variation-table.ts`, `probability-tree.ts`, `trig-circle.ts`, `number-line.ts`, `courbe.ts`, `figure.ts`, `stat-chart.ts`, `qr.ts`), `template.ts` (types marqués `TemplateMarkdown` / `ResolvedMarkdown`).                          |
| `parser/`           | `markdown-parser.ts` (`parseMarkdown`, 3 500 lignes), `math-extractor.ts`, sous-parseurs Markdown (listes, tableaux, citations, code) et un parseur par bloc spécial (`*-parser.ts`).                                                                                                                                                       |
| `parser/` (gardes)  | `indented-fences.ts`, `block-ranges.ts`, `block-closure.ts`, `unclosed-block.ts` : où commence et finit un bloc (voir Invariants).                                                                                                                                                                                                          |
| `utils/`            | **Scènes** : `courbe-scene.ts`, `figure-scene.ts`, `stat-chart-scene.ts`, `simulation-scene.ts`, `comparison-scene.ts`, `number-line-render.ts`… — géométrie calculée une fois, dessinée par l'écran ET le PDF. Plus `detail-kinds.ts` (encadrés), `list-depth.ts`.                                                                         |
| `generators/`       | `typst-generator.ts` (`generateTypst`, aiguillage par type de nœud) + un générateur Typst par bloc (`*-typst.ts`). Pas d'export `.tex` (retiré, M8).                                                                                                                                                                                        |
| `parameterization/` | `parser/` (tokenizer, `{{random}}`, `{{eval}}`), `resolver/` (`resolveVariables`, `resolveText`), `validator/` (dépendances circulaires), `display-options.ts`, `expression-transforms.ts`.                                                                                                                                                 |
| `builders/`         | `sign-table.ts` (`signTableNode`), `variation-table.ts` (`variationTableNode`) : traduisent une grille calculée par `mathAST` en `VariationTableNode`. **Ne calculent aucun signe.** La première borne n'est marquée ouverte que si le PREMIER intervalle l'est (x² sur [0 ; +∞[ commence par `[0 ; 0]`). Là où f est définie mais pas f' ( | x − 2 | en 2, ∛(x²) en 0), la ligne de f' porte une double barre, celle de f garde la valeur (V194). |
| `importers/latex/`  | `transpileLatexToMarkdown` : import d'un exercice LaTeX (dialogue `src/lib/components/exercises/LaTeXImportDialog.svelte`).                                                                                                                                                                                                                 |

_Vérifié le 2026-12-08._

### Rendu écran — `src/lib/components/markdown/`

- `MarkdownRenderer.svelte` — Orchestrateur : cache d'AST (`src/lib/utils/markdown-cache.ts`), mode restreint, mots cliquables, aiguillage par type.
- `nodes/*.svelte` — Un composant par nœud : `VariationTable`, `ProbabilityTree`, `TrigCircle`, `NumberLine`, `Courbe`, `FigureBlock`, `StatChart`, `QrBlock`, `MathInline`, `MathPrompt`, `BlankInput`…
- `nodes/ListNode.svelte` — Rend les blocs **dans un item de liste** (vidéo comprise) : chaque nouveau bloc doit y être aussi. Il ne rend ni citation, ni case `choix`, ni les blocs `associer`, `trous`, `tortue`, `calcul`, `robot`, `labyrinthe`, `yohaku`, `tableur`, `echiquier`, `motif`, `python-a-ecrire` : dans un item, ils ne sont pas affichés.
- **Paragraphe après les puces d'une sous-question** (écart V388, 2026-12-25) : aligné sur le tiret ou moins en retrait, il appartient à la sous-question ; plus à droite que le tiret, il reste dans la puce (`list-parser.ts`, `column`). Après un saut de ligne dur, la ligne suivante reste dans la puce. Écrit après une sous-liste, un tableau ou un bloc de code (lignes vides comprises) reste entier, à tous les niveaux. Tests : `__tests__/parser/list-parser.test.ts`.
- **Paragraphe entre deux sous-listes** (écart V315, 2026-12-18) : il reste entre elles, la sous-liste est coupée en deux à cet endroit (`list-parser.ts`, `lateAfter`). Seulement devant un enfant direct : suivi d'un sous-item plus profond, il reste après toutes les sous-listes, comme avant. Tests : `__tests__/parser/list-parser.test.ts`, rendu `components/markdown/__tests__/liste-paragraphe-entre-sous-listes.svelte.test.ts`.
- `nodes/StaticBlockNode.svelte` — Rend les blocs sans trou de l'énoncé d'une question à trous (`FillBlanksInput`, qui traite lui-même paragraphes, formules, images et titres) : chaque nouveau bloc doit y être aussi.
- `nodes/Blockquote.svelte` — Contenu d'une citation ou d'un encadré : blocs de base seulement (paragraphe, titre, formule, liste, tableau, image, vidéo, citation imbriquée, code, trait), aucun bloc spécial.
- `nodes/TrigCircle.svelte` — Cercle trigonométrique. En mode `interactive`, la souris est lue en unités du dessin (viewBox 320 × 320, `svgPoint`) : le point saisi reste juste quand le cercle est affiché réduit ou agrandi (diapositive réduite, deck mis à l'échelle ; testé par `TrigCircle-echelle.svelte.test.ts`).
- `nodes/CodeBlock.svelte`, `utils/code-highlight.ts` — Bloc de code ordinaire. Coloré par `highlight.js` chargé à la demande (cœur + un morceau par langage) **après** le montage (le rendu serveur reste en texte brut) : python (`py`), javascript (`js`), typescript (`ts`), bash (`sh`, `shell`), json, xml (`html`, `svg`), css, sql, latex (`tex`). Langage absent ou autre : texte brut, sans détection automatique. Chat élève : langages retirés (`stripFenceLanguages`), donc jamais coloré.
- `utils/math-utils.ts` — `expressionToLatex` / `expressionToRawLatex` : `~…~` → LaTeX via `parseCustomSafe` de `mathAST` ; erreur → LaTeX rouge.
- `content-locale.ts` — Langue du document (virgule FR / point EN des décimaux).
- `content-capital-pairs.ts` — Sens de `AB` (longueur ou produit) des formules maison, posé par la carte d'une question ou d'un exercice ; `clearCapitalPairs` le coupe (chat du tuteur, `TutorChat`).
- `content-digit-grouping.ts` — Seuil des espaces de groupement (4 pour un modèle « Espaces dès 4 chiffres », sinon le BIPM, 5), posé par la carte d'une question, lu par `MathInline`, `MathBlock`, `MathPrompt`, `ParagraphNode` et `FillBlanksInput`.
- `authoring-errors.ts` — Le prof voit le message d'erreur d'un bloc, l'élève un cadre neutre.
- `internal-link-context.ts` — Lecteur des références `[[…]]` (rôle, classe, jeton du cahier public), posé par la prop `internalLinks` de `MarkdownRenderer`, lu par `InternalLink` ; sans fournisseur : élève.
- `render-budget.ts` — `DOCUMENT_FIGURE_LIMITS` : plafond de figures/courbes par document.
- `restricted-rendering.ts` — Mode restreint du chat élève (`restrictDocument`, `stripFenceLanguages`). Et `provideProjectMediaOnly` (prop `projectMediaOnly` de `MarkdownRenderer`, cahier de texte) : vidéos du seul stockage du projet, les autres — YouTube compris — rendues en lien par `VideoDisplay` ; formules porteuses d'une commande à attributs (`hasUnsafeMathCommand`) rendues en texte par `MathInline` / `MathBlock` / `MathPrompt` (formule à case), blocs spéciaux qui en portent une — dans n'importe quelle chaîne, libellé compris — remplacés par un bloc de code (`neutralizeUnsafeBlocks`) ; images hors de notre stockage rendues en lien par `ImageDisplay`. Le filtre lit le texte écrit, sans développer les macros : les macros par défaut de MathLive dont le développement porte une commande interdite sont refusées ou examinées (`REVIEWED_SAFE_MATHLIVE_MACROS`, valeurs fixes), garde `restricted-rendering-macros.test.ts`.

_Vérifié le 2026-12-08._

### Ailleurs

- **PDF** : `src/lib/typst/` (carnets), `src/lib/exercises/typst/exercise-typst-generator.ts` et
  le rendu des exercices de fiche (`src/lib/worksheets/document/render-exercise.ts`, prof et élève)
  appellent `generateTypst`.
- **Éditeur riche** (TipTap) : `src/lib/components/rich-text/markdown-import.ts` /
  `markdown-export.ts` (aller-retour : un bloc spécial devient un `codeBlock` de son langage et
  revient intact), vues d'édition dans `src/lib/extensions/`.
- **Contrôle d'auteur** : `scripts/check-ubumark.ts` (`pnpm check:ubumark`).
- **Lecture des formules par un lecteur d'écran** (E32) : `src/lib/utils/formula-speech/`.
  MathLive ne sait lire une formule qu'en anglais, et laisse ses balises de synthèse vocale dans
  l'`aria-label` (« the fraction `<break time="150ms"/>` pie over… »). `install.ts`
  (`installFormulaSpeech`, appelé une fois par `src/hooks.client.ts`) écoute l'événement `render`
  de chaque `<math-span>` / `<math-div>` et remplace cette lecture : en français
  (`speakLatexInFrench` de `french.ts`, fonction pure sur l'arbre de `latex-tree.ts`), ou en
  anglais sans balises quand un ancêtre porte `lang="en"`. Ce `lang` est posé par
  `MarkdownRenderer` (prop `locale`), `MathInline` et `MathBlock` (langue du contenu). Tournures :
  une forme simple se dit d'un trait (« pi sur 12 », « x au carré », « f de x ») ; une forme
  composée annonce son début et sa fin (« fraction, x plus 1, sur, x moins 2, fin de fraction ») ;
  une commande inconnue est dite par son nom. Une formule découpée (`MathInline` en lieu étroit)
  porte la lecture entière sur son conteneur, ses morceaux sont cachés. Un nouveau symbole :
  une ligne dans `WORDS` de `french.ts` et un cas dans `__tests__/french.test.ts`. **Ce code
  tourne sur toutes les pages, sur du contenu écrit par des élèves (chat)** : au-delà de 4 000
  caractères ou de 40 niveaux d'imbrication, la formule est dite en texte brut, et
  `speakLatexInFrench` ne lève jamais ; ne jamais lire deux fois un même sous-arbre (une tour
  d'exposants coûterait 2^n). `speech-markup.ts` (`stripSpeechMarkup`) retire les balises de la
  lecture anglaise de MathLive. Commandes de décor (`\class`, `\htmlStyle`, `\cssId`…) : seul
  leur contenu se lit ; espaces à dimension (`\hspace`, `\kern`, `\mkern`…) : rien (V279, la
  solution encadrée était épelée).
- **Cadre mesuré** (solution encadrée de la correction) : `src/lib/components/markdown/measured-frame.ts`
  (`measuredFrames`), posé par `MathInline` sur chaque `<math-span>` dont le LaTeX porte
  `\class{cadre-mesure}` (`framedLatex` de `src/lib/utils/measured-frame-latex.ts`, avec une cale
  `\hspace` de chaque côté). Mesure des caractères dans le shadow DOM (nœuds texte, barres de
  fraction, SVG), comme `contentRect` de `InteractiveFormula.svelte`, puis cadre arrondi posé
  par-dessus dans le shadow DOM, de la couleur des caractères. Repère de la formule retrouvé par
  trois sondes : juste sous une mise à l'échelle ou une carte retournée (miroir). La formule est
  rembourrée en hauteur juste assez pour contenir son cadre (sinon un conteneur qui défile le
  rogne). Style par une feuille adoptée du shadow DOM (`:host`, `!important` : la remise à zéro
  `* { padding: 0 }` de la page l'emporterait), jamais en ligne : le HTML de la page ne porte aucun
  `style`. Recalé au rendu paresseux de MathLive, au changement de taille, à la fin d'une
  transition. Tests : `src/lib/components/markdown/__tests__/cadre-mesure.svelte.test.ts`. À revoir
  à la montée en MathLive 0.112, qui met `\enclose{roundedbox}` à la taille du contenu (arnog/mathlive#3108).
- **Chapeau des angles** (`\widehat`, `\widetilde`, `\overarc` ; V362) : MathLive, de 0.108.0 à 0.111.4,
  pousse l'accent d'une demi-largeur vers la droite. Notre copie est corrigée par
  `patches/mathlive-0.111.4.patch`, avec la formule d'arnog/mathlive#3184 ; garde :
  `src/lib/utils/__tests__/mathlive-chapeau.test.ts`. Monter ou retirer le patch :
  [environnement-de-dev](../pratiques/environnement-de-dev.md).
- **Formules mal écrites** : le même patch reprend de MathLive 0.112.0 et 0.112.1 les corrections
  de blocages de lecture (options de `\bbox`, nombre en fin de formule, option entre crochets) sans lesquelles le
  rendu pouvait ne pas se terminer ; garde : `src/lib/utils/__tests__/mathlive-blocages.test.ts`.
- **Instanciation** des modèles : `src/lib/questions/generator/instance-generator.ts`
  (`generateInstance`) et `src/lib/questions/generator/content-resolver.ts` appellent le paramétrage.

_Vérifié le 2026-12-08._

### Références internes et adressage — `src/lib/resources/`

Une référence `[[type:uuid|libellé]]` (ou
`[[worksheet:uuid#3,5-7|libellé]]`) cite une ressource ; ce module dit **où elle vit** pour un
lecteur donné, et rien de plus (le droit de lire reste aux gardes des routes et à la RLS).

- `kinds.ts` : `RESOURCE_KINDS` (exercice, fiche, `worksheet_exercise` — l'identifiant est celui
  de la jonction `worksheet_exercises` —, question, évaluation, chapitre, exercice Python,
  notebook, construction, document, `blockly_exercise` — un exercice Blocs, préfixe `blocs:`) et
  `isResourceKind`. Le parser (`markdown-parser.ts`, type de nœud `InternalLinkNode`) reconnaît
  les mêmes types. Sans dépendance, importable côté serveur.
- `registry.ts` : `RESOURCE_REGISTRY` (libellé, icône, une route par rôle `ViewerRole` :
  `teacher`, `student`, `admin`, `public`, ou `null`) et `resolveResource` → `url` ou `null`.
  Routes construites par `resolve()` de SvelteKit : une route disparue est une erreur de type.
  Appelants : `InternalLink.svelte` (rendu ubumark ; lecteur pris dans `internal-link-context.ts`,
  une prop explicite l'emporte), la page `/dashboard/teacher/recherche`. Le lecteur peut porter
  `worksheetLinks` (identifiant de fiche en minuscules → adresse, ou `null`) : une fiche présente
  mène là, ou nulle part si `null` (« Mon travail » : distribution retenue par la ligne, ou fiche pas
  encore ouverte) ; absente, la route de l'élève par défaut. `blocklyLinks` fait de même pour les
  exercices Blocs cités (clé : identifiant en minuscules ; `null` = pas encore ouvert à l'élève,
  référence inerte). L'exercice Blocs mène à `/blocs/exercices/<id>` pour tous les rôles.
  `exerciseLinks` fait de même pour les exercices cités (mon-travail PR 8 : `null` = pas encore
  ouvert à l'élève ; absent, la route de l'élève par défaut), et `pythonLinks` pour les exercices
  Python cités (mon-travail PR 9 : `null` = pas ouvert à l'élève ; absent, `/python-exercises/<id>`).
  `constructionLinks` fait de même pour les constructions citées (mon-travail PR 11 : `null` =
  brouillon ou effacée, référence inerte ; absent, `/constructions/<id>`) ; il passe par
  `internal-link-context.ts` et `InternalLink.svelte`, comme les autres.
  Le contrôle (`assessment`, id de l'**évaluation**) n'a **aucune route élève propre** : ses pages portent l'id de
  l'assignation, que la référence ne connaît pas. Seul `assessmentLinks` (id en minuscules → adresse, ou `null` =
  pas encore donné) donne un lien à l'élève ; sans lui, texte inerte (le lien statique d'avant menait toujours à
  un 404).
- `references.ts` : `REFERENCE_REGEX` (même grammaire que le parser, `markdown-parser.ts`),
  `extractResourceReferences` (dédoublonnées, sélection comprise), `referenceKey` (clé d'une
  référence, sélection comprise : lue par le serveur et par les pastilles automatiques de
  l'éditeur, `reference-points-extension.ts`), `referenceIdsOfKind`,
  `referencesToLabels` (aperçu en texte du cahier de texte, via `journalContentPreview`, pastilles
  retirées), `extractPointIds`, `stripPointReferences`, `contentForReader` / `homeworkForReader`
  (contenu du cahier envoyé à l'élève et au lien public, sans pastille ; second argument : un
  masque, les sujets d'évaluation cachés) et `pointMarkupLabel`
  (repère écrit dans une pastille) (pastilles `[[point:…]]`). Lus par
  `src/lib/server/curriculum-coverage.ts` (couverture du programme tirée d'une séance) et
  `src/lib/server/worksheets/citations.ts`.
- `assessment-subjects.ts` : `assessmentWorksheetIds` (fiches citées dans un encadré Évaluation,
  lues par `parseMarkdown` avec `activityCallouts`), `citedWorksheetIds`,
  `stripWorksheetReferences` / `stripAllWorksheetReferences` (ni lien ni nom ; même grammaire que
  `strip_worksheet_references` en base). Voir [cours-et-chapitres § Séance](cours-et-chapitres.md).
- `prefixes.ts` (`KIND_PREFIXES`, `parseResourceQuery`, `prefixHint`, `TYPE_CHOICES`,
  `matchingTypeChoices`), `exercise-selection.ts` (`parseExerciseSelection`,
  `formatExerciseSelection`, `describeExerciseSelection`) et `suggestions.ts`
  (`recentReferences`, `citedChapterIds`) servent le sélecteur `[[` de
  `src/lib/extensions/resource-link-extension.ts` : `[[exos:derivees#3` cherche les fiches et vise
  l'exercice 3. La sélection désigne des **numéros** dans la fiche, pas des identifiants. Le
  préfixe se tape avec ou sans accent (`controle:` = `contrôle:` = les contrôles ; `serie:` = les
  séries, type `series`, au catalogue depuis le 2026-12-08). `[[` seul montre la **liste des types** (groupe « Types ») : un clic écrit le
  préfixe (`[[fiche:`) et la popup reste ouverte ; une ou deux lettres filtrent la liste
  (`[[co` → Contrôle, Construction). Sous les types viennent les **suggestions avant frappe**
  (`suggestionItemsBeforeTyping`), lues dans le stockage de l'extension (`suggestions`, prop
  `resourceSuggestions` de `RichTextEditor`), fournies par la seule séance du cahier de texte :
  chapitres de la classe tant qu'aucun n'est cité, puis fiches, exercices et séries de chaque chapitre
  cité (dans l'ordre du texte, 10 au plus), puis « Cités récemment » ; un préfixe ne garde que son
  type, `[[chapitre:` liste toujours les chapitres de la classe. Dès deux lettres, la recherche
  `/api/search` prend le relais.
  Une série citée (`[[series:<id>|…]]`) est un lien pour l'élève et sur le lien public du cahier :
  `/automaths/serie/<id>` (registre `src/lib/resources/registry.ts`, sans jeton), qui relit la série
  en base et lance la Saisie ; le prof garde la page d'édition (décision 17 du chantier
  `cahier-de-texte`).
- Tests : `src/lib/resources/__tests__/` ; `registry.test.ts` parcourt `src/routes` et vérifie
  que chaque route déclarée existe.

_Vérifié le 2026-12-13._

## La syntaxe

Chaque exemple ci-dessous est **tiré d'un test existant** (cité) ; aucun n'est inventé.

_Vérifié le 2026-12-08 (les exemples et leurs tests, sous-section par sous-section)._

### Formules

| Écriture         | Sens                                             | Test                                                          |
| ---------------- | ------------------------------------------------ | ------------------------------------------------------------- |
| `$x^2$`, `$$…$$` | LaTeX en ligne / en bloc                         | `src/lib/ubumark/__tests__/parser/math-extractor.test.ts`     |
| `~2x+3~`         | notation custom en ligne (`syntax: 'custom'`)    | idem, « Calculate ~2x+3~ and ~y^2~ »                          |
| `~~x^2=4~~`      | notation custom en bloc                          | idem, « Formula:\n~~x^2=4~~\nEnd »                            |
| `~3[m.s^{-1}]~`  | grandeur : unité entre crochets collée au nombre | `src/lib/ubumark/generators/__tests__/unit-rendering.test.ts` |
| `$2~\unit{cm}$`  | grandeur en LaTeX                                | idem                                                          |

La notation custom est stockée **telle quelle** dans l'AST ; elle n'est convertie en LaTeX qu'au
rendu (`expressionToLatex` à l'écran, `expressionToRawLatex` puis `convertLatexToTypstMath` au PDF).
Les lettres-fonctions viennent de `generic_functions` de la version de l'exercice (`exercise_versions`, ADR 0044 ; `genericFunctionsConfig`) :
une liste déclarée **remplace** les défauts (f, g, h, u, v, w, F, G, H). Le sens de `AB` (longueur
ou produit) passe au PDF par l'option `capitalPairs` de `generateTypst` (absente : produit, l'écriture
d'avant) ; à l'écran par le contexte `content-capital-pairs.ts`. Règles des unités et des
crochets de calcul : [notation-unites](../pratiques/notation-unites.md). `pnpm check:ubumark` signale
les grecs sans antislash, les formules en erreur et les lettres découpées (§ Contrôle d'auteur).

**Calcul aligné** (décision de David) : un bloc
`$$\begin{array}{rcl}…\end{array}$$` écrit une suite de calculs ou un raisonnement, une ligne par
étape (`\\`), en trois colonnes : membre de gauche (aligné à droite), relation (**centrée**),
membre de droite (aligné à gauche). La relation a sa colonne pour qu'un ⇒ court se centre sous un
⇔ long et que les membres de droite partent du même bord ; un `aligned` les alignait sur le bord
gauche des flèches, décalés dès que deux flèches n'avaient pas la même largeur. Rien de propre à ubumark : le LaTeX est stocké tel quel, `MathBlock` le rend par
MathLive (bloc centré), le PDF par la grille de `generateAlignedEquation`, qui lit un `array{rcl}`
comme un `aligned` (relation déjà centrée en colonne 2). À l'édition
(`src/lib/extensions/calcul-aligne.ts`, câblé dans `MathBlock` de `math-extension.ts`) :
**Cmd/Ctrl/Alt+Entrée** dans un bloc ajoute une ligne sous le curseur (`ajouterLigne`) — un bloc
simple devient un calcul centré, coupé sur le premier connecteur logique (⇔, ⇒, ⇐) hors
parenthèses, sinon sur la première relation (=, <, ≤…), et la nouvelle ligne reprend au milieu la
relation de la précédente, le curseur à droite ; un bloc `aligned` existant est converti ;
**Retour arrière** sur une ligne vide la retire (`retirerLigneVide`, MathLive s'y arrêtait), et au
début de la colonne de droite efface la relation du milieu (`effacerRelation` : MathLive ne passe
pas d'une cellule à l'autre) ; une relation tapée en tête de la colonne de droite est **rangée au
milieu** dès que quelque chose s'écrit après elle (`rangerRelation`), jamais tant que l'atome avant
le curseur peut encore devenir une autre relation (`relationEnCours` : `=` puis `>` → ⇒, `<=>` en
trois touches ; poser le marqueur couperait le raccourci), et au plus tard en quittant le champ
(`rangerRelation(…, true)` au `blur`). **Fractions au grand format** : un `array` met ses
cellules en style texte (MathLive comme LaTeX), si bien qu'une fraction y rapetissait et que la
taille variait d'une ligne à l'autre. Chaque membre non vide est donc écrit `\displaystyle …` (la
relation, non) et les lignes sont séparées par `\\[6pt]` : sans cet écart, deux fractions de lignes
voisines se touchaient (MathLive n'ajoute aucun espace entre les lignes d'un `array`, au contraire
d'`aligned`). L'écart est en `pt`, sans décimale : le rendu français réécrirait `0.6em` en
`0{,}6em`, que MathLive ne lit plus. La lecture accepte le `{\displaystyle …}` que MathLive
sérialise après une frappe et l'ancienne forme (ni style, ni écart) ; `normaliserCalcul` la
réécrit. Un ancien bloc est **affiché** dans la nouvelle forme (champ de l'éditeur, `MathBlock` de
`components/markdown` pour l'énoncé et la messagerie), mais le nœud n'est réécrit qu'à la première
frappe, et au `blur` pour un membre tapé dans une cellule restée vide : ouvrir un document ne le
modifie pas. Le PDF retire le style et l'écart (grille Typst). Un milieu déjà rempli est gardé tel quel, même une relation
hors des listes (`\subset`, `\in`) ; le PDF le prend aussi tel quel. Le marqueur n'est jamais écrit
dans le nœud (`synchroniser` l'ignore) ;
`ou` / `et` tapés deviennent `\:\mathrm{ou}\:` / `\:\mathrm{et}\:` (`RACCOURCIS_MOTS`, blocs
seulement ; `\text{…}` laissait MathLive en mode texte). Le curseur est repéré par un marqueur
`\maltese` posé puis retiré. Le `addRowAfter` natif de MathLive n'est pas utilisé : en fin de
champ, il enveloppait la formule dans `\displaylines{…}`. Tests :
`src/lib/extensions/__tests__/calcul-aligne.test.ts` (découpe), `calcul-aligne-chaine.test.ts`
(aller-retour markdown, rendu, PDF), `calcul-aligne-editeur.svelte.test.ts` (navigateur, taille
rendue d'une fraction comprise), `components/markdown/__tests__/calcul-centre-grand-format.svelte.test.ts`
(ancien bloc affiché au grand format, mode restreint compris).

Option `afterQuestion(index)` de `generateTypst` (cadres de réponse des fiches, ADR 0030 lot 3) :
ce qu'elle rend se pose à la fin de chaque élément de **premier niveau** des listes numérotées de
**premier niveau**, après ses sous-éléments ; `index` court d'une liste à l'autre. Le cadre
emmène ce qui le précède : élément d'un seul bloc insécable, sinon son dernier bloc `sticky`.
Option `keepEndWithNext` : le dernier bloc du document (dernier élément d'une liste) reste collé
à ce qui suit (cadre unique). Aucun nœud d'AST
ajouté : le parseur ne peut pas produire de cadre depuis le texte d'un prof. Détail :
[fiches-et-pdf](fiches-et-pdf.md) § Cadres de réponse.

**Paragraphe collé au bloc qui le suit** (décision de David, 2026-10-26) : au PDF, un paragraphe
ne reste pas seul en bas de page quand le bloc qui le suit part sur la suivante (« 30 pièces en
vrac : » puis son ` ```monnaie `). Il est `sticky` devant tout bloc **sauf** un autre paragraphe, un
titre ou un trait (dessins, formules centrées, tableaux, listes, citations), au niveau du document
comme dans un élément de liste (`keepsWithNext`). Premier paragraphe d'un élément : porté par
`ubu-item` (`tete:`), dans le même bloc collé que le numéro, sinon le numéro resterait seul sur sa
ligne. Effet de bord voulu : le bloc qui suit ce premier paragraphe est centré, comme partout (il
restait à gauche). Tests : `generators/__tests__/paragraphe-colle-typst.test.ts` (rendu réel
compilé, texte des pages lu par pdfjs).

**Calcul sur plusieurs lignes, jamais coupé** (V400, 2026-12-25) : la grille d'un `align*` ou d'un
calcul centré passe par `ubu-calcul` (en-tête de lisibilité), qui la mesure : bloc insécable jusqu'à 55 % de la
hauteur de page. Plus haute, elle pourrait ne tenir dans aucune colonne (paysage, grande taille) :
elle se coupe comme avant.
La phrase qui l'annonce suit la règle ci-dessus. Tests : `generators/__tests__/coupures-colonnes.test.ts`.

**Formules du PDF comme à l'écran** (lot `typst-formules-3`, décisions de David du 2026-12-26 ;
`generators/__tests__/typst-formules-3.test.ts` et `typst-formules-3-compilation.test.ts`, qui compile) :

- **Grille des calculs** (`ubu-grille`, en-tête de lisibilité) : trois colonnes par égalité (gauche,
  relation, droite) puis le texte d'explication ; cellules posées sur la **ligne de base** de leur
  ligne, mesurée (V410). Deux égalités par ligne (`a &= 1 & b &= 2`) : deux groupes séparés (V381).
- **`align*` composé en grand** (`alignCell`) : `\frac`, `\binom`, intégrales et sommes comme dans une
  formule centrée ; `\tfrac` reste petite. `array{rcl}` (calcul centré de l'éditeur) garde la règle
  du texte : seules les `\dfrac` y sont grandes.
- **Fractions à étages** (`markDisplayFractions`) : `\dfrac` et `\cfrac` en taille normale à tous les
  étages, sauf en exposant ou en indice ; numérateur ou dénominateur de plus de 30 signes : toute la
  fraction est réduite, étages compris. `\dbinom` toujours grand, `\binom` petit au fil du texte.
- **`\displaystyle`** agrandit jusqu'à la fin de son groupe : `display(#$…$)`.
- **Indice ou exposant sans accolades** : un seul caractère, comme LaTeX (`x^23` = x²3, `v_nu_n` = vₙuₙ).
- **Lettres** : `\varphi` et ses pareilles traduites (`phi`, `theta.alt`…) ; un nom inconnu de Typst
  fait échouer tout le PDF. `\phantom` → `#hide`, `\lfloor` → `floor.l`, `\imath` → `dotless.i`.
- **Espace négative** : `\!` → `#h(-1em/6)`, Typst n'a pas de nom pour elle (V414).
- **d de dx** : droit (`dif x`) ; un d en exposant ou en indice (`\int_c^d f(x)`) reste une lettre
  italique (V412). Tests : `typst-formules-4.test.ts`.
- **Coupures de ligne** : espace nulle insécable (U+2060) entre une formule et le trait d'union qui la
  suit (« $y$-coordinate »), et après la barre d'une unité (« km/s », quatre lettres au plus de
  chaque côté, `escapeTypst`).

**Formule dans du gras** (`**le volume est divisé par $27$**`, V401, 2026-12-25) : le parseur pose
`bold` sur le nœud `math-inline`, la formule est en gras au PDF et à l'écran. PDF : `boldFormula`
(`typst-generator.ts`) choisit la police mathématique grasse, signes compris, et `math.bold` en
secours pour une police qui n'en a pas (Luciole Math : lettres et chiffres seulement). Écran :
`MathInline` (`bold`) pose la graisse, dont le shadow DOM hérite ; `mathlive-bold.ts` épaissit ce
que MathLive dessine sans police grasse (grands délimiteurs, racines, flèches, barres). Tests :
`generators/__tests__/gras-formule-typst.test.ts`,
`src/lib/components/markdown/__tests__/gras-formule.svelte.test.ts`.

**Collé en fin de page seulement** (chantier coupures-pdf, décision de David du 2026-11-09) : sur
plusieurs colonnes, la coupure n'est interdite qu'en fin de **page** ; en fin d'une colonne qui
n'est pas la dernière, le paragraphe reste en bas et le bloc commence en haut de la colonne
suivante (même feuille). Typst : `#context block(sticky: ubu-colle())` (`keepWithNextOnPage`), et
`tete:` d'`ubu-item` de même. `ubu-colle()` (en-tête de lisibilité) lit le dernier marqueur
`TYPST_BREAK_MARKER` (`place` + `metadata` étiqueté `<ubu-coupure>`, valeur = largeur disponible) :
dernière colonne si x + 2 × largeur dépasse la largeur de la page ; une colonne → toujours collé ;
pas de marqueur (premier passage de Typst) → collé. Le marqueur est posé **avant** la chaîne collée
et jamais entre deux de ses blocs (`isChained` : après un titre, un paragraphe collé, ou en tête
d'un document qui suit un titre d'exercice, option `chainedStart`). Un titre markdown (`## …`),
collé par Typst à ce qui le suit, ouvre une chaîne : marqueur avant lui. Un élément qui commence
par une chaîne (question « 1) a) … », titre dans une question) : le marqueur remonte devant l'élément,
puisque « 1) » est collé à « a) » ; resté entre les deux, il partait avec la chaîne, la décision
s'inversait à chaque passage et Typst s'arrêtait après 5 passages sans mise en page stable (dernières
pages mal numérotées, V385 ; 10 PDF sur 320 en base le 2026-12-25). Le compilateur le signale par
« layout did not converge », que les tests refusent. Liste `:colonnes` : aucun
marqueur dans les cellules (la largeur lue serait celle de la cellule), un seul avant la grille : il reste où finit le contenu
précédent, quoi que devienne la chaîne, donc la mise en page converge. `place` et non un bloc de
hauteur nulle : premier bloc d'une colonne, celui-ci empêchait Typst d'y supprimer l'espace
au-dessus du titre. Les autres collages (titre d'exercice, cadre de réponse, `keepWithNext`)
restent collés partout. Tests de mise en page réelle (page et colonne lues par `query` après
compilation) : `generators/__tests__/coupures-colonnes.test.ts`. Cases à cocher : dans le texte, `☐` et `☑` deviennent au PDF une case dessinée de 0,85 em, vide ou cochée (`escapeTypst`, `CASE_VIDE_TYPST`, `CASE_COCHEE_TYPST`, sans crochets) — le caractère seul est trop petit pour un stylo ; l'écran garde le caractère. Le texte d'auteur échappe ses crochets (`escapeTypstBrackets`) : posé dans un
contenu `[…]`, un intervalle écrit en texte (`]2 ; 3[`) le fermait trop tôt et le PDF ne compilait
plus (déjà vrai avant, selon la place du crochet). `escapeTypst` échappe aussi la barre qui ouvre un `//` ou un `/*` :
Typst y lisait un commentaire et la fin de la ligne disparaissait du PDF (L85). Titre de section,
sa consigne et consigne d'exercice d'une fiche passent par `escapeTypstBrackets` (T23), comme la
consigne d'une affectation et le texte des cellules de tableau, donc du titre d'exercice (L140) :
test `src/lib/worksheets/document/__tests__/texte-du-prof-typst.test.ts`, qui compile pour de vrai.
**Dièse en formule** (T38) : en maths Typst, `#` ouvre du code ; `convertLatexToTypstMath` rend
chaque `#` et `\#` de l'auteur en `\#` (`protectAuthorHashes`, antislashs lus par paires : le `#`
de `\\#` aussi), sauf la couleur hexadécimale de `\textcolor{#FF5722}{…}`. La couleur d'un
`\textcolor` n'est recopiée que si elle est hexadécimale ou un nom (`red`, `blue.darken`) ;
sinon le contenu reste noir.
**Lignes d'une matrice** (`array`, `matrix`, `pmatrix`… ; V365) : séparées par le marqueur `<<<MATROW>>>`
pendant la conversion, rendu `;` à la fin ; la règle des intervalles français prenait le `;` entre
deux lignes à crochets pour celui de `[a ; b]`, et tout sortait sur une ligne. Une commande qui
devient un nom Typst passe par `replaceLatexCmd`, qui l'espace de ses voisins (V364 : `\times\cdots`
s'imprimait « timesdots.c »).

**Factorielle et apostrophe** : Typst lit `!=` comme « ≠ » ; `convertLatexToTypstMath` écrit donc `! =`
pour `4!=24` (V371), avant de convertir `\neq`, qui reste « ≠ ». Une apostrophe après une espace
(`\vec{u}\,'`) reçoit une base vide, `thin ""'` : sans elle, Typst l'imprime en grand sur la ligne (V370).

**Ligne de code trop large** (V382, décision de David du 2026-12-25) : Typst la repliait au bord
gauche du bloc, et la suite se lisait comme une nouvelle instruction. `codeBlockTypst`
(`generators/code-typst.ts`, blocs de code et départ d'un ` ```python-a-ecrire `) passe le bloc
à la fonction Typst `ubu-code` (en-tête de lisibilité), qui mesure la colonne et coupe elle-même : à
la dernière espace possible, sinon au bord ; la suite est en retrait de 2 espaces sous sa ligne, après
une flèche grise « ↪ ». Le bloc reste celui de Typst, seules ses lignes trop larges sont réécrites,
chacune dans une boîte (`show raw.line`) : un `layout` autour du bloc entier laissait le titre ou
« 1) On écrit : » seul en bas de page. Les couleurs de Typst sont gardées
(`ubu-tranche`). Une ligne démesurée (plus de 30 morceaux ou de 4 000 octets) garde le repli de
Typst : une boîte ne se coupe pas entre deux pages. Les carnets Python (`notebook-generator.ts`) passent aussi par `ubu-code`, pour leurs cellules de
code et leurs tests, pas pour les sorties. Tests : `generators/__tests__/code-replie-typst.test.ts` (PDF réel, vraie police du code).

**Titre d'exercice jamais seul en bas de page** (chantier coupures-pdf, PR 2, 2026-11-09). Le titre
(`sticky`) ne suit le début de l'énoncé parti sur la page suivante que si le **premier morceau** du
bloc de l'énoncé est vide (Typst 0.13, mesuré au compilateur de prod). Deux choses y laissaient une
trace : un `block` qui enveloppe le contenu, et un `context` (un dessin `cetz` en est un) devant un
bloc qui part en entier. D'où `ubu-item` / `ubu-item-bloc` : `context` puis `pad` (sans trace),
précédés d'un bloc vide collé qui emmène la trace du `context` ; l'espacement de l'item (1,5em, le
plus grand l'emporte sur celui du voisin) porté par deux blocs vides de hauteur nulle, `v(0pt, weak:
true)` annulant l'espacement du gabarit entre eux et le contenu ; `ubu-item-bloc` pose son numéro par
`place` (la grille laissait une trace). Question qui commence par sa sous-question (« 3) a) … ») :
« 3) » s'écrit dans la première ligne de « a) » (`avant:` d'`ubu-item`, à toute profondeur), sinon
une fraction en tête de a) le laissait plus haut (V387, `numero-sous-question-typst.test.ts`) ; si
a) commence lui-même par un bloc, les deux numéros restent posés en haut. La tête collée (`tete:`) reste dans le même `pad` que le
corps : un dessin en tête d'un `pad` à part ne la laissait pas le suivre. En tête d'un document qui
suit un titre d'exercice (`chainedStart`) : bloc vide collé (`CHAINED_START_TYPST`) pour un énoncé
qui commence par un dessin. Espacements identiques au point près (test contre l'ancienne
définition). Effet de bord accepté par David : le texte des questions est désormais justifié comme
le reste de la fiche (l'ancienne définition le laissait souvent en drapeau). Tests :
`coupures-colonnes.test.ts`, le dessin `cetz` y est imité par un `layout` centré (hors réseau).

_Vérifié le 2026-12-25._

### Marques en ligne propres à ubumark

| Écriture                                 | Nœud / effet                                   | Test                                                                              |
| ---------------------------------------- | ---------------------------------------------- | --------------------------------------------------------------------------------- |
| `Texte {{blank:1}} suite`                | `BlankNode` (case texte, `BlankInput.svelte`)  | `src/lib/ubumark/__tests__/parser/markdown-parser.test.ts`                        |
| `$3+5=\placeholder[0]{}$`                | case dans une formule (`MathPrompt.svelte`)    | `src/lib/components/questions/__tests__/QuestionCard-champ-stable.svelte.test.ts` |
| `$<<expr:expression1>>10^2$`             | relie la formule à une expression du modèle    | `src/lib/ubumark/__tests__/parser/blank-and-expression.test.ts`                   |
| `{{hint:myHintId}}`                      | `HintReferenceNode`                            | `src/lib/ubumark/__tests__/parser/hint-parser.test.ts`                            |
| `[[chapter:<uuid>\|Chapitre Fractions]]` | `InternalLinkNode`                             | `src/lib/ubumark/__tests__/parser/internal-link-parser.test.ts`                   |
| `[[point:<uuid>\|Nombre dérivé]]`        | `CurriculumPointNode` (pastille, ne rend rien) | `src/lib/components/rich-text/__tests__/curriculum-point-roundtrip.test.ts`       |
| `Le [nombre]{.def} est pair.`            | mot cliquable forcé (lexique)                  | `src/lib/ubumark/__tests__/parser/lexicon-marks.test.ts`                          |
| `[x]{.rappel}`                           | détail en ligne typé                           | `src/lib/ubumark/__tests__/parser/detail-callouts.test.ts`                        |
| `**nombre [pair]{.def} positif**`        | marquage dans une mise en forme (tout en gras) | `src/lib/ubumark/__tests__/parser/lexicon-marks.test.ts`                          |
| `C'est [le cône]{.orange}.`              | texte coloré (ADR 0042)                        | `src/lib/ubumark/__tests__/parser/texte-colore.test.ts`                           |
| `[la règle]{.rappel .vert}`              | plusieurs classes : détail coloré              | `src/lib/ubumark/__tests__/parser/texte-colore.test.ts`                           |

Le marqueur `<<expr:…>>` est posé par le générateur de questions, pas par l'auteur.

**Code en ligne** (V367, V368) : un `_` ou un `*` à l'intérieur du code n'arrête pas le gras ou
l'italique qui l'entoure (``**réponse `nb_termes`**``), dans un paragraphe comme dans une cellule
de tableau. Cellule à l'écran : `tableCellMarkedInline` ignore le code quand il cherche une marque
douteuse (`x_1`, `3 * 4 * 5`, affichés tels quels). Cellule et titre d'exercice au PDF :
`processTableCellContent` met les codes de côté avant de lire formules, gras et marquages. Un accent
grave jamais refermé s'affiche tel quel. Tests : `src/lib/ubumark/__tests__/parser/code-dans-gras.test.ts`,
`src/lib/ubumark/generators/__tests__/code-tableau-typst.test.ts`,
`src/lib/components/markdown/__tests__/gras-cellule-tableau.svelte.test.ts`.

**Pastille de point du programme** `[[point:<uuid>|<repère>]]` (cahier de texte, chantier
`cahier-de-texte`, PR 3) : même grammaire qu'une référence, mais ce n'est pas une ressource (hors
de `RESOURCE_KINDS`). **Lue seulement avec l'option `curriculumPoints`** du parser (le cahier :
`JournalContent`, l'éditeur qui reçoit un catalogue de points) : le parser en fait alors un
`CurriculumPointNode`, que le rendu ne montre **jamais**. Sans l'option (chat, partout ailleurs),
elle reste le texte tapé, visible : sinon un élève pourrait cacher du texte au prof qui modère.
Invisible n'est pas secret : le **serveur retire les pastilles** de ce qu'il envoie à l'élève et
au lien public (`contentForReader`, `homeworkForReader`) ; une séance ou un travail faits seulement
de pastilles sont vides pour eux. Un élève qui lirait la table par l'API, sous la RLS, verrait
encore le markdown brut : une pastille n'est pas faite pour un secret. `referencesToLabels` la
retire des aperçus. Dans l'éditeur, nœud atomique `curriculumPoint`
([editeur-riche.md](editeur-riche.md)). L'identifiant fait foi, le repère n'est qu'une aide à la
lecture du markdown brut (sans `[ ] | $ * _ ~` ni accent grave : `pointMarkupLabel`). Avec une
sélection (`#3`), ce n'est pas une pastille (retirée quand même pour l'élève et des aperçus).

**Références dans un tableau** : le `|` d'une référence `[[type:id|libellé]]` (ressource ou
pastille) ne sépare pas deux cellules (`splitCells`, `table-parser.ts`).

**Marquages `[texte]{.classe …}`** ([ADR 0042](../adr/0042-texte-colore-dans-la-prose.md)). Un seul
motif (`SPAN_MARK_REGEX`, `src/lib/ubumark/utils/detail-kinds.ts`) lu en deux passes (marquage
extérieur, puis celui qu'il contient : `[le [grand]{.rouge} cône]{.bleu}`) ; chaque classe est lue
par `parseSpanClasses` : type de détail (ADR 0017), `def` / `nodef` / `def=cible` (dictionnaire, la
cible en dernier), ou l'un des **12 noms de la palette des figures** (`TextNode.color`, synonymes
anglais ramenés au français ; la formule du passage hérite `MathInlineNode.color`). Le marquage le
plus proche l'emporte. Une classe inconnue (`{.turquoise}`, `{.rapel}`, `{.#ff0000}`) : texte normal
sans crochets, et `TextNode.unknownClasses` sur le premier nœud du passage → message au prof
(`TextNode.svelte`, contexte `showAuthoringErrors`), rien pour l'élève. Écran :
`var(--color-fig-<nom>)` (`inline-color.ts`, `InlineColor.svelte` autour d'une formule) ; rendu
restreint (chat des élèves) : aucune couleur. Une cellule de tableau à marquage passe par
`tableCellMarkedInline`. PDF (`typst-generator.ts`, `wrapInlineColor`) : `#text(fill: …)[…]` dans
la variante claire du nom (`namedColorTypst`, celle des figures ; noir et blanc purs), au plus près du
texte (il l'emporte sur le gris d'un calcul, dans le surlignage d'un rappel) ; une cellule de tableau
lit ses marquages hors formules (`processTableCellContent`, un passage rendu à son tour) ; une classe
inconnue y donne du texte normal. Rendu réel vérifié : `texte-colore-typst.test.ts` (couleurs de
remplissage du PDF compilé). L'éditeur riche le relit et l'écrit (`text-color.ts`, écart V322) : il
retient la valeur écran du nom, jamais une teinte. Limite connue : un `\textcolor` hors formule n'a pas de filet
(LaTeX brut pour l'élève), `pnpm question:specs` le refuse.

_Vérifié le 2026-12-08._

### Marques de bloc propres à ubumark

| Écriture                                  | Effet                                                 | Test                                                                            |
| ----------------------------------------- | ----------------------------------------------------- | ------------------------------------------------------------------------------- |
| `> [!rappel] $(a+b)^2 = a^2 + 2ab + b^2$` | encadré typé (`callout`: rappel, méthode, attention)  | `src/lib/ubumark/__tests__/parser/detail-callouts.test.ts`                      |
| `> [!cours]` puis le contenu              | encadré d'activité (`activity`), **cahier seulement** | `src/lib/ubumark/__tests__/parser/activity-callouts.test.ts`                    |
| `:colonnes 2` puis une liste              | liste sur 2 à 4 colonnes                              | `src/lib/ubumark/__tests__/parser/list-columns.test.ts`                         |
| `![alt](url){…}`, `!video[…](url)`        | image dimensionnée / vidéo                            | `src/lib/ubumark/__tests__/parser/image-parser.test.ts`, `video-parser.test.ts` |

**Encadrés d'activité du cahier** (chantier cahier-de-texte, décisions de David du 2026-12-08) :
`> [!cours]`, `> [!exercices]`, `> [!évaluation]`, `> [!automatismes]`, `> [!correction]`
(accent et majuscule libres). Lus **seulement** avec l'option `activityCallouts` de
`parseMarkdown` (`ParseOptions`), que donnent `JournalContent` et l'éditeur de la séance ;
ailleurs (Mon cours, questions), la citation reste ordinaire et le marqueur reste du texte. Le
nœud porte `activity` (`ActivityKind`, `utils/activity-kinds.ts`) ; `Blockquote.svelte` l'affiche
avec son étiquette (une couleur d'accent, pas d'icône : `ACTIVITY_CALLOUT_CLASSES` de
`detail-styles.ts`). Pas de rendu PDF propre (le cahier n'a pas de PDF) : citation ordinaire.

**Éditeur riche** : la citation TipTap porte deux attributs, `callout` et `activity`
(`src/lib/extensions/activity-callout-extension.ts`, attributs ajoutés à la citation de
StarterKit). `markdown-import.ts` les pose, `markdown-export.ts` réécrit le marqueur seul sur sa
ligne, sous sa forme canonique (`CALLOUT_KIND_WORDS`, `ACTIVITY_KIND_WORDS` : `[!méthode]`,
`[!évaluation]`) ; un encadré d'**activité** vide n'est pas exporté. Avant, l'éditeur perdait le
marqueur `[!méthode]` à l'aller-retour. Test : `rich-text/__tests__/callouts-roundtrip.test.ts`.

_Vérifié le 2026-12-08._

### Blocs spéciaux

Un bloc spécial est une fence dont le langage est un mot réservé. Ouverture **exacte** (` ```line `
oui, ` ```linear ` non : bloc de code ordinaire). Ils sont reconnus au premier niveau **et**
dans un item de liste : en retrait sous l'item, ou ouverts sur la ligne même de l'item
(`- ```cubes`, corps en retrait). Cette seconde forme vaut pour tout bloc de code : `parseList`
y joint l'ouverture à son corps (sans quoi le bloc serait lu vide, « bloc non fermé »). Test : `__tests__/blocs-speciaux-listes.test.ts`. Dans un item, chaque langage a sa
branche dans `parseContentWithCodeBlocks` (`markdown-parser.ts`) : un langage oublié y est lu
comme du code brut, à l'écran et dans le PDF (un bloc illisible y garde sa source en bloc de
code, Q64).

- `variation` — Nœud (`type`) : `variation-table` · Parseur (`src/lib/ubumark/parser/`) : `variation-table-parser.ts` · Rendu écran : `VariationTable.svelte` · Générateur PDF : `variation-table-typst.ts`
- `probtree` — Nœud (`type`) : `probability-tree` · Parseur (`src/lib/ubumark/parser/`) : `probability-tree-parser.ts` · Rendu écran : `ProbabilityTree.svelte` · Générateur PDF : `probability-tree-typst.ts`
- `trig` — Nœud (`type`) : `trig-circle` · Parseur (`src/lib/ubumark/parser/`) : `trig-circle-parser.ts` · Rendu écran : `TrigCircle.svelte` · Générateur PDF : `trig-circle-typst.ts`
- `line` — Nœud (`type`) : `number-line` · Parseur (`src/lib/ubumark/parser/`) : `number-line-parser.ts` · Rendu écran : `NumberLine.svelte` · Générateur PDF : `number-line-typst.ts`
- `courbe` — Nœud (`type`) : `courbe` · Parseur (`src/lib/ubumark/parser/`) : `courbe-parser.ts` · Rendu écran : `Courbe.svelte` · Générateur PDF : `courbe-typst.ts`
- `figure`, `figure-a-completer`, `figure-de-travail` — Nœud (`type`) : `figure` · Parseur (`src/lib/ubumark/parser/`) : `figure-parser.ts` · Rendu écran : `FigureBlock.svelte` · Générateur PDF : `figure-typst.ts` (via registre)
- `barres`, `circulaire`, `histogramme`, `frequences-cumulees`, `tableau-croise`, `loi`, `simulation`, `effectifs`, `nuage`, `boite-a-moustaches` — Nœud (`type`) : `stat-chart` (champ `kind`) · Parseur (`src/lib/ubumark/parser/`) : `stat-chart-parser.ts` · Rendu écran : `StatChart.svelte` (`BoxPlotChart.svelte` pour la boîte à moustaches, `BoxPlotPlacer.svelte` à construire) · Générateur PDF : `stat-chart-typst.ts`
- `qr` — Nœud (`type`) : `qr` · Parseur (`src/lib/ubumark/parser/`) : `qr-parser.ts` · Rendu écran : `QrBlock.svelte` · Générateur PDF : `qr-typst.ts`
- `scratch` — Nœud (`type`) : `scratch` · Parseur (`src/lib/ubumark/parser/`) : `scratch-parser.ts` · Rendu écran : `ScratchBlock.svelte` (dessin : `utils/scratch-render.ts`) · Générateur PDF : `scratch-typst.ts` (texte)
- `horloge` — Nœud (`type`) : `horloge` · Parseur (`src/lib/ubumark/parser/`) : `horloge-parser.ts` · Rendu écran : `Horloge.svelte` · Générateur PDF : `horloge-typst.ts`
- `tortue` — Nœud (`type`) : `tortue` · Parseur (`src/lib/ubumark/parser/`) : `tortue-parser.ts` · Rendu écran : `TortueProgramme.svelte` (éditeur `blockly/TortueEditeur.svelte`, chargé à la demande ; corrigé `TortueCorrige.svelte`) · Générateur PDF : `tortue-typst.ts`
- `calcul` — Nœud (`type`) : `calcul` · Parseur (`src/lib/ubumark/parser/`) : `calcul-parser.ts` · Rendu écran : `CalculProgramme.svelte` (éditeur `blockly/CalculEditeur.svelte`, chargé à la demande ; corrigé `CalculCorrige.svelte`) · Générateur PDF : `calcul-typst.ts`
- `robot` — Nœud (`type`) : `robot` · Parseur (`src/lib/ubumark/parser/`) : `robot-parser.ts` · Rendu écran : `RobotCode.svelte` (dessin `RobotQuadrillage.svelte` ; corrigé `RobotCorrige.svelte`) · Générateur PDF : `robot-typst.ts`
- `labyrinthe` — Nœud (`type`) : `labyrinthe` · Parseur (`src/lib/ubumark/parser/`) : `labyrinthe-parser.ts` · Rendu écran : `Labyrinthe.svelte` (grille `LabyrintheGrille.svelte` ; corrigé `LabyrintheCorrige.svelte`) · Générateur PDF : `labyrinthe-typst.ts`
- `rayer` — Nœud (`type`) : `rayer` · Parseur (`src/lib/ubumark/parser/`) : `rayer-parser.ts` · Rendu écran : `Rayer.svelte` (grille `RayerGrille.svelte` ; corrigé `RayerCorrige.svelte`) · Générateur PDF : `rayer-typst.ts`
- `traverser` — Nœud (`type`) : `traverser` · Parseur (`src/lib/ubumark/parser/`) : `traverser-parser.ts` · Rendu écran : `Traverser.svelte` (grille `TraverserGrille.svelte` ; corrigé `TraverserCorrige.svelte`) · Générateur PDF : `traverser-typst.ts`
- `yohaku` — Nœud (`type`) : `yohaku` · Parseur (`src/lib/ubumark/parser/`) : `yohaku-parser.ts` · Rendu écran : `Yohaku.svelte` (grille `YohakuGrille.svelte` ; corrigé `YohakuCorrige.svelte`) · Générateur PDF : `yohaku-typst.ts`
- `tableur` — Nœud (`type`) : `tableur` · Parseur (`src/lib/ubumark/parser/`) : `tableur-parser.ts` · Rendu écran : `Tableur.svelte` (feuille `TableurGrille.svelte` ; corrigé `TableurCorrige.svelte`) · Générateur PDF : `tableur-typst.ts`
- `echiquier` — Nœud (`type`) : `echiquier` · Parseur (`src/lib/ubumark/parser/`) : `echiquier-parser.ts` · Rendu écran : `Echiquier.svelte` (tableau `EchiquierTableau.svelte` ; corrigé `EchiquierCorrige.svelte`) · Générateur PDF : `echiquier-typst.ts`
- `motif` — Nœud (`type`) : `motif` · Parseur (`src/lib/ubumark/parser/`) : `motif-parser.ts` · Rendu écran : `Motif.svelte` (dessin `MotifDessin.svelte` ; corrigé : le même, `BuildAnswer`) · Générateur PDF : `motif-typst.ts`
- `python-a-ecrire` — Nœud (`type`) : `python-a-ecrire` · Parseur (`src/lib/ubumark/parser/`) : `python-a-ecrire-parser.ts` · Rendu écran : `PythonAEcrire.svelte` (case `PythonCaseInput.svelte` ; corrigé `PythonCorrige.svelte`) · Générateur PDF : `python-a-ecrire-typst.ts`
- `engrenages` — Nœud (`type`) : `engrenages` · Parseur (`src/lib/ubumark/parser/`) : `engrenages-parser.ts` · Rendu écran : `Engrenages.svelte` (dessin `utils/engrenages-moteur.ts`) · Générateur PDF : `engrenages-typst.ts`
- `tri` — Nœud (`type`) : `tri` · Parseur (`src/lib/ubumark/parser/`) : `tri-parser.ts` · Rendu écran : `Tri.svelte` (barres et boutons `TriBarres.svelte`, déroulé `utils/tri-moteur.ts`) · Générateur PDF : `tri-typst.ts`
- `operation` — Nœud (`type`) : `operation` · Parseur (`src/lib/ubumark/parser/`) : `operation-parser.ts` · Rendu écran : `Operation.svelte` · Générateur PDF : `operation-typst.ts`
- `collection` — Nœud (`type`) : `collection` · Parseur (`src/lib/ubumark/parser/`) : `collection-parser.ts` · Rendu écran : `Collection.svelte` · Générateur PDF : `collection-typst.ts`
- `monnaie` — Nœud (`type`) : `monnaie` · Parseur (`src/lib/ubumark/parser/`) : `monnaie-parser.ts` · Rendu écran : `Monnaie.svelte` · Générateur PDF : `monnaie-typst.ts`
- `partage` — Nœud (`type`) : `partage` · Parseur (`src/lib/ubumark/parser/`) : `partage-parser.ts` · Rendu écran : `Partage.svelte` · Générateur PDF : `partage-typst.ts`
- `schema-barres` — Nœud (`type`) : `schema-barres` · Parseur (`src/lib/ubumark/parser/`) : `schema-barres-parser.ts` · Rendu écran : `SchemaBarres.svelte` · Générateur PDF : `schema-barres-typst.ts`
- `cubes`, `solide`, `patron` (nœud `espace`, un genre par clôture) — Nœud (`type`) : `espace` · Parseur (`src/lib/ubumark/parser/`) : `espace-parser.ts` (+ `solide-parser.ts`, `patron-parser.ts`) · Rendu écran : `Espace.svelte` + `Cubes.svelte` / `CubesGeste.svelte` / `Solide.svelte` / `SolideGeste.svelte` / `Patron.svelte` / `PatronGeste.svelte` · Générateur PDF : `espace-typst.ts`
- `choix` (clôture ```` si un choix contient un bloc) — Nœud (`type`) : `choice` · Parseur (`src/lib/ubumark/parser/`) : `choix-parser.ts` · Rendu écran : `ChoiceBlock.svelte` · Générateur PDF : `typst-generator.ts` (une case à cocher par choix, `CASE_VIDE_TYPST` ; « A) … » avant le 2026-12-17)
- `ranger` — Nœud (`type`) : `ranger` · Parseur (`src/lib/ubumark/parser/`) : `ranger-parser.ts` · Rendu écran : `RangerPlacer.svelte` · Générateur PDF : `typst-generator.ts` (`generateRangerTypst`)
- `associer` — Nœud (`type`) : `associer` · Parseur (`src/lib/ubumark/parser/`) : `associer-parser.ts` · Rendu écran : `AssocierPlacer.svelte` · Générateur PDF : `typst-generator.ts` (`generateAssocierTypst`)
- `trous` — Nœud (`type`) : `trous` · Parseur (`src/lib/ubumark/parser/`) : `trous-parser.ts` · Rendu écran : `TrousEtiquettes.svelte` · Générateur PDF : `typst-generator.ts` (`generateTrousTypst`)

Bloc ```choix (case « choix » d'une question, [questions.md](questions.md)) : réglages en tête
(`plusieurs:`, `melanger:`, `case:` posée par le générateur), un choix par ligne `- …`, suite en
retrait de 2 espaces ; les choix restent du markdown (formules non extraites, `blockLineRanges`),
rendus un à un. Hors question : liste A, B, C non cliquable (`ChoiceList.svelte`). Corrigé : les
statuts du QCM, posés par `ChoiceCasesScope` (bons choix et choix cochés à tort seulement) ; résultat attendu (`onlyCorrect`) : les bons choix seuls,
chacun avec la lettre de sa position affichée ([questions.md](questions.md), § 6 bis). Le nœud garde
son texte (`source`) : l'éditeur riche le rend en bloc de code `choix`, et l'export pose une clôture
plus longue que toute clôture intérieure (```` si un choix contient un bloc). Réécriture d'un bloc
de modèle : `serializeTemplateChoiceBlock` ; `rewritable: false` quand une ligne ou un réglage est
illisible (la réécriture le perdrait).

Bloc ``ranger (étiquettes à ranger, [questions.md](questions.md)) — `__tests__/ranger/ranger-parser.test.ts`,
`RangerPlacer.svelte.test.ts` : `signe: <` (défaut), `>` ou `aucun` (étapes d'une démonstration), `case:` posée par le générateur, une
étiquette par ligne `- …` (ubumark sur une ligne, formules non extraites, `blockLineRanges`) ; 2 à 8
(3 au moins dans une question, `build-answer.ts`), deux à deux différentes ; erreurs en phrases (`errors: string[]`). Clôture `` obligatoire (sinon
jusqu'à la fin du texte, comme ```choix). Ordre vu par l'élève : `displayedLabels` — dans une question
le bloc est déjà mélangé ; hors question (cours, aide, PDF d'un cours) mélange fixe (graine tirée du
texte des étiquettes : un motif par bloc), même rendu au serveur, au navigateur et sur papier. Écran `RangerPlacer.svelte` : les
étiquettes en haut (une posée garde sa place, vide), les places en dessous séparées du signe ; glisser
(`touch-action: none` sur les étiquettes) ou toucher l'étiquette puis la place ; place prise :
échange, venue d'en haut l'autre remonte ; toucher une étiquette posée la renvoie en haut ; clavier
Tab, Entrée, flèches, Échap ; noms « Étiquette 2 sur 3 », « Place 1 sur 3, vide », jamais l'ordre
juste. Corrigé : places fausses marquées, rangement juste dessous (`expected`). PDF : étiquettes
encadrées puis places en pointillés (grilles centrées en hauteur, signe en mode math). Éditeur riche :
bloc de code `ranger`. **`signe: aucun`** : étiquettes et places en colonne sur toute la largeur,
places numérotées « 1. », « 2. »…, aucun signe (une étape longue passe à la ligne ; une formule
aussi, après un `=` ou un `+` de premier niveau : `RangerPlacer` pose `provideBreakableMath`
(`content-breakable-math.ts`), `MathInline` y pose la formule en morceaux (`splitLatexAtBreaks`,
`utils/latex-break-points.ts`), jamais dans une accolade, un `\left … \right`, un environnement,
`\{ … \}` ni l'argument optionnel d'une commande, ni après un signe ; l'opérateur finit le morceau,
suivi de `\;` / `\:`, l'espace que MathLive retire en fin de morceau ; le conteneur porte la lecture
de la formule entière (calculée après le montage, MathLive ne sait pas la lire au rendu serveur :
`math-inline-serveur.test.ts`), les morceaux sont `aria-hidden` — E52) ; flèches ↑ ↓ dans
la colonne, ← → d'une colonne à l'autre ; consigne lue « Étapes à remettre dans l'ordre » ; PDF :
étiquettes l'une sous l'autre, puis places numérotées pleine largeur. Juge inchangé (l'étiquette posée,
place par place) : n'écrire que des étapes qui ne peuvent pas permuter.

Bloc ``associer (associer deux colonnes, [questions.md](questions.md)) —
`__tests__/associer/associer-parser.test.ts`, `AssocierRelier.svelte.test.ts`,
`AssocierEtiquettes.svelte.test.ts`, `associer-typst-compilation.test.ts`, `associer-courbe.test.ts`, `associer-blocs.test.ts`, `AssocierBlocs.svelte.test.ts`,
`AssocierCourbe.svelte.test.ts` : réglage `geste: relier`
(défaut, rien d'écrit) ou `geste: étiquettes` en tête (`gesture`, gardé dans l'énoncé de l'instance) ; une ligne `- élément -> étiquette` par élément (2 à 8, deux à
deux différents), `- -> étiquette` pour un intrus ; étiquettes différentes de 3 à 10, une étiquette
écrite plusieurs fois n'en fait qu'une (`labels`, `answers` = rang de la bonne étiquette de chaque
élément). Sans aucun lien (`- élément ->` partout), le bloc se lit sans réponse : énoncé d'une instance
ou geste libre ; des liens écrits et d'autres oubliés → erreur. `case:` posée par le générateur. Ordre
des étiquettes vu par l'élève : `displayedAssocierLabels` (`utils/associer.ts`) — dans une question, tel
quel ; hors question, mélange fixe tiré du texte (`textSeed` de `utils/ranger.ts`). Écran
`AssocierPlacer.svelte`, aiguilleur selon le geste ; mêmes props et mêmes réponses (position affichée de
l'étiquette de chaque élément). **Relier** (`AssocierRelier.svelte`) : éléments à gauche, un point au
bout, étiquettes à droite, un point devant, deux colonnes même au téléphone (texte à la ligne, point
centré sur sa case) ; traits dans un SVG posé par-dessus, entre les centres des points mesurés
(`ResizeObserver`) ; glisser d'un point à l'autre (le trait suit le doigt) ou toucher une case puis une
case de l'autre colonne, dans les deux sens ; un trait par élément (le nouveau remplace l'ancien),
plusieurs vers une étiquette ; toucher un trait, ou un élément relié sans rien de pris, l'efface ;
clavier ↑ ↓ dans une colonne, ← → vers l'autre, Entrée, Échap ; noms « Élément 1 sur 3, pas relié »,
« Étiquette 2 sur 3 ». Corrigé : trait juste vert, faux rouge, bon trait en pointillés verts sous un
élément faux (`expected`). **Étiquettes** (`AssocierEtiquettes.svelte`) : les étiquettes en haut,
**toujours disponibles** (une étiquette sert à plusieurs éléments), puis une rangée « élément | place »
par élément, deux colonnes égales même au téléphone ; glisser ou toucher l'étiquette puis la place ;
glisser une place vers une autre l'y déplace (échange si elle est prise), vers les étiquettes la vide ;
toucher une place remplie la vide ; clavier ← → dans les étiquettes, ↑ ↓ d'une place à l'autre et vers
les étiquettes, Entrée, Échap ; noms « Étiquette 2 sur 3 », « Place de l'élément 1 sur 3, vide ».
Corrigé : place verte ou rouge, « Correction :
» et la bonne étiquette sous une place fausse (`expected`). PDF : deux colonnes à relier (« • » au bout
de chaque élément et devant chaque étiquette) ; chaque rangée est insécable (`grid.cell(breakable: false)`
sur l'élément) : en bas de page, une courbe passe à la page suivante avec son numéro et son point. Éditeur riche : bloc de code `associer`. Comme ranger,
absent de `SPECIAL_BLOCK_KINDS` ; dans un item de liste (énoncé d'une série d'automatismes), lu par
`parseContentWithCodeBlocks` (deux colonnes, jamais du code). **Bloc d'affichage dans un élément**
(les blocs qui montrent une image :
`ASSOCIER_ITEM_BLOCKS` de `utils/associer.ts` — figure, courbe, variation, line, diagrammes statistiques
sauf `simulation`, solide, cubes, patron, horloge, trig, probtree, partage, collection, monnaie,
schema-barres ; jamais les blocs de programme ou de jeu) : après
`- `, le bloc en retrait de 2 espaces (sur la ligne du tiret ou sous un texte), puis
`-> étiquette` sur la dernière ligne de la suite, en retrait ; clôture ```` du bloc associer (sinon
`ASSOCIER_FENCE_MESSAGE`, posé par `parseAssocierBlock` à l'aperçu et par `assignBlankIndices` au tirage ;
`findAssociersToPlace` cherche les blocs du premier niveau sur les lignes intactes), comme ` ```choix `. L'élément garde son markdown
sur plusieurs lignes (`associerItemHasBlock`) ; refus : bloc hors de la liste, courbe à `placer:` /
`tracer:`, tout bloc qui porterait une case (`associerItemAsksSomething` de `associer-item-gesture.ts`,
avec les chercheurs du générateur : droite à `placer:`, horloge à régler, barres à construire, tableau à
compléter… → `ASSOCIER_ITEM_GESTURE_MESSAGE` ; le générateur n'ouvre aucune case pour un bloc dans un
associer, `inAssocierOf` : le message est celui du bloc associer), bloc
dans une étiquette ou un intrus, suite en retrait sans bloc (texte sur plusieurs lignes, réglage en
retrait), lien absent ou pas en dernière ligne, plus de 6 éléments
(`ASSOCIER_MAX_BLOCK_ITEMS`). Les sortes se mêlent dans un même associer. Les erreurs propres d'un bloc
(fenêtre manquante…) s'affichent sur le bloc, pas dans le bloc associer. Instance : `serializeAssocierBlock` écrit la suite en retrait et un
`->` vide en dernière ligne. Écran : `AssocierContenu.svelte` (bloc en petit, 130 à 180 px — 130 px au moins à 393 px de large, colonne
des blocs 1,6 pour 1 dans `AssocierRelier.svelte`, écart E70 — ; 300 px pour un bloc large,
`ASSOCIER_WIDE_ITEM_BLOCKS` : variation, line, probtree, schema-barres, `effectifs`, `tableau-croise`, `loi` ; sans
`pointer-events` : le geste se fait sur la case ; étiquette trop longue coupée avec un tiret, `hyphens: auto`).
PDF : éléments numérotés « 1. » (tous, dès qu'un élément a un bloc), courbe en taille `petite`, chaque
bloc ramené à 4,5 cm au plus (7 cm pour un bloc large) par `fitAssocierBlockTypst` (mesure à la
compilation, réduction sans jamais agrandir ; un bloc qui prend la largeur donnée, mesuré nul, reçoit
une boîte de cette largeur).

Bloc ``trous (texte à trous à étiquettes, [questions.md](questions.md), chantier
[`trous-etiquettes`](../archive/wip/trous-etiquettes-progress.md)) — `__tests__/trous/trous-parser.test.ts`,
`trous-typst-compilation.test.ts`, `TrousEtiquettes.svelte.test.ts` : le texte, une ligne non vide par
ligne affichée (lignes vides ignorées), en markdown en ligne (gras, formules, variables) ; chaque trou est
sa bonne étiquette entre crochets, **hors formule** (`[arithmétique]`, `[$r$]` ; `$[0 ; 1]$` n'est pas
un trou), coupé par `splitHoles` (`lines` : morceaux `text` / `hole`). Dernière ligne `intrus: a ; b`
(séparateur `;` hors formule). Étiquettes différentes de 3 à 12 (`labels` : ordre de première
apparition, intrus en dernier ; `answers` = rang de la bonne étiquette de chaque trou), 1 à 10 trous.
Refus (messages au prof) : aucun trou, trou vide `[]`, `[` sans `]` (un intervalle s'écrit en
formule), `[_]` ou `?` en formule (une autre case), un bloc ` ``` ` dans le texte, `;` hors formule
dans une étiquette (le message propose l'intervalle en formule, `$[0 ; 1]$`), `intrus:` ailleurs qu'en dernière ligne, un intrus déjà étiquette d'un trou, un lien `[texte](adresse)`, un trou dans du gras ou de l'italique. `case:` posée par le générateur. **Forme
d'instance** : trous vides `[]` et réserve dans l'ordre affiché en dernière ligne `étiquettes: …`
(`serializeTrousBlock`) ; écrite par le prof, elle se lit sans réponse (geste libre ; refusée dans une
question). Ordre de la réserve : `displayedTrousLabels` (`utils/trous.ts`, celui d'associer : tel quel
dans une question, mélange fixe tiré du texte ailleurs). Écran `TrousEtiquettes.svelte` : la réserve en
haut (étiquettes **toujours disponibles**), puis le texte, chaque trou une place **dans la ligne**, de la
largeur de la plus longue étiquette (gabarit invisible : toutes les étiquettes empilées dans la place),
qui revient à la ligne avec le texte ; la ponctuation qui suit un trou lui reste collée (`trousPieces`) ;
geste, clavier et corrigé ceux d'`AssocierEtiquettes` (glisser ou toucher puis poser, échange,
retrait ; ← → dans la réserve, ↓ vers le premier trou, ← → ↑ ↓ d'un trou à l'autre, ↑ du premier trou
vers la réserve ; noms « Étiquette 2 sur 5 », « Trou 1 sur 4, vide » ; place verte ou rouge,
« Correction : » et la bonne étiquette sous une place fausse). Un trou au milieu d'un gras ou d'un
italique (`**a [x] b**`, `*a [x] b*`, repéré par `openEmphasis`) est refusé : chaque morceau étant
rendu à part, les `*` s'afficheraient tels quels (l'italique `_…_` n'est pas repéré). PDF : réserve encadrée, texte non justifié, trous
en pointillés numérotés (numéro en petit devant), jamais la réponse. Éditeur riche : bloc de code
`trous`. Dans un item de liste (série d'automatismes), lu par `parseContentWithCodeBlocks`.

La liste des genres statistiques est `STAT_CHART_KINDS` (`src/lib/ubumark/types/stat-chart.ts`).

_Vérifié le 2026-12-08._

**Tableau de variations / de signes** — `src/lib/ubumark/__tests__/parser/variation-table-integration.test.ts` :

````text
```variation
variable: x
domain: -inf, 0, +inf

sign: f(x)
  -inf,0: +
  0: z
  0,+inf: -
```
````

Une ligne `variation: f(x)` suivie de `-1: 3, top` / `0: 0, bottom` ajoute les flèches
(`src/lib/ubumark/__tests__/parser/variation-table-parser.test.ts`). Un tableau de signes **est**
un ` ```variation ` sans ligne `variation:`. Une borne ±∞ sans entrée est complétée au rendu
par `withImplicitEndpoints`. Les virgules séparent les valeurs : écrire `11/2`, pas `5,5`.
**Domaine à crochets** (`parseDomainContent`) : un crochet par point (`]0, [2, [+inf[`, `]a[, +inf`) ou
réunion d'intervalles (`]-inf, 0[, ]0, +inf[`) ; coupure à chaque virgule hors parenthèses et accolades,
un point commun à deux intervalles n'est gardé qu'une fois, ouvert (`open`) s'il est exclu des deux
(`[-1, 0[, [0, 1]` : 0 fermé). `open` ne se voit pas au PDF (vartable 0.2.1 n'a pas de `]a[`).
**Marque sur une borne du domaine** (`-3: z` quand le domaine commence en −3) : l'écran affiche le « 0 » ;
au PDF, `generateVariationTableTypst` n'envoie à vartable 0.2.1 que `||` en borne (un « 0 » final y
faisait planter la compilation, un « 0 » initial était ignoré) : la borne reste sans marque, en attendant
la montée de vartable (`docs/wip/outils-manquants.md`).

**Cellules cachées** (tableau de signes à compléter, chantier `tableau-signes`,
`src/lib/ubumark/__tests__/parser/variation-table-hidden.test.ts`) : l'auteur écrit le tableau juste et
préfixe d'un `?` chaque cellule à faire compléter — valeur de x (`domain: -inf, ?-3, 2, +inf`, jamais ±∞),
signe d'un intervalle (`-inf,-3: ?-`), marque d'un point (`-3: ?z`, `?||`, `?rien` pour « ni 0 ni double
barre » ; `?0` = `?z`), et dans une ligne `variation:` (chantier `variations-a-completer`,
`variation-table-hidden-variation.test.ts`) valeur d'un point (`-2: ?4, top`, case `valeur`), limite (chantier `variation-limite-infinie`,
`questions/__tests__/tableau-limite-infinie.test.ts` : infinie au bord, `+inf: ?+inf, top`, réponse
`+\infty` ; autour d'une double barre seulement (`|h|`, `d` refusés : ni case à l'écran ni au PDF), infinie ou finie, `3: ||, ?-inf, ?+inf`, forme
longue `||, ?-inf, bottom, +inf, top`, un seul côté `||, left, ?-inf, bottom` ; `readHiddenLimits` :
une case `valeur` par limite, `HiddenCell.side` gauche / droite, gauche d'abord) et flèche d'un
intervalle de deux valeurs voisines (`-2,2: ?flèche` ou `?fleche`, case `fleche`, réponse `↗` / `↘` lue sur
les positions écrites, bornes implicites comprises ; à côté d'une double barre, la limite du côté que touche
la flèche, `||, , bottom, , top` compris, outil 59). Le parseur range l'expression sans `?` (`DomainPoint.hidden`), garde la vraie valeur
dans `values` et liste les cellules dans `cases` (`HiddenCell` : `kind` valeur / signe / marque / fleche, `answer`),
numérotées dans l'**ordre de lecture** (domaine, puis chaque ligne, `sign:` ou `variation:`, colonne par
colonne : point, intervalle, point…), quel que soit l'ordre d'écriture. Ligne `case: N` (numéro de la première case, posé par le générateur) ; `source`
garde le texte brut (l'éditeur riche repart de lui : les `?` survivent à l'aller-retour). Énoncé masqué
d'évaluation : `??n` (valeur de x masquée, reprise telle quelle dans les clés, d'intervalles comme d'une
ligne `variation:`), `?` seul (signe, marque ou flèche masqué), `?, position` (valeur d'une ligne
`variation:` masquée) et `||, ?, bottom, +inf, top` (limite masquée, hauteurs écrites), `answer` vide. `findVariationsToFill` (énoncé
entier) liste les tableaux à compléter, délimités comme le parseur : au moins une case, ou refusés à cause
d'un `?` en tête de valeur ; `nested` pour un bloc en retrait ou cité (seul le préfixe de la fence est
retiré : le retrait des cellules compte). Refusés, message « Ligne N : … » et bloc rendu en source : `?` sur
±∞ du domaine, dans une étiquette ou une clé, `?|h|`, `?d`, signe caché sur
un point, marque cachée sur un intervalle, clé hors du domaine ; dans une ligne `variation:`, `?` sur une
marque (`||`, `|h|`, `d`), une limite autour de `|h|` ou `d`, sur une hauteur ou un côté autour d'une double barre (`||, -inf, ?bottom, …`,
`||, ?left, …`), limites illisibles, valeur sans position, flèche sur un point ou sur deux
colonnes, flèche sans flèche à dessiner (valeurs à la même hauteur, centrée, côté vide d'une double barre à une
limite, `|h|`, `d`), cellule écrite deux
fois. Un bloc sans `?` donne l'arbre d'avant (ni `cases`, ni
`source`). `revealVariationBody` (corps du bloc) rend le même tableau révélé : ni `case:`, ni `?` en tête
de valeur (`??n` gardé), lignes `?rien` et `?flèche` retirées — corrigé imprimé d'une série d'automatismes. Typst (`generateVariationTableTypst`, option `hiddenCells`) : `blank` (défaut) dessine une case
vide pour une valeur ou un signe, retire le « 0 » d'une marque (le trait reste, comme pour toute colonne) ;
`filled` dessine la valeur. Ligne `variation:` en `blank` : `variationRowForDisplay` (valeurs qui encadrent une
flèche cachée au milieu, limite d'une double barre du côté d'une flèche cachée aussi, borne implicite voisine non posée, `(center, $$)` en bout de ligne), valeur cachée
en case vide à sa hauteur ; limite cachée autour d'une double barre (`formatAsymptoteWithHiddenLimits`) :
case vide à la place de la limite, l'autre limite écrite ; une flèche cachée : **aucune flèche du tableau** n'est dessinée (`arrow-style:
(stroke: none)`), car vartable 0.2.1 n'en omet pas une seule et tracerait une flèche horizontale entre deux
valeurs centrées (choix de David). Écran (`VariationTable.svelte`, même option `hiddenCells`) : `blank`
(défaut, tout renderer ordinaire) = case vide en pointillés, la réponse ne s'affiche jamais ; `filled`
(éditeur riche, bonne réponse) = la valeur dans la case ; snippet `cell` = saisie de l'élève
(`FillBlanksInput`). Ligne `variation:` à l'écran : hors `filled`, `variationRowForDisplay` ; flèche cachée
= case à la place de la flèche (aucune flèche dessinée), remplie de `↗` / `↘` en `filled` ; limite
cachée = case à la place de la limite, de son côté de la barre (`hiddenAt(ligne, clé, côté)`).
`withSingleCellShown` (énoncé entier) : le seul tableau à compléter n'a qu'une case `valeur` d'une ligne
`variation:` (valeur ou limite) → le même énoncé, ce tableau devenu ordinaire, la case écrite `\ldots` à
sa hauteur (QCM, [questions.md](questions.md)) ; sinon `null`. ⚠️ Sur papier, une marque cachée ne se distingue pas encore d'une colonne « sans
marque » donnée (vartable 0.2.1 ne place rien sur le trait).

**Nombres du tableau** : abscisses, étiquettes de ligne, valeurs et limites passent par
`toLocaleDecimal`, à l'écran comme au PDF (`0.6375` écrit par l'auteur → « 0,6375 » en français,
« 0.6375 » en anglais ; [ecriture-des-nombres.md](ecriture-des-nombres.md)).

**Tableau trop large** (téléphone ; `VariationTable.svelte`,
`nodes/__tests__/VariationTable-telephone.svelte.test.ts`) : le tableau défile dans `.vt-defilement`
(positionné : un descendant absolu y reste) ; une ombre marque le bord derrière lequel il en reste
(`data-deborde-droite` au départ, `data-deborde-gauche` une fois défilé), relue au défilement et au
redimensionnement. Tableau à compléter sur écran étroit (≤ 30rem) : marges de cellule de moitié ; sur
écran tactile (`pointer: coarse`), pas de bouton clavier dans la case de valeur — la toucher ouvre le
clavier, « Fermer le clavier » (`MathKeyboardClose.svelte`) le referme. 2-330 à 390 px : 565 → 396 px pour 308 de place
(non vérifié le 2026-12-08).

_Vérifié le 2026-12-08._

**Arbre, cercle, droite graduée** — `src/lib/ubumark/__tests__/blocs-speciaux-listes.test.ts`
(les quatre blocs « historiques », en item de liste) :

````text
```probtree        ```trig              ```line
Rouge:1/2          preset: quarters     start: 0
Bleue:1/2          ```                  end: 5
```                                     step: 1
                                        ```
````

Branches imbriquées par indentation (`Pile:1/2` puis `  Face:1/2`), options `root:`, `outcomes:`,
`intersection:` : `src/lib/ubumark/__tests__/parser/probability-tree-parser.test.ts`.

**Étiquette d'un évènement** (`probTreeLabelLatex`, `utils/probtree-label.ts`, commune à l'écran
et au PDF) — `src/lib/ubumark/utils/__tests__/probtree-label.test.ts`, `probability-tree-etiquettes.svelte.test.ts`,
`probability-tree-typst.test.ts` : `$` autour retirés ; une lettre, indicée ou non (`A`, `G_1`, `G_{12}`, `G_1'`), en maths ; un mot, indicé
ou non (`Pile`, `Malade_1`), en texte droit, l'indice en maths ; une étiquette qui contient `\`
(`\overline{G}`, `\mathrm{G}_1`) est laissée telle quelle.

**Place des étiquettes et des probabilités** (V416) — `probability-tree-typst.test.ts`,
`probtree-layout.test.ts`, `probability-tree-place.svelte.test.ts` : la largeur réservée aux
évènements suit l'étiquette la plus large de l'arbre, les branches font au moins deux fois la
probabilité la plus large, et une probabilité large s'écarte davantage d'une branche pentue. Un arbre
court garde les minimums (PDF 0,8 et 2,2 ; écran 25 px et 80 px). Le PDF mesure les textes dans le
document (`measure`, donc dans la police du moment) ; l'écran les estime (`utils/probtree-layout.ts`).

**Segments, demi-droites, crochets** (chantier [demi-droite](../archive/wip/demi-droite-progress.md), 3-014,
2-251) — `src/lib/ubumark/__tests__/number-line/number-line-demi-droite.test.ts`,
`NumberLine-crochets.svelte.test.ts`, `number-line-typst.test.ts` : `segments: [-2, 1] vert, ]2, +inf[`.
Borne infinie : `-inf` / `+inf` (`inf` seul = `+inf`, aussi `∞`, `\infty`) ; le nœud porte
`startInfinite` / `endInfinite`, et `start` / `end` y valent la fenêtre. Refusé : crochet fermé sur
l'infini (`[3, +inf]`, « l'infini est toujours exclu »), `-inf` à droite ou `+inf` à gauche. Borne
finie hors de la fenêtre : avertissement, comme avant. Dessin, écran et PDF : extrémités en
**crochets**, becs vers l'intérieur si la borne est comprise, vers l'extérieur sinon
(`bracketDirection`, `bracketPoints` de `utils/number-line-render.ts`) ; aucun crochet sur une borne
infinie, le trait va jusqu'au bout de la droite (pointe de flèche). Le trait est **sur l'axe** ; un
segment qui en chevauche un autre (bout commun compris) monte d'un étage au-dessus de l'axe
(`segmentLevels`, même règle à l'écran et au PDF) — deux intervalles disjoints d'une réunion restent
tous deux sur l'axe. À l'écran, flèches et graduations passent par-dessus le trait.

**Droite à placer** (chantier [reponses-a-placer](../archive/wip/reponses-a-placer-progress.md), CP-008) —
`src/lib/ubumark/__tests__/number-line/number-line-placer.test.ts`,
`NumberLinePlacer.svelte.test.ts` : `placer: 7` dans un ` ```line ` (nœud : `placer`, et `caseIndex`
lu de `case: N`, posée par le générateur). Refusé : hors de la droite, entre deux graduations, échelle
`log`, avec `points:` (seuls les points de l'élève), valeur illisible ; `case:` sans `placer:`.
`NumberLine.svelte` passe la main à `NumberLinePlacer.svelte` : l'élève touche la droite (le point se
pose sur la graduation la plus proche, il se glisse ; zone `touch-action: pan-y`), ou ◀ ▶ (un cran ;
sans point, ▶ pose sur la première graduation, ◀ sur la dernière), ou le clavier (← → ↑ ↓, Début, Fin ;
zone `role="slider"`, `aria-valuetext` « point sur 12 »). Point de l'élève **sur** la droite, bleu
(`pointsOnLine`) ; jamais la valeur attendue à l'écran ni dans un attribut lu. Calcul pur
`utils/number-line-placer.ts` : rang de graduation, réponse `placerAnswer` (entier `7`, décimal à
point `0.75`, sinon fraction LaTeX `\frac{4}{3}`), la même pour la réponse attendue et celle de
l'élève ; `placerText` pour l'élève (`0,3`, `4/3`) — pas écrit en fraction (`step: 1/5`) → graduation
en fraction du pas (`4/5`, `5/10`, entier `1`), jamais en décimal. Dans une question : faux → « Tu as placé le point
sur 9. » (ou « Tu n'as rien placé. ») et la droite juste à côté, point vert. Hors question : le même
geste, rien de jugé. PDF : la droite sans point (l'enfant fait sa croix).

**Plusieurs points** (PR 2, `number-line-placer-plusieurs.test.ts`) — `placer: A=3 ; B=7 ; C=12` :
`placer` est une liste de `NumberLineTarget` (`name`, `value`), dans l'ordre écrit ; `placer: 7`
donne un point au nom vide. Refusé : plus de 6 points, nom autre qu'une lettre majuscule, nom en
double, point sans nom dès qu'il y en a deux, point vide (`;` en trop) ; chaque point est vérifié
comme un point seul. Deux points sur la même graduation : permis (leurs noms côte à côte,
`SHARED_LABEL_GAP`). Une case par point : `caseIndex` est la première, le point k a la case N + k.
À l'écran : une étiquette par point sous la droite (entre ◀ et ▶, `aria-pressed`), A active au
départ ; toucher la droite pose le point actif, et poser un point absent active le suivant non
placé ; toucher un point posé (moins de 16 px) le reprend ; ◀ ▶ et le clavier déplacent le point
actif (`aria-valuetext` « point B sur 7 »). Correction : une phrase par point faux (« Tu as placé B
sur 9. », « Tu n'as pas placé C. ») ; cadre rouge dès qu'un point est faux, vert quand tous sont
justes ; la droite juste avec tous les points, nommés, en vert.

**Droite à représenter** (chantier [demi-droite](../archive/wip/demi-droite-progress.md), PR 2, 3-014, 2-251) —
`src/lib/ubumark/__tests__/number-line/number-line-representer.test.ts`,
`NumberLineRepresenter.svelte.test.ts` : `representer: [2, +inf[` (demi-droite) ou `[-1, 3[` (intervalle
borné) dans un ` ```line ` (nœud : `representer`, `NumberLineRepresenter` : `bounded` et `interval`, un
`NumberLineSegment`, null quand la valeur est masquée ; `caseIndex` lu de `case: N`). Écriture lue
comme `segments:` (mêmes erreurs sur l'infini). Refusé : borne hors de la droite ou entre deux
graduations, plusieurs intervalles, couleur, `]-inf, +inf[` (toute la droite), échelle `log`, avec
`placer:` ou `segments:` (ils diraient la réponse) ; `case:` sans `placer:` ni `representer:`. Masqué
dans l'énoncé envoyé (`masked-statement.ts`, `maskRepresenter`) en gardant le geste :
`representer: ?` (demi-droite), `representer: ? ; ?` (borné). `findLinesToPlace` trouve aussi ces
droites ; `isLineToRepresent(source)`. `NumberLine.svelte` passe la main à
`NumberLineRepresenter.svelte` : toucher la droite pose la borne sur la graduation la plus proche (la
retoucher la déplace) ; demi-droite : « ← vers la gauche » / « vers la droite → » (`aria-pressed`)
choisissent le côté (grisés sans borne) ; un bouton par borne la bascule (« 2 comprise » / « 2 exclue ») ; borné : deux
touchers posent les deux bornes, puis toucher déplace la plus proche, pas de côté ; ◀ ▶ et le clavier
déplacent la borne active (suivie par sa graduation : la case relue trie les bornes). Dessin de l'élève en bleu : un point tant que le trait n'est pas connu,
puis le segment et ses crochets. Borne posée sans côté : « Choisis de quel côté sont les solutions. »
Calcul pur `utils/number-line-representer.ts` : état (`RepresenterState` : bornes en rangs de
graduation, comprise ou non ; côté), réponse `representerAnswer` (`[2 ; +∞[`, bornes écrites par
`placerText` ; incomplète `2 comprise, côté ?`, `-1 comprise, autre borne ?`), la même pour l'attendu
(`expectedInterval`) et l'élève, relue par `stateOfAnswer` ; réponse incomplète (`isIncompleteRepresentation`) = case vide pour Entrée et Valider, case reconnue par `isLineToRepresentBlank` ; juge `isRepresentedIntervalCorrect`
(sans la droite, sur les nombres : `4/6` vaut `2/3` ; crochet fermé sur l'infini jamais juste) ; phrases `representerMistakes` : « La limite
des solutions n'est pas là. », « Les solutions sont de l'autre côté de 2. », « Le nombre 2 est-il
solution ? Le crochet dit le contraire. » (une par borne fausse), « Pose les deux bornes. ».
Correction : les phrases et la droite juste en vert (énoncé non masqué). PDF : la droite seule.

**Droite à graduer** (outil n° 61, chantier [outil-graduer-segment](../wip/outil-graduer-segment-progress.md), 6-129) —
`src/lib/ubumark/__tests__/number-line/number-line-graduer.test.ts`,
`NumberLineGraduer.svelte.test.ts` (même dossier), `generation-graduer.test.ts` : `graduer: 3` dans un
` ```line ` (nœud : `graduer`, `NumberLineGraduer` : `parts`, null quand la valeur est masquée), avec ou
sans `placer:`. Refusé : `graduer:` hors de 2..12 ou non entier, plus de 500 graduations une fois
partagée, avec `points:`, `representer:`, `segments:`, échelle `log` (ou un `zoom:`) ; un point de
`placer:` hors de la droite ou pas sur la grille `step / d` (« … n'est pas sur une graduation (unité
partagée en 3) »). À l'écran, la droite ne montre que les graduations de `step` ; sous elle
« Parts dans une unité : − 1 + » (« Une part de moins » / « Une part de plus », de 1 à 12, 1 au
départ). `NumberLine.svelte` passe la main à `NumberLineGraduer.svelte`, qui dessine la droite de
`graduerConfig(config, n)` (pas `step/n`, `major × n` : nombres écrits inchangés) et réutilise
`NumberLinePlacer` pour les points (aimant sur les graduations de l'élève ; changer n retire les
points posés). Cases : N = le nombre de parts (`partsAnswer`, `3`), N + 1 + k = le point k
(`placerAnswer` sur la droite partagée : la valeur, `\frac{5}{3}`, quel que soit le partage) — juge
ordinaire, chaque point jugé sur sa valeur (6 parts et A sur 10/6 : parts fausses, A juste). Calcul
pur `utils/number-line-graduer.ts` (`graduerConfig`, `partsOfAnswer`, `graduerPointAnswer`,
`graduerCaseCount`, `partsMistake`, `graduerSolutionNode`). Correction : « Tu as partagé l'unité en
4 parts ; il en fallait 3. » (une part : « Tu n'as pas partagé l'unité ; il fallait la partager en 3
parts. »), « Tu as placé A sur 4/3. », « Tu n'as pas placé A. », puis la droite juste en vert (d
parts, points). Masqué dans l'énoncé envoyé : `graduer: ?` (et `placer: A=?`). Série d'automatismes :
refusée (non prise en charge). PDF : aucune graduation intermédiaire (l'enfant partage au
guide-âne) ; `unite: 6 cm` (toute droite, pas seulement à graduer) donne la vraie longueur d'un
intervalle de `step` (`unitCm`), droite réduite seulement si la colonne est trop étroite (une colonne de fiche, ~8,7 cm) ; refusé si illisible, sur échelle `log`, ou
au-delà de 17 cm en tout.

**Largeur réelle** (toutes les droites graduées, écran seulement) — `number-line-largeur.test.ts`,
`NumberLine-largeur.svelte.test.ts` : `NumberLine.svelte` dessine la droite en px à la largeur de son
conteneur (`bind:clientWidth`, plancher `NL_MIN_WIDTH` = 160 ; 600 avant le montage), sans viewBox
réduite : marges, chiffres, points et traits gardent leur taille, seul l'écart entre graduations se
resserre ; pas de défilement horizontal (il se battrait avec le glisser). `valueToX`, `xToValue`,
`computeGraduations`, `computeLineExtents` prennent la largeur (défaut 600 : PDF et
inchangés) ; `NumberLinePlacer` lit le doigt en px (`xToValue(…, rect.width)`).
**Nombres écrits trop serrés** (écarts E63 et E82, `number-line-etiquettes-serrees.test.ts`) : quand
deux nombres voisins se toucheraient, l'écran n'en écrit qu'un sur deux (ou sur N), tous les traits
gardés — `thinLabels` (`utils/number-line-render.ts`), appelée par `NumberLine.svelte` seul, le PDF
garde tout. Le zéro reste écrit (sinon le premier nombre : le dernier peut disparaître) ; un « ? »
reste toujours, un nombre qui le toucherait est retiré. Largeur d'un nombre : `estimateLabelWidth`
(mesures à l'écran : un chiffre 8 px, « −6 » 20,5 px), plus 4 px d'air ; le rythme est celui du plus
petit écart entre deux nombres écrits.
PDF (`number-line-typst.ts`) : droite de 12 cm, **réduite** à la largeur disponible si elle la
dépasse (colonne de fiche ≈ 8,7 cm ; `layout` + `measure` + `scale(reflow: true)`, comme l'arbre de
probabilités ; jamais agrandie) — `number-line-typst.test.ts`.
Droite à placer : le prof (aperçu, éditeur) est averti quand, sur un téléphone (conteneur de référence
`NL_PHONE_WIDTH` = 320 px), deux graduations voisines seraient à moins de 20 px
(`phoneGapWarning`, plus petit écart, échelle log comprise) : une droite de 0 à 20 au pas de 1 en
donne 12. Une droite d'affichage (sans `placer:`) n'est pas avertie : ses graduations fines se
lisent, on ne les vise pas. L'élève ne voit jamais l'avertissement ; la correction ne le répète pas.

**Zooms** (outil n° 54, chantier [droite-zoom](../wip/droite-zoom-progress.md), 6N1H-3, 6N1H-4) —
`src/lib/ubumark/__tests__/number-line/number-line-zoom.test.ts`, `NumberLine-zoom.svelte.test.ts` :
`zoom: 12.4 ; 12.5 ; step 0.01` (puis `major 10`, `labels 12.4, 12.5` au besoin), une ligne par zoom,
**4 au plus** (`MAX_ZOOMS`). Nœud : `zooms`, liste de `NumberLineConfig` (`arrows: false`, `scale: linear`,
`autoLabels: false` : **aucune étiquette** sans `labels`, l'élève retrouve les valeurs ; la droite
principale garde ses étiquettes aux grandes graduations). Chaque zoom est vérifié contre la droite
**du dessus** (la principale ou le zoom précédent) : bouts sur ses graduations (« n'est pas sur une
graduation de la droite du dessus », « hors de la droite du dessus »), début < fin, pas positif et
pas plus grand que le zoom (tolérance d'arrondi) et qui tombe juste sur la fin, `labels` dans le zoom,
500 graduations au plus, morceau inconnu refusé. Refusé avec un zoom :
`representer:`, `graduer:`, `segments:`, `scale: log` (« pas encore possible avec … »). Dessin, écran et
PDF : chaque zoom sous le précédent (`ZOOM_ROW_GAP` = 110 px, `ZOOM_GAP` = 2 cm), même largeur, relié
par deux pointillés (`nl-zoom-link`) des bouts agrandis sur la droite du dessus aux bouts du zoom ; un
pointillé part sous le nombre écrit de sa graduation s'il y en a un (`isLabeledAt`) ; un
point se dessine sur **toutes** les droites où il tombe (`pointsInside`, bouts compris), même couleur.
Écran : `aria-label` « Droite graduée, avec N zooms ». Vérifié au rendu : page
`/aide-ecriture/blocs/droite-graduee` (exemple « Lire au millième par zooms successifs ») et PDF compilé
par typst.ts 0.6.1-rc5.

**Point à placer sur un zoom** (outil n° 58, chantier [outil-line-zoom](../wip/outil-line-zoom-progress.md))
— `number-line-zoom.test.ts`, `NumberLinePlacer-zoom.svelte.test.ts` : `placer:` avec des `zoom:`, chaque
point sur une graduation du **dernier** zoom (« placer : 12.6 est hors du dernier zoom (de 12,47 à
12,48) », « … n'est pas sur une graduation ») ; jamais avec `points:`. L'élève pose son point sur le
dernier zoom (`NumberLinePlacer` : la droite du geste est `node.zooms.at(-1)`), seule droite à porter
son point (`NumberLine`, `pointsOnLastRowOnly`) ; un point qui tombe aussi sur une graduation du dessus
(12,47) se pose quand même sur le dernier zoom. Au corrigé, le point juste se dessine sur toutes les
droites où il tombe ; PDF : `placer:` devient `points:` comme sans zoom.

**Graduations décimales** (`NumberLine-etiquettes-decimales.svelte.test.ts`, `number-line-typst.test.ts`)
— une graduation écrite (`labels: 1.4, 1.5`) passe par `toLocaleDecimal` : `1{,}4` à l'écran (langue
du contenu, `readContentLocale`), `1","4` dans le PDF (option `language` de `generateNumberLineTypst`,
français par défaut) ; en anglais, le point reste. Les entiers de 5 chiffres ou plus sont groupés aux deux
(`10\,000`, `10 thin 000`). Le cadre d'une étiquette fait 100 px, centré sur sa graduation
(« 99 000 000 » en fait 64 ; le cadre de 60 px le coupait, `NumberLine-etiquettes-longues.svelte.test.ts`). Une graduation **calculée** non entière s'écrit en
fraction (`formatAutoLabel` : 1,4 → 7/5) : une droite qui ne part pas d'un entier donne ses
graduations écrites en décimal par `labels:`.

_Vérifié le 2026-12-08._

**Courbe** — `src/lib/ubumark/__tests__/courbe/courbe-markdown.test.ts` :

````text
```courbe
x: -4 ; 6
y: -8 ; 12
f(x) = x^2 - 2
```
````

Bornes à virgule décimale permises (`x: -2,5 ; 3`, écart D40) : le point-virgule sépare les deux
bornes, la virgule y est décimale ; de même pour `y:` et `droite:`.

**Forme de la figure** (`courbe-frame.ts`, `fitCourbeFrame`) : par défaut, la fenêtre de l'auteur remplit un cadre
4:3, donc les deux unités sont rarement égales. **Repère orthonormé** (D63, David, 2026-12-25 ;
`courbe-orthonorme.test.ts`) : la ligne `repere: orthonormé` (nœud : `spec.orthonormal`) garde la fenêtre écrite et
donne au cadre la forme de la fenêtre, à l'écran, au PDF et dans les repères à compléter (`placer:`, `tracer:`,
`construire`). La figure tient dans un carré de la largeur de sa taille : fenêtre plus haute que large → figure moins
large, jamais plus haute. Refusé : une étendue de plus de 4 fois l'autre (`COURBE_MAX_ASPECT`), une autre valeur
qu'`orthonormé`. Le pas de grille automatique dépend du cadre : tout contrôle de nœud reçoit `orthonormal`
(`CourbeGridSpec`). Écarté : garder le cadre 4:3 et élargir la fenêtre (l'axe montrerait plus que ce qui est écrit).

**Nom d'une courbe** (`nom=\mathcal{C}_f`) : placé seul vers la droite du plus long morceau visible (`labelAnchor`,
`courbe-scene.ts`), à l'écart des points nommés et des autres noms et, quand une des six positions essayées le
permet, des deux axes et des autres courbes. Sous l'ancre quand la courbe monte (`below`), au-dessus sinon : il ne
tombe pas sur son propre trait.

**Nom d'un point** (V379, David, 2026-12-25 ; `courbe-noms-points.test.ts`) : en haut à droite du point, sinon dans le
premier coin libre (haut gauche, bas droite, bas gauche) ; aucun coin libre → en haut à droite, avec un contour
couleur du fond (`placePointNames`, `utils/courbe-point-names.ts`). Sont évités : courbes, droites, axes, disques,
nombres des axes, « O », noms de courbes et noms de points déjà placés. Coin choisi dans la scène (`scene.points[].corner`, `halo`), donc le
même à l'écran et au PDF. **Nombres des axes** : toujours en face de leur trait, dessinés par-dessus les tracés avec
le même contour (`.courbe-nombres`), mais sous les disques (bornes, contacts, données).

**Aire** (`courbe-aire-entre.test.ts`) — `aire: f ; -2 ; 4` (entre f et l'axe des abscisses) ou `aire: f ; g ; 0 ; pi/2`
(entre deux courbes, restreinte aux deux domaines), au plus `COURBE_LIMITS.areas`. Fond uni de la couleur de f ; avec
`hachures` en fin de ligne, hachures et contour, à l'écran (`<pattern>`) et au PDF (`tiling`). Refusé : fonction
inconnue, deux fois la même, bornes à l'envers.

**Titres d'axes** — `axes: x = Durée (min) ; y = Température (°C)` (un axe ou les deux, 60 caractères
au plus, `spec.axisTitles`), au bout de chaque axe, à l'écran (`Courbe.svelte`) et au PDF
(`courbe-typst.ts`, chaîne Typst entre guillemets : un `#` ou un `[` ne casse pas la fiche). Refusé :
titre vide, axe nommé deux fois, autre axe que x, y ou `droite` (second axe, plus bas).

**Courbe de données** (chantier [relier-points](../archive/wip/relier-points-progress.md), CM2-125, CM2-159) —
`src/lib/ubumark/__tests__/courbe/courbe-donnees.test.ts`, `Courbe.svelte.test.ts` :
`données: (6 ; 8) ; (8 ; 11) ; (10 ; 15)` (ou `donnees:`, virgule décimale permise ; nœud : `spec.donnees`,
`CourbeData`, points triés par abscisse). Une ligne brisée bleue (`COURBE_DATA_COLOR`) relie les points, un disque
par point, à l'écran (`.courbe-donnees`, `.courbe-donnee`) et au PDF ; un point hors fenêtre n'a pas de disque et
la ligne est coupée au bord (avertissement). La courbe se **lit** : la question se pose dans une case ordinaire,
rien de plus à la correction. La description accessible donne les valeurs (`Courbe de données de 8 points :
(6 ; 8), …`), sans quoi la question ne se lit pas au lecteur d'écran. Refusé : moins de 2 points, plus de
`COURBE_LIMITS.dataPoints` (25), deux points de même abscisse, point mal écrit, avec `placer:` ou `tracer:`. Une
seule série à gauche ; une couleur en fin de ligne (`données: … ; (20 ; 12)   vert`, `CourbeData.color`,
`scene.dataColor`, bleu sans elle ; tout autre mot après les points est refusé). **Nombres des abscisses sous le
cadre** (outil 116, 2de 2-367, `courbe-abscisses-en-bas.test.ts`) : avec `données:`, quand l'axe des abscisses
n'est pas au bas du cadre (valeurs sous 0), ses nombres s'écrivent sous le cadre, à l'écran et au PDF ; l'axe et
ses traits restent à y = 0 (`scene.axes.xLabelsY`, ordonnée des nombres ; le 0 des abscisses y garde son nombre,
le « O » reste à l'origine). Automatique, sans mot à écrire (Q4, 2026-12-02) ; les courbes de fonctions ne
changent pas.

**Second axe vertical** (outil 115, chantier [outil-courbe-axes](../archive/wip/outil-courbe-axes-progress.md), 1re
statistiques 5-096, 5-143) — `src/lib/ubumark/__tests__/courbe/courbe-second-axe.test.ts`, `Courbe.svelte.test.ts` :
`droite: 0 ; 1000` (fenêtre de l'axe de droite, `spec.droite`) et `données droite: (…) ; (…)` (ou `donnees droite:`,
seconde série, `spec.donneesDroite`, rouge par défaut, `COURBE_RIGHT_DATA_COLOR`) ; titre par `axes: … ; droite = …`
(`axisTitles.droite`). L'axe se dessine au bord droit du cadre ; ses graduations sont **en face des lignes de la
grille de gauche** (y compris en face de y = 0 quand l'origine est visible : à gauche, le « O » y remplace le 0) (`rightAxisTicks` de `courbe-scene.ts`, correspondance affine des deux fenêtres) ; la série de droite est
ramenée à l'échelle de gauche dans la scène (`scene.rightAxis` : couleur, graduations, lignes, disques). Chaque axe
vertical (trait, nombres, titre) prend la couleur de sa série, à l'écran (`.courbe-axe-droite`, place en plus à
droite du cadre) et au PDF (nombres au-delà de la flèche de l'axe des abscisses). Refusé : `droite:` sans
`données droite:` et l'inverse, `données droite:` sans `données:`, deux séries de la même couleur, titre `droite`
sans `droite:`, fenêtre à l'envers, graduation de droite à plus de deux décimales (`rightAxisProblem` : « ne tombent
pas sur des nombres simples » ; ex. y de 0 à 70 de 10 en 10 et droite de 0 à 1 000). Seulement dans ` ```courbe `,
pas dans les blocs statistiques (Q1 de la phase 0, 2026-12-02).

**Repère à placer** (chantier [points-repere](../archive/wip/points-repere-progress.md), CM1-136, 5-128…) —
`src/lib/ubumark/__tests__/courbe/courbe-placer.test.ts`, `CourbePlacer.svelte.test.ts` :
`placer: A=(2 ; 3) ; B=(-1 ; 2)` dans un ` ```courbe ` (nœud : `spec.placer`, liste de `CourbeTarget`
`name`, `x`, `y` ; `caseIndex` lu de `case: N`, posée par le générateur ; `placer: (2 ; 3)` = un point
au nom vide). Virgule décimale permise dans `placer:` et `grille:` (comme dans `x:` / `y:`). Refusé :
plus de 6 points, nom autre qu'une lettre majuscule, nom en double, point sans nom dès qu'il y en a
deux, nom déjà pris par `points:`, cible hors de la fenêtre ou **hors d'un nœud de la grille** (pas de
`grille:`, sinon le pas automatique `courbeGridSteps`, le même que la grille dessinée) ; `case:` sans
`placer:`. Courbes, `points:` donnés et asymptotes permis à côté. `Courbe.svelte` passe la main à
`CourbePlacer.svelte`, qui dessine le nœud **sans** `placer` (la cible n'entre jamais dans le DOM) et
les points de l'élève par la prop `marks` : toucher le repère pose le point actif sur le nœud le plus
proche (`nearestNode`), il se glisse ; toucher un point posé (moins de 18 px) le reprend ; une
étiquette-bouton par point quand il y en a plusieurs (`aria-pressed`, A active au départ, poser active le suivant non placé) ;
clavier : flèches = un cran (`moveByStep`), Début = l'origine, sinon le nœud bas-gauche (`startNode`) ;
zone `role="slider"`, `aria-valuetext` « point A en (2 ; 3) » (position de l'élève). Pas de pointillés
de lecture vers les axes (décision Q6). Calcul pur `utils/courbe-placer.ts` : réponse `pointAnswer`
(`'1.5;-0.5'`), lecture `readPointAnswer`, juge `isPlacedPointCorrect` (nombres comparés),
`pointText` (`(1,5 ; -0,5)`), phrases `placedPointMistake`. Dans une question : une phrase par point
faux (« Tu as placé A en (3 ; 1). », « Tu n'as pas placé C. », et quand x et y sont échangés « … : tu
as échangé l'abscisse et l'ordonnée. ») ; cadre rouge dès qu'un point est faux, vert si tous sont
justes ; le repère juste à côté, points nommés en vert. Hors question : le même geste, rien de jugé.
PDF : le repère sans les points (l'enfant fait ses croix). Corrigé imprimé d'une série d'automatismes :
les points attendus y sont dessinés, mais par réécriture du bloc (`placer:` → `points:`,
`pointsDuRepere` de `worksheets/serie-automatismes.ts`).

**Repère au corrigé dessiné** (`solution: oui`, V108, décision de David du 2026-11-28) —
`courbe-solution.test.ts`. Avec `placer:`, `tracer:` ou `construire` (refusé sans geste, ou avec `case:`) : la
réponse attendue est dessinée en vert, à l'écran comme au PDF, et le repère n'est plus un geste
(`findCourbesToPlace` le saute, aucune case). Points attendus nommés ; droite (verticale comprise)
d'un bord à l'autre et deux de ses nœuds ; flèche juste, et les pointillés d'une somme de deux
vecteurs. Une source pour les deux rendus : `solvedOverlay` (`utils/courbe-solution.ts`), lue par
`Courbe.svelte` (repère sans ses gestes, réponse par-dessus) et `courbe-typst.ts`. Seul écrivain :
le corrigé d'une série d'automatismes, pour le vecteur à tracer, la droite verticale, la courbe à
tracer point par point et l'escalier à construire (`dessineParLeBloc` ; points à placer et autres
droites : réécriture du bloc).

**Droite à tracer** (même chantier, lot 2, 2-316, 2-445) — `courbe-tracer.test.ts`,
`CourbeTracer.svelte.test.ts` : `tracer: y = 2x - 1` dans un ` ```courbe ` (nœud : `spec.tracer`,
`CourbeLineToTrace` `equation`, `line`). Équation réduite, verticale (`x = 3`) ou cartésienne
(`2x + 3y - 6 = 0`), en syntaxe mathAST (`1/2x`, `0.5x`, `2*(x - 1)`, virgule décimale permise) ou avec
une fraction LaTeX (`\frac{1}{2}x`, `\dfrac` : un côté qui porte une commande autre que `\pi` est lu
par `parseLatex`, écart L88),
80 caractères au plus ; le parseur la normalise (`normalizeCourbeExpression` puis une espace autour de
`=`, `+`, `-` binaires : `y = -2x + -3` → `y = -2x - 3`) et la lit en `ax + by + c = 0`
(`lineCoefficients`, `utils/courbe-tracer.ts` : évaluée en trois points, vérifiée affine en quatre
autres). Refusé : pas une droite (`y = x^2`, `y = 1/x`), autre inconnue que x et y, plus d'un `=`,
droite qui passe par **moins de deux nœuds** de la grille dans la fenêtre (`lineNodes`), `tracer:` et
`placer:` dans le même bloc (un seul geste par repère, décision du 2026-11-02), deux lignes
`tracer:`. `CourbePlacer.svelte` fait le geste : deux points sans nom, étiquettes-boutons « 1 » et
« 2 » ; dès qu'ils sont distincts, la droite qui passe par eux (`lineThrough`) se dessine d'un bord à
l'autre de la fenêtre (`lineSegmentInWindow`, prop `traces` de `Courbe.svelte`). Une case, réponse
`x1;y1/x2;y2` (`tracedAnswer`, `readTracedAnswer`) ; juste si les deux points sont distincts et sur la
droite (`isTracedLineCorrect`, écart rapporté à `|ax| + |by| + |c|`), quels qu'ils soient ; le juge
ne vérifie pas que ce sont des nœuds de la fenêtre (l'écran ne pose que des nœuds, et une réponse
forgée hors nœud désigne quand même la bonne droite). Phrases (`tracedLineMistake`) : « Il faut placer
deux points. », « Tes deux points sont au même endroit : ils ne font pas une droite. », « Ta droite
n'est pas celle d'équation » suivie de l'équation en formule (`MathInline`), mise au propre par
`equationLatex` (`tidy` de mathAST côté par côté : `y = 1x + 0` des variables s'écrit `y = x`) ;
correction : la droite juste et ses deux nœuds les plus proches de l'origine (`correctionPoints`,
`solutionLine`), en vert ; rien quand l'équation est masquée (`tracer: ?`). PDF : le repère seul ;
`solution: oui` dessine la droite et ses deux nœuds. La phrase écrit une espace insécable avant la formule
(`&nbsp;` dans le gabarit : Svelte retire celle du texte).

**Vecteur à tracer** (même chantier, lot 3, 2-298, décisions § 10) — `courbe-vecteur.test.ts`,
`CourbeVecteur.svelte.test.ts` : `tracer: vecteur (3 ; -2)`, nommé `tracer: vecteur u = (3 ; -2)`
(une minuscule), origine imposée `… depuis A` (A pris dans `points:`, quel que soit l'ordre des
lignes) dans un ` ```courbe ` (nœud : `spec.vecteur`, `CourbeVectorToTrace` `name`, `coords`,
`from`, `origin`, `line` ; `tracer:` sans `vecteur` reste une droite). Coordonnées : des nombres
(virgule décimale permise), multiples du pas de la grille. Refusé : vecteur nul, coordonnée hors
grille, vecteur qui ne tient dans la fenêtre depuis aucun nœud, `depuis A` sans A dans `points:`,
A hors nœud ou A + u hors fenêtre, avec `placer:` (`vectorProblem`, `utils/courbe-vecteur.ts`).
`CourbePlacer.svelte` fait le geste : étiquettes-boutons « Origine » / « Extrémité » (nom accessible
sans « Point ») ; origine imposée : posée d'office, ni déplaçable ni reprenable, aucune étiquette
(seule l'extrémité bouge, il n'y a rien à choisir), pas de disque (A est dessiné par `points:`) ; dès que les deux bouts sont distincts,
une flèche (prop `traces`, `arrow: true` de `Courbe.svelte` : trait arrêté au pied de la pointe,
triangle `polygon`, groupe `.courbe-fleche`) ; l'extrémité perd son disque, qui cacherait la pointe.
`aria-valuetext` « extrémité en (3 ; -2) ». Une case, réponse `x1;y1/x2;y2` (origine imposée :
toujours A en premier) ; attendue `vecteur 3;-2` ou `vecteur 3;-2 depuis -1;2` (`vectorExpected`) ;
juste si l'extrémité moins l'origine donne le vecteur, et si l'origine est A quand elle est imposée
(`isTracedVectorCorrect`). Phrases (`tracedVectorMistake`) : « Il faut placer l'origine et
l'extrémité. » (imposée : « Il faut placer l'extrémité. »), « Ton origine et ton extrémité sont au
même endroit. », sens inversé « Ta flèche va dans le mauvais sens : elle représente le vecteur
(-3 ; 2). », échange « Ta flèche représente le vecteur (-2 ; 3) : tu as échangé l'abscisse et
l'ordonnée. », sinon « Ta flèche représente le vecteur (2 ; 1), pas (3 ; -2). » (nommé : `\vec{u}`
et les coordonnées en formule). Correction : la flèche juste en vert (`solutionVector`) depuis A,
sinon depuis l'origine de l'élève si elle tient dans la fenêtre, sinon depuis le nœud le plus proche
de l'origine du repère où elle tient ; rien quand les coordonnées sont masquées. PDF : le repère (avec
A) ; `solution: oui` dessine la flèche juste (`mark: (end: ">")`).

**Extrémité imposée** (outil 93, chantier `outil-courbe-gestes`) — `courbe-vecteur-vers.test.ts`,
`CourbeVecteurVers.svelte.test.ts` : `tracer: vecteur u = (3 ; -2) vers B` (B pris dans `points:` ;
`CourbeVectorToTrace` `to`, `end`). L'extrémité est posée d'office en B, l'élève ne pose que l'origine
(aucune étiquette, nom accessible « Repère : l'origine de ta flèche ») ; réponse `x1;y1/x2;y2` (toujours
B en second) ; attendue `vecteur 3;-2 vers 2;0` ; juste si la flèche arrive en B et donne le vecteur.
Phrases : « Il faut placer l'origine. », u⃗ compté depuis B → « mauvais sens » (les autres comme plus
haut). Refusé en plus : B hors nœud ou B − u hors fenêtre, `depuis` et `vers` sur la même ligne,
`vers` avec une combinaison. Correction et PDF : la flèche juste qui arrive en B.

**Vecteurs donnés et somme à tracer** (chantier `somme-vecteurs`, 2-297, phase 0 du 2026-11-08) —
`courbe-somme.test.ts`, `CourbeSomme.svelte.test.ts`. `vecteurs: u = AB, v = AC` (ou `AB` sans nom ; au plus
`COURBE_LIMITS.vectors` = 4, points pris dans `points:` quel que soit l'ordre des lignes ; `spec.vecteurs`,
`CourbeGivenVector` `name`, `from`, `to`) : flèches noires de la scène (`scene.vectors`, `.courbe-vecteur-donne`),
nom en italique près du milieu, à gauche du sens ; un bout hors fenêtre : pas de flèche. Écran et PDF (énoncé).
Refusé : point inconnu ou nom non découpable en deux points (`A1B` se lit A1, B), vecteur nul, nom en double,
nom déjà pris par un point. `tracer: vecteur u + v depuis A`, `tracer: vecteur 2u - AC` : combinaison de
vecteurs de `vecteurs:` ou de couples de points (`readCombination`, `utils/courbe-combinaison.ts`),
coefficients **entiers de −3 à 3, sauf 0** (`COURBE_LIMITS.coefficient`), au plus 4 termes
(`COURBE_LIMITS.terms`) ; `spec.vecteur.terms` (`CourbeVectorTerm` : `coef`, `name`, `from`, `to`, `at`, `u`),
`coords` = la somme ; ensuite les mêmes refus que le vecteur seul (nul, hors fenêtre). Refusé aussi : nom absent de
`vecteurs:` (« w : aucun vecteur de ce nom dans vecteurs: »), un nom devant la combinaison (`w = u + v`).
`tracer: vecteur (3 ; -2)` reste permis. Masquage d'évaluation : rien (la combinaison est la tâche), et la garde `findUnmaskedAnswers` ne la
prend pas pour une fuite (`isCombinationVectorValue`, `utils/masked-value.ts`). Même case,
même juge. Phrases (`combinationMistake`, inline markdown, formules `$…$`, `markdown: true`) : mauvais sens
« Ta flèche va dans le mauvais sens : elle représente $-(\vec{u}+\vec{v})$. » ; pour deux termes, un terme
seul « Ta flèche représente $\vec{u}$ seul, pas $\vec{u}+\vec{v}$. », signe d'un terme changé
« Ta flèche représente $\vec{u}-\vec{v}$, pas $\vec{u}+\vec{v}$. » ; sinon « Ta flèche représente le
vecteur (2 ; 2), pas $\vec{u}+\vec{v}$. » (un couple s'écrit `\overrightarrow{AC}`). Correction
(`constructionTraces`, deux termes) : en pointillés verts sous la flèche juste, les deux côtés du
parallélogramme qui manquent quand les deux représentants partent de l'origine de la flèche juste (plus le côté d'un
terme que l'énoncé ne dessine pas : coefficient ≠ 1, ou couple de points absent de `vecteurs:`), sinon le premier terme depuis cette origine puis le second à son bout (Chasles) ; un
trait dont un bout sort de la fenêtre est laissé. PDF `solution: oui` : les mêmes pointillés (`dash: "dashed"`).
Défaut connu : le nom d'un point (en haut à droite) peut chevaucher une flèche qui en part.

**Courbe à tracer point par point** (outil 60, `docs/archive/wip/outil-courbe-gestes-progress.md`) —
`courbe-tracee.test.ts`, `CourbeTracee.svelte.test.ts`, `generation-courbe-tracee.test.ts` :
`tracer: courbe y = x^2 - 1 sur [-3 ; 3]`, nommée `tracer: courbe f(x) = …`, `… avec 5 points` (nœud :
`spec.courbeTracee`, `CourbeCurveToTrace` : `name`, `expression`, `from`, `to`, `minPoints`). `x²` / `x³`
deviennent `x^2` / `x^3` (`curveExpressionText`) ; sans `sur`, la fenêtre en x. Refusé (`curveProblem`,
`utils/courbe-tracee.ts`) : intervalle hors de la fenêtre, borne qui n'est pas un nœud de la courbe, moins de 3
nœuds d'abscisse entière (défaut) ou `avec N points` sous 3, au-delà des nœuds de la courbe ou de 41, avec
`placer:` ; nom déjà pris par une fonction ou une suite ; fonction dessinée qui passe par tous les nœuds de la
courbe (`drawnCurveAnswer`, « elle dessinerait la réponse »). `Courbe` se lit comme `courbe`. `minPoints` par défaut : les nœuds de la courbe d'abscisse entière (`integerCurveNodes`). Écran
(`CourbeTracee.svelte`) : toucher pose un point sur le nœud le plus proche, un point de même abscisse est remplacé
(`withCurvePoint`), toucher un point posé le retire, le glisser le déplace (il passe par-dessus la verticale d'un autre point sans l'effacer) ; clavier : flèches = curseur gris,
Entrée / Espace pose ou retire ; ligne brisée bleue de gauche à droite. Une case, `x1;y1/…` triés
(`curveAnswer`) ; attendue `courbe x^2 - 1 sur -3;3 points 7` (`nom f` après `courbe` si nommée,
`curveExpected`). Phrases (`tracedCurveMistakes`) : « Le point (-2 ; -5) n'est pas sur la courbe : f(-2) = 3. »
(« pour x = -2, y = 3 » sans nom), « … est en dehors de [-3 ; 3]. », « La courbe doit aller de x = -3 à
x = 3. », « Il faut au moins 7 points. », « Tu n'as placé aucun point. ». Correction : la vraie courbe en vert
sur l'intervalle (fonction ajoutée au repère) et ses nœuds d'abscisse entière. `solution: oui` et PDF corrigé : la
courbe en 120 segments et ces nœuds (`solvedOverlay`) ; énoncé PDF : le repère vide. Masquage d'évaluation :
rien, l'expression est la tâche (`isCurveTraceValue`, `utils/masked-value.ts`).

**Escalier à construire** (outil 48, `docs/archive/wip/outil-escalier-suite-progress.md`) — `courbe-construire.test.ts`,
`CourbeConstruire.svelte.test.ts` : sur la ligne d'une suite récurrente d'un ` ```courbe `, `construire N`
(1 à 6) à la place d'`escalier` (nœud : `spec.construire`, `CourbeStaircaseToBuild` : `sequenceName`,
`firstIndex`, `start`, `relation`, `margin`, `terms`). Seul u₀ est marqué sur l'axe des abscisses, avec la courbe
et la droite `y = x` ; `CourbeConstruire.svelte` : l'élève touche l'axe pour poser u₁…u_N (étiquettes sous le
repère dès deux termes, flèches gauche / droite du clavier pour affiner), sa marche se dessine à chaque terme
(`studentCobweb`). Le toucher est arrondi au plus à 1 % de la largeur (`snapAbscissa`). Une case par terme. Refusé : terme (uₖ₋₁ ; uₖ) hors de la fenêtre, deux termes
consécutifs à moins de 2 marges, avec `escalier`, `placer:`, `tracer:` ou `données:` dans le même repère, deux
suites à construire. Masquage d'évaluation : sans objet. PDF (`courbe-typst.ts`) : le repère sans l'escalier ;
`solution: oui` dessine le vrai escalier en vert (`solutionCobweb`, `courbe-solution.ts`).

**Cercle trigonométrique à placer** (chantier [cercle-trotteuse](../archive/wip/cercle-trotteuse-progress.md)
§ 4 et § 6, 1re spé 306) — `src/lib/ubumark/__tests__/parser/trig-circle-placer.test.ts`,
`__tests__/trig/trig-placer.test.ts`, `TrigPlacer.svelte.test.ts`, `trig-circle-placer-typst.test.ts` :
`placer: M = 2*pi/3 ; N = -pi/4` dans un ` ```trig ` (nœud : `placer`, liste de `TrigNamedPoint` ;
`caseIndex` lu de `case: N`, posée par le générateur ; points séparés par « ; », angles écrits comme
dans `angles:`, degrés compris). **24 crans de π/12.** Refusé : angle entre deux crans (`pi/5`), point
sans nom, nom en double ou déjà pris par `points:`, plus de 8 points, `mode: interactive`, `equation:`,
`display: table` ou `circle+table`, et un angle **déjà montré par le cercle** : par `points:` (un point
donné au même endroit), par `angles:` ou un préréglage plus fin que les repères (`preset: sixths` avec
`placer: M = -2*pi/3`) ; les quatre repères 0, π/2, π, 3π/2 ne comptent jamais pour `angles:` ni pour un
préréglage (l'élève y place `5π/2`
ou `-π/2` sans que leur écriture soit au tableau) ; `case:` sans `placer:`. `M = ?` (énoncé d'une
évaluation notée) : angle de remplacement, rien de vérifié. `TrigCircle.svelte` passe la main à
`TrigPlacer.svelte`, qui dessine le nœud **sans** `placer` (l'angle attendu n'entre jamais dans le
DOM), avec 24 graduations sans étiquette (prop `ticks`) et les points de l'élève (prop `marks`, nom
sans valeur) : toucher le cercle pose le point actif sur le cran le plus proche (`nearestStep`), sauf
près du centre (30 % du rayon) ; il se glisse ; toucher un point posé le choisit sans le déplacer ;
une étiquette-bouton par point quand il y en a plusieurs ; ◀ ▶ toujours visibles et flèches = un cran
(sens indirect / direct), Début = 0, sans point le premier appui pose sur 0 ; zone `role="slider"`,
`aria-valuetext` « point M sur 2π/3 » (position de l'élève, mesure principale). Calcul pur
`utils/trig-steps.ts` (crans, partagé par le parseur et le juge, sans import circulaire) et
`utils/trig-placer.ts` : réponse = le cran (`'8'`, `stepAnswer`), lecture `readStepAnswer`, attendue
`expectedStepAnswer` (mesure principale dans ]−π ; π] en LaTeX, `\frac{2\pi}{3}`), juge
`isPlacedAngleCorrect` (même cran, donc modulo 2π), phrases `placedAngleMistake` (« Ton point M est
sur 3π/4. », « Tu n'as pas placé M. »). PDF (`trig-circle-typst.ts`) : le cercle gradué sans les
points, l'élève fait sa croix. **Corrigé dessiné** (`solution: oui` avec `placer:`, outil 24,
`solution-oui-trig-solide.test.ts`) : nœud `solved: true` ; l'écran (`TrigCircle.svelte`) et le PDF
dessinent le cercle gradué et les points de `placer:` en vert, nommés, sans geste ; refusé sans
`placer:`, avec `case:` ou un angle masqué ; un tel cercle n'est pas « à placer »
(`findTrigCirclesToPlace` l'écarte : aucune case créée).

_Vérifié le 2026-12-08._

**Figure** (en-tête, `---`, puis script du DSL de `geometry-core` — doc :
[dsl-builtins](geometrie/dsl-builtins.md)) — `src/lib/ubumark/__tests__/figure/figure-markdown-to-typst.test.ts` :

````text
```figure
fenetre: 0 ; 4 ; 0 ; 3
---
A = point(1, 1)
```
````

Clés de l'en-tête : `fenetre:` (obligatoire), `taille:`, `description:`, `axes:`, `grille:`,
`papier: quadrillé|pointé` (outil 30, 2026-11-30 : `pointé` dessine un point à chaque nœud au lieu des lignes, à
l'écran — `FigureFrameSvg.gridDots`, rayon gardé sur téléphone — comme au PDF ; exige `grille:`, au plus 40 points par axe (`FIGURE_LIMITS.gridDots` ; la toile dézoomée les retire au-delà) ; nœuds, aimantation,
jugement et messages « en carreaux » sont ceux du quadrillage, figure à compléter comprise —
`figure-papier-pointe.test.ts` ; outil 111, 2026-12-01 : `triangulaire` = points à distance d'un pas de leurs six
voisins, rangées décalées d'un demi-pas (`x = pas·(i + j/2)`, `y = pas·j·√3/2`), `hexagonal` = les mêmes sans le
centre de chaque hexagone (`i − j ≡ 1 mod 3`, l'origine est un point) ; un seul pas, au plus 40 points par rangée et
40 rangées ; coordonnées habituelles (`sqrt(3)/2`). `ubumark/utils/figure-lattice.ts` fait foi pour le dessin
(`FigureFrame.grid.nodes`), l'aimantation (`snapToGrid`, `gridNodesNear`, flèches du clavier : haut / bas = la
rangée voisine) et le jugement « sur un nœud » (`point.ts`, `symmetry.ts`). Figure à compléter sur ce papier :
seulement `point A' = …` (symétrie, rotation de 60° ou 120°…) et `symetrique par …`, outils segment, point,
droite, demi-droite, compas (`assertLatticePaper`, « pas encore sur papier triangulaire ») ; un point attendu
hors du réseau est refusé ; « l'axe est oblique » y devient `SYMMETRY_FLIPPED_LATTICE_FEEDBACK` —
`figure-papier-triangulaire.test.ts`, `figure-lattice.test.ts`, `construction-papier-triangulaire.test.ts`), `graduations:`, et deux réglages qui font passer la figure **dans la toile** (chantier
`figure-et-choix`, lot 6, 2026-10-29) : `deplacable: oui|non` (accent admis) et
`rendu: normal|croquis|mixte`. Le nœud ne porte `interactive: { draggable, renderMode }` que si l'une
des deux clés est écrite (figure stockée : toujours, option `interactive`, fenêtre facultative) —
`src/lib/ubumark/__tests__/figure/figure-reglages-interactifs.test.ts`.

**Figure à manipuler** : `FigureBlock` charge à la demande `FigureCanvasView` quand `deplacable: oui`
ou `rendu:` ≠ `normal` (sinon le SVG statique, rien ne change). Partout à l'écran (énoncé, cours,
fiche, lexique) ; chat élève inchangé (rendu restreint, aucun bloc). Même scène que le statique
(`buildFigureScene` : liste blanche, budgets du bloc), même cadre (`figureViewFromWindow`), repère
`FigureFrameLayer` (séparateur décimal du document) ; noir par défaut → `noir` (couleur du texte).
`GeometryCanvas` en mode `inDocument` : **vue figée** (ni molette, qui fait défiler la page, ni
déplacement de la vue), aucun raccourci clavier sur la page (espace, Ctrl+Z), pas de panneau de
style ; `touch-action: none` seulement si les objets se déplacent. `deplacable: oui` : points, textes
et noms glissent, rien n'est noté ni gardé, bouton « Remettre la figure » (la scène est reconstruite).
`rendu:` seul : toile figée (`role="img"`). **PDF** : figure statique, clés ignorées
(`figure-markdown-to-typst.test.ts`). Gardes : `components/markdown/nodes/__tests__/FigureBlockToile.svelte.test.ts`.

**Pièce déplacée** (`deplacer(…)`, outil n° 70, corrigé d'un découpage-recollement) —
`src/lib/ubumark/__tests__/figure/figure-deplacer.test.ts` : dans le script,
`deplacer(D1, D2, D3, vers=(H1, H2, H3), couleur=…, remplissage=…)`, seul sur sa ligne (hors
affectation ou boucle, sinon `REFUSED_CALLS`) ; le 1er sommet va sur le 1er, etc.
`figure-moves.ts` réécrit l'appel **avant** l'exécution en deux polygones ordinaires : la place de
départ en tirets, sans remplissage, et la pièce à sa place d'**arrivée** avec le style de l'auteur.
Le dessin fixe est donc l'image finale (PDF, toile de `deplacable:`, « réduire les animations »).
La scène porte `moves` (`resolveMoves` : départ et arrivée de chaque pièce, vérifiées superposables),
`figureToSvg` les rend en `svg.moves` (`moveToSvg`) ; `FigureBlockView` joue le déplacement une fois
quand la figure entre à l'écran (`playWhenVisible`, relancé seulement si la figure gagne ou perd ses pièces, pas à chaque largeur), en `transform` du polygone (`moveTransform` : la pièce glisse, puis tourne), puis montre un bouton « Rejouer » (« Jouer » tant qu'elle n'a pas joué : figure trop haute pour être vue aux trois cinquièmes) ; lecture interrompue → pièce à l'arrivée. « Réduire les animations » suivi en direct (`prefersReducedMotion`). La pièce est retrouvée par un nom réservé (`__deplacer_piece_<n>`), jamais écrit. Pièce plate, pièces non superposables (chaque distance à 0,5 % près, au moins 0,003), ou qu'il faudrait retourner (sens du plus grand triangle de sommets) : erreur d'auteur, figure non dessinée (retournement refusé par David le 2026-11-30). Exemple dans la fiche
du catalogue (`block-catalog/figure.ts`, « Une pièce découpée qui va à sa place »).

**Figure à compléter** (case « figure » d'une question : la figure de départ que l'élève complète) —
`src/lib/ubumark/__tests__/construction/construction-parser.test.ts` :

````text
```figure-a-completer
fenetre: 0 ; 10 ; 0 ; 6
outils: droite
verifier: droite_par A ; B
---
A = point(1, 2)
B = point(7, 2)
C = point(4, 5)
```
````

Même en-tête et même langage que ` ```figure `, plus trois lignes propres, lues par
`construction-parser.ts` (`readConstructionHeader`) puis effacées avant le parseur de figure (numéros
de ligne gardés) : `outils:` (`CONSTRUCTION_TOOLS` : `droite`, `segment`, `point`, `equerre`, `compas`, `report`, `rapporteur`, `regle` (la règle graduée, ADR 0036), `noms` et `codes` (outil n° 86, seulement pour `verifier: codes`, refusés dans une figure de travail) ; un seul pour
`droite_par`, `carre`, `rectangle` ; plusieurs = une palette ; absent : celui de la vérification,
`CHECK_TOOL`, ou, sans `grille:` (ou `grille: non`), les instruments pour `point` et `symetrique` (et
pour `droite`, quadrillage ou non, sans `report` sur quadrillage (`LINE_GRID_TOOLS`, `outils: report` y est refusé) ; pour `cercle`, `triangle`, `angle` et `segment`, refusés sur quadrillage, sauf le cercle `cercle(O, passant=A)` et les triangles rectangle et à reproduire (palette Segment) ; un cercle de centre donné reçoit `centeredCircleTools` : le compas, plus le report pour `rayon=distance(D, E)`, la règle graduée et le compas pour `rayon=4 cm`),
`PLAIN_PAPER_TOOLS` ; sans quadrillage, une palette sans `equerre`, `compas`, `report`, `rapporteur` ni `regle` est refusée), `verifier:` (obligatoire, une par ligne ; `CONSTRUCTION_CHECK_KINDS` : `droite_par P ; Q`,
`carre A ; B`, `rectangle A ; B ; C` (sur papier uni, cotés : `carre A ; B ; C ; D`,
`rectangle A ; B ; C ; D : BC = 3 cm`, chantier `regle-graduee`, PR 6 : quatre sommets, C et D absents de la
figure, palette Segment · Équerre · Règle graduée exactement, seul dans la figure, quadrillage refusé ;
sans équerre, `rectangle A ; B ; C ; D : AB = 4 cm ; AC = 6 cm`, chantier `rectangle-sans-equerre` : le
côté [AB] et la diagonale [AC] dans n'importe quel ordre (`BA`, `CA` admis), au mm près, le côté plus
court que la diagonale, [AC] tracé dans la figure à la longueur écrite, B et D absents, palette Segment ·
Compas · Règle graduée exactement, seul dans la figure, quadrillage refusé ; reconnu aux deux longueurs
ou à une longueur nommée autre que [BC], `readDiagonalRectangle`),
`losange A ; B ; C ; D : AB = 5 cm ; AC = 8 cm` ou `losange A ; B ; C ; D : DAB = 60` (outil n° 106,
`readLosange` : le côté [AB] et la diagonale [AC] dans n'importe quel ordre, au mm près, le côté plus long
que la moitié de la diagonale ; ou l'angle en A, `BAD` admis, de 1° à 179° ; palette `losangeTools`
exactement, seul dans la figure, quadrillage refusé),
`symetrique par d` / `symetrique A ; B ; C par d` (`symétrique`
accentué admis ; `d` = droite, segment ou point nommé, le centre d'une symétrie centrale ; sans liste de
points, les droites, demi-droites et cercles visibles se transforment aussi, outil n° 1 : leur outil — `droite`,
`demidroite`, `compas` — exigé dans `outils:` par `assertSymmetry`, et sur quadrillage la Règle et le Compas
de l'écran vont aux nœuds dans un symétrique, `symmetryImage` de `FigureACompleterView`) — un seul carré,
rectangle ou symétrique, jamais mêlé à `droite_par` ; `translation de A vers B` / `translation E ; F ; G de A
vers B` (outil n° 1, § 1b, `TranslationCheck`, `readTranslation`, `translationError` : A et B différents,
deux points listés au moins ; seule dans la figure, sur quadrillage, au segment seul ; juge
`questions/construction/symmetry.ts`) ; `point A' = <expression>`, outil point, une ligne par
point à placer, expression du langage des figures au plus 200 caractères, nom unique (sur papier uni,
`rotation(A, centre=O, angle=50)`, outil n° 71a : `rotationOf`, `plainPaperPointTools` ajoute le rapporteur à la
palette déduite et `outils:` l'admet ; angle entier de -180 à 180 sauf 0, O et A visibles, rapporteur posé en O sur [OA) dans la fenêtre (`protractorWindowError`, `protractorFits`, sauf à 180°), `rotationSupportError` ; refusée dans une figure composée (`compositeCoherenceError`) ;
messages `rotationSenseFeedback`, `rotationAngleFeedback`, `rotationDistanceFeedback` ; correction [OA], [OA']
codés et arc de l'angle, papier uni seulement ; `homothetie(A, centre=O, rapport=1.5)`, outil n° 71b : `homothetyOf`,
`plainPaperPointTools` ajoute la règle graduée, `outils:` l'admet sur papier uni seulement ; rapport ni 0 ni 1, O et A
visibles, OA et OA' sur un millimètre et sur la règle, `homothetySupportError` ; refusée dans une figure composée ;
messages `homothetyAlignedFeedback`, `homothetySideFeedback`, `homothetyDistanceFeedback` ; correction [OA], [OA']
en pointillés ; `translation(M, vecteur=(A, B))`, outil n° 71c : `translationOf`, 4e sommet du parallélogramme ABM'M,
`report` exigé dans `outils:` sur papier uni ; A, B, M visibles, M hors de (AB), `translationSupportError` ; refusée
dans une figure composée ; messages `translationDirectionFeedback` et `crossedParallelogramFeedback` (ABM'M) ;
correction [AM], [BM'], [MM'] en pointillés, côtés opposés codés) ; `droite m = <expression>`,
même forme, une droite à construire, jamais mêlée à une autre vérification hors d'une figure composée (`bissectrice(A, O, B)`, lot 9 : `bissectriceOf`, la seule droite qui admet le rapporteur dans `outils:` ;
`perpendiculaire(A, d)` / `parallele(A, d)`, outil n° 40 : `throughLineOf`, sur papier uni `equerre` exigé dans `outils:` ;
médiatrice et `point M = milieu(A, B)`, outil n° 38 : `rulerMidpointOf`, `regle` admise dans `outils:` sur papier uni
seulement, avec `point` et `equerre` pour la médiatrice ; l'écran aimante alors le Point aux graduations de la règle posée) ; `cercle c = <expression>`, de même,
un cercle à construire sur papier uni (cercle circonscrit), ou de centre donné (`cercle(O, passant=A)`, aussi
sur quadrillage ; `cercle(O, rayon=distance(D, E))`, papier uni, `report` exigé dans `outils:` ;
`cercle(O, rayon=4 cm)`, papier uni, palette `regle, compas` exactement, mêlé seulement à d'autres
cercles (ou dans une figure composée), longueur au mm près et plus de 0 (`rulerCircleError`) ; lecture : `centeredCircleOf`) ; `triangle ABC : AC = u ; BC = v`, trois sommets d'une lettre, les
longueurs de [AC] et [BC] (dans n'importe quel ordre, `CA` admis) par un segment nommé ou deux points
(`AC = AB`), un triangle à construire sur papier uni, seul, palette Segment · Compas · Report · Règle ; ou
un angle par trois lettres, le sommet A ou B au milieu (`triangle ABC : CAB = 40 ; ABC = 65`, somme < 180 ;
`triangle ABC : AC = u ; CAB = 40`, l'angle au bout du côté donné ; `triangle ABC : CAB = 40 ; ACB = 75`,
l'angle en C avec un angle en A ou en B, l'autre calculé par le parseur, `thirdAngle`, outil n° 1, § 1c), palette `triangleTools` (Rapporteur ·
Règle · Segment, plus Report · Compas avec une longueur) ; ou le triangle rectangle (n° 20) : un angle de 90°
(`rightAngleOf`), seul ou avec la longueur du côté qui le porte (`triangle ABC : CAB = 90 ; AC = u`) ou de
l'hypoténuse (`CAB = 90 ; BC = 5 cm` ou `BC = w`, `hypotenuseOf`, outil n° 96 : papier uni seulement, palette
Segment · Équerre · Compas · Règle graduée en cm, Segment · Équerre · Report à reporter), palette
Segment · Équerre (· Report) sur papier uni, Segment seul sur quadrillage, où la longueur s'écrit
`AC = 3 carreaux` (`TRIANGLE_SQUARES_REGEX`, unité obligatoire, 1..50, `TriangleLength.squares`) ou par deux
points ; ou, sur papier uni, en cm (`AC = 4 cm`, `TRIANGLE_RULED_REGEX` lue par `readLengthText`, au mm
près, `TriangleLength` `{ length, unit }`, chantier `regle-graduee`, PR 4), palette Segment · Équerre ·
Règle graduée ; les cm aussi hors du triangle rectangle, sur papier uni (chantier `triangle-cote-cm`) :
`triangle ABC : AC = 4 cm ; BC = 5 cm`, palette Segment · Compas · Règle graduée, et
`triangle ABC : CAB = 50 ; AC = 4 cm`, palette Segment · Rapporteur · Règle graduée · Compas ; refusés :
l'hypoténuse sur quadrillage, 90° avec un autre angle, `AC = u` sur quadrillage, les carreaux sans quadrillage ou hors du
triangle rectangle, les cm sur quadrillage ou mêlés à un segment à reporter ; ou le triangle à
reproduire sur quadrillage (outil n° 47) : `triangle ABC : reproduit DEF`, seule donnée, le modèle DEF
(trois lettres différentes, aucune commune avec ABC ; `TriangleCheck.model`), `grille:` exigée, palette
Segment seule (`triangleTools`) ; B présent dans la figure = [AB] tracé, sinon l'élève trace les trois côtés ;
`angle AOy = 50`, un point du côté donné, le sommet, le nom du côté à tracer, une mesure entière de 1 à 179
(`°` admis), un angle à construire sur papier uni, seul, palette Rapporteur · Segment ; `mesure AOB`, trois
points dont le sommet au milieu, un angle à mesurer sur papier uni, seul, le rapporteur seul (suivi de
`, rapporteur posé` : déjà posé sur le premier côté nommé, figé, `outils:` refusé) ; le rapporteur
refusé ailleurs, sauf dans un triangle à angle donné (pas l'angle droit, à l'équerre), une bissectrice, l'image d'un point par une rotation sur
papier uni ou un triangle suivi de la mesure d'un angle ;
`segment AB = 6 cm` (aussi `5 cm 3 mm`, `5,3 cm`, `72 mm`, au millimètre près, plus de 0), A un point de la
figure, B le nom de l'autre bout, un segment à tracer à la règle graduée sur papier uni, seul, palette
Règle graduée · Segment ; suivi de `sur [Ax)`, le long de la demi-droite x d'origine A de la figure ;
`segment AB = DE + EF + FD sur [Ax)` (outil n° 83, `SegmentSumCheck`, kind `segment_somme`, `readSegmentSum`) : des
segments à reporter bout à bout au compas sur [Ax) (deux au moins, chacun par deux lettres différentes, sans B ;
`sur [Ax)` obligatoire), seul, papier uni, palette Report · Segment (les deux exigés, rien d'autre : ni règle
graduée ni compas) ;
`mesure AB` (n° 26, `SegmentMeasureCheck`, kind `mesure_segment`), deux points, un segment tracé à mesurer à la
règle graduée sur papier uni, seul, la règle graduée seule, longueur en cm entiers (suivi de `en mm` : en mm
entiers ; `en cm` admis ; autre suite refusée ; `verifier: mesure_segment` refusé, on écrit `mesure AB`) ; la règle graduée
refusée ailleurs ; **triangle puis mesures** (outil n° 97, `triangleMeasuresOf`, `triangle-measures.ts`) :
`triangle ABC : … · mesure MC · mesure ACB` (« · » sépare les vérifications d'une ligne), un seul triangle de
papier uni d'abord, puis une à trois mesures (`mesure_segment` en cm décimaux ou `en mm`, `mesure` d'angle sans
`rapporteur posé`) sur des points visibles ou le sommet C ; palette du triangle plus la règle graduée et le
rapporteur (`triangleMeasureTools`, posés pour mesurer, jamais notés) ; réponse : les tracés puis une `mesure(…)`
par case (`splitMeasuredAnswers` / `serializeMeasuredAnswers`) ; le triangle jugé d'abord, puis chaque mesure
calculée sur le C de l'élève (`studentVertexOf`), arrondie au mm (au degré), juste à 1 mm (1°) près ; à la
correction, le segment mesuré en pointillés avec sa longueur, l'angle codé de sa mesure ; énoncé masqué
`verifier: ? · mesure MC` ; **figure composée** (outil n° 45, `isCompositeFigure`) : plusieurs `verifier:` de
familles différentes, toutes parmi `segment AB = 6 cm`, carré / rectangle cotés, `segment [AC]` (kind
`segment_par`, le segment qui joint deux points, refusé hors d'une figure composée), `cercle` et `point`
(`compositeFamilyOf`), font un programme de construction, une étape par ligne ; papier uni et `outils:`
exigés ; chaque étape passe la cohérence d'une vérification seule, avec les outils de `outils:` qui lui
servent (`compositeStepTools`) ; un outil qui ne sert à aucune étape est refusé ; un mélange avec une autre
famille (mesure, angle…) garde son message « ne se mêle pas ») ; outil n° 98 : le `triangle` à construire de
papier uni (pas le triangle à reproduire) entre dans une figure composée, son C repris aux étapes d'après
(`compositeBuiltNames`) ; l'angle droit seul (`CAB = 90`, C pas fixé) y est refusé s'il est suivi d'une étape ; outil n° 99 : la `droite` à construire
(médiatrice, bissectrice, perpendiculaire, parallèle) entre dans une figure composée, papier uni, et
`point O = intersection(m, m')` reprend les droites des étapes d'avant par leur nom
(`namedLinesIntersectionOf`, `resolveNamedLines` ; une droite d'une étape d'après est refusée, deux
étapes du même nom aussi) ; outil n° 85 (`RayThroughCheck`,
`PointOnCheck`) : `droite_par A ; B` entre dans une figure composée, `demidroite [CD)` (kind
`demidroite_par`, `readRayThrough`, outil `demidroite` exigé) et `point F sur (AB) hors de [AB]` (kind
`point_sur`, `readPointOn` : `(AB)`, `[AB]`, `[AB)`, `(AB]` refusé, « hors de … » facultatif ; quadrillage
et outil `point` exigés) n'existent que dans une figure composée (seuls, ils en font une d'une étape) ; une
figure composée faite seulement de `droite_par`, `segment [AC]`, `demidroite`, `point` et `point … sur` se
prend sur quadrillage (`isGridComposite`). À l'écran, l'outil Demi-droite trace de l'origine au bord de la
fenêtre (`clipLineToWindow`), touchers aux nœuds sur quadrillage ; `arc(A, O, B)` (outil n° 84, `ArcCheck`, `readArc`) : l'arc de centre O de A à B, sens trigonométrique comme
`arc(A, O, B)` du langage des figures, une ligne par arc, seul dans la figure (ni mêlé à une autre vérification ni dans une figure
composée), quadrillage ou papier uni, palette déduite `compas` ; refusés : A = B (renvoi vers `cercle(O, passant=A)`), un centre
égal à un bout, le même arc deux fois ; dans une question d'arcs, le Compas trace des arcs à l'écran (`FigureACompleterView.svelte`,
`trackArc` et `snapArcEnd` de `drawing.ts`) : le centre, le départ, puis l'arc suit le pointeur (`pointermove`, `touch-action: none`
pendant l'arc) et un toucher sur l'arrivée, aimantée sur le cercle (nœud ou point de la figure), le trace ; un tour complet trace le
cercle ; sans mouvement, l'arc le plus court ; au clavier, les flèches du quadrillage ou les boutons « ↺ 15° » / « 15° ↻ » font tourner la mine, `turnArc` ; repiqué au centre d'un arc
déjà tracé, le départ s'aimante au bout de cet arc ou sur son cercle, `resumeArcStart`, pour reprendre un arc levé en chemin) ; `colorier disque(O, rayon=3 cm)` (outil n° 82, `RegionCheck`,
`readRegion`) : le disque de centre donné à colorier, `sauf disque(…)` (couronne, même centre, rayon plus petit donné de la même
façon) puis `dans polygone(A, B, C, D)` facultatifs, seul dans la figure ; palette exactement celle du cercle plus `colorier` (le
pot de peinture, `regionTools`), rayon en cm sur papier uni seulement (`regionError`) ; `codes AB = AC ; angle droit A` (outil n° 86, `CodesCheck`, `readCodes`, `codesError`) : les faits de l'énoncé sur un polygone tracé, séparés par `;` — une égalité de côtés (`AB = AC = BC`, crochets admis, sommets d'une lettre, chaque côté dans une seule égalité, trois égalités au plus) une égalité d'angles (outil n° 91, `angle B = angle C`, `angle en B` admis, chaque angle dans une seule égalité, trois au plus, jamais aussi en `angle droit`) ou un angle droit (`angle droit A`, `angle droit en A`) ; un angle se nomme aussi par trois lettres, le sommet au milieu (outil n° 92, `angle droit AHB`, `angle BAD = angle DAC` ; `AHB` et `BHA` sont le même angle, trois sommets différents) ; ou, seule sur la ligne (jamais mêlée à d'autres faits), la construction d'un symétrique (outil n° 94, `codes symetrique A ; B par d`, `symétrique` admis, un à trois points d'une lettre, différents, `symmetric` de `CodesCheck`, palette `codes` seule : les noms sont donnés ; garde de l'auteur : l'axe une droite tracée de la figure, chaque `segment(A, A')` tracé, A hors de l'axe, A' son symétrique) ; une seule ligne, seule dans la figure, quadrillage ou papier uni, palette `noms` et / ou `codes` (rien d'autre ; absente : `codes`) ; la garde de l'auteur (`assertCodes`) exige chaque côté nommé tracé, chaque angle droit ou angle d'une égalité un coin de la figure (`codesCorners`) : d'une lettre, le seul coin d'un sommet (« le sommet H a plusieurs coins ; nommer l'angle par trois lettres »), de trois, deux côtés tracés voisins autour du sommet (un pied posé sur un côté le coupe en deux ; angle plat ou coupé par un autre côté refusé), un coin écrit une seule fois (`A` et `DAB`), chaque fait vrai sur le dessin (longueurs à 1,5 % près, angles à 1,5°), et, avec `noms`, des sommets d'une lettre majuscule et aucun autre point visible (son nom serait caché) ; le point où se croisent deux segments est un sommet s'il est le bout d'un côté tracé (`segment(O, C)`) ; l'écran est `FigureCodesView.svelte` (chargé par `FigureBlock` à la place de `FigureACompleterView`) : outil Noms, les noms des points cachés (`hidePointLabels` de `FigureBlockView`, et du PDF), l'élève touche une lettre puis un sommet (écrite au milieu du plus grand vide entre les côtés, `codesNameHeadings`) ; sans l'outil Noms, les noms de la figure s'écrivent de même, arrondis au côté `etiquette=` le plus proche, hors d'un coin que la correction code s'il reste un autre vide (`codesNamePositions`, `withLabelPositions`, à l'écran et au PDF ; un `etiquette=` de l'auteur garde sa place, chantier `etiquettes-codes`) ; outil Codes, toucher un côté fait 1, 2, 3 traits puis rien, toucher un coin fait tourner petit carré, 1, 2, 3 petits arcs, puis rien, un bouton par coin au sommet de plusieurs coins (outil n° 92, plus loin du sommet dans un coin étroit) ; à la correction, les noms et les codes attendus seuls (`codesSolution`) ; `pave A ; B ; C ; D ; E` (outil n° 102, `PaveCheck`, `readPave`, `paveError`) : la perspective cavalière d'un pavé à compléter, la face de devant ABCD et le bout de la fuyante [AE], `; F ; G ; H` facultatifs (les noms du fond, `back`, absents de la figure), `pavé` admis, seul dans la figure, sur quadrillage, au segment seul (interrupteur Trait plein · Tirets à l'écran, juge `questions/construction/pave.ts`) ; et `case: N`, posée
par le générateur de questions ; deux clés posées par une série d'automatismes seulement (outil 112) :
`solution: oui` (corrigé : la construction attendue dessinée, jamais avec `case:`, refusée dans une
figure de travail, `ConstructionSpec.solution`) et `vraie-grandeur: oui` (`realSize`). Deux clés font une **épure** (chantier `epures-achras`) : `gestes: 3`
(le budget, 1 à 20) et la solution de l'auteur, une ligne `tracer:` par trait (`c = cercle(A, passant=B)`,
`c = cercle(O, rayon=distance(A, B))` pour un report, `d = droite(P, Q)`, `s = segment(P, Q)`), plus une par
croisement nommé (`P = intersection(c, d, 1)`, qui ne compte pas) : `ConstructionSpec.epure`, `epureTraceOf`. Une ligne
`nommer: P, R` (facultative) donne les points que le texte de la correction cite : croisement ou point caché,
marqué et nommé au corrigé seulement (écran et PDF, `correctionPoints`) ; refusé s'il est déjà visible, s'il est
la réponse ou s'il tombe sur un point visible (`assertNamedPoints`).
Refusées (`epureErrors`) : solution absente ou d'un autre nombre de traits que `gestes:`, outil hors de
`EPURE_TOOLS` (règle, segment, compas, report, point), quadrillage, plus d'une vérification ou une autre que
`droite`, `point`, `cercle`, `triangle`, `regulier`, figure de travail. `regulier 4 sur A ; B` (de côté [AB], tracé) et `regulier 6 dans O ; A`
(inscrit, centre O, sommet A), 3, 4 ou 6 côtés (`RegularCheck`, `readRegular`), n'existent que dans une épure. Dans une épure, `droite` et `point` admettent toute
expression du langage des figures, imbriquée comprise (`droite t = perpendiculaire(A, droite(O, A))`). Le nœud est un nœud **`figure`** qui porte `construction`
(`ConstructionSpec`, `types/construction.ts`) : partout où une figure s'affiche (écran, PDF, listes),
le bloc s'affiche comme sa figure de départ (au PDF, une figure à `mesure AB` ou à `vraie-grandeur: oui` est imprimée à l'échelle 1 unité = 1 cm quand elle tient dans la place disponible, sinon réduite comme les autres : `atRealScale`, `figure-typst.ts`). Corrigé dessiné (`solution: oui`, outil 112) : à l'écran, `FigureBlock` ouvre la vue de correction comme `showSolution` ; au PDF, `figure-correction-typst.ts` dessine ce que montre la correction de l'écran (mêmes `solution*` de `drawing.ts`, mêmes étapes, `questions/construction/correction-steps.ts`) — la réponse en vert plein, les traits de construction en tirets fins (« une construction possible »), les codages en vert, un segment de longueur donnée avec son bout nommé et sa longueur ; ni règle ni rapporteur posés ; découpé à la fenêtre (`clippedOverlay`). Dans un item de liste, le bloc est lu comme une figure (`parseConstructionFigureContent`), jamais comme du code. Le repérage est celui de ` ```figure `
(`isFigureBlockStart` reconnaît les trois mots, figure de travail comprise ; ` ```construction ` n'ouvre rien : le mot désigne les constructions animées, voir [CONTEXT.md](../../CONTEXT.md) « Figure à compléter ») ; l'éditeur riche rend le bloc à son mot
(`figureFence`, `markdown-import.ts`). Jugement : [questions](questions.md) (case « figure »). Fiche
de l'aide à l'écriture : `block-catalog/figure-a-completer.ts` (`/aide-ecriture/blocs/figure-a-completer`).

**Figure de travail** (` ```figure-de-travail ` : l'élève peut tracer pour vérifier, rien n'est
noté) : mêmes lignes que la figure à compléter sauf `verifier:`, refusé avec sa ligne
(`WORK_FIGURE_CHECK_MESSAGE`) ; `outils:` absent → `droite`. `readConstructionHeader(source, { work: true })`
rend `construction: { tools, checks: [], work: true }` ; `isConstructionBlockStart` reconnaît les deux
mots, `isWorkFigureBlockStart` celui-ci ; `deplacable:` et `rendu:` y sont refusés, comme dans une figure
à compléter (« une figure de travail ne se déplace pas », option `construction` de `parseFigureContent`).
Écran, PDF (figure de départ), éditeur riche (`figureFence`) : comme la figure à compléter. Jugement
(aucun) et correction : [questions](questions.md). Fiche : `block-catalog/figure-de-travail.ts`.
Gardes : `questions/__tests__/figure-de-travail.test.ts`, `figure-a-completer-typst.test.ts`,
`construction-bloc.test.ts`.

_Vérifié le 2026-12-08._

**Statistiques** — `src/lib/ubumark/__tests__/stat-chart/markdown.test.ts` sauf mention :

````text
```barres            ```circulaire      ```histogramme       ```loi
titre: Sports        Bus = 14           [0 ; 10[ = 12        X = 1 ; 2
Football = 12        Vélo = 6           ```                  P = 1/2 ; 1/2
Danse = 7            ```                                     ```
```
````

- ` ```barres ` **empilées** (outil 114, 1re statistiques 5-110, 5-137 ; phase 0 validée le
  2026-12-02) : `couches: Loyer ; Courses ; Loisirs` (de bas en haut, 2 à 4,
  `STAT_CHART_LIMITS.layers`) puis une ligne par barre, une valeur par couche
  (`2021 = 600 ; 300 ; 100`) ; `couches:` avant ou après les données. Nœud : `spec.layers`
  (`{ names, values[barre][couche] }`), `data[i].value` = total de la barre (axe, `axe:` écrit).
  Refus situés (`checkLayers`) : nombre de valeurs ≠ nombre de couches (« 2024 : 3 nombres
  attendus (Loyer ; Courses ; Loisirs), 2 reçus »), plusieurs nombres sans `couches:`, une seule
  couche, pourcentages dont une barre ne fait pas 100 %, effectifs et pourcentages mélangés, avec
  `placer:` / `axe: à choisir`, `données:`, `indicateurs:`, `afficher:`. Scène
  (`buildStackedBarScene`) : un `SceneBar` par morceau non nul (`layer`, `base` = bas du
  morceau), `BarScene.layers` (`SceneLayer` : nom, teinte, motif `plein` · `obliques` ·
  `horizontales` · `croisillons`) ; couche du bas dans la teinte de `couleur:`, les autres dans
  `LAYER_COLORS` sans doublon ; une couche à 0 n'a pas de morceau, la légende la garde.
  `valeurs: oui` écrit chaque morceau en son milieu, jamais le total ; un morceau de moins de 12 px
  (`LAYER_VALUE_MIN_PX`) n'écrit pas sa valeur, qui chevaucherait la voisine. Total d'une barre
  arrondi au millionième (2,2 % + 85,9 % + 11,9 % = 100, pas 100,00000000000001 refusé par `axe:`).
  PDF : légende dans le bloc insécable du dessin. Description accessible
  « Diagramme en barres empilées : 2021 — Loyer 600, Courses 300, Loisirs 100 ; … ». Écran
  (`StatChart`, `.stat-couche`, un `<pattern>` par couche hachurée, légende sous le dessin) et
  PDF (`stackedBarsTypst`, `tiling` par couche, valeur sur pastille blanche) lisent la même
  scène — `src/lib/ubumark/__tests__/stat-chart/barres-empilees.test.ts`, rendu
  `StatChart.svelte.test.ts` (« barres empilées »).
- ` ```circulaire ` en **demi-disque** (outil 88, 5-111, 5-113) : `forme: demi-disque` (défaut
  `disque`, nœud : `spec.pieShape`, absent pour le disque) — diagramme semi-circulaire, diamètre en
  bas, secteurs de gauche à droite par le haut (scène : de 270° à 450° depuis midi, `PieScene.half`),
  chaque secteur fait sa part de 180° (`étiquettes: angles` → « Bus — 84° »). Repères extérieurs
  gardés au-dessus du diamètre sans se chevaucher (`spreadHalfOutsideMarkers`) ; nom accessible
  « Diagramme semi-circulaire » ; écran (`StatChart`, dessin coupé sous le diamètre) et PDF lisent la
  même scène. `forme:` hors ` ```circulaire ` refusé —
  `src/lib/ubumark/__tests__/stat-chart/demi-disque.test.ts`.
- ` ```circulaire ` sur téléphone : le disque rétrécit avec son cadre (`.stat-disque`, sans largeur minimale : il ne porte que
  des repères), par exemple dans une proposition de choix ; les autres graphiques gardent 300 px au moins et défilent.
- ` ```circulaire ` avec **`étiquettes: fractions`** (outil 44, CM2-124, CM2-158) : la légende écrit
  la part de chaque catégorie, part ÷ total, irréductible et exacte (`exactShares` : 2 sur 10 → 1/5,
  35 % → 7/20 ; 0 et 1 en entier). `SceneLegendItem.fraction` (`{ num, den }`) porte la fraction en
  étage : écran (`StatChart`, `.stat-fraction`, « 1/5 » pour les lecteurs d'écran), PDF
  (`$display(frac(1, 5))$`) ; `text` garde « Orange — 1/5 », la description « Orange 1/5 ». Le numéro reste dans la
  part ; disque et demi-disque — `src/lib/ubumark/__tests__/stat-chart/etiquettes-fractions.test.ts`.
- ` ```loi ` donnée par un tableau (`X = …`, `P = …`) avec **`probabilités:`** (K12c du chantier
  calculatrice, 2026-12-06) : `P(X = a)`, `P(X ⩽ a)`, `<`, `⩾`, `>`, `P(a ⩽ X ⩽ b)` ; somme exacte
  des probabilités des valeurs voulues, écrite comme E(X) sous le tableau (`P(X ⩾ 2) = 1/2 = 0,5`,
  0 hors du tableau), après E, V, σ. Parseur : `parseTableQuery` → `LawData.tableQueries`
  (`TableQuery`, bornes telles qu'écrites) ; scène : `tableQueryLines`, valeurs sans arrondi dans
  `indicatorValues`. Refusées : « sachant que », valeur absolue, autre forme (le message dit les
  formes prises en charge), et avec une probabilité « ? » —
  `src/lib/ubumark/__tests__/stat-chart/loi-tableau-probabilites.test.ts`.
- ` ```loi ` des lois post-bac (chantier lois-post-bac, PR L1b, 2026-12-06) : `X ~ P(3)` ou
  `Poisson(3)` (tableau de 0 à max(10, ⌈λ + 4√λ⌉) puis « … », `jusqu'à:`, caché au-delà de
  k = 30 comme la binomiale, `LawData.poisson`), `T ~ T(10)` ou `Student(12,4)`, `K ~ χ²(4)`,
  `khi2(4)`, `khideux(4)` (lois à densité, `density.law.family` `student` / `chi-squared` ; courbe
  du khi-deux coupée en haut pour ν < 2, mention `chartNote` sous la courbe à l'écran et dans le
  PDF), `X ~ B(n ; p)` jusqu'à n = 10⁶ (`LawData.binomialFloat` au-delà de 1000 : flottants, sans
  tableau ; `intervalle:` et `seuil:` en flottants depuis la PR L1c). Probabilités loin du centre : « ≈ 6,2 × 10⁻¹⁶ »,
  « < 10⁻³⁰⁰ », « ≈ 1 (l’événement contraire…) » ([statistiques.md](statistiques.md), point 10).
  Pas de ` ```simulation ` de ces trois lois (refus) —
  `src/lib/ubumark/__tests__/stat-chart/lois-post-bac.test.ts`.
- ` ```loi ` des lois à densité du lot 4 (chantier lois-post-bac, PR L4b, 2026-12-08) :
  `F ~ F(3 ; 20)` ou `Fisher(3 ; 20)`, `G ~ Γ(2 ; 3)` ou `gamma(2 ; 3)` (forme, intensité),
  `Y ~ Bêta(2 ; 5)` ou `beta(2 ; 5)` — « ; » ou « , » suivie d'une espace entre les deux
  paramètres (`density.law` : `{ family: 'fisher' | 'gamma' | 'beta', first, second }`,
  `hasTwoParameters`). Scène : `buildTwoParameterScene` ; cadre `twoParameterFrame` (quantiles
  0,1 % et 99,9 %, Fisher coupée à 20 fois sa médiane, Bêta dans [0 ; 1]), 240 points de courbe ;
  une courbe infinie au bord (`twoParameterInfiniteEdges`) est coupée au haut du cadre par la
  gauche, la droite ou les deux (Bêta en U), mention `chartNote`. « E(F) n’existe pas pour
  d₂ ⩽ 2 », « V(F) … d₂ ⩽ 4 ». Refus : paramètre nul, négatif ou au-delà de 10⁶, Γ ou F au
  paramètre si petit que la masse est collée à 0 avec `diagramme: oui` (bord droit du cadre
  sous 0,5 : `twoParameterFrameHigh`, la même borne que le cadre), ` ```simulation ` —
  `src/lib/ubumark/__tests__/stat-chart/lois-lot4.test.ts`.
- ` ```loi ` de la loi hypergéométrique (PR L4b-H, 2026-12-09) : `X ~ H(32 ; 4 ; 5)` ou
  `Hypergéométrique(32 ; 4 ; 5)` (`LawData.hypergeometric` : `population`, `successes`,
  `draws`, `queries`, `chart`). `checkHypergeometric` reprend le chemin de la loi uniforme
  discrète (`probabilités:` exactes, `P(A | B)`, `masquer:`) ; `seuil:`, `intervalle:`,
  `jusqu'à:` et ` ```simulation ` refusés. Scène `buildHypergeometricScene` : tableau et bâtons
  exacts, titre « H(10 ; 10 ; 5), X = 5 à coup sûr » quand une seule valeur est possible ;
  quantiles par `hypergeometricAdapter` ; somme par `finiteOf` (`law-sum.ts`). `approximation: B`
  (`law-approximation.ts`) : B(n ; K/N), bâtons hachurés de 0 à n (`approximationWindow`), la
  condition n ⩽ N/10 dans l'annonce ; un événement impossible ou certain sous H garde sa ligne sous B
  (`approximationLines`, `withoutReplacement`, L4b-H-bis) — `src/lib/ubumark/__tests__/stat-chart/hypergeometrique.test.ts`.
- ` ```loi ` avec un **quantile** dans `probabilités:` (chantier lois-post-bac, PR L1c,
  2026-12-06) : `P(X ⩽ ?) = 0,95`, `<`, `⩾`, `>`, ou `P(? ⩽ X ⩽ ?) = 0,95` (deux « ? », même
  risque de chaque côté) ; toutes les lois, la loi donnée par un tableau comprise. Parseur :
  `parseQuantile` → `LawData.quantiles` (`LawQuantile`, place parmi les autres probabilités) ;
  scène : `law-quantile-scene.ts` (`quantileAnswers`, lignes rangées à leur place). Le premier
  quantile, s'il ouvre `probabilités:` et sans `aire:`, est dessiné (`quantileDrawn`) : l'aire de
  p sous la courbe et une flèche de « 0,95 » vers a (`DensityScene.quantile`), ou les bâtons de
  l'événement en couleur et une flèche sur k (`SceneBar.mark`), à l'écran et dans le PDF.
  Refusés : `=` (« un quantile se cherche avec ⩽, <, ⩾ ou > »), un seul « ? » dans un
  encadrement, p hors de ]0 ; 1[, une autre variable —
  `src/lib/ubumark/__tests__/stat-chart/quantiles.test.ts`.
- ` ```loi ` avec une **approximation** (chantier lois-post-bac, PR L1d, 2026-12-06) :
  `approximation: N` (loi normale de même espérance et même variance), `approximation: P` (loi
  de Poisson de même espérance), une loi écrite (`N(30 ; 20)`, `P(λ)`, `T(ν)`, `χ²(ν)`), ou celle
  d'une variable (`Z ~ N(0 ; 1)`, écrite par `.approcher T par Z`). Parseur : `parseApproximation`
  (`utils/law-approximation.ts`) → `LawData.approximation` (`LawApproximation`, paramètres écrits
  en entier, décimal si la loi l'est, sinon fraction : `N(0 ; 5/4)` pour T(10)). Scène : une ligne
  « Approximation : N(30 ; 21), même espérance et même variance que X » avant les probabilités,
  puis sous chacune « avec N(30 ; 21) : ≈ 0,138, écart ≈ 0,026 » et, d'une loi à valeurs
  entières vers une loi à densité, « avec N(30 ; 21) et la correction de continuité :
  P(X ⩽ 25,5) ≈ 0,163, écart ≈ 7,5 × 10⁻⁵ » (`approximationLines` ; l'événement relu en entiers
  est écrit quand il change, P(X = 30) vaut 0 sans correction). Avec `diagramme: oui` : les
  bâtons de la loi exacte sur μ ± 4σ (60 au plus, sinon aucun dessin ; une valeur écrite sur
  cinq au-delà de 20) et la courbe par-dessus (`BarScene.overlay`), ou deux séries de bâtons
  pour la loi de Poisson ; une loi à densité garde sa courbe, l'autre en pointillés
  (`DensityScene.second`, l'axe vertical monte à la plus haute) ; légende des deux lois, à
  l'écran et dans le PDF. Mention dessous (`LawScene.chartNote`, `approximationWindowNote`,
  L1d-bis) : de chaque côté coupé, « valeurs au-delà de 23 non représentées (P(X > 23) ≈ 0,006) »
  (« en deçà de 11 », P(X < 11)) ; plus de 60 valeurs : « trop de valeurs à dessiner (63) :
  seules les probabilités sont données », écrite sans dessin. Refus : loi déjà normale ou de Poisson, loi à densité par une loi
  discrète, espérance ⩽ 0 pour P, V(T) inexistante, loi donnée par un tableau (pas encore) ou
  somme calculée hors famille (« pas encore pour la loi de S = X + Y… ») —
  `src/lib/ubumark/__tests__/stat-chart/approximations.test.ts`.
- ` ```loi ` : **chaque loi** rend `LawScene.indicatorValues`, la valeur sans arrondi de chaque
  ligne, alignée sur `indicators` (fraction exacte ou flottant ; `exponentialValue` suit les cas de
  `exponentialLine`) — l'uniforme discrète, l'uniforme continue, la normale et l'exponentielle
  comprises (l'Atelier range `A = P(X ⩽ 1)`), test : `stat-chart/density.test.ts`.
- ` ```loi ` d'une **somme** (chantier lois-post-bac, PR L1e, 2026-12-06) : `S = X + Y` puis les
  deux lois (`X ~ U(1 ; 6)`, `Y ~ B(5 ; 0,3)`, ou un tableau `X = …` / `P = …`), X et Y supposées
  indépendantes. Lecture : `readLawSum` (parseur) et `utils/law-sum.ts` (`readSumLine`,
  `operandLines`, `resolveLawSum`) → `LawData.sum` (`LawSum`). Famille reconnue (B + B de même p,
  P + P, N + N, χ² + χ²) : le bloc devient `S ~ B(15 ; 0,3)`. Sinon, deux lois finies : la loi de S
  par toutes les paires (`finiteLawSum`, au plus `SUM_MAX_VALUES` = 1 000 valeurs), posée comme un
  tableau ; probabilités en fractions si tous les dénominateurs sont ⩽ 10 000, sinon arrondies à
  3 décimales (`shownAsFractions` — la loi écrite par l'auteur, elle, reste toujours exacte) ;
  tableau jusqu'à `SUM_TABLE_VALUES` = 12 valeurs, bâtons jusqu'à `SUM_CHART_VALUES` = 60, au-delà
  la mention « trop de valeurs à dessiner (71) ». Scène : `withSum` (titre « Loi de S = X + Y (X et
  Y supposées indépendantes) », « E(S) = E(X) + E(Y) = 7 »). Hors famille, une loi infinie ou à densité :
  refus avec E(S) et V(S). Refus : `X + X` (« ce n'est pas la somme de deux tirages »), `X − Y`, `2X + 1`,
  `X × Y` (`combinationRefusal`) — `src/lib/ubumark/__tests__/stat-chart/law-sums.test.ts`.
- ` ```loi ` avec la **fonction de répartition dessinée** (chantier lois-post-bac, PR L1f-a,
  2026-12-06) : `répartition: oui` avec `diagramme: oui` → `LawData.cdfDrawn`, et la scène
  `LawScene.cdfChart` (`CdfScene`, genre `repartition`) à côté du dessin de la loi : la courbe de F
  d'une loi à densité, sur le cadre et les graduations de la densité (`cdfCurve` ; exacte pour
  l'uniforme, par les queues pour N, T et χ²), ou l'escalier d'une loi discrète tiré des bâtons
  dessinés (`steps`, une marge de l'écart le plus petit de chaque côté, point plein à gauche de
  chaque palier, ouvert à droite). Toutes les lois qui se dessinent : nommées et loi d'une somme ;
  sans bâtons (B(100 ; 0,3)), pas de F. Le premier quantile, quand il est dessiné, se lit aussi sur
  F (`CdfScene.readings`, hauteur `QuantileDrawing.marks[].level`) : de p sur l'axe vertical à la
  courbe puis jusqu'à a, en pointillés — loi à densité, toutes les formes (F(a) = 1 − p pour `⩾`,
  (1 − p)/2 et (1 + p)/2 pour deux « ? ») ; loi discrète, `⩽` seulement (le saut en k franchit p).
  L'écriture de a passe à gauche de a dans la moitié droite du cadre ; une valeur hors du cadre
  (G(0,2), k = 14 au-delà des bâtons) n'est lue ni sur F ni sur les bâtons, la réponse reste écrite.
  À l'écran : côte à côte (`.stat-cote-a-cote`, l'un sous l'autre quand la place manque) ; PDF :
  deux petits dessins dans une grille (`sideBySide`, taille `petite`). Sans `diagramme: oui`, U et E
  gardent leur seule ligne « F(x) = … » ; les autres lois refusent (« F se dessine à côté de la
  loi, avec diagramme: oui ») ; une loi donnée par un tableau refuse `répartition:` (pas de dessin) —
  `src/lib/ubumark/__tests__/stat-chart/repartition.test.ts`,
  `src/lib/components/markdown/nodes/__tests__/StatChart-repartition.svelte.test.ts`.
- ` ```loi ` : le **curseur** qui relie la loi et F (chantier lois-post-bac, PR L1f-b, 2026-12-06,
  phase 0 § 6f). La scène calcule d'avance ses positions (`CdfScene.cursor`, `cdfCursor`) : loi à
  densité, un pas rond (la puissance de 10 la plus proche du centième de la largeur) d'un bord du
  cadre à l'autre ; loi discrète, les valeurs des bâtons dessinés. Chaque position porte F(x), sa
  valeur courte pour l'axe et sa phrase « F(1,2) = P(Y ⩽ 1,2) ≈ 0,885 », écrite comme `P(Y ⩽ 1,2)`
  tapé (par les queues, `floatProbabilityText` ; exacte pour l'uniforme ; une somme calculée : le
  cumul des bâtons). Départ : la médiane. Pas de curseur pour deux lois superposées (Q-F-2).
  Écran : `LawCdfPair.svelte` (les deux dessins côte à côte, la réglette, le doigt glissé sur un
  dessin par la prop `pick` de `StatChart`, aimanté aux entiers pour une densité) dessine l'aire
  jusqu'à x (ou les bâtons jusqu'à x en couleur, les autres en gris) et la lecture de F(x) en
  réutilisant `area`, `highlighted` et `readings`. Ce qui était déjà dessiné (aire d'un événement,
  quantile) reste jusqu'au premier geste ; « Revenir » le remet (Q-F-3). Coupé dans un énoncé de
  question ou un exercice à faire (`components/markdown/law-cursor.ts`, `provideLawCursorOff`,
  Q-F-1) ; PDF sans curseur. `LawScene.cdfHidden` : F calculée mais repliée (bouton
  « Répartition » de l'Atelier) — `src/lib/ubumark/__tests__/stat-chart/curseur.test.ts`,
  `src/lib/components/markdown/nodes/__tests__/StatChart-curseur.svelte.test.ts`.
- ` ```loi ` dans l'Atelier : les **poignées de l'aire** (chantier lois-post-bac, PR L1g,
  2026-12-06, phase 0 § 6g). `LawScene.handles` n'est posé que par les commandes de loi
  (`withHandles`, `law-commands.ts`), jamais par un bloc de fiche (Q-L1-6) : sur la première
  probabilité de la ligne (celle de l'aire), avec la tête de la loi de SA ligne. Module pur
  `ubumark/utils/law-handles.ts` : formes (`a ⩽ X ⩽ b`, `X ⩽ b`, `X > a`, `X = k` d'une loi
  discrète, `|X − m| ⩽ a` en miroir ; ni conditionnelle, ni quantile, ni deux lois superposées),
  positions (densité : la puissance de 10 la plus proche du millième de la largeur, aimantée aux
  entiers à moins de 0,4 % ; discrète : les bâtons), une poignée qui ne passe pas l'autre, une
  borne hors du dessin sans poignée, l'événement réécrit (`P(1,25 ⩽ Y ⩽ 2)`) et sa probabilité
  écrite comme tapée (`handleProbability` : même bloc que `lawEvent`). Écran : l'état
  (`components/markdown/law-handle-state.svelte.ts`, un par ligne : replier F ne le remet pas au
  départ) ; `LawHandlesView` (la loi seule) ou `LawCdfPair` (avec F : le doigt près d'une poignée
  la prend, ailleurs le curseur ; le curseur bougé cache les poignées, Q-F-3) ; `StatChart` dessine
  les poignées (prop `handles`, prise à 22 px d'écran) ; `LawHandlesControls` : une réglette
  invisible par poignée (clavier, lecteur d'écran ; le focus se voit en halo), la probabilité,
  « Revenir », « Écrire » (contexte `components/markdown/law-writer.ts`, fourni par `CalculView`
  seulement, et seulement si la loi retenue est encore celle de la ligne, Q-G-2). Le dessin seul
  change (Q-G-1) : la ligne tapée reste — `src/lib/atelier/__tests__/poignees-aire.test.ts`,
  `src/lib/components/markdown/nodes/__tests__/StatChart-poignees.svelte.test.ts`.
- **Le nuage aux points qu'on déplace** (chantier lois-post-bac, PR L3e, 2026-12-08, phase 0 du
  lot 3 § 6) : pas un bloc, la scène `nuage` que l'Atelier met sous `.ajustement`, construite par
  le parseur du bloc ` ```nuage ` puis complétée de `ScatterScene.drag` (`ScatterDragData` :
  valeurs, prévisions, pas d'aimantation), jamais posé par une fiche. `StatChart` reçoit la prop
  `points` (prise du point le plus proche à 22 px d'écran, en x et en y ; halo d'accent au focus ;
  un doigt sur un point ne fait pas défiler la page : `touchstart` non passif, `holdPointsStill`,
  posé seulement avec `points` — `touch-action` n'est pas lu sur un cercle SVG dans Chrome).
  Calculs et textes : `src/lib/atelier/scatter-drag.ts` ; écran :
  `components/atelier/ScatterDragView.svelte` — `src/lib/atelier/__tests__/nuage-glisse.test.ts`.
  PR L3f : `ScatterScene.squares` (carrés des écarts : chaque point et sa valeur `fitted` sur la
  droite ; `StatChart` en fait des carrés d'écran, coupés au cadre) et `ScatterScene.hand` (droite
  à la main coupée au cadre, deux poignées) ; la prop `points` prend un `ScatterTarget` (un point
  ou une poignée) — `nuage-carres.test.ts`, `components/atelier/__tests__/nuage-clavier.svelte.test.ts`.
- **Le dessin d'un test** (chantier lois-post-bac, PR L2d, 2026-12-08, phase 0 du lot 2 § 3) :
  pas un bloc, la scène que `.test` met sous sa réponse dans l'Atelier. `ubumark/utils/test-scene.ts`
  (`buildTestScene`) rend une scène `densite` avec `test` (`TestOverlay`, `TestMark` dans
  `stat-chart-scene.ts`) : la loi sous H₀ (N(0 ; 1), T(ν), χ²(ν), cadre du lot 1 étiré jusqu'à
  1,5 fois, au-delà une flèche au bord), `pArea` (deux queues reliées par l'axe en bilatéral),
  `rejection` (bornes, zone) et `openLine`. `StatChart` dessine l'aire de la p-valeur dans la couleur
  d'accent, la région de rejet hachurée dans la couleur du texte (motif `${uid}-rejet`), les bornes
  en pointillé, la valeur observée en trait plein, et une légende ; `CalculView` ajoute « Ouvrir la
  loi » (`desk.write(openLine)`). Pas de curseur (Q-L2-6). Proportion aux conditions non remplies
  (PR L2d-bis) : `buildExactBinomialTestScene` rend une scène `barres` (`probabilityBars`) avec
  `test` (`BarTestOverlay` : `pText`, `note`, `openLine`) ; les bâtons de la p-valeur exacte
  `highlighted`, les autres gris, `mark` sur la valeur observée ; `StatChart` ajoute la légende et
  la mention des valeurs coupées. Khi-deux (PR L2e) : `TestOverlay.chiTable`
  (`ChiSquaredTableScene`, `ChiSquaredCell`) porte le tableau observé / attendu / contributions,
  `layout` `classes` (adéquation : une colonne par classe) ou `croise` (indépendance : les trois
  nombres empilés dans chaque case), `largest` en gras, `small` (attendu < 5) d'un astérisque ;
  `CalculView` le rend (`components/atelier/ChiSquaredTable.svelte`) avant le dessin de χ²(ν).
  `CrossTableScene.independenceLine` (posée par `.croiser` dans l'Atelier, jamais par un bloc) :
  `CalculView` ajoute « Tester l'indépendance » (`desk.write`). Mosaïque (PR L2f, Q-L2-7) :
  `buildMosaicScene` (`ubumark/utils/mosaic-scene.ts`) rend une `MosaicScene` : `chart`, une scène
  `barres` à couches (outil 114) à 100 %, une barre par modalité de M de largeur proportionnelle à
  son effectif (`left` / `right` inégaux, l'axe toujours de 0 au nombre de colonnes), découpée
  selon les fréquences conditionnelles de L (couche k : teinte k mod 5, motif k mod 4, vingt
  paires distinctes) ; `reading` (la phrase de lecture) ; `absent` (modalités sans individu, nommées
  sous le dessin). Portée par `CrossTableScene.mosaic` (bouton « Mosaïque » de `CalculView`,
  replié au départ, non persisté) et `TestOverlay.mosaic` (indépendance : dessinée d'office sous
  χ²(ν)) ; rendue par `components/atelier/MosaicChart.svelte` (le `StatChart` des barres, puis les
  notes). Atelier seul, pas de bloc —
  `src/lib/ubumark/utils/__tests__/test-scene.test.ts`, `src/lib/atelier/__tests__/test-khi-deux.test.ts`,
  `src/lib/ubumark/__tests__/stat-chart/mosaique.test.ts`,
  `e2e/verifs/lois-post-bac.spec.ts`. Cent intervalles (PR L2h, phase 0 § 6) : la scène
  `intervalles` (`ConfidenceIntervalsScene`, dans l'union `StatChartScene`), bâtie par
  `buildConfidenceIntervalsScene` (`ubumark/utils/confidence-intervals-scene.ts`) : cadre (tous les
  intervalles et la vraie valeur, 5 % d'air, [0 ; 1] pour p), graduations, `truth`, `intervals`,
  `dense` (au-delà de 200), `reading`, `redrawLine` (« Retirer »), description qui donne les numéros
  des ratés (20 au plus). Dessinée par `components/atelier/ConfidenceIntervalsChart.svelte`, pas
  par `StatChart` (tracé à la largeur de la console, échelle 1 ; étiquettes de graduation espacées
  de 44 px au moins) ; Typst n'en écrit que la phrase (jamais dans un document) —
  `src/lib/atelier/__tests__/cent-intervalles.test.ts`, `e2e/verifs/lois-post-bac.spec.ts`.
- ` ```loi ` dans l'Atelier : une loi qui **suit le curseur** de ses paramètres (PR L1h,
  2026-12-07, phase 0 § 6h). Deux champs posés par le code, jamais par l'écriture du bloc :
  `LawData.frame` (le cadre imposé : la densité refaite sur lui, `densityChart` ; le haut des
  bâtons, `probabilityBars`) et, sur la scène, `LawScene.block` (les lignes du bloc d'une commande
  de loi, pour le refaire sur un autre cadre, `lawChartFor` dans `law-commands.ts`) et
  `LawScene.lineKey` (la ligne de l'historique). Chaque cran fait une scène neuve : les poignées
  gardent leurs nombres (`handleStateFor(handles, lineKey)`, `keptHandleValues` : une borne qui
  sort du dessin revient à l'écrite), le curseur de F garde son x (`LawCdfPair`, mémoire par
  ligne) ; `lawFrameOf` et `unitedLawFrame` lisent et unissent les cadres.
- ` ```tableau-croise ` : `lignes: A ; B`, `colonnes: X ; Y`, `A = 1 ; 2`, `B = 3 ; 4` (même test).
- ` ```frequences-cumulees ` : `lecture: médiane` puis des classes `[0 ; 10[ = 12` (même test).
- ` ```effectifs ` : `données: 12 ; 15 ; 12 ; 8 ; 15 ; 12`
  (`src/lib/ubumark/__tests__/stat-chart/frequency-table.test.ts`).
- ` ```nuage ` : `x: 1 ; 2 ; 3 ; 4 ; 5 ; 6` / `y: 12 ; 15 ; 19 ; 22 ; 27 ; 30`, options
  `ajustement: affine`, `indicateurs: point moyen ; équation ; r`, `prévoir: x = 4,5`
  (`src/lib/ubumark/__tests__/stat-chart/scatter.test.ts`).
- ` ```simulation ` : `X = 1 ; 2 ; 3 ; 4 ; 5 ; 6`, `P = 1/6 ; …`, `tirages: 50`
  (`src/lib/ubumark/__tests__/stat-chart/simulation-block.test.ts`) ; ou une loi nommée,
  `X ~ G(0,2)`, `U(1 ; 6)`, `U([0 ; 10])`, `E(0,5)`, `N(10 ; 4)` (σ² en 2ᵉ paramètre ; histogramme
  sur μ ± 3σ) — `src/lib/ubumark/__tests__/stat-chart/simulation-laws.test.ts`.
- **Barres et boîtes à moustaches à l'écran : dessin à la largeur disponible** (écart E46,
  2026-11-24) — `src/lib/ubumark/utils/stat-chart-fit.ts`, test
  `src/lib/ubumark/__tests__/stat-chart/fit.test.ts`. Le SVG n'est jamais rétréci par le
  navigateur : `StatChart` (barres), `BoxPlotChart`, `BarresPlacer` et `BoxPlotPlacer` mesurent
  leur place (`bind:contentRect` sur `.stat-mesure`, `min-width` du SVG = largeur du dessin, `height` = sa hauteur : Safari calcule sinon une hauteur automatique 1/64 px trop courte, qui rétrécit le dessin) et `fitBarScene` / `fitBoxPlotScene`
  rendent un dessin de cette largeur, à l'échelle 1 (texte de 12 px). Place suffisante ou pas
  encore mesurée (rendu serveur) : le dessin de `taille:`. Plus étroit : la scène est
  reconstruite pour ce cadre (`buildStatChartScene(spec, { plotWidth })` : noms inclinés,
  graduations automatiques, rangées de valeurs), la hauteur des barres reste celle de
  `taille:`. Sous 300 px, ou quand les textes des colonnes se toucheraient (18 px par colonne
  au moins), le dessin garde sa largeur et défile dans son cadre. Boîtes : axe écrit trop serré
  pour le cadre → une graduation étiquetée sur `labelStride` (les traits restent tous). Le PDF
  n'est pas concerné. **Polygone des fréquences cumulées** (écart V288, choix A de David,
  2026-12-19) : même principe par `fitClassFrame` (test
  `src/lib/ubumark/__tests__/stat-chart/fit-frequences-cumulees.test.ts`, rendu
  `StatChart-frequences-cumulees-telephone.svelte.test.ts`) ; seule la largeur du cadre change
  (la scène ne dépend pas de la largeur), plancher **240 px** (une question sur un téléphone de
  375 px laisse 260 à 300 px), marge droite = demi-étiquette de la dernière borne, étiquettes
  trop serrées écrites une sur `labelStride`. Les autres genres (histogramme, nuage, circulaire…)
  gardent l'ancien comportement (dessin rétréci, ou 300 px qui défilent). Prop `sticks` (calculatrice seulement, V241) : après ce
  recalcul, les barres deviennent des bâtons fins (`asSticks`) ; sans elle, rien ne change.
- ` ```barres ` à construire (chantier [reponses-a-placer](../archive/wip/reponses-a-placer-progress.md)
  § 17, 18 ; CP-072, CE1-088, CE2-082) — `src/lib/ubumark/__tests__/stat-chart/barres-placer.test.ts`,
  `BarresPlacer.svelte.test.ts` : `axe: 0 à 20, de 2 en 2` (nœud : `spec.axis`, `{ max, step }` ; part
  de 0, haut multiple du pas, au plus 40 graduations ; une barre plus haute refusée ; sans `de N en N` :
  de 1 en 1), `placer: Natation ; Danse` ou `placer: toutes` (`spec.toPlace`, rangs dans `data`, dans
  l'ordre des données ; nom sans tenir compte de la casse) et `caseIndex` (`case: N`, posé par le
  générateur). Refus de `placer:` : sans `axe:` (calculé, il trahirait la plus grande barre), axe
  au-delà de 100 (`STAT_CHART_LIMITS.placeAxisMax` : l'unité ne se viserait plus au doigt), avec
  `valeurs: oui`, `indicateurs:` (l'effectif total ou la moyenne donneraient la barre), des pourcentages,
  deux séries, un nom absent, nommé deux fois ou ambigu (nom exact d'abord : `Lundi` et `lundi`) ; `case:` sans
  `placer:`. `données:` permis (l'élève compte puis construit). Repérage dans un énoncé :
  `findBarsToPlace`, `hasStatChartToPlace`. Scène : les barres à construire marquées `toPlace` (leur
  `value` reste l'effectif attendu, que seule la correction dessine), description accessible
  « Danse à construire » au lieu de l'effectif. Écran `BarresPlacer.svelte` (`StatChart` le prend
  quand `spec.toPlace`) : barre pas construite = pointillés au pied de sa colonne ; toucher la colonne
  d'une barre à construire la choisit et monte son haut au doigt, glisser l'ajuste (ailleurs la page
  défile) ; aimant à l'unité (`barValueAt`), étiquettes, ▲ ▼, flèches, Début, Fin ; `role="slider"`,
  nom accessible sans l'effectif attendu. Faux : une phrase par barre (`barMistake` : « Ta barre Danse
  monte à 9. », « Tu n’as pas construit la barre Danse. ») et le diagramme juste. Calcul pur
  `utils/barres-placer.ts`. PDF : barres à construire absentes, l'enfant les dessine.
  **Échelle choisie par l'élève** (§ 24, 25 ; CE2-082 « échelle adaptée ») —
  `barres-echelle.test.ts` : `axe: à choisir` (nœud : `spec.chooseScale`, `spec.axis` reste null), avec
  `placer: toutes` seulement (sans échelle, une barre dessinée n'aurait pas de hauteur), données
  jusqu'à 1000 (sinon refus : aucune échelle ne rentre). Scène : `SCALE_TICKS` (10) graduations sans
  nombres (`scaleToChoose`) tant qu'aucune échelle n'est choisie. Écran : boutons « Une graduation
  vaut : 1 · 2 · 5 · 10 » quand toutes les données sont ≤ 100 (CE2, modèles en prod inchangés), « 10 ·
  20 · 25 · 50 · 100 » dès qu'une dépasse 100 (outil n° 36, CM1-135, CM2-121 ; `scaleStepsFor`,
  `scaleOfAnswer` n'accepte que les boutons proposés). Grandes échelles : barres aimantées et ▲ ▼ au
  pas de l'échelle (`scaleSnap` : 20 → 2, 25 → 5, 50 → 5, 100 → 10 ; `barSnap` prend le plus fin du pas
  choisi et de celui de l'échelle juste, pour qu'une échelle trop grande ne rende pas une barre
  inatteignable) ; parseur : chaque donnée multiple du pas de l'échelle juste (« avec une graduation de
  100, les barres vont de 10 en 10 : la barre A (343) est impossible à construire »). Avant le choix, « Choisis d’abord l’échelle. » et les barres
  ne bougent pas ; choisir numérote l'axe (`scaleAxis`), changer d'échelle garde la valeur des barres
  et efface celles qui ne rentrent plus. Une case pour l'échelle **avant** celles des barres
  (`barsCaseCount`) ; juste = la plus petite échelle où tout rentre (`adaptedScale`) ; faux :
  `scaleMistake` (« Avec 2 par graduation, la barre Alphaville (42) ne rentre pas. », « … rentre, mais
  avec 5 il serait plus grand et plus lisible. ») ; diagramme juste à cette échelle (`solvedSpec`).
  PDF : axe muet et une ligne « Une graduation vaut : ____ » où l'enfant écrit l'échelle.
  **Corrigé dessiné** (`solution: oui`, V109, décision de David du 2026-11-28) —
  `barres-solution.test.ts`, `HorlogeBarresSolution.svelte.test.ts` : avec `placer:` (refusé sans, ou
  avec `case:`), les barres à construire sont dessinées en vert (nœud : `spec.solvedBars`, leurs rangs ;
  `spec.toPlace` null : `findBarsToPlace` saute le bloc, aucune case). Échelle à choisir : l'axe juste
  (`adaptedScale`), plus de ligne « Une graduation vaut ». Scène : barres `solved` ; écran `StatChart`
  (classe `stat-barre-solution`) et PDF (`// barre solution`) en vert. Seul écrivain : le corrigé d'une
  série d'automatismes.
- ` ```boite-a-moustaches ` (chantier [boite-a-moustaches](../archive/wip/boite-a-moustaches-progress.md),
  palier 1 : affichage, pour 3-062 et la 2de) — `src/lib/ubumark/__tests__/stat-chart/boite-a-moustaches.test.ts`,
  `StatChart-boite-a-moustaches.svelte.test.ts` : une ligne par boîte `Nautic = 28 ; 30 ; 37 ; 45 ; 58`
  (minimum ; Q1 ; médiane ; Q3 ; maximum, virgule décimale, fraction d'entiers `1/2` comme dans `données:`
  (écart L90, `boxValue`), nom avec espaces permis, `= …` seul : boîte
  sans nom), ou `données: 3 ; 5 ; 7 ; …` — UNE boîte sans nom calculée par `describeList`
  (`statistics/describe.ts`, quartiles du programme ; aucun second calcul). Options : `axe: 25 à 60, de 5
en 5` (départ quelconque, décimaux permis ; sans `de p en p` : de 1 en 1 ; sinon axe calculé « rond »
  par `scatterAxis`, qui contient min et max), `titre:` (titre de l'**axe**), `valeurs: oui` (les cinq
  valeurs sous chaque boîte, en rangées pour que deux valeurs proches ne se recouvrent pas),
  `description:`, `taille:` ; une grammaire à part (`parseBoxPlotContent`), nœud `spec.boxPlot`
  (`{ boxes, axis, axisTitle, showValues, fromData }`). Refus situés : pas exactement 5 valeurs, valeur
  qui n'est pas un nombre, désordre (la paire fautive nommée), valeur hors de l'axe écrit, deux boîtes
  du même nom (casse ignorée) ou deux sans nom, `données:` avec des lignes de boîtes, aucune boîte, plus
  de 4 boîtes (`STAT_CHART_LIMITS.boxPlots`), axe mal écrit / à l'envers / pas qui ne tombe pas juste /
  plus de 40 graduations, `données:` de plus de 500 valeurs, option inconnue ou répétée. Scène `utils/boxplot-scene.ts` (bornes,
  graduations, rangées des étiquettes `valueRows`, bandes en px `bands`, partagées par l'écran et le
  PDF) ; description accessible « Boîte Nautic : minimum 28, premier quartile 30, médiane 37, troisième
  quartile 45, maximum 58. » (sans nom : « Boîte à moustaches : … »). Écran `BoxPlotChart.svelte` :
  boîtes horizontales empilées, nom au-dessus à gauche, médiane épaisse, moustaches terminées par un
  petit trait, quadrillage léger aux graduations, une seule couleur d'accent. PDF : le même dessin
  (cetz). Liste, case choix, éditeur riche (bloc de code `boite-a-moustaches`) : génériques, comme
  les autres genres. Fiche `/aide-ecriture/blocs/boite-a-moustaches` (`boxPlotEntry`).
  Hors bloc : `boxPlotSceneOf` (même fichier) dessine des boîtes déjà calculées sans le parseur,
  donc sans sa limite de 4 boîtes — les 2 à 5 boîtes de `.comparer` (lois post-bac, L3d), posées
  dans `ComparisonScene.boxes` et dessinées par `StatChart.svelte` sous le tableau de comparaison,
  redessinées à la largeur de l'écran.
  **À construire** (palier 2, pour 3-030) — `boite-a-moustaches-construire.test.ts`,
  `BoxPlotPlacer.svelte.test.ts` : `placer: Notes` ou `placer: toutes` (`spec.boxPlot.toPlace`, rangs
  dans `boxes`, dans l'ordre de l'auteur ; nom sans la casse ; une boîte sans nom : `toutes` seulement)
  et `caseIndex` (`case: N`, posé par le générateur). Refus : sans `axe:` (calculé, il trahirait le
  minimum et le maximum), avec `valeurs: oui`, nom absent, nommé deux fois ou vide, valeur attendue
  entre deux graduations (l'élève ne pourrait pas la poser), `case:` sans `placer:`. `données:` permis
  avec `placer: toutes` (l'attendu est la boîte de `describeList`). Valeur masquée : `Notes = ? ; ? ; ?
; ? ; ?` (les cinq ou aucune ; boîte `masked`, seulement si elle est à construire). Scène : la boîte
  à construire marquée `toPlace`, description « Boîte Notes : à construire. ». Écran
  `BoxPlotPlacer.svelte` (`StatChart` le prend quand `spec.boxPlot.toPlace`) : nom et ligne en
  pointillés à la hauteur de la boîte ; boutons Min, Q1, Médiane, Q3, Max ; toucher la bande d'une
  boîte à construire (toute la hauteur s'il n'y en a qu'une) pose le trait choisi (lui et son nom en
  `light-dark(var(--color-fig-orange), var(--color-primary))`, lisibles sur le fond clair, E45), glisser l'ajuste,
  aimant à la graduation (`boxValueAt`) ; un trait posé pour la première fois passe au suivant pas
  posé ; flèches (une graduation), Début, Fin ; `role="slider"`, nom accessible sans l'attendu. La
  boîte se dessine dès Q1 et Q3 posés, chaque moustache dès ses deux bouts ; ordre libre, des traits
  dans le désordre sont faux. Faux : une phrase par trait (`boxTraitMistake` : « Ta médiane est à 12. », « Tu n’as pas placé le maximum. », « (boîte Nautic) » quand il y en a plusieurs) et la boîte
  juste (`solvedBoxPlotSpec`), sauf énoncé masqué. Calcul pur `utils/boxplot-placer.ts`. PDF : l'axe
  et le nom seuls, l'enfant dessine. Repérage dans un énoncé : `findBoxPlotsToPlace` ;
  `hasStatChartToPlace` (barres ou boîte, ex-`hasBarsToPlace`).

_Vérifié le 2026-12-08._

**QR code** (lot 2 des QR codes, [qr-codes](qr-codes.md)) — `src/lib/ubumark/__tests__/qr/` :

````text
```qr
/glossaire
légende: Le glossaire en ligne
taille: 3cm
```
````

Ligne 1 : l'adresse — `/chemin` ou `chiph.re/…` deviennent `https://www.chiph.re/…`, une adresse
`https://` extérieure est gardée telle quelle, tout le reste (`http://` extérieur, `javascript:`…)
est refusé (`src/lib/qr/qr-target.ts`). Puis `légende:` (120 caractères au plus ; sans elle,
l'adresse s'imprime sous le QR) et `taille:` (2,5 à 6 cm, `cm` obligatoire, virgule acceptée ;
3 cm par défaut). Bloc en erreur : messages situés pour le prof, « QR code indisponible » pour
l'élève et au PDF. La matrice est calculée au rendu, pas au parseur (`uqr` hors du parseur). Au
PDF, le SVG du QR stylé ([QR codes](qr-codes.md#le-style-imposé)) est posé en image vectorielle
(`#image(bytes(…), format: "svg")`), sans fichier ni paquet réseau ; compilation réelle testée (`qr-typst-compilation.test.ts`). Dans l'éditeur riche :
bloc de code `qr`, bouton « Insérer un QR code ». Chat élève (rendu restreint) : jamais rendu.

**Programme Scratch** (chantier `bloc-scratch`, palier 1, 2026-11-01) — `src/lib/ubumark/__tests__/scratch/` :

```scratch
quand le drapeau vert pressé
mettre [a v] à (5)
répéter jusqu'à ce que <(a) > [20]>
mettre [a v] à ((a) * (2))
fin
dire (a)
```

Le corps du bloc **est** le programme, dans la syntaxe des `scratchblocks` (paquet `scratchblocks`,
MIT, version épinglée), **en français seulement** : une instruction par ligne, `fin` ferme une
boucle ou un `si`, une ligne vide sépare deux scripts (un `définir …` à côté du script qui
l'appelle). Le parseur est léger : il garde le texte tel quel (`source`), signale seulement le bloc
vide et le bloc non fermé ; fermé par le premier `` seul (texte libre : pas de règle Q66), une
autre clôture rencontrée avant le rend non fermé (Q63). La vérification des instructions
(`utils/scratch-check.ts` : instruction non reconnue, anglais compris, « fin » en trop, « sinon »
sans « si », messages situés par ligne) et le dessin (`utils/scratch-render.ts`, style Scratch 3,
échelle 0,675) sont chargés **à la demande, dans le navigateur seulement** : le dessin mesure le
texte avec un canvas. Avant, et au rendu serveur : le programme en texte monospace. Erreur : messages
pour le prof, « Programme indisponible » pour l'élève. Nom accessible : le programme en une ligne.
Le dessin se réduit à la largeur de sa colonne (case choix comprise). Au PDF (palier 1) : le
programme en texte brut ; le dessin en image SVG est l'objet du palier 2. `check:ubumark` vérifie
les instructions, choix d'un ```` ``choix ```` compris. Éditeur riche : bloc de code `scratch`
(aller-retour). Chat élève (rendu restreint) : jamais rendu. Aide : `/aide-ecriture/blocs/scratch`.

**Horloge à aiguilles** (chantier [horloge](../wip/horloge-progress.md)) — `src/lib/ubumark/__tests__/horloge/` :

````text
```horloge
heure: 8 h 30 ; 8 h 45
légendes: Départ ; Arrivée
chiffres: quarts
```
````

`heure:` (obligatoire) : 1 à 4 heures `9 h`, `9 h 30`, `9h5`, `9 h 30 min`, `9 h 30 min 15 s`
(heures 0 à 23, minutes et secondes 0 à 59 ; `9:30`, `9 h 40 s` et `9 h 25 40 s` refusés : les secondes demandent `min`), une horloge par heure.
**Des secondes écrites dessinent la trotteuse** (fine, à contrepoids, sans couleur de plus ; chantier
[cercle-trotteuse](../archive/wip/cercle-trotteuse-progress.md)) ; la grande aiguille reste alors pile sur sa minute.
Des secondes avec `minutes: cachées` : refus. Facultatives : `légendes:` (une par horloge, 40 caractères, sans `;`),
`chiffres: tous | quarts | aucun`, `graduations: minutes | heures | aucune`,
`minutes: visibles | cachées` (cachées : heure entière exigée), `cadran: 12 | 24` (couronne
intérieure 13 à 24), `taille:` (2 à 8 cm ; 4 cm par défaut). La petite aiguille avance avec les
minutes ; 13 h se dessine comme 1 h. Petite aiguille (lire et placer) : seule couleur d'accent,
`light-dark(var(--color-fig-orange), var(--color-primary))` (l'accent seul n'avait que 2,2 de
contraste sur le cadran clair, E44). Scène partagée `utils/horloge-scene.ts` ; au PDF, Typst
natif (ni paquet ni image). Nom accessible « Horloge à aiguilles », **jamais l'heure** (la réponse).
Dans un choix d'une case choix : 3 cm (`--horloge-taille` posé par `MultipleChoiceInput` et `ChoiceList` ;
série figée : `withChoiceClockSize` ajoute `taille: 3cm`, lettre seule sur sa ligne).

**Horloge à placer** (chantier [reponses-a-placer](../archive/wip/reponses-a-placer-progress.md) § 13, 14 ;
CP-047, CE1-060, CE2-058, CM1-093) — `src/lib/ubumark/__tests__/horloge/horloge-placer.test.ts`,
`HorlogePlacer.svelte.test.ts` : `placer: 9 h 25` **à la place de** `heure:` (nœud : `spec.placer`,
`spec.times` vide — un rendu qui l'ignore ne dessine aucune aiguille — et `caseIndex`, posé par le
générateur). Refus : avec `heure:`, avec `minutes: cachées`, plusieurs heures (`;`), plus d'une
légende ; `case:` sans `placer:`. Cadran de 6 cm par défaut (`HORLOGE_SIZE_CM.placer`). Écran
`HorlogePlacer.svelte` : deux aiguilles **indépendantes** (pas de remontoir), en attente sur le 12
(grisées, pointillés) tant qu'elles ne sont pas posées ; étiquettes « petite aiguille » / « grande
aiguille » (la grande active au départ), toucher le cadran tourne l'aiguille active (60 crans),
toucher une aiguille posée la reprend (une autre que l'active : choisie sans bouger, seul le glisser la déplace), ◀ ▶ et flèches d'un cran ; `role="slider"`, nom accessible
sans l'heure attendue. Calcul pur `utils/horloge-placer.ts` : réponse `handsAnswer` (`'47 25'`),
lecture `readHands` (petite pile sur l'heure si minutes = 0, strictement entre deux heures sinon),
`isPlacedTimeCorrect` (accepte aussi le cran de la vraie place de la petite aiguille, `trueHourTick` :
9 h 05 sur le 9, 9 h 55 sur le 10), phrases `handsMistakes` (rien placé, aiguille pas posée, aiguilles inversées,
« Tu as placé les aiguilles sur 5 h 45. », petite pile sur l'heure ou entre deux heures à tort).
Hors question (cours, aperçu) : le même geste, rien de jugé. PDF : le cadran sans aiguilles,
l'enfant les dessine. **Trotteuse** (CM2-083, chantier [cercle-trotteuse](../archive/wip/cercle-trotteuse-progress.md)) :
`placer: 9 h 25 min 40 s` ajoute une troisième aiguille et l'étiquette « trotteuse » (ordre de pose : grande,
petite, trotteuse ; ◀ ▶ d'une seconde) ; réponse `'47 25 40'`, attendue `'9 h 25 min 40 s'` (`timeText`), la
trotteuse jugée à la seconde exacte ; phrases en plus : trotteuse pas posée, grande aiguille et trotteuse
inversées. Masquée : `placer: ? s` (`maskedPlacerValue`), pour que la trotteuse reste à poser.
**Corrigé dessiné** (`solution: oui`, V109, décision de David du 2026-11-28) — `horloge-solution.test.ts`,
`HorlogeBarresSolution.svelte.test.ts` : avec `placer:` (refusé sans, ou avec `case:`), le cadran montre
l'heure attendue, ses aiguilles (trotteuse comprise) en vert, à la taille de l'horloge à placer ; ce
n'est plus un geste (`findHorlogesToPlace` saute le bloc). Écran `Horloge.svelte` (classe
`horloge-solution`, pas `HorlogePlacer`), PDF `horloge-typst.ts` (`// solution`). Seul écrivain : le
corrigé d'une série d'automatismes.

**Programme tortue** (chantier [blockly](../archive/wip/blockly-progress.md), PR 4) —
`src/lib/ubumark/__tests__/tortue/tortue-parser.test.ts` :

````text
```tortue
attendu: répéter 4 [ avancer 3 ; tourner à droite 90 ]
montrer: oui
comparer: forme
```
````

Toujours une question : le bloc porte sa case (`caseIndex`, posé par le générateur). `attendu:`
(obligatoire) : programme de référence en notation texte ([blockly](blockly.md) § Programme
tortue en réponse) ; il doit se lire, s'exécuter et tracer au moins un trait, sinon erreur
d'auteur située. `montrer: oui | non` (défaut `non`) : la figure à reproduire (`spec.modele`,
segments normalisés ; avec `montrer: oui`, 500 segments au plus, `TORTUE_FIGURE_MAX_SEGMENTS`,
sinon l'énoncé masqué ne se relirait plus). `comparer: position | forme` (défaut `position`).
`niveau: 4e | 3e` (défaut : sans niveau, `spec.niveau = 'base'`) : tortue avec variables
(chantier `tortue-variables`) — blocs admis et notation de `attendu:` / `départ:` au niveau
([blockly](blockly.md) § Tortue de 4e et 3e), lus après toutes les lignes (la clé peut venir après
`attendu:`) ; refus dans l'ordre : variable lue jamais mise (`variableJamaisMise`, `attendu:`
seulement : `départ:` peut lire une variable que l'élève mettra), bloc
au-dessus du niveau (`messageNiveauTortue` : « « mettre … à » est un bloc de 4e (ajouter niveau:
4e) », même sans niveau ; sans niveau, il passe avant la variable : `avancer trois` dit « « trois »
est une variable : un bloc de 4e »), programme illisible ; autre valeur refusée (« 4e ou 3e »).
`blocs: N` (entier de 1 à 500, `TORTUE_BLOCS_MAX` ; défaut : sans limite, `spec.blocsMax`) : au
plus N blocs, comptés par `nombreDeBlocsTortue` (au niveau) ; `attendu:` qui dépasse la limite refusé ; gardée dans
l'énoncé masqué (consigne, pas réponse). Clés inconnues, valeurs
hors liste, clé en double : refus. Masqué (évaluation notée, `maskTortue`) : `attendu: ?`, et
avec `montrer: oui` une ligne `figure: x1 y1 x2 y2 ; …` (`figureText`) qui porte la figure
sans le programme ; `figure:` écrite par un auteur est refusée. Dans un item de liste : nœud lu,
sans case ; masqué quand même (cité ou en retrait, `attendu:` reste la réponse), et vu par
`findUnmaskedAnswers`. Éditeur riche : bloc de code `tortue`, texte gardé. Écran (carte,
verrouillage, corrigé) : [blockly](blockly.md) § L'écran d'une question tortue. PDF
(`tortue-typst.ts`, `tortue-typst.test.ts`, compilé pour de vrai) : avec `montrer: oui`, la
figure (`spec.modele`, ou `figure:` d'un énoncé masqué) sur un quadrillage recadré à un carreau
autour d'elle et du départ (point noir), 0,5 cm le carreau, 14 cm au plus de large comme de haut, sans quadrillage au-delà de 40 carreaux ; puis le cadre
« À faire sur Chiphre : programme la tortue avec les blocs, à l'écran. » (`TORTUE_A_FAIRE_SUR_CHIPHRE`).
Sans `montrer:`, le cadre seul ; bloc en erreur : « Programme tortue indisponible ».
`départ:` (avec ou sans accent) : un programme posé d'avance dans l'espace de blocs de l'élève, à
modifier (BO « modifier ses paramètres ») ; il doit se lire, sinon erreur située ; jamais masqué
(il ne dit pas la réponse). L'écran le pose dans l'espace de blocs quand la case est vide ; il ne
devient la réponse qu'au premier changement ([blockly](blockly.md) § L'écran d'une question de calcul).

**Programme de calcul** (5e, 4e, 3e ; chantier [blockly](../archive/wip/blockly-progress.md), PR 5a ;
`niveau:` le 2026-11-16) — `src/lib/ubumark/__tests__/calcul/calcul-parser.test.ts`,
`calcul-niveaux.test.ts` :

````text
```calcul
attendu: afficher (nombre + 2) × 4
essais: -3 ; 0 ; 2,5
départ: afficher nombre
```
````

Toujours une question, comme ``tortue (`caseIndex` posé par le générateur). `attendu:`
(obligatoire) : programme de référence en notation texte ([blockly](blockly.md) § Programme de
calcul en réponse) ; il doit se lire, et, pour **chaque** essai, marcher et afficher au moins un
nombre, sinon erreur d'auteur située (« Avec le nombre 0 : Division par zéro… », « n'affiche
rien avec le nombre −3 »). `essais:` : 1 à 20 nombres distincts (`;`, virgule décimale, `-` ou
`−`), sinon `ESSAIS_PAR_DEFAUT`. `départ:` : comme pour ``tortue. `niveau:` (`5e`, `4e`, `3e` ;
5e par défaut, `spec.niveau`) : les blocs admis ([blockly](blockly.md) § Niveaux 4e et 3e) ;
`attendu:` et `départ:` doivent tenir dans le niveau, sinon refus qui nomme le bloc et le niveau
à demander (« « mettre … à » est un bloc de 4e (ajouter niveau: 4e) ») ; chaque « si » de
`attendu:` doit être vrai et faux au moins une fois sur les essais (« « si nombre > 100 » n'est
jamais vrai sur les essais : ajouter à essais: … ») ; une variable lue jamais mise est refusée
(« faute de frappe ? »). `nombre aléatoire entre a et b` (`3e`, 2026-12-24, `calcul-hasard.test.ts`) :
tous les cas sont examinés ; trop de cas (`répéter 100 [ … ]`) → refus qui propose `répéter nombre
[ … ]` avec `essais: 1 ; 2` ; il suffit qu'un cas affiche quelque chose ([blockly](blockly.md)
§ Nombre aléatoire). Réponse attendue : `4e | <essais> |
<programme>` au-dessus de la 5e (`calcul-answer.ts`). Clés inconnues, en double,
ligne hors `clé: valeur` : refus. Masqué : `attendu: ?` seul (essais et départ restent). Dans un
item de liste ou un choix : nœud lu, sans case, signalé ; masqué quand même et vu par
`findUnmaskedAnswers`. Éditeur riche : bloc de code `calcul`, texte gardé. Écran (carte, « Essayer
avec », corrigé avec tableau nombre → résultat, ou résultat → chances avec du hasard) : [blockly](blockly.md) § L'écran d'une question de
calcul. PDF (`calcul-typst.ts`, `calcul-typst.test.ts`, compilé pour de vrai) : le cadre « À faire
sur Chiphre : assemble le programme de calcul avec les blocs, à l'écran. »
(`CALCUL_A_FAIRE_SUR_CHIPHRE`), ni référence ni départ ; bloc en erreur : « Programme de calcul
indisponible ». Fiche du catalogue : `block-catalog/calcul.ts`.

_Vérifié le 2026-12-08._

**Robot sur un quadrillage** (CE1-080, chantier [suite-fleches](../archive/wip/suite-fleches-progress.md),
PR 1a : bloc et juge ; PR 1b : écran, corrigé, PDF) — `src/lib/ubumark/__tests__/robot/` (`robot-parser`,
`robot-moteur`, `robot-typst`, `robot-catalogue`), `components/markdown/nodes/__tests__/RobotCode.svelte.test.ts` :

````text
```robot
quadrillage: 8 x 5
codage: avance-pivote
départ: 2, 1, droite
arrivée: 6, 4
interdites: 4, 1 ; 4, 2
produire: oui
```
````

Un robot dans une case d'un quadrillage de cases, (1, 1) = case en bas à gauche. `quadrillage:`
(obligatoire, 2 à 12 colonnes et lignes), `départ:` (obligatoire ; en `codage: avance-pivote`, le
sens du robot en plus : haut, droite, bas, gauche ; refusé en `flèches`, le défaut), `arrivée:` (la
case verte), `interdites:` (cases grises). Sans `produire:`, un bloc d'affichage, sans case. Avec
`produire: oui`, une question (`findRobotsToProduce`, `caseIndex` posé par le générateur) :
`arrivée:` obligatoire, et il faut un code de 15 instructions et 4 virages au plus jusqu'à elle
(`plusCourtCode`, BO du CE1), sinon erreur d'auteur ; le générateur refait le tirage tant que la
scène tirée est impossible (`robotSceneImpossible` : aucun code, départ ou arrivée sur une case
grise, arrivée au départ ; toute autre erreur sort tout de suite), puis laisse passer le dernier,
dont la case dit l'erreur ; `{{random:…}}` est refusé dans le bloc (le tirage ne serait pas le
même que celui vérifié : une variable à la place). Refus : case hors du quadrillage, départ ou arrivée sur une case grise, arrivée au départ,
clé inconnue ou en double, `case:` sans `produire: oui` ni `executer:`. Moteur (`utils/robot-moteur.ts`, sans
dépendance) : notation d'un code (`→ → ↑` ; `avance de 4, pivote à gauche, avance de 3`,
`lireCode` / `ecrireCode`, flèches collées, « a » sans accent, NFD et point final tolérés, 15 instructions au plus, « avance de » 1 à 9), `simuler` (case par case,
arrêt à la première case hors du quadrillage ou grise), `virages`, `plusCourtCode` (parcours en
largeur, le moins de virages parmi les plus courts, la plus grande avance d'abord). Rien à masquer en évaluation : la scène ne dit
pas le code. Dans un item de liste ou un choix : nœud lu, sans case, signalé. Éditeur riche : bloc
de code `robot`, texte gardé.

Écran (`RobotCode.svelte`) : sans `produire:`, le dessin seul (`RobotQuadrillage.svelte` : cases,
cases grises, case verte, le robot sur son départ, son nez dans son sens en avance-pivote). À
produire : sous le quadrillage, une réserve de cartes jamais épuisée (`←` `↑` `→` `↓` ; « avance
de … », « pivote à gauche », « pivote à droite ») et la bande « Mon code ». Toucher une carte de la
réserve l'ajoute au bout ; la glisser l'insère où on la lâche (avant ou après la carte sous le
doigt) ; toucher une carte posée la retire, la glisser la déplace, la glisser sur la réserve la
retire ; « Effacer la dernière », « Tout effacer ». « avance de » ouvre une rangée de chiffres 1 à 9
(et « Retirer ») ; tant qu'un « avance de » attend son chiffre, la réponse de la case est vide, la
carte reste posée (cartes gardées tant que la case dit la réponse du dernier geste) et l'élève lit
« Choisis de combien de cases avance le robot. ». 15 cartes : la réserve se grise, « 15
instructions au plus. ». Réponse de la case : `ecrireCode` du code. Pas de bouton « Essayer »
(phase 0, Q4). Validé : cartes verrouillées, réserve cachée, trajet de l'élève vert ou rouge, une
croix sur le bord où il sort ou bute, et, faux, le trajet d'un code juste en pointillés (la réponse
attendue, sinon `spec.solution`). Clavier : ← → d'une carte à l'autre, Alt + ← → déplace la carte
posée qui a le focus, Échap ferme les chiffres ; le focus ne se perd jamais (il suit la carte
déplacée, passe à la voisine d'une carte retirée, au premier chiffre — ou au chiffre posé — quand la
rangée s'ouvre, à la carte quand elle se ferme, à la réserve quand la bande se vide, à la carte posée
quand la 15e grise la réserve) ; un clic clavier n'est jamais avalé par un glissement qui vient de
finir. Dans une question (`FillBlanksInput`), le bloc repart de la case à chaque question
(`{#key blanks}`) : un « avance de » sans chiffre (case vide) ne passe pas à la suivante ;
noms accessibles (« Ajouter : flèche vers la droite », « Instruction 2 sur 5 : … »).

Corrigé (`RobotCorrige.svelte`, par `BuildAnswer` kind `robot`) : le trajet de l'élève, pourquoi
c'est faux (sortie, case grise, arrivée manquée), « Ton code : … », puis « Un code juste : … » — le
CODE seul (`readExpectedRobotAnswer(expected).solution`), jamais la chaîne `<scène> | <code>` de la
réponse attendue ; sans réponse, le trajet juste et ce code.

PDF (`robot-typst.ts`) : le quadrillage en formes Typst natives (case verte à bord épais, lisible
en noir et blanc ; réduit pour tenir dans 8 × 7 cm) ; à produire, « Écris le code : » et 15 cases
vides en pointillés (8 par rangée en flèches, 3 cases larges en avance-pivote) ; jamais le code
juste. Bloc en erreur : cadre « Robot indisponible ». Fiche du catalogue : `block-catalog/robot.ts`.

**Robot à exécuter et cases colorées** (outil n° 104, chantier
[outil-robot-executer](../archive/wip/outil-robot-executer-progress.md), 6-195, 6-196) —
`__tests__/robot/robot-executer.test.ts`, `nodes/__tests__/RobotExecuter.svelte.test.ts` :
`executer: avance de 3, pivote à gauche, avance de 2` (ou `executer: → → ↑` ; `exécuter:` lu aussi)
donne le code que suit le robot, et fait du bloc une question à une case (`findRobotsToProduce` le
trouve, comme `produire: oui`) : l'élève touche la case où le robot s'arrête. Refus : code vide,
illisible ou de plus de 15 instructions, robot qui sort du quadrillage ou bute sur une case grise
(erreurs de tirage : `robotSceneImpossible` refait le tirage), `executer:` avec `produire:` ou
`arrivée:` (la case verte donnerait la réponse). `couleurs: rouge 4, 3 ; bleu 2, 2` (rouge, bleu,
jaune, orange, violet ; pas de vert, réservé à l'arrivée), permis aussi sans `executer:` : cases
colorées, une lettre dans leur coin (R, B, J, O, V) ; refus : couleur inconnue, case grise, hors du
quadrillage, colorée deux fois. Écran (`RobotCode.svelte`) : le code en cartes qu'on ne touche pas
(`<ol aria-label="Code du robot">`) au-dessus du quadrillage ; chaque case est un bouton
(`RobotQuadrillage`, `toucher`) : une seule dans l'ordre de tabulation, les flèches passent d'une
case à l'autre, Entrée ou Espace la touche ; la case touchée porte une croix dans son coin, toucher
une autre case y déplace la croix, retoucher la même l'efface (réponse vide). Réponse de la case :
`4,3` (`ecrireCaseTouchee`). Validé : le trajet du code, le robot sur sa case d'arrivée, bord vert
épais sur cette case (une case colorée garde sa couleur), la croix de l'élève en rouge si elle est
fausse. Corrigé (`RobotCorrige`) : « Code du robot : … », le trajet, l'arrivée, la croix rouge et le
message du juge. PDF : « Code : … » au-dessus du quadrillage, « Fais une croix dans la case où le
robot s'arrête. » dessous (`ROBOT_FAIS_UNE_CROIX`), cases colorées teintées avec leur lettre ;
série d'automatismes : au corrigé, `executer:` devient `arrivée:` (la case en vert) et « Code : …,
le robot s'arrête sur la case verte. » dessous (robot revenu à son départ : pas d'`arrivée:`,
« le robot revient sur sa case de départ. »).

**Labyrinthe de nombres** (outil n° 53, chantier [labyrinthe](../archive/wip/labyrinthe/labyrinthe-progress.md), PR 1 :
bloc, juge, écran, PDF) — `src/lib/ubumark/__tests__/labyrinthe/` (`labyrinthe-moteur`,
`labyrinthe-parser`, `labyrinthe-typst`), `questions/generator/__tests__/generation-labyrinthe.test.ts`,
`components/markdown/nodes/__tests__/Labyrinthe.svelte.test.ts` :

````text
```labyrinthe
grille: 6 x 4
règle: premier
parcourir: oui
```
````

Une grille de nombres, une entrée sur le bord gauche, des sorties numérotées de 1 à L de haut en bas
sur le bord droit ; case = (ligne, colonne), (1, 1) en haut à gauche. `grille:` (obligatoire, 3 à 7
colonnes, 2 à 7 lignes), `règle:` (obligatoire, `lireRegle`, accents et pluriels tolérés) :
`premier`, `multiple de n` (2 à 99), `chiffre des <rang> = c` (dix-millièmes à dizaines de mille,
c de 0 à 9). `parcourir: oui` : une question (`findLabyrinthesAParcourir`, `caseIndex` posé par le
générateur). `solution: oui` : le bon chemin teinté, sans question (refusé avec `parcourir: oui`).
`graine: N` : posée par le générateur dans chaque bloc à parcourir qui n'en a pas (`avecGraines`,
juste après la résolution de l'énoncé, tirée de la source de l'instance) : chaque instance a son
labyrinthe, et l'écran, le corrigé et le juge relisent le même. Sans `graine:`, elle est tirée du
texte du bloc (hors `case:`) : même texte, même labyrinthe. Refus : clé inconnue ou en double, `case:`
sans `parcourir: oui`, graine non entière, bloc non fermé, **grille trop large pour un téléphone**
(`colonnesSurTelephone` : d'après la longueur du plus long nombre que la règle peut tirer,
`nombreLePlusLong`, 7 colonnes au plus jusqu'à 3 caractères, 5 de 4 à 6, 4 au-delà ; mesuré à 375 px,
iPhone SE, dans la carte d'une question, cases d'au moins 34 px de large, `pnpm voir --petit` ;
chantier labyrinthe, 2026-11-24). Le refus vaut aussi pour un bloc d'affichage, montré à l'écran.

Moteur (`utils/labyrinthe-moteur.ts`, sans dépendance à l'écran) : `tirerLabyrinthe(colonnes, lignes,
règle, graine)` tire la ligne d'entrée, puis un chemin de l'entrée à la dernière colonne (parcours au
hasard, borné, qui vise `colonnes + lignes − 1 + colonnes/2` cases puis plus court ; à défaut, tout
droit). Le chemin ne touche la dernière colonne qu'à sa fin et ne se touche jamais lui-même (deux
cases non consécutives ne sont pas voisines) : ses cases sont les seules qui suivent la règle, il est
le seul chemin juste. Nombres (sans répétition tant que la réserve suffit) : premier — les premiers,
et des intrus impairs qui ne finissent pas par 5, jusqu'à 100 (200 si la réserve manque) ; multiple de
d — des multiples, et des intrus à 1 ou 2 d'un multiple, jusqu'à max(100, 20 d) ; chiffre d'un rang —
des entiers d'au moins 3 chiffres (rang + 2) pour un rang de la partie entière, des décimaux à 2
chiffres entiers et au moins 3 décimales pour un rang après la virgule (une de plus si c = 0 tombe à
la dernière), premier chiffre et dernière décimale jamais nuls ; les intrus ont un autre chiffre au
rang et le chiffre cherché à un autre rang. Écriture : virgule, espaces fines dès 5 chiffres entiers
(`ecrireNombre`) ; `suitLaRegle` relit le nombre écrit.

Réponse (`utils/labyrinthe-answer.ts`) : le chemin de l'élève en texte, `ligne,colonne` séparées
d'une espace (`2,1 2,2 3,2`) ; attendu = `<C>x<L> <entrée> | <bon chemin>` ; juge
(`labyrintheAnswerVerdict`) : juste si le chemin part de l'entrée, va de case voisine en case voisine,
ne passe que par des cases du bon chemin (les seules qui suivent la règle) et finit sur la dernière
colonne ; faux, il dit pourquoi (entrée, case sautée, intrus, sortie manquée). Corrigé dit :
`cheminDit` → « Sortie 3 : 73 → 89 → 97 ». Évaluation notée : l'énoncé envoyé garde la grille et sa
graine (la solution se lit déjà dans les nombres : c'est l'exercice). Dans un item de liste ou un
choix : nœud lu, sans case, signalé. Éditeur riche : bloc de code `labyrinthe`, texte gardé.

Écran (`Labyrinthe.svelte`, dessin `LabyrintheGrille.svelte`, grille HTML) : sans `parcourir:`, la
grille seule (`solution: oui` : le chemin teinté en vert). À parcourir : l'élève touche l'entrée, puis
une case voisine de la dernière, jamais une case déjà prise ; les cases qu'il peut toucher sont
cerclées, les autres `aria-disabled` ; toucher la dernière l'efface ; arrivé sur la dernière colonne,
il ne peut plus qu'effacer ; « Tout effacer » ; état lu (`aria-live`) : « Touche l'entrée pour
commencer. », « N cases dans ton chemin. », « Sortie N atteinte. ». Le chemin est lu de la valeur de
la case (`lireChemin`), sans état propre. Clavier : un seul arrêt de tabulation, flèches d'une case à
l'autre, Entrée ou Espace pour toucher. Colonnes à la largeur des nombres (2,125 rem, 34 px, au moins, police
réduite dès 4 caractères, puis dès 6) ; au-delà de l'écran, la grille défile de côté. Après la
validation : verrouillé, le chemin vert ou rouge, la case fautive (`premiereFaute`) en rouge vif, le
bon chemin cerclé en pointillés. Corrigé (`LabyrintheCorrige.svelte`, par `BuildAnswer` kind
`labyrinthe`) : le chemin de l'élève et pourquoi c'est faux, ou le bon chemin teinté ; dessous
« Le bon chemin : Sortie N : … ».

PDF (`labyrinthe-typst.ts`) : la grille (`#grid` de `box`), « → » devant l'entrée, les numéros des
sorties ; cases à la largeur du plus long nombre, réduites (texte compris) pour tenir dans 8,5 cm ;
`solution: oui` : les cases du chemin teintées, leurs nombres en gras. Bloc en erreur : cadre
« Labyrinthe indisponible ». Fiche du catalogue : `block-catalog/labyrinthe.ts`.

**Grille à rayer** (outil n° 126, chantier [comptes-mere-ubu](../archive/wip/comptes-mere-ubu-progress.md),
PR 1 : bloc, juge, écran, PDF) — `src/lib/ubumark/__tests__/rayer/` (`rayer-moteur`, `rayer-parser`,
`rayer-typst`), `questions/generator/__tests__/generation-rayer.test.ts`,
`components/markdown/nodes/__tests__/Rayer.svelte.test.ts` :

````text
```rayer
grille: 4 x 4
nombres: relatifs de -9 à 9
rayer: oui
```
````

Une grille de nombres, le total de chaque ligne à sa droite, celui de chaque colonne en dessous ;
l'élève raye des nombres jusqu'à ce que chaque ligne et chaque colonne, sans ses nombres rayés, donne
son total. `grille:` (obligatoire, 3 à 6 colonnes, 3 à 6 lignes). `nombres:` (`lireNombres`, défaut
`entiers`) : `entiers` (1 à 9 ; bornes `de a à b`, 1 à 99), `relatifs` (−9 à 9 ; un négatif et un
positif, −99 à 99), `décimaux` (0,1 à 9,9 ; un chiffre après la virgule, 0,1 à 99,9) ; jamais 0
(rayer un 0 ne changerait rien : deux solutions), jamais un entier pour les décimaux ; au moins
5 nombres possibles (`RAYER_MIN_VALEURS`). `rayer: oui` : une question (`findGrillesARayer`,
`caseIndex` posé par le générateur). `solution: oui` : la grille déjà rayée, sans question (refusé
avec `rayer: oui`). `graine: N` : posée par le générateur (`avecGrainesRayer`, chaînée après
`avecGraines` du labyrinthe : sans bloc à rayer, aucun tirage de plus) ; sans elle, tirée du texte du
bloc (hors `case:`). Refus : clé inconnue ou en double, `nombres:` inconnus, bornes à l'envers, hors
limites ou trop proches, `case:` sans `rayer: oui`, bloc non fermé, **grille trop large pour un
téléphone** (`colonnesSurTelephone` : d'après `plusLongTexte`, le plus long des nombres et des totaux
possibles ; colonne des totaux comprise, mêmes seuils que le labyrinthe : 6 colonnes jusqu'à
3 caractères, 4 de 4 à 6, 3 au-delà ; mesuré à 375 px le 2026-12-19 : 6 × 6 d'entiers de 10 à 99,
261 px ; 6 × 6 de relatifs, 251 px ; 4 colonnes de décimaux, 236 px, sous les 273 px de la carte).

Moteur (`utils/rayer-moteur.ts`) : nombres et totaux en entiers d'unités de l'échelle (10 pour les
décimaux : 4,5 → 45), sans erreur d'arrondi. `tirerGrille(colonnes, lignes, nombres, graine)` tire
les nombres, puis les cases à rayer (entre un quart et la moitié ; chaque ligne et chaque colonne en
garde une), calcule les totaux, et recommence (300 grilles au plus, sinon `null` → erreur d'auteur
« élargis les bornes ») tant que `compterSolutions` ne trouve pas une seule façon de rayer.
`compterSolutions` : pour chaque ligne, les masques de cases gardées qui donnent son total (une ligne
toute rayée compte si son total est 0), puis parcours ligne par ligne, élagué par ce que les lignes
restantes peuvent encore ajouter à chaque colonne ; arrêt à la limite (2). Mesuré : au pire 1 grille
sur 7 a une seule solution (relatifs de −3 à 3 en 6 × 6) ; plus de 9 sur 10 avec les bornes par
défaut. Test « golden » : le tirage de trois graines est figé (seule la graine est gardée dans
l'énoncé, le juge lit la grille de la réponse attendue). `ecrireValeur` : signe moins typographique,
virgule, jamais « ,0 ».

Réponse (`utils/rayer-answer.ts`) : les cases rayées, `ligne,colonne` séparées d'une espace, dans
l'ordre de lecture (`ecrireRayees`) ; '' = rien de rayé. Attendu = JSON `{echelle, valeurs, lignes,
colonnes, rayees}` (les totaux et la solution). Juge (`rayerAnswerVerdict`) : il suit les **totaux**,
pas la solution (la grille tirée n'en a qu'une) : juste si chaque ligne et chaque colonne, sans ses
cases rayées, donne son total ; faux, il rend les lignes et colonnes fausses et le message (« La 1re
ligne et la 2e colonne ne donnent pas leur total. ») ; rien de rayé, case hors grille, attendue
illisible : faux sans message. `expectedAnswerLatex` = la solution (`rayerSolutionAnswer`).
`calculDeLigne` : « −3 + 5 + 4 = 6 », négatifs entre parenthèses après le premier terme. Copie
corrigée vide : « Tu n'as rayé aucune case. » (`EMPTY_RAYER_TEXT`). Dans un item de liste ou un choix :
nœud lu, sans case, signalé. Éditeur riche : bloc de code `rayer`, texte gardé.

Écran (`Rayer.svelte`, dessin `RayerGrille.svelte`) : sans `rayer:`, la grille seule (`solution:
oui` : les bonnes cases rayées). À rayer : toucher une case la raye (`aria-pressed`), la retoucher la
remet ; « Tout remettre » ; état lu : « Touche un nombre pour le rayer. », « N cases rayées. ».
**Aucun total ne s'allume pendant qu'il cherche** (phase 0, Q3 : l'appli ne calcule pas à sa place).
Case rayée : grisée, trait fin **en diagonale**, jamais horizontal (il se confondrait avec le signe
moins d'un relatif). Clavier : un seul arrêt de tabulation, flèches, Entrée ou Espace. Après la
validation : verrouillée (cases restées boutons, `aria-disabled`), cadre vert ou rouge, totaux des
lignes et colonnes fausses en rouge. Corrigé (`RayerCorrige.svelte`, par `BuildAnswer` kind `rayer`) :
la grille de l'élève et le message, puis « La grille juste » ; dessous, le calcul de chaque ligne.

PDF (`rayer-typst.ts`) : la grille (`#grid` de `box`), totaux en gras ; cases à la largeur du plus
long nombre ou total, réduites pour tenir dans 8,5 cm avec la colonne des totaux ; `solution: oui` :
les cases à rayer grisées et barrées en diagonale. Série d'automatismes (`grillesARayerAFiger`) :
l'énoncé garde le bloc sans `case:`, le corrigé le même bloc avec `solution: oui` ; une case par
grille. Bloc en erreur : cadre « Grille indisponible ». Fiche du catalogue : `block-catalog/rayer.ts`.

**Grille à traverser** (chantier `peages`, journal `docs/wip/peages-progress.md`, PR 1 : bloc, juge,
écran, PDF) — `src/lib/ubumark/__tests__/traverser/` (`traverser-moteur`, `traverser-parser`,
`traverser-typst`), `questions/generator/__tests__/generation-traverser.test.ts`,
`components/markdown/nodes/__tests__/Traverser.svelte.test.ts` :

````text
```traverser
grille: 3 x 3
opérations: +, −, ×, carré
contrôles: comparaison, distance, multiple
détour: oui
traverser: oui
```
````

Un nombre de départ entre par la case en haut à gauche, passe de case voisine en case voisine (chaque
case une fois au plus) et sort par la case en bas à droite avec la valeur demandée. Une case le change
(« + 4 », « × (−3) », « au carré ») ou le contrôle (« passe si > 3 », « passe si |x − 2| < 5 »,
« passe si pair ») : un contrôle bloque le nombre qui ne convient pas. `grille:` (obligatoire, 2 à
4 colonnes, 2 à 4 lignes). `opérations:` (défaut `+, −, ×` ; `carré` en plus) : au moins + ou −.
`contrôles:` (défaut `aucun`) : `comparaison`, `distance`, `multiple`, au moins 6 cases. `détour: oui` :
le bon chemin est plus long que le plus court ; au moins 6 cases, et 3 x 3 avec des contrôles.
`traverser: oui` : une question (`findGrillesATraverser`, `caseIndex` posé par le générateur).
`solution: oui` : le bon chemin et ses valeurs, sans question (refusé avec `traverser: oui`).
`graine: N` : posée par le générateur (`avecGrainesTraverser`, chaînée après celles du labyrinthe et de
la grille à rayer : sans bloc à traverser, aucun tirage de plus) ; sans elle, tirée du texte du bloc
(hors `case:`). Accents facultatifs dans les clés. Les tailles et opérations refusées sont celles où
presque aucun tirage ne convient, `carré` sans contrôle dès 12 cases compris ; mesuré le 2026-12-26 sur
les 1 176 autres réglages : au pire 1 tirage sur 830 (4 x 4, + × carré, comparaison, détour), pour 20 000
essais.

Moteur (`utils/traverser-moteur.ts`) : `tirerTraverser(réglages, graine)` tire les cases (+ et − de 1 à
9 ; × par −3, −2, −1, 2 ou 3 ; un ou deux carrés ; jamais un contrôle à l'entrée, un quart des cases au
plus), un départ de −9 à 9 sauf 0, puis suit **tous** les chemins (`cheminsDeLaGrille`, 184 en 4 x 4) et
garde une valeur demandée : atteinte par un seul chemin, différente du départ, sans aucune valeur
au-delà de 100 en distance à 0 sur ce chemin (`TRAVERSER_VALEUR_MAX`) ni de 200 ailleurs, impasses
comprises, jusqu'au contrôle qui bloque (`TRAVERSER_EXPLORATION_MAX`), et, s'il y a des contrôles, dont le chemin en traverse
un au moins, et qu'un autre chemin donnerait si aucun contrôle ne le bloquait (un contrôle au moins sert). Test à
graine figée : le tirage ne doit pas changer (l'énoncé ne garde que la graine).

Réponse (`utils/traverser-answer.ts`) : le chemin en texte, écrit comme celui du labyrinthe
(`1,1 2,1 2,2`) ; attendu = JSON `{colonnes, depart, cible, cases, chemin}`, cases codées (`+4`, `*-3`,
`^2`, `>3`, `|2|5`, `%2` : `codeCase`). Juge (`traverserAnswerVerdict`) : il **refait le calcul**, sans
comparer à la solution ; faux, il dit où ça casse : « La case « passe si > 3 » bloque ton nombre : il
vaut −1. », « Tu sors avec 11, il fallait 6. », « Ton chemin n'arrive pas à la sortie. » ; tracé que
l'écran ne permet pas ou réponse illisible : faux. `cheminDit` : « 5 → 9 → −18 ». Copie corrigée vide :
« Tu n'as tracé aucun chemin. » (`EMPTY_PATH_TEXT`). Dans un item de liste ou un choix : nœud lu, sans
case, signalé. Éditeur riche : bloc de code `traverser`, texte gardé.

Écran (`Traverser.svelte`, dessin `TraverserGrille.svelte`) : le geste du labyrinthe (case en haut à
gauche, puis une voisine de la dernière ; toucher la dernière l'efface ; « Tout effacer » ; un seul
arrêt de tabulation, flèches, Entrée ou Espace). Un contrôle a un bord en tirets et des coins ronds.
**Pendant la recherche, ni le nombre en cours ni la réaction d'un contrôle** (David, 2026-12-26) : les
cases du chemin portent seulement leur rang. Les cases qui répondent au toucher viennent de
`casesTouchables` (moteur), partagée avec la récréation (`PeagesPartie.svelte`, qui n'affiche le nombre que dans
ses grilles d'apprentissage). Après la validation : chemin vert ou rouge, la case où il
casse en rouge vif, le bon chemin cerclé. Corrigé (`TraverserCorrige.svelte`) : le chemin faux et son
message, puis le bon chemin avec le nombre après chaque case et le calcul en une ligne ; un lecteur
d'écran entend la grille, le chemin et la case où il casse. Mesuré à 375 px
(iPhone SE, dans la carte) : 4 colonnes font des cases de 65 x 64 px, aucun texte ne déborde. La grille
prend 6,5 rem par colonne, moins si la place manque, même dans un cadre réglé sur son contenu
(piste `minmax(0, …)` autour d'elle : `container-type: inline-size` lui retire sa largeur propre).

PDF (`traverser-typst.ts`) : départ, cases, sortie ; 4 colonnes = 8,7 cm ; `solution: oui` : les cases
du chemin grisées, le nombre après chacune en petit dans son coin (un contrôle descend son texte
dessous), le calcul dessous. Bloc en erreur :
cadre « Grille indisponible ». Fiche du catalogue : `block-catalog/traverser.ts`.

**Grille jugée par ses contraintes, Yohaku** (outil n° 56, chantier [outil-yohaku](../archive/wip/outil-yohaku-progress.md))
— `src/lib/ubumark/__tests__/yohaku/` (`yohaku-parser`, `yohaku-typst`),
`questions/generator/__tests__/generation-yohaku.test.ts`,
`components/markdown/nodes/__tests__/Yohaku.svelte.test.ts`, parcours `e2e/verifs/bloc-yohaku.spec.ts` :

```yohaku
opération: produit
ligne: [x+2] | [x+3]
ligne: [2x+1] | x+1
```

Grille 2 × 2 (seulement : `YOHAKU_TAILLE`). `opération:` (`somme` ou `produit`, `operation` sans
accent accepté) et deux `ligne:` obligatoires, deux cases séparées par `|` ; `solution: oui | non`
(défaut `non`) ; `case: N` posé par le générateur. Une case est une formule en syntaxe maison (celle
des modèles, `{{a}}` résolu avant) ; **entre crochets, l'élève la remplit**. L'auteur écrit UNE
solution : le bloc calcule les totaux (`utils/yohaku-moteur.ts` : case lue par `parseCustomSafe` puis
nettoyée par `cleanCoefficientsAst`, `1x+-3` → `x − 3`, virgule décimale acceptée et écrite
`2{,}5` ; total = somme ou produit passé par `expandedForm`, le moteur de `.développer`). Une clé `ligne:` par ligne (pas une `grille:` suivie de
lignes nues) : une ligne nue sans chiffre aurait été lue comme du texte par la règle de fermeture
(Q66). Une grille qui a une case entre crochets est une question (`findYohakusARemplir`). Refus :
clé inconnue ou en double, opération inconnue, moins ou plus de deux lignes, ligne sans deux cases,
case vide ou illisible, case qui est une égalité, `|x|` (le `|` sépare les cases), aucune case
entre crochets (y compris avec `solution: oui`). **Énoncé d'une évaluation notée**
(`maskGestureAnswers`, `maskYohaku`) : chaque case à remplir devient `[?]` et les totaux sont
écrits (`totaux: L1 ; L2 | C1 ; C2`, syntaxe maison, `spec.totaux`) : la solution de l'auteur ne
part pas au navigateur ; `findUnmaskedAnswers` signale une grille non masquée. `totaux:` sans case
`[?]`, ou case `[?]` sans `totaux:` : refus.

Réponse (`utils/yohaku-answer.ts`) : les cases à remplir en LaTeX (MathLive), ordre de lecture, en
tableau JSON (`ecrireReponse`) ; une grille effacée envoie une réponse vide. Attendu (`expectedYohakuAnswer`) : JSON de l'opération, de la
solution en LaTeX, des cases à remplir et des totaux. Juge (`yohakuAnswerVerdict`) : chaque case lue seule (`lireCaseEleve` :
illisible ou égalité → « Une case ne se lit pas : vérifie ce que tu as écrit. »), le calcul
construit en arbre puis écrit (jamais le texte de l'élève collé dans un autre) ; **chaque ligne
et chaque colonne doit donner son total** (`areEquivalent`, 500 ms, comme une case d'expression),
pas la solution de l'auteur : plusieurs remplissages sont justes, fractions comprises (décision de
David, 2026-11-28). Case vide : « Remplis toutes les cases. » ; faux : « La 2e ligne et la 1re
colonne ne donnent pas le bon produit. », avec `lignesFausses` / `colonnesFausses`. Exemple de
réponse juste (`expectedAnswerLatex`) : `yohakuSolutionAnswer`.

Écran (`Yohaku.svelte`, dessin `YohakuGrille.svelte`, grille CSS) : cases bordées, total de chaque
ligne à droite et de chaque colonne dessous (trait épais), signe `×` ou `+` dans le coin ; un total
trop large se coupe après un `+` (`splitLatexAtBreaks`, pour l'iPhone SE) ; case à remplir = champ
MathLive sans bouton de menu, ni bouton clavier sur écran tactile. Après la validation : cases vertes
ou rouges, totaux faux en rouge, la raison dessous. Hors question : cases vides, ou la solution
(`solution: oui`). Corrigé (`YohakuCorrige.svelte`, `BuildAnswer` kind `yohaku`) : la grille de
l'élève, lignes et colonnes fausses marquées, ou la solution de l'auteur avec « D'autres
remplissages sont justes. ». PDF (`yohaku-typst.ts`, `generateYohakuTypst`) : la grille (`#grid`),
les totaux, cases à remplir vides ; `solution: oui` y écrit la solution. Bloc en erreur : « Grille
indisponible ». Fiche du catalogue : `block-catalog/yohaku.ts`.

_Vérifié le 2026-12-19._

**Formule de tableur** (outil n° 105, chantier [outil-formule-tableur](../archive/wip/outil-formule-tableur-progress.md))
— `src/lib/ubumark/__tests__/tableur/` (`tableur-parser`, `tableur-answer`, `tableur-typst`),
`questions/generator/__tests__/generation-tableur.test.ts`,
`components/markdown/nodes/__tests__/Tableur.svelte.test.ts`, parcours `e2e/verifs/bloc-tableur.spec.ts` :

```tableur
  | A      | B
1 | Nombre | Double
2 | {{n}}  | ?
attendu B2: =A2*2
```

Une ligne d'en-tête qui commence par `|` (colonnes A, B, C… dans l'ordre, 8 au plus,
`TABLEUR_MAX_COLONNES`), puis une ligne par ligne de la feuille : son numéro (croissants, 30
lignes au plus), ses cellules séparées par `|` (`|` final permis, cellules manquantes = vides).
Une cellule est un nombre (`7`, `2,5`, `-3`), un mot, vide, ou `?` : la cellule où l'élève tape sa
formule, **une case par cellule `?`** (ordre de lecture, `buildCaseCount`). `attendu B2: =A2*2` :
une ligne par cellule `?`, la formule de l'auteur (normalisée à la lecture : capitales, `×` → `*`) ;
`solution: oui | non` (défaut `non`) : la formule écrite dans la cellule ; `case: N` posé par le
générateur. Fermeture du bloc : celle des blocs spéciaux (Q63, Q66), les lignes `| A | B` comptées
comme lignes du bloc (`tableurBlockEnd`). Refus : en-tête absent, en double ou après les lignes,
colonnes hors ordre, trop de cellules, numéros non croissants, formule écrite dans la grille
(« une formule s'écrit sur une ligne attendu B3: »), aucune cellule `?`, cellule `?` sans
`attendu`, `attendu` d'une cellule qui n'est pas `?`, en double ou sans `=`, `attendu:` sans
cellule, clé inconnue ; et (`verifierAttendus`) une formule de l'auteur qui ne se calcule pas sur la
grille (message du tableur) ou qui **donne toujours la même valeur quand les nombres changent**
(`=14`) : toute constante serait juste. **Énoncé d'une évaluation notée** (`maskGestureAnswers`) :
`attendu B2: ?` ; la grille reste ; `findUnmaskedAnswers` signale une feuille non masquée ; `?` écrit
dans un modèle : refusé (`MASKED_IN_TEMPLATE`).

Calcul : **un calculateur propre au bloc** (`utils/tableur-calcul.ts`, `calculerCellules`), sans
rien de `src/lib/atelier/` — le tableur de l'Atelier ajoutait 120 Ko (gzip) au code de correction
chargé par toutes les pages de questions (décision C de David, 2026-11-30 ; garde
`__tests__/tableur/tableur-sans-atelier.test.ts`, graphe d'esbuild de `answer-validator.ts`). Il
lit, après `=` : nombres (virgule ou point), cellules `A2`, `$A$2`, `A$2`, plages `B2:B8` et
colonnes `A:A` (dans une fonction seulement), textes entre guillemets, `+ - * / ^`, `%` (suffixe
sur le terme qui précède : `=B2*20%`, `=20%^2` = 0,04, comme l'Atelier), parenthèses ;
`^` à droite (`2^3^2` = 512) et moins unaire moins fort que `^` (`-A2^2` = −49), comme en
mathématiques ; fonctions SOMME, MOYENNE, MEDIANE (`MÉDIANE` aussi), MIN, MAX (mots et cellules
vides des plages ignorés ; SOMME sans nombre vaut 0, les autres le disent), SI à trois parties
(une comparaison obligatoire, `= <> < <= > >=` entre nombres, `=` et `<>` seulement pour un mot,
sans casse ; résultats nombres ou textes ; imbriquées — comme l'Atelier, un mot ne vient que d'un
texte écrit dans une branche de SI : `=A2` sur un mot, `="a"` sont refusés), ARRONDI(x;n) (moitié loin de zéro) ; arguments séparés par `;`. Valeurs
**exactes** : fractions d'entiers (`BigInt`), `=A2/3` ≠ `=A2*0,33` ; seule une puissance
d'exposant non entier (ou au-delà de 64) est approchée ; numérateur et dénominateur limités à
1 000 bits (`BITS_MAX`, vérifié dans chaque opération et avant une puissance), au-delà « Le
résultat est trop grand. » (sans cette borne, `=((0,5^64)^64)^64` prenait 88 s). Montré : entier, décimal fini à la
française (`2,5`), sinon fraction (`7/3`) ; trop long, `≈ 1,4142` ou `≈ 1,27 × 10^30`. Refus (phrases du
bloc) : « Je n'ai pas su lire cette formule. », « Je ne connais pas la fonction X. » (RACINE,
ALEA.ENTRE.BORNES… : pas de hasard dans le juge), plage ou comparaison hors de leur place, mot dans
un calcul (« A1 contient un mot (Nombre) : … »), « Division par zéro. », cellule vide citée (« C2
est vide. »), cycle (« Cycle : B2 dépend d'elle-même. »), cellule citée en erreur. Borné :
200 caractères, 40 niveaux d'imbrication ; synchronisé avec le tableur de l'Atelier par
`tableur-synchro-atelier.test.ts` (écarts connus : `=2^3^2`, sens des maths décidé le 2026-11-30 ;
`=2^50%`) ; ne lève jamais (garde `try` de plus dans
`calculerFeuille`). Formule tapée (`normaliserFormule`, `formuleTableur`) : `×` → `*`, `÷` → `/`,
`−` → `-`, `≤ ≥ ≠`, guillemets courbes, capitales hors des guillemets. Grilles d'essai (`grillesEssais`) : d'abord les grilles **au
seuil** (6 au plus) — chaque cellule nombre prend tour à tour les constantes des formules de
l'auteur et leurs voisins (c − 1, c, c + 1, et c ± un dernier chiffre pour un décimal), dans son
genre et son signe (`constantesDe`, `valeursAuSeuil` : `>=10` contre `>10` se départagent à 10) ;
puis `TABLEUR_ESSAIS` = 5 grilles tirées, où chaque cellule nombre reçoit un autre nombre de même genre (entier ; décimal au même nombre de
chiffres après la virgule, sans zéro final ; même signe), mots inchangés ; graine = empreinte de la
grille (FNV-1a) : mêmes essais partout. Valeurs comparées (`memeValeur`) : fractions égales, approchées à
10⁻⁹ près (en relatif), mots égaux.

Réponse : la formule tapée, telle quelle. Attendu (`expectedTableurAnswer`) : JSON de la cellule
jugée, des cellules écrites et des formules de l'auteur de toutes les cellules `?` (le juge n'a pas
besoin du bloc). Juge (`jugerFormuleTableur`, `tableurAnswerVerdict`) : la formule de l'élève et
celle de l'auteur calculées sur la grille affichée puis sur les grilles d'essai (au seuil, puis tirées), les autres
cellules `?` prenant la formule de l'auteur (**valeurs justes** : une erreur en B1 ne rend pas C1
fausse) ; mêmes valeurs partout → juste (`=2*A2`, `=A2+A2`, `=$A$2*2`, `=SOMME(B2:B8)/7` pour
`=MOYENNE(B2:B8)`). Messages : case vide « Tu n'as écrit aucune formule. » ; plus de 200 caractères
(`TABLEUR_FORMULE_MAX`, aussi `maxlength` du champ) « Ta formule est trop longue : 200 caractères
au plus. » ; `="admis"` (un texte seul) jugé comme une constante ; sans `=` « Une
formule commence par =. » ; illisible, fonction inconnue, cellule qui contient un mot : le message
du calculateur ; cycle « Ta formule utilise sa propre cellule. » ; cellule vide citée « La cellule C2
est vide. » ; faux ici « Ta formule donne 21 au lieu de 14. » ; faux sur un essai « Si A2 vaut 3,
ta formule donne 5 au lieu de 6. » (les cellules nombres dont dépend la formule de l'auteur,
`cellulesUtiles`, nommées jusqu'à 3, sinon « si les nombres changent ») ; formule sans cellule juste
ici « Ta formule donne 14 ici, mais si A2 vaut 3, elle donne encore 14 au lieu de 6. Une formule
doit utiliser les cellules. ». `expectedAnswerLatex` = la formule de l'auteur
(`formuleAttendueTableur`).

Écran (`Tableur.svelte`, dessin `TableurGrille.svelte`, `<table>`) : lettres des colonnes, numéros
des lignes (en-têtes grisés), cellule `?` au trait épais ; question : un champ texte d'une ligne
(pas MathLive, `data-tableur-focus`) et une rangée de touches `= + − × ÷ ( ) :` qui écrivent à la
place de la sélection du dernier champ touché ; une feuille large défile dans son cadre. Après la
validation : cellule verte ou rouge, la raison dessous (« B2 : … » quand il y a plusieurs
cellules). Hors question : cellule vide, ou la formule (`solution: oui`). Corrigé
(`TableurCorrige.svelte`, `BuildAnswer` kind `tableur`, une ligne pour le bloc avec les réponses de
toutes ses cases) : la feuille avec la formule de l'élève (verte ou rouge) ou de l'auteur, puis pour
chaque cellule « Ta formule » et la raison, « Une formule juste », « D'autres formules sont
justes. » et le tableau des essais (Ici, `A2 = 3`… → ce que donne sa formule → ce qu'il fallait).
PDF (`tableur-typst.ts`, `generateTableurTypst`) : la feuille en `#table`, textes en chaînes Typst
(`#"=A2*2"`, jamais du balisage), cellules `?` vides au trait épais ; `solution: oui` y écrit la
formule. Bloc en erreur : « Tableur indisponible ». Fiche du catalogue : `block-catalog/tableur.ts`.

**Échiquier d'un problème** (outil n° 67, chantier [outil-echiquier](../archive/wip/outil-echiquier-progress.md),
5-001, 6e résolution de problèmes ; méthode de l'IREM de Lorraine) — `src/lib/ubumark/__tests__/echiquier/`
(`echiquier-parser`, `echiquier-answer`, `echiquier-typst`, `echiquier-griser`), `questions/generator/__tests__/generation-echiquier.test.ts`,
`components/markdown/nodes/__tests__/Echiquier.svelte.test.ts`, parcours `e2e/verifs/bloc-echiquier.spec.ts` :

```echiquier
lignes: prix unitaire ; masse totale ; prix total
colonnes: pommes
cases: 3 €/kg ; 5 kg ; ?
autres lignes: nombre de fruits ; durée
autres colonnes: oranges ; total
construire: oui
```

Un tableau : grandeurs en lignes, objets en colonnes, données dans les cases. `lignes:` et
`colonnes:` (obligatoires, en-têtes séparés par `;`, 5 au plus, `ECHIQUIER_MAX`), `cases:`
(obligatoire : lignes séparées par `;`, cases d'une ligne par `|`, une case peut rester vide),
`autres lignes:` / `autres colonnes:` (en-têtes proposés en plus, 8 en tout au plus par direction),
`construire: oui | non`, `griser: en-tête ; …` (lignes et colonnes qui ne servent pas, PR 2,
6N5-15), `solution: oui | non`, `case: N` posé par le générateur. Refus : clé
inconnue ou en double, en-tête vide, en double ou de plus de 40 caractères, `cases:` qui ne tombe
pas juste, « autre » en-tête déjà attendu, aucune donnée ; `griser:` qui nomme un en-tête absent
du tableau, à la fois ligne et colonne, ou toutes les lignes ou toutes les colonnes. `construire: oui` fait du bloc une
question à une case (`findEchiquiersAConstruire`). Les listes proposées à l'élève sont triées
(ordre alphabétique, `trierChoix`) : leur ordre ne dit rien. **Énoncé d'une évaluation notée**
(`maskEchiquier`) : `lignes:`, `colonnes:`, `cases:` et les `autres` deviennent `choix lignes:`,
`choix colonnes:` et `données:` (les listes triées, `choixEcrits`), `griser:` devient `griser: ?`
(le geste, pas les en-têtes) ; `findUnmaskedAnswers` signale un échiquier non masqué (`griser:` en
clair compris) ; un énoncé masqué mêlé au tableau attendu est refusé.

Réponse (`utils/echiquier-answer.ts`) : le tableau de l'élève en JSON (`ecrireTableau` :
`{"lignes":[…],"colonnes":[…],"cases":[[…]]}`, son ordre, '' pour rien de choisi) ; revenu au
tableau de départ (une ligne, une colonne, rien de choisi), réponse vide (« Tu n'as rien
construit. », `EMPTY_TABLE_TEXT`). Attendu (`expectedEchiquierAnswer`) : le tableau de l'auteur, même
forme ; c'est aussi la réponse juste donnée en exemple. Juge (`echiquierAnswerVerdict`) : en-têtes
comparés sans les majuscules ni les espaces en trop (`cleEchiquier`), **ordre indifférent** ; en-tête
pas choisi → « Choisis un en-tête pour chaque ligne et chaque colonne. » ; en-têtes en trop ou
manquants nommés (« La ligne « durée » ne sert pas. Il manque la colonne « total ». ») ; mêmes
en-têtes : chaque case contre celle de l'auteur au même croisement, case vide de l'auteur laissée
vide (« … la case « prix unitaire » – « pommes » n'est pas la bonne. »). **Griser** : la réponse
porte aussi les rangs grisés (`"lignesGrises":[…],"colonnesGrises":[…]`, absents : rien de grisé) ;
l'attendue a ceux de l'auteur (`tableauDeLAuteur`, `rangsGrises`) ; tableau juste au grisage faux →
faux, nommé (« Ton tableau est juste, mais la colonne « poires » ne sert pas : grise-la. La ligne
« masse » sert : ne la grise pas. », `lignesGrisFausses` / `colonnesGrisFausses`) ; tableau faux :
son message, le grisage n'est pas jugé ; attendue sans rangs : le grisage de l'élève est ignoré.

Écran (`Echiquier.svelte`, dessin `EchiquierTableau.svelte`, `<table>` qui défile seul sur un
téléphone) : en question, chaque en-tête et chaque case est une liste `MySelect` (case : « — » pour
la vider) ; un en-tête pris ailleurs n'est plus proposé ; une croix retire une ligne ou une colonne,
« + Ligne » et « + Colonne », sous le tableau pour rester visibles sur un téléphone, en ajoutent
(autant que d'en-têtes proposés). Avec `griser:`, un bouton « Griser » / « Réactiver »
(`aria-pressed`) sous chaque en-tête ; ligne ou colonne grisée hachurée (`data-grise`), ses listes
restent utilisables ; retirer une ligne grisée retire son grisage. Après la validation : bord
vert ou rouge, en-têtes et cases fausses barrés en rouge, grisage faux entouré de rouge en
pointillés (`echiquier-gris-faux`), la raison dessous, plus de boutons. Hors
question : sans `construire:` (ou avec `solution: oui`) le tableau de l'auteur ; avec `construire:
oui`, un tableau vide d'une ligne et d'une colonne de plus que l'attendu et les listes en texte
(et la consigne de hachurer avec `griser:`) ; le tableau de l'auteur montre ses lignes et colonnes
à griser hachurées.
Corrigé (`EchiquierCorrige.svelte`, `BuildAnswer` kind `echiquier`) : le tableau de l'élève marqué, ou
celui de l'auteur avec « L'ordre des lignes et des colonnes ne compte pas. ». PDF
(`echiquier-typst.ts`, `generateEchiquierTypst`, `#table`) : à construire, le tableau vide plus grand
d'une ligne et d'une colonne et les listes « Grandeurs », « Objets », « Données » dessous, avec
`griser:` « Puis hachure les lignes et les colonnes qui ne servent pas. »
(`ECHIQUIER_CONSIGNE_HACHURE`) ; sinon (ou `solution: oui`) le tableau de l'auteur, lignes et
colonnes à griser hachurées (`tiling`). Bloc en erreur : « Échiquier indisponible ». Série
d'automatismes (`echiquiersAConstruire`) : énoncé sans `case:`, corrigé avec `solution: oui`. Fiche
du catalogue : `block-catalog/echiquier.ts`. Les questions « en ligne ou en colonne ? » et « quelle
opération ? » restent des cases choix sous le bloc.

**Motif à continuer** (outil n° 72, chantier [outil-motif-suivant](../archive/wip/outil-motif-suivant-progress.md),
PR 1 : `jetons` et `allumettes` ; PR 2 : `cubes`) — `src/lib/ubumark/__tests__/motif/`
(`motif-parser`, `motif-answer`, `motif-typst`), `questions/generator/__tests__/generation-motif.test.ts`,
`components/markdown/nodes/__tests__/Motif.svelte.test.ts`, parcours `e2e/verifs/bloc-motif.spec.ts` :

```motif
pieces: jetons
etape:
  . o .
  o o o
  . o .
etape:
  . . o . .
  . . o . .
  o o o o o
  . . o . .
  . . o . .
```

`pieces:` obligatoire (`jetons`, `allumettes` ou `cubes`, `pièces` accepté) ; `etape:` 2 à 5 fois (`étape` accepté), seule sur sa ligne, son dessin sur les lignes
suivantes (en retrait conseillé : le retrait commun est retiré) ; `solution: oui | non` (défaut `non`) ;
`case: N` posé par le générateur. **La dernière étape est celle que l'élève construit** : tout bloc
lisible est une question (`findMotifsAConstruire`, une case). Jetons : `o` = un jeton, `.` = rien,
séparés par des espaces ou collés, rangées de même longueur, 8 jetons de large et 10 rangées au plus.
Allumettes : le dessin à la main, `+` coin, `-` allumette horizontale entre deux `+`, `|` allumette
verticale sous un `+` (`+-+-+` / `| | |` / `+-+-+`), une rangée de coins en premier et en dernier, 7
carrés de large et 8 de haut au plus (`MOTIF_LIMITS`) ; une ligne vide au milieu d'un dessin est une
rangée sans allumette. Cubes : les hauteurs des piles, vue de dessus, comme ` ```cubes ` (première
rangée AU FOND), un chiffre de 0 à 6 par pile (`.` pour 0), séparés par des espaces ou collés, `/`
sépare aussi les rangées (`1 2 / 0 1`), 6 piles de large et 6 rangées au plus. Les lignes de dessin n'ont jamais de `:` : jamais prises pour une clé. Refus
(messages situés ; les plus courants ont une entrée `mistakes` du catalogue) : `pieces:` absente ou inconnue,
moins de 2 ou plus de 5 étapes, étape vide, caractère inconnu, rangées inégales (jetons, cubes),
pile de plus de 6 cubes, allumette
mal placée (parité des rangées et colonnes), dessin d'allumettes sans rangée de coins au bout, dessin
avant la première `etape:`, étape trop large ou trop haute, clé inconnue ou en double.

Modèle (`types/motif.ts`) : chaque étape en **grille fine** (`MotifGrille`) — jetons, une case par
jeton possible ; allumettes, le dessin lui-même (coins aux rangées et colonnes paires, allumette
horizontale en rangée paire et colonne impaire, verticale l'inverse) ; cubes, une case par pile
(`cases` : pile ou non), sa hauteur dans `hauteurs`. `spec.boite` : la boîte de l'étape attendue
(en cases, en points ou en piles) ; `spec.grille` : la grille vide de l'élève, la boîte plus
un carreau (un point) de chaque côté. **Énoncé d'une évaluation notée** (`maskGestureAnswers`,
`maskMotif`) : la dernière étape devient `etape: ? 3x5` (la taille de sa boîte, `MOTIF_MASQUEE`), son
dessin est retiré ; la grille de l'élève ne change pas, l'étape ne part pas au navigateur ;
`findUnmaskedAnswers` signale un motif non masqué.

Réponse (`utils/motif-answer.ts`) : la grille fine de l'élève, `0`/`1`, rangées séparées par `/`
(`motifAnswer`, l'écriture de ` ```cubes ` `dessiner:`), `''` sans pièce (case non répondue) ;
cubes : les hauteurs de la vue de dessus (`motifCubesAnswer`, l'écriture de `retrouver:`,
`0 0 0 / 0 2 1 / 0 0 0`, une case vide compte 0), `''` sans cube. Attendu (`expectedMotifAnswer`) :
`jetons : 010/111/010`, l'étape recadrée (sur ses coins pour les allumettes) ; `cubes : 1 2 3`
(`cropHeights`). Juge (`motifAnswerVerdict`) : juste si les pièces sont l'étape **à une translation
près** (d'un point entier pour les allumettes ; piles ET hauteurs pour les cubes, dans le plan) ;
sinon « Il manque 1 jeton. » / « 2 allumettes de trop. » / « Il manque 1 cube. » (des cubes : le
total des hauteurs),
même nombre et forme égale à une rotation ou une symétrie (les 7 transformations du carré) : « La
bonne forme, mais tournée : garde le même sens que les étapes d'avant. » (`MOTIF_TOURNE`, phase 0 Q2 :
faux), sinon « Le bon nombre de jetons, mais pas la bonne forme. ». Exemple de réponse juste
(`expectedAnswerLatex`) : `motifSolutionAnswer`.

Écran (`Motif.svelte`, dessins `MotifDessin.svelte`) : les étapes données sous « Étape 1 »…, puis
« Étape N » : jetons, un quadrillage de carreaux de 34 px (un bouton par carreau) ; allumettes, une
grille de points à 34 px d'écart, un bouton par place d'allumette (zone de toucher en losange, trait
léger tant qu'elle n'est pas posée) ; cubes, les étapes données en perspective (`Cubes.svelte`,
l'arête de 1 cm de ` ```cubes `), puis une vue de dessus de cases à chiffre de 34 px (1 à 6, autre
caractère refusé, « devant » dessous) et, à côté, l'empilement de l'élève en perspective, redessiné
à chaque chiffre. Clavier : Tab, Entrée, Espace ; « Tout effacer ». Après la
validation : cadre vert ou rouge (`data-etat`), le message et « Correction : étape N » dessinée (cubes : en perspective).
Hors question : le même geste, rien de jugé ; `solution: oui` dessine l'étape attendue. Corrigé
(`BuildAnswer` kind `motif`) : le même composant, verrouillé, ou l'étape attendue seule. PDF
(`motif-typst.ts`, `generateMotifTypst`) : les étapes données, puis la grille vide (quadrillage ou
points) de la taille de l'écran ; `solution: oui` y dessine l'étape attendue. Cubes : les étapes en
perspective réduite à 60 % (`cubesPerspectiveTypst` d'`espace-typst.ts`), puis la vue de dessus vide
(cases de 0,7 cm, « devant ») ; `solution: oui` y écrit les hauteurs. Bloc en erreur :
« Motif indisponible ». Fiche du catalogue : `block-catalog/motif.ts`.

_Vérifié le 2026-12-08._

**Programme Python exécuté** (outil 49, chantier [outil-python](../archive/wip/outil-python-progress.md))
— `src/lib/ubumark/__tests__/python-a-ecrire/`, `questions/generator/__tests__/generation-python.test.ts`,
`questions/python/__tests__/` (juge simulé, et `judge-python-case-real.svelte.test.ts` avec le vrai
Pyodide), `components/question-inputs/__tests__/FillBlanksInput-python.svelte.test.ts`,
`components/questions/__tests__/QuestionCard-python.svelte.test.ts` :

````text
```python-a-ecrire
fonction: seuil
depart: |
  def seuil(A):
      u = {{u0}}
      n = 0
      while ...:
          ...
      return n
solution: |
  def seuil(A):
      u = {{u0}}
      n = 0
      while u <= A:
          u = {{q}} * u
          n = n + 1
      return n
essais: seuil(2) ; seuil(100) ; seuil(10000)
exiger: boucle
```
````

`fonction:` (nom de fonction Python), `solution:` (doit définir la fonction, `def seuil(`) et `essais:`
(1 à 20 appels séparés par `;`, chacun appelle la fonction) sont obligatoires ; `depart:` (ou
`départ:`, éditeur vide sinon), `exiger:` (`boucle`, `sans print`, séparées par `,` ou `;` :
`PYTHON_EXIGENCES`) et `tolérance:` (ou `tolerance:`, nombre de ]0 ; 0,001], `1e-9`, virgule acceptée)
facultatifs ; `case: N` posé par le générateur. `depart:` et `solution:` en **bloc
littéral** : `|` puis les lignes en retrait, retrait commun retiré, lignes vides gardées (une valeur
sur la même ligne vaut un programme d'une ligne). Les clés sont à la marge : une ligne en retrait
appartient au bloc littéral au-dessus. `{{…}}` résolus au tirage comme partout (un décimal reste
`1.5`, jamais `1,5`, dans un bloc de code). Tout bloc ```python-a-ecrire est une question
(`findPythonsAEcrire` garde le retrait des programmes, contrairement aux autres blocs). Refus : clé
inconnue ou en double, ligne non comprise, les trois clés obligatoires manquantes, nom de fonction
invalide, solution sans `def <fonction>(`, essai qui n'appelle pas la fonction, exigence inconnue.
La solution ne s'exécute PAS au tirage (pas de Python côté serveur) : une solution qui plante n'est
vue qu'à l'écran (« Cette question a un problème… ») ; une solution qui boucle sans fin sur un essai
donne à l'élève « Ton programme ne s'arrête pas » (piège d'auteur, à essayer dans l'aperçu).

Pièges d'auteur : `{{…}}` est collé tel quel dans le code, sans calcul ni parenthèses (`{{q}} * u`
avec `q = 0.5+1` donne `0.5+1 * u`) : tirer des nombres simples, ou écrire `({{q}}) * u`. Un
`{{` littéral (f-string Python) serait pris pour une variable. Sans `tolérance:`, les décimaux se comparent au
dernier chiffre près : deux écritures justes d'un même calcul (`(x + a/x)/2` et `x - (x**2 - a)/(2*x)`,
`y * (1 + h)` et `y + h*y`) ne rendent pas le même flottant, l'élève serait compté faux. Avec
`tolérance: t`, deux nombres (et, dans une liste, chaque paire) sont égaux si leur écart est au plus
`t`, ou au plus `t` fois le plus grand des deux (`eps_abs` = `eps_rel` = `t` du worker, chantier
`questions-1spe-programmes`). Borne 0,001 (`MAX_TOLERANCE`) : la tolérance vaut pour tout
le bloc, entiers compris, et relative (0,01 laisserait passer un seuil 151 pour 150). Les essais sont coupés sur `;` (pas
de `;` dans une chaîne d'un essai), et seuls les arguments par position sont compris
(`seuil(100)`, pas `seuil(A=100)`). Un départ laissé tel quel n'est pas une réponse (« Valider »
reste grisé) : le départ ne doit pas être déjà juste.

Hasard (`randint`…) : à chaque essai, la solution et le programme de l'élève partent de la même
graine (refixée juste avant chacun des deux appels, `runOneGeneratorRefCase`), donc tirent les mêmes
nombres s'ils tirent dans le même ordre ; tous les essais partent de la même graine. Mettre la ligne
qui tire dans le départ et demander de la garder : un tirage de plus, ou écrit autrement
(`random()` au lieu de `randint`), change les nombres et le programme est compté faux.

Boucle sans fin de l'élève : le worker ne peut pas interrompre un programme qui tourne ; le fil
principal abandonne au bout de ~10 s (délai de 5 s + marge), puis le worker est recréé (Pyodide
rechargé, quelques secondes).

Écran (`PythonCaseInput.svelte`) : l'éditeur CodeMirror des exercices Python (`PythonEditor`, sans
autocomplétion), prérempli par `depart:`, librement modifiable ; « Python se charge… » tant que
Pyodide n'est pas prêt. Hors question (`PythonAEcrire.svelte`) : le départ en bloc de code, ou
« Écris en Python la fonction `f`. ». Juge et valeur de la case : [questions.md](questions.md)
§ Natures de réponse (programme Python). Corrigé (`PythonCorrige.svelte`, `BuildAnswer` kind
`python`) : le programme de l'élève (cadre vert ou rouge, message du verdict s'il est faux), puis la
solution de l'auteur, seulement si le programme est faux ou absent. PDF (`python-a-ecrire-typst.ts`) : le départ en bloc de code (`python`), jamais la
solution ; sans départ, « Écris en Python la fonction … » ; en erreur : « Programme Python
indisponible ». Éditeur riche : bloc de code `python-a-ecrire` (retraits gardés). Fiche du
catalogue : `block-catalog/python-a-ecrire.ts`.
**Engrenages** (outil n° 52, chantier [outil-engrenages](../archive/wip/outil-engrenages-progress.md))
— `src/lib/ubumark/__tests__/engrenages/` (`engrenages-parser`, `engrenages-moteur`,
`engrenages-typst`), `components/markdown/nodes/__tests__/Engrenages.svelte.test.ts` :

```engrenages
roues: 12 ; 18 ; 8
légendes: Moteur ; Relais ; Roue
taille: 8cm
```

`roues:` obligatoire : 2 ou 3 nombres entiers de dents de 6 à 60 (`ENGRENAGES_TEETH`), de gauche à
droite, en ligne seulement (trois roues en triangle ne tourneraient pas). `légendes:` (une par
roue, 20 caractères au plus, défaut `A ; B ; C`) ; `taille:` (largeur, 4 à 16 cm, défaut 8 cm).
Refus : clé inconnue ou en double, nombre de roues, dents non entières (`{{a}}` non résolu compris)
ou hors bornes, légendes en nombre différent des roues. Le bloc ne pose pas de question : les
réponses vont dans les cases du modèle.

Scène (`utils/engrenages-moteur.ts`, `gearsScene`, la même à l'écran et au PDF) : même module pour
toutes les roues, rayon primitif = dents / 2 ; toutes les dents dessinées (4 sommets par dent) ;
phase de chaque roue calculée pour qu'un creux tombe en face de la dent de sa voisine, quelle que
soit la parité ; repère de A tourné vers B, des autres vers leur voisine de gauche. Mouvement
(`wheelRotation`) : A tourne de θ, la roue i de ± θ × dents(A) / dents(i), en sens alterné. Retour
(`gearsReturn`) : plus petit multiple commun des dents ; tours de chaque roue = ce nombre / dents.

Écran (`Engrenages.svelte`) : figure à l'arrêt dans l'énoncé. **Dans une correction** (contexte
`correction-context.ts`, posé par `CorrectionView`, et par `InCorrection.svelte` dans l'aperçu de
l'éditeur de modèle et la « Solution » d'un exercice) : bouton « Voir tourner » ; les roues tournent
jusqu'au premier retour de tous les repères (1,6 s par tour de la plus grande roue, de 2 à 20 s),
avec le compteur de tours ; à la fin, « Les repères sont revenus ensemble à leur place après 36
dents : A a fait 3 tours, B a fait 2 tours. » (`aria-live`). Mouvement réduit demandé : la phrase
seule. L'animation dans l'énoncé est écartée (phase 0, Q1) : l'élève compterait les tours au lieu
de chercher le multiple commun. PDF (`engrenages-typst.ts`) : la figure à l'arrêt en image SVG
(`gearsSvg`), légendes en texte Typst posées sous chaque roue (le moteur SVG de Typst n'a pas nos
polices). Bloc en erreur : « Engrenages indisponibles ». Fiche du catalogue :
`block-catalog/engrenages.ts`.

**Tri animé** (outil n° 127, chantier [outil-127](../archive/wip/outil-127-progress.md)) —
`src/lib/ubumark/__tests__/tri/` (`tri-parser`, `tri-moteur`, `tri-typst`),
`components/markdown/nodes/__tests__/Tri.svelte.test.ts` :

```tri
valeurs: 5 ; 2 ; 4 ; 1 ; 3
méthode: bulles
légende: Chaque barre est un Palotin.
```

`valeurs:` obligatoire : 2 à 12 nombres entiers de 1 à 100 (`TRI_COUNT`, `TRI_VALUE`), dans l'ordre
de départ. `méthode:` : `bulles`, seule et par défaut. `légende:` : texte simple, 120 caractères au
plus. Refus : clé inconnue ou en double, nombre de valeurs, valeur non entière (`{{a}}` non résolu
compris) ou hors bornes, méthode inconnue, légende vide. Le bloc ne pose pas de question.

Déroulé (`utils/tri-moteur.ts`, `sortSteps`) : la liste de tous les pas (paire, échange ou non,
ordre obtenu, barres rangées). Chaque passage s'arrête avant les barres déjà rangées ; un passage
sans échange termine le tri. Deux valeurs égales ne s'échangent pas.

Écran (`Tri.svelte`, qui recrée `TriBarres.svelte` quand les nombres changent) : **animé partout, énoncé compris** (décision de David, 2026-12-23), à la
différence des engrenages : un article du Shtam n'est pas une correction. Conséquence écrite dans la
fiche du catalogue : une question sur le nombre d'échanges garde le bloc pour la correction. Rien
ne démarre tout seul ; Lecture / Pause (le pas commencé se termine), Pas suivant, Recommencer. Un
pas : la paire se colore, puis l'échange glisse ; de 0,6 à 1 s selon le nombre de pas. Mouvement
réduit : les barres changent de place sans glisser. La phrase sous les barres (« 5 et 2 : échange »)
est lue par les lecteurs d'écran, sauf pendant la lecture. PDF (`tri-typst.ts`) : barres en Typst
natif dans l'ordre de départ. Bloc en erreur : « Tri indisponible ». Fiche : `block-catalog/tri.ts`.

**Figure partagée en parts égales** (chantier [fractions-a-colorier](../archive/wip/fractions-a-colorier-progress.md),
PR 1 : affichage ; PR 2 : `colorier:` ; PR 3 : `unites:`) — `src/lib/ubumark/__tests__/partage/` :

````text
```partage
forme: bande 8
gris: 3
```
````

`forme:` (obligatoire) : `bande N` et `disque N` (2 à 12 parts), `grille L×C` (`x` ou `×`, 1 à 10 lignes et
colonnes, au moins 2 parts ; 10×10 = centièmes), `carre-diagonales` (4 triangles). `gris:` (facultatif) : un
nombre (les N premières parts, de 0 au total) ou une liste de rangs distincts `1, 4, 6` (une seule part : virgule finale, `gris: 4,`) ; absent : aucune part
coloriée. Une clé inconnue ou répétée, un rang hors figure : phrase « Ligne N : … »
dans `errors: string[]`. Numérotation : bande de gauche à droite, grille ligne par ligne depuis le coin haut
gauche, disque depuis midi dans le sens horaire, carré haut / droite / bas / gauche. Scène partagée
`utils/partage-scene.ts` (un polygone par part, arc du disque en pas de 3° ; 1 unité = 0,025 cm, écran comme
PDF) ; écran : SVG, parts coloriées en `--color-fig-orange` (contraste ≥ 3:1 sur le fond, WCAG 1.4.11), nom accessible sans la réponse
(« Bande partagée en parts égales », ni le nombre de parts ni les coloriées, comme l'horloge) ; PDF : Typst natif (`polygon`), parts coloriées **grisées**. Bloc en erreur : messages pour le prof,
cadre « Partage indisponible » pour l'élève. Éditeur riche : bloc de code `partage`. Chat élève (rendu restreint) :
jamais rendu. Fiche fixe du catalogue : `src/lib/block-catalog/partage.ts`.

_Figure à colorier_ (`colorier: 3/8`, à la place de `gris:`) : l'élève colorie, la figure est dessinée sans part
coloriée. Variables permises (`colorier: {{n}}/{{d}}`, lues sur l'énoncé résolu). `spec.colorier` =
`{ num, den, parts }` (`parts` = num × total ÷ den, nombre de parts à colorier sur CETTE figure). Erreurs
au prof : `gris:` et `colorier:` ensemble, fraction mal écrite ou de dénominateur 0, **0 part** (rien à
colorier), fraction **> 1** sans assez de figures (« 7/4 dépasse 1 : ajoute unites: 2 »), fraction qui ne tombe pas
juste sur le partage (`1/3` sur une bande de 8) ; `1/2` sur une bande de 4 est permis (2 parts). `case: N`
est posée par le générateur (`findPartagesToColorier`, `hasPartageToColorier`), jamais écrite par le prof.
Écran (`PartageColorier.svelte`, aussi hors question : cours, aperçu, geste libre) : toucher une part la
colorie, la retoucher l'efface ; **glisser** colorie ou efface plusieurs parts, la première part touchée décide
(pointer events, `touch-action: none`, part lue sur la géométrie de la scène, `partAtPoint`) ; figure
agrandie de 15 % à l'écran (grille 10×10 : cellules ≈ 28 px) ; bouton « Tout effacer ». Chaque part est un
`role="button"` à bascule, nom « Part 3 sur 8, coloriée » ; Tab, Espace, Entrée ; le nom de la figure reste la
forme seule. Réponse de la case (`utils/partage-colorier.ts`) : les rangs coloriés, triés, `1, 4, 6` (vide =
rien colorié), de sorte que la correction redessine la figure de l'élève ; attendue : `3/8` (parts à colorier /
parts de la figure). Jugement : juste si le NOMBRE de parts coloriées est celui attendu, quelles que soient
les parts (`isColoringCorrect`). Correction : « Tu as colorié 2 parts sur 8 ; il fallait en colorier 3
(3/8). » (`coloringMistakes`), la figure de l'élève et la figure juste (les premières parts). PDF : la figure
vide à colorier au crayon ; `generatePartageTypst(node, { solved: true })` dessine la figure juste (aucun
corrigé imprimé ne l'appelle encore : les séries d'automatismes ne gèrent pas les blocs à placer).

_Plusieurs figures_ (`unites: N`, de 1 à 5 ; absent = 1) : N figures identiques côte à côte, pour une fraction
supérieure à 1 (`colorier: 7/4` sur `unites: 2` de bandes de 4 ; `gris: 7`). `spec.units` ; parts **numérotées à la
suite** (figure 2 de p + 1 à 2p, p parts par figure), `partageSpecTotal(spec)` ; `spec.colorier.parts` compte sur l'ensemble.
Plus de figures que nécessaire est permis (figures à laisser vides). Erreurs : `unites:` hors bornes, fraction
ou `gris:` au-delà des figures dessinées (« écris unites: 3 », le nombre qu'il faut ; au-delà de 5 : le
plafond). Scènes : `buildPartageScenes(spec)`, une par figure ; écran : un SVG par figure, `flex-wrap` (à la
ligne sur téléphone), nom « Bande partagée en parts égales, figure 2 sur 3 », part « Figure 2, part 3 sur
4 » ; un glissé reste dans la figure où il commence. PDF : une `box` par figure, séparées de 0,6 cm, à la ligne
quand la page est trop étroite. Attendue : parts / parts d'UNE figure (`'7/4'`) ; `isColoringCorrect` borne
les rangs à 5 figures (la réponse attendue ne dit pas combien sont dessinées). Correction : « Tu as colorié
5 parts ; il fallait en colorier 7 (7/4, chaque figure a 4 parts). », figures justes unités pleines d'abord.

**Schéma en barres** (chantier [schema-barres](../archive/wip/schema-barres-progress.md) ; nombres à écrire par l'élève :
outil n° 32, chantier `outil-schema-barres`) — `src/lib/ubumark/__tests__/schema-barres/` :

````text
```schema-barres
Or : ? (4) ; 70 (2)
Argent : ? (4)
Bronze : ? (2,5) ; -80 (1,5)
total : 320 €
```
````

Une ligne `Nom : segments` = une barre, dans l'ordre du texte, alignées à gauche ; le nom (libre, peut être vide :
`: ? ; ?`) est écrit à gauche, colonne alignée à droite. Segments séparés par `;` : `étiquette (longueur)` ou
`étiquette` seule (longueur 1) ; longueur décimale à virgule ou à point, de 0,1 à 50, **écrite par le prof, jamais
calculée** sur les nombres. Étiquette commençant par `-` : **partie manquante** (pointillés, sans fond, étiquette
écrite sans le signe). `= texte` en fin de ligne : accolade horizontale sous la barre, de son début à la fin de son
dernier segment plein. Segments entre crochets (`Léa : ? ; [? ; ?] = 48`, outil n° 33) : l'accolade va du début du
premier à la fin du dernier segment couvert (parties manquantes comprises), texte centré dessous ; `braceSegments`
(rangs inclus) dans la barre. Une paire de crochets par barre, autour de segments entiers, toujours suivie de `= texte`. `total : texte` (casse indifférente) : accolade verticale à droite de toutes les barres (une
barre ne peut pas s'appeler « total »). Au plus 6 barres et 12 segments par barre. Échelle commune : la plus longue
barre (pointillés compris) occupe toute la largeur de dessin, une unité a la même largeur partout. Erreurs situées
(« Ligne N : … » dans `errors: string[]`, `spec: null`) : ligne sans `:`, segment vide, longueur illisible / nulle /
négative / hors bornes, parenthèse non fermée, aucune barre, trop de barres ou de segments, `total` répété ou vide,
`=` vide, barre faite seulement de parties manquantes, crochet non fermé, deux paires de crochets, crochets vides,
sans `= texte`, `=` dans les crochets, crochet au milieu d'un segment. Le parseur ne voit que le texte résolu (`{{a}}` déjà remplacé).
Scène partagée `utils/schema-barres-scene.ts` (rectangles, accolades en lignes brisées, textes ; largeur d'un texte
estimée par famille de caractères — étroits 7, courants 10, capitales et chiffres 13, larges `m`, `w`, `Œ`, `%`… 16,5 — toujours au-dessus de la mesure au corps 16, Inter et Luciole, pour qu'un nom ne sorte pas du dessin, rogné ; 1 unité = 0,022 cm au PDF) ; écran : SVG `role="img"` réduit à la colonne ; colonne étroite (case choix sur téléphone, n° 34 des outils
manquants) : barres raccourcies (`schemaBarresDrawWidth`, largeur de colonne mesurée) pour que le texte garde 12 px,
jamais sous 120 unités ni sous la longueur où une étiquette sort de sa part ; dans une case choix, le schéma est sous la lettre, sur toute la largeur du bouton (`MultipleChoiceInput`, classe `figure-dessous`, écart E99 : à côté de la lettre, 8 cases « 88 » tombaient à 9,5 px au téléphone) ; PDF et grand écran inchangés ; traits
`currentColor`, segments pleins sur `--color-muted` (aucune couleur d'accent), nom accessible « Schéma en barres : Or,
Argent, Bronze » (les noms des barres, jamais les étiquettes) ; PDF : Typst natif (`rect`, `line`, `text`), noir sur
blanc, pointillés pour la partie manquante, boîtes de texte élargies de 50 % pour ne jamais passer à la ligne. Bloc
en erreur : messages pour le prof, cadre « Schéma en barres indisponible » pour l'élève (`SCHEMA_BARRES_UNAVAILABLE`).
Éditeur riche : bloc de code `schema-barres`. Chat élève (rendu restreint) : jamais rendu (liste blanche de
`restricted-rendering.ts`). Fiche du catalogue : `src/lib/block-catalog/schema-barres.ts`, vitrine `/demo/blocs`.

**Nombres à écrire par l'élève** (outil n° 32, `schema-barres-a-completer.test.ts`) : `?` collé à un nombre
(`?12`, `?2,5`, `?1 000`) dans une part, un texte d'accolade ou le total = **valeur cachée**, une case ; `?` seul (ou
suivi d'une espace) reste l'inconnue, écrite « ? » ; ce qui suit le nombre (`?9 €`) reste écrit à droite de la case ;
`??` = valeur cachée masquée (énoncé d'évaluation, sans réponse). `SchemaBarresCase` { `rank`, `value` tel qu'écrit,
`after` } sur le segment (`case`), la barre (`braceCase`) ou le schéma (`totalCase`) ; le texte rempli (`label`,
`brace`, `total`) est la valeur écrite à la française (`schemaBarresNumberText`, `?2.5` → `2,5` ; « ? » pour `??`)
suivie de `after` ; `spec.cases` = les valeurs, rang par rang, dans l'ordre de lecture : barres
de haut en bas, parts de gauche à droite, accolade de la barre, puis total. Clés `case: N` (posée par le générateur,
`caseIndex`) et `solution: oui | non` (`solution`). Erreurs : `?` suivi d'autre chose qu'un nombre, plus de 8 valeurs
cachées (`SCHEMA_BARRES_CASES`), `case:` sans valeur cachée, `case:` non entière, `solution:` ni oui ni non. Repérage
dans un énoncé : `findSchemasBarresACompleter` (blocs à valeur cachée, `?{{a}}` non résolu compris ; `nested` en retrait
ou cité), `hasSchemaBarresACompleter` ; masquage `maskSchemaBarresLine` (`?12 €` → `?? €`). Scène : sans `fill`, un
cadre vide (`cases`, 60 × 28 unités) par valeur cachée et le texte qui suit à sa droite ; avec `fill` (valeurs rang par
rang, vide = cadre), les nombres écrits, `caseRank` gardé ; la largeur de dessin monte jusqu'à ce que chaque cadre
tienne dans sa part (`casesFitDrawWidth`, échelle commune, même dessin à l'énoncé et au corrigé). PDF : cadres vides,
nombres avec `solution: oui`. Écran (`SchemaBarres.svelte`) : cadres vides seuls ; `fill` + `verdicts` (nombres verts
ou rouges) ; snippet `cell(rang)` : la case de saisie posée par-dessus le dessin, en % de la scène, au moins 2,75 rem
de large, MathLive sans menu ni bouton clavier. Côté question : voir [questions.md](questions.md) (genre `schema-barres`
des blocs à construire).

_Vérifié le 2026-12-08._

**Assemblage de cubes** (chantier [solides](../archive/wip/solides-progress.md), lot 1 : affichage ; lot 2 : gestes ;
[ADR 0034](../adr/0034-solides-trois-blocs-un-noeud-une-scene-cavaliere.md)) — `src/lib/ubumark/__tests__/espace/` :

````text
```cubes
hauteurs: 2 1 1 / 1 0 1
vue: face
```
````

Un seul nœud `espace` (`types/espace.ts`) pour les blocs d'espace : `EspaceSpec` est une union sur `kind`
(`CubesSpec | SolideSpec | PatronSpec` : resserrer par `kind` avant de lire `spec.task`), `genre` = le mot de clôture. `hauteurs:` (obligatoire) : rangées séparées par `/` ou une par ligne en retrait
sous la clé ; la première rangée est **au fond**, la dernière **devant** ; hauteurs entières de 0 à 6, au
plus 6 rangées × 6 colonnes, rangées de même longueur. Les rangées et colonnes entièrement vides **au bord**
sont retirées (une variable à 0 ne décale pas le dessin), un trou intérieur reste. `vue:` : `perspective`
(défaut), `dessus` (rangée du fond en haut), `face`, `droite` (le devant à gauche), `gauche` (le devant à droite).
Erreurs « Ligne N : … » dans `errors`. Scène partagée `utils/espace-scene.ts` (calcul pur, 1 unité = 1 cm :
l'arête d'un cube mesure 1 cm écran comme PDF) : perspective cavalière, fuyantes à 45° vers le haut à droite
réduites de moitié, faces vues = devant, dessus, droite ; une face collée à un cube voisin n'est pas émise ;
ordre du peintre (fond → devant, gauche → droite, bas → haut). Écran : SVG, trois teintes tirées des tokens
(`--color-background` dessus, mélanges de `--color-foreground` devant et côté), contours
`--color-foreground`, aucune couleur d'accent ; nom accessible = la vue seule, **jamais le nombre de cubes**
(« Assemblage de cubes en perspective ») ; dans un choix, `--espace-taille: 3cm` plafonne la largeur
(comme `--horloge-taille`). PDF : Typst natif (`polygon`), trois gris (dessus clair, côté foncé). Bloc en
erreur : messages pour le prof, cadre « Solide indisponible » pour l'élève. Éditeur riche : bloc de code `cubes`.
Chat élève (rendu restreint) : jamais rendu. Fiche du catalogue : `src/lib/block-catalog/cubes.ts`.

_Assemblage que l'on peut tourner_ (chantier [solides-3d](../archive/wip/solides-3d-progress.md), lot 6,
[ADR 0045](../adr/0045-figures-de-l-espace-qui-tournent.md), `cubes-tourner.test.ts`,
`CubesTourner.svelte.test.ts`, comportements 53 à 68 du journal) — `tourner: oui | non` (éteint par défaut) →
`CubesSpec.rotate` (`true`, ou absent). Seulement pour la perspective sans geste : valeur autre que `oui` /
`non`, `vue:` à plat, `dessiner:` (l'élève recopierait la vue en tournant la perspective) ou `retrouver:`
(perspective cachée) → le bloc n'est **pas** en erreur, la phrase va dans `EspaceNode.rotationErrors`,
`rotate` reste absent, le dessin et le geste sont ceux d'un bloc sans la clé (`SolideRotationNote.svelte`,
« Bloc cubes : la figure ne tournera pas », au-dessus de `Cubes.svelte` et de `CubesGeste.svelte`). Scène :
`buildEspaceScene(spec, vue)` (`vue` : `EspaceVue` du moteur) → `cubesFaces(heights, vue)`, repère x = colonne,
y = niveau, z = profondeur, pivot au centre de la boîte de l'assemblage. Les cubes restent pleins, sans tirets :
une face est émise si elle est libre (pas de cube collé, le sol ne compte pas) et tournée vers l'œil (la
direction de l'œil ramenée dans le repère de l'assemblage, une face vue par la tranche n'est pas émise) ; ordre
du peintre : sur chaque axe, de la case la plus loin de l'œil à la plus proche (un cube ne peut en cacher un
autre que s'il n'est plus loin sur aucun axe). Teintes : une face garde la sienne, l'arrière est `devant`, la
gauche `cote`, le dessous `dessus`. **Cadre carré fixe** : demi-côté = distance du centre à un coin de la
boîte × √(1 + déport²), où l'assemblage tient à tout angle et pendant le passage de la cavalière à la vue
droite ; `width` et `height` ne dépendent pas de `vue`. À `VUE_DE_DEPART`, c'est le dessin fixe déplacé en
bloc (mêmes faces, même ordre). Sans `vue` (PDF, bloc sans la clé, vues à plat) : le dessin fixe, inchangé.
Écran (`Cubes.svelte`) : la rotation est celle d'un solide (`createEspaceRotation` de
`solide-rotation.svelte.ts`, dont `createSolideRotation` est le cas du solide ; plus bas) — glisser, flèches,
Échap, « Figure à tourner » puis « Vue de départ », bascule arrêtée au dessus et au dessous. Nom accessible :
« Assemblage de cubes en perspective, figure que l'on peut tourner ».

_Gestes de l'élève_ (lot 2, `spec.task`, exclusifs entre eux et avec `vue:`) : `dessiner: face` (`dessus`,
`droite`, `gauche`) → `{ kind: 'dessiner', view }` ; `retrouver: face, droite` (une ou plusieurs parmi `face`,
`droite`, `gauche` : la vue de dessus est **toujours** donnée, c'est la grille de saisie ; `dessus` listée,
liste vide, vue répétée → erreur) → `{ kind: 'retrouver', views }`. `case: N` est posée par le générateur
(`findCubesToBuild`, `hasCubesToBuild`), jamais écrite par le prof (`case:` sans geste → erreur). Écran
(`CubesGeste.svelte`, aiguillé par `Espace.svelte` aussi hors question : cours, aperçu, geste libre) :
`dessiner:` → la perspective et un quadrillage vide **agrandi d'un carreau de chaque côté** de la vue
(`drawingGridSize`), carreaux = boutons à bascule (« Carreau rangée 2, colonne 2, colorié », Espace / Entrée),
couleur `--color-fig-orange` comme ``partage, bouton « Tout effacer » ; `retrouver:` → **pas de perspective**,
la vue de dessus en grille de cases à nombre (1 à 6, « Nombre de cubes, rangée 1 (au fond), colonne 1 »,
le trou sans case, « devant » dessous ; cases à remplir **teintées** d'un peu de `--color-primary`, pour ne
pas les confondre avec les carreaux blancs des vues données — la grille de la correction reste blanche) et les vues listées, titrées. Réponses et juges (`utils/cubes-gestes.ts`,
calcul pur) : `dessiner:` → le quadrillage, rangées de haut en bas séparées par `/`, `1` = colorié
(`00000/01000/01110/00000`, `''` rien colorié), attendue la vue sans marge (`100/111`), juste **à une
translation près** (`isDrawingCorrect`, carreaux recadrés) ; `retrouver:` → les hauteurs, écriture du bloc,
`-` case vide (`2 1 - / 1 0 1`), attendue `face, droite : 2 1 / 1 2`, juste si l'assemblage a la **même vue de
dessus et les mêmes vues listées** (`isRetrouverCorrect` : plusieurs réponses justes, jamais comparé aux
hauteurs du bloc). Aiguillage : `isCubesAnswerCorrect` (le `:` de l'attendue dit `retrouver:`). Correction :
« Ce n'est pas la vue de face de l'assemblage. » + la vue juste ; « Ton assemblage n'a pas la même vue de
droite. » (une par vue fausse) + l'assemblage du bloc, et « Il y a d'autres réponses justes. » quand
`retrouverHasOtherSolutions` (l'assemblage le plus haut permis par les vues en est un autre, ou une pile peut
descendre d'un cube seule) ; vide : « Tu n'as rien colorié. » / « Tu n'as pas rempli toutes les cases. ». PDF
(`generateEspaceTypst(node, { solved })`) : figures côte à côte, titrées ; quadrillage vide ou vue grisée,
vue de dessus vide ou hauteurs écrites. Le corrigé (`solved`) n'est pas branché dans une fiche ordinaire (`typst-generator.ts` appelle sans option), comme pour ``partage. **Corrigé dessiné** (`solution: oui` avec un geste, sans `case:`, outil 112) : l'écran (`CubesGeste` `solution`) et le PDF (`solved` d'office) montrent la réponse, sans geste ni case — corrigé d'une série d'automatismes ; `solution: oui` sans geste, avec `case:` ou autre que « oui » : erreur située (`readSolution`, partagée avec `patron). Clé réservée aux corrigés de séries : écrite par un auteur dans un modèle, elle montre la réponse (aucune case, rien de masqué en évaluation), comme `solide — `__tests__/espace/solution-oui-patron-cubes.test.ts`.

**Solide en perspective cavalière** (chantier [solides](../archive/wip/solides-progress.md), lot 3 : affichage, § 8 du
journal) — `src/lib/ubumark/__tests__/espace/solide-*.test.ts` :

````text
```solide
forme: pave 4 2 3
sommets: A B C D E F G H
marquer: face EFGH, arete AE, sommet G
cotes: cm
```
````

Même nœud `espace`, genre `solide`, lu par `parser/solide-parser.ts` (`SolideSpec` : `form`, `dims`, `names`,
`marks`, `cotes`, `hidden`, `section`, `points`, `vectors`, `task`). `forme:` (obligatoire) : `cube a`, `pave l p h`, `prisme triangle b h L`
(isocèle), `prisme triangle-rectangle a b L` (base = face de devant, vraie grandeur), `pyramide carree a h`,
`pyramide rectangle l p h`, `pyramide triangle a h` (équilatérale), `cylindre r h`, `cone r h`, `boule r` ;
prisme et pyramide à base **régulière de 5 à 8 côtés** (outil n° 100, lot `solides-plus`, `solide-bases-polygones.test.ts`) : `prisme pentagone a L`
(ou `hexagone`, `heptagone`, `octogone` : `SOLIDE_POLYGON_SIDES`), `pyramide hexagone a h` ; `pose: debout | couche` (prisme seulement) :
le prisme triangulaire est couché par défaut, celui de 5 à 8 côtés debout ; la pose est rangée dans la forme
(`prisme-hexagone-couche`, `prisme-triangle-debout`), si bien que `solideTopology` et `polyhedronVertices` n'ont rien d'autre à lire.
Prisme à n côtés : une base (0 … n−1, premier côté devant ou au sol), puis l'autre dans le même sens ; prisme triangulaire debout : B
devant, AC au fond (comme le tétraèdre : avec le côté de base devant, le sommet du fond tombait sur l'arête de droite), cotes sur la base
du haut ; cote de la hauteur d'un prisme debout contre son arête verticale la plus à gauche ;
**assemblage** (outil n° 107, lot `solides-plus`, `solide-assemblage.test.ts`) : `forme: assemblage <base> a` (base régulière
`triangle`, `carre`, `pentagone` … `octogone` : `SOLIDE_ASSEMBLAGE_SIDES` ; `a` = côté du bas) + `etages:` obligatoire, 1 à 3 étages
du bas vers le haut (`prisme h`, `pyramide h` en premier ou dernier seulement, `tronc h c`) ; une virgule suivie d'un chiffre reste un
nombre à virgule. `dims` = le **profil** (côté du niveau 0, puis hauteur et côté du haut de chaque étage, 0 = une pointe), si bien que
`solideTopology(form, dims)` (le seul appel qui a besoin de `dims`) et `polyhedronVertices` le lisent sans champ de plus ; sommets étage par
étage, chaque base dans le sens du prisme debout, une pointe en un seul sommet ; places `dessous` / `dessus` seulement. Refusés par le
lecteur : étage seul qui est déjà un solide, deux étages de même pente, solide **creux** (la pente des faces latérales doit décroître
strictement en montant : `hiddenEdges` ne sait que les solides convexes), `cotes:` (sauf `non`), `pose:`, `section:` ;
nombres > 0, virgule ou point, au plus 1000 et 3 décimales, rapport ≤ 10 (`SOLIDE_MAX_RATIO`) ; cône : hauteur > 0,5 × rayon (`SOLIDE_FLAT_CONE`, sinon le sommet tombe dans l’ellipse). Les dimensions sont des **proportions** : le
dessin est ramené à `SOLIDE_SIZE` = 4 cm sur son plus grand côté. `sommets:` : un nom par sommet (majuscule,
puis `'` ou un nombre ; `-` sans nom) dans l'ordre de `solideTopology` — cube, pavé ABCD en **bas** (A devant
gauche, sens direct), EFGH au-dessus (E sur A) ; prisme ABC devant, DEF derrière ; pyramide S puis la base ; tétraèdre (`pyramide triangle`, `tetraedre-vue.test.ts`) : base tournée, A au fond à gauche, B devant, C au fond à droite, seule AC en tirets, cote du côté sur [BC] en bas à droite (avec un sommet au fond, ce sommet tombait sur l'arête S – sommet de devant) ;
cône S, O ; cylindre O, O' ; boule O (un centre nommé reçoit un point). `marquer:` (virgules) : `face ABCD`
(n'importe quel ordre) ou `face dessus` (places `devant | derriere | dessus | dessous | gauche | droite` de
`topology.places`), `arete AE`, `sommet G` ; solides ronds : sommets seulement. `cotes: cm | mm | m | oui |
non` ; `cachees: non` → tout en plein. Scène `utils/espace-solides.ts` (calcul pur, écran = PDF) : polyèdre →
arête cachée (tirets) quand toutes ses faces tournent le dos à l'œil (normales sortantes) ; projection et arêtes cachées par le **moteur de vue** `utils/espace-vue.ts` ([ADR 0045](../adr/0045-figures-de-l-espace-qui-tournent.md), chantier `solides-3d`, lot 1) : `VUE_DE_DEPART` = la cavalière, vue du dessin fixe et du PDF (figée par `solide-scene-figee.test.ts`) ; les autres vues servent aux figures que l'on peut tourner (`tourner: oui`, plus bas) ; `vueProjection(vue, pivot)` sait aussi tourner la figure autour de son centre (`yaw`, `pitch`) et passer à une vue droite (`oblique` 1 → 0, départ aux angles `VUE_DROITE_YAW` / `VUE_DROITE_PITCH` où les fuyantes tombent comme en cavalière), `hiddenEdges` recalcule les tirets d'un polyèdre convexe à chaque angle, `turnVue` borne la bascule (le haut reste en haut ; `tilt` : la bascule propre au dessin, solides ronds compris) — `espace-vue.test.ts` ;
cylindre / cône / boule → ellipses **à plat** (`ELLIPSE_RATIO` 0,3, comme le CP), moitié arrière en tirets,
génératrices du cône **tangentes** (`asin(ry / h)`) ; nom d'un sommet posé dans le plus grand angle libre
entre ses arêtes (`freeDirection`), un centre à gauche, à la première place de `NAME_PLACES`
(plus loin, puis en tournant autour du sommet) qui ne touche ni une arête ni le contour d'une
section (`firstFree`, E48 / E49 ; les noms des points d'une section restent contre leur arête) ; le nom d'un **centre** évite aussi les cotes écrites à côté de leur trait (`sideCote` : boule coupée près du centre, cylindre étroit coupé parallèlement à l'axe) ; cotes à la française, hauteurs (pyramide, cône,
prisme isocèle) et rayons intérieurs en tirets ; cote de la hauteur d'une **pyramide** renvoyée hors du
solide (`side: 'renvoi'`, `leaderCote`) : trait fin (`thin`, `SOLIDE_LEADER_STROKE`, épaisseur commune
`solideLineStroke`) du milieu de la hauteur vers la droite, texte au bout, première hauteur libre de
`LEADER_RISES` (au milieu, une arête latérale traversait le texte ; `cote-hauteur-pyramide.test.ts`). Ordre de dessin : face marquée (gris translucide), tirets,
traits, arêtes marquées (épaisses), points, étiquettes. Nom accessible (`solideLabel`) : « Solide en
perspective cavalière » + marques et cotes, **jamais le nom du solide** (réponse de « nommer le solide »).
PDF : Typst natif (`curve`, `dash`, `polygon` gris). Fiche du catalogue : `src/lib/block-catalog/solide.ts`.

**Sections** (lot 6, § 11 du journal, `solide-section.test.ts`) — `section:` (une seule, `SolideSpec.section`,
type `SolideSection`) : cube, pavé `parallele ABCD 2` ou `parallele dessus 2` (plan ‖ à la face, à la distance
donnée de cette face, vers l'intérieur), puis `IJKL` facultatif (le i-ème nom sur l'arête qui part du i-ème
sommet **écrit** de la face, écrite dans l'ordre du tour) ; cylindre `perpendiculaire h` (hauteur au-dessus de la base du bas) ou
`parallele d` (plan **de face**, à `d` de l'axe, côté de l'œil : rectangle vu en vraie grandeur) ; boule `d`
(plan horizontal à `d` du centre, `0` ou `oui` : grand cercle). Sans distance : au milieu (pavé, cylindre ⊥),
par l'axe ou le centre (cylindre ‖, boule). Distance hors du solide, prisme / pyramide / cône, noms de section
hors pavé ou déjà pris → erreur au prof. Scène : `SolideScene.section` (polygone teinté en orange translucide
`--color-fig-orange`, PDF `rgb(248, 200, 150)`), contour en trait plein épais ; le **plan n'est pas dessiné** ;
boule coupée : sans équateur. `cotes:` écrit la **distance du plan** (pavé : sur l'arête choisie par
`SECTION_COTE`, dans la face avant pour dessus / dessous), jamais les dimensions de la section ; noms IJKL
posés en tournant autour du point jusqu'à ne toucher aucune étiquette (`overlaps`). Nom accessible : « coupé
par un plan », noms de la section et distance — **jamais la nature de la section** (réponse de 3e-020).

**Solide dans une boule** (outil n° 128, `solide-inscrit.test.ts`) — `forme: boule R` + `dedans: cylindre h`, `cone h` ou
`cube` (`SolideSpec.inside`, type `SolideInside`) : le solide dont le bord touche la sphère ; rayon de la base (`insideBaseRadius`)
et côté du cube calculés. Lecture à part (`parseInside`) : seules `sommets:`, `marquer:`, `cachees:` vont avec (`cotes: non` et
`tourner: non` tolérées). `sommets:` : cylindre O H A (H centre de la base du haut, A sur son bord) ; cône S O H A (H et A sur la
base, en bas) ; cube, ses huit sommets puis le centre facultatif. `marquer: triangle OHA` (cylindre, cône ; ordre libre).
Erreurs : hauteur ≥ diamètre, trop plat ou trop fin (`insideUnreadable`), O et H confondus (cône de hauteur R, les deux nommés).
Géométrie pure dans `utils/solide-inscrit.ts`, mise en scène par `insideScene` (`espace-solides.ts`) : **aucune fuyante, hauteurs
raccourcies** (œil incliné de asin 0,3, cube tourné comme dans la vue droite), sinon le solide sortirait du contour de la
boule. `SolideLine.tone` : `equateur` (gris fin), `dedans` (bleu, `SOLIDE_INSIDE_STROKE`), `triangle` (orange ; l'intérieur
passe par `SolideScene.section`). Nom accessible : « Solide dans une boule, en perspective », puis le triangle ; jamais le nom
du solide.

**Points déclarés et vecteurs donnés** (chantier [solide-vecteur](../archive/wip/solide-vecteur-progress.md), lot 1,
`solide-vecteurs.test.ts`) — polyèdres seulement, sommets nommés (`sommets:`) exigés. `points: I milieu AE, O
centre ABCD` (`SolideSpec.points`, type `SolidePoint` : `name`, `of` = indices dont il est l'isobarycentre,
`label`) : `milieu` de deux points distincts (sommets ou points **déjà** déclarés, `J milieu IG`), `centre`
d'une face (n'importe quel ordre, rangé dans l'ordre du tour) ou, cube et pavé, `centre ABCDEFGH` (« centre du
cube »). Au plus `SOLIDE_MAX_POINTS` = 8 ; nom pris par un sommet, par la section, ou deux fois → erreur.
**Indices** : les sommets d'abord, puis le n-ième point déclaré à `vertexCount + n` (`solidePoints3` rend les
positions 3D dans cet ordre). `vecteurs: AB, u = AI` (`SolideSpec.vectors`, `SolideVector` : `from`, `to`,
`name` minuscule puis un chiffre éventuel) : au plus `SOLIDE_MAX_VECTORS` = 8 ; vecteur nul (même point, ou
deux points confondus en 3D) → erreur. Scène : `SolideScene.points` (disque + nom), `SolideScene.arrows`
(`SolideArrow` : trait jusqu'au pied de la pointe, `head[0]` = extrémité ; `small` = petite flèche posée
au-dessus du nom d'un vecteur, de gauche à droite). Un nom à chiffre (`w1`) s'écrit w avec 1 en indice
(`SolideLabel.sub` : `tspan` abaissé, taille `SOLIDE_SUB_SCALE` à l'écran, `sub(…)` au PDF), comme `\vec{w_{1}}`
de la phrase de correction ; les noms de points (`O1`) restent en ligne. Les flèches sont en trait plein, même à travers le solide.
Noms des points et des vecteurs posés par `firstFree` : sans toucher une étiquette, un trait (arêtes, flèches,
`segmentHitsBox`) ni un point dessiné ; nom de vecteur du côté extérieur d'abord, près du milieu de la flèche.
Nom accessible : « point I milieu de [AE] », « vecteur AB », « vecteur u égal à AI ». PDF : trait `curve`,
pointe `polygon(fill: black)`.

**Droites données** (chantier [solides-3d](../archive/wip/solides-3d-progress.md), lot 7a, `solide-droites.test.ts`) —
polyèdres seulement, sommets nommés exigés. `droites: (AG), d = (IG)` (`SolideSpec.droites`, type `SolideDroite` :
`from`, `to` = indices de deux points, sommets puis points déclarés ; `name` : une minuscule puis `'` ou un
chiffre, ou `null`) ; parenthèses facultatives ; clé absente → pas de champ `droites` (la figure reste celle
d'avant). Lecture (`readDroites`) : au plus `SOLIDE_MAX_DROITES` = 4 ; erreurs : point inconnu, deux points
confondus, trois points, nom mal écrit, donné deux fois ou déjà pris par un vecteur, **même droite écrite deux
fois** (les deux points de l'une sur l'autre, à `SAME_LINE` près : `(AG)` et `(AO)` avec O centre du cube),
solide rond, sommets sans nom, `section:` dans le même bloc (« ne va pas encore avec ») ; va avec `tracer:` (outil
n° 74). Scène :
`SolideScene.droites` (absent sans droites), une liste de morceaux `SolideLine` bout à bout par droite. La
droite est un objet de l'espace, le même sous tous les angles : la corde dans le solide (`chordInSolid`, moteur
de vue) allongée de `DROITE_OVERHANG` × la plus grande dimension de chaque côté. Tirets (`dashed`) là où une
face passe devant : `hiddenStretches` (moteur de vue, polyèdre **convexe**) coupe le segment là où il traverse
le plan d'une face et là où son dessin croise celui d'une arête, puis lit chaque morceau en son milieu (en
allant du point vers l'œil, traverse-t-on le solide ?). Un bout de droite encore derrière le solide reste en
tirets (diagonale `(DG)` de la face du fond d'un cube, en cavalière) ; `cachees: non` → tout en plein. Posée
sur une face tournée vers l'œil, la droite se voit ; sur une face du fond, non. **Un trait posé sur une arête a
l'état de cette arête** (droite comme côté du bord d'un plan) : un segment dans le plan d'une face que l'œil
voit, de face ou exactement par la tranche (`faceTowardEye`, la règle de `hiddenEdges`), est en plein d'un bout
à l'autre — butée de la vue de dessus ou de dessous, face de côté après un demi-tour
(`solide-bord-en-butee.test.ts`). Les bouts des droites comptent
dans le cadre fixe d'une figure que l'on peut tourner (`reach`). Nom : « (d) » près d'un bout, à côté du
trait (`DROITE_NAME_BACK`, `firstFree`) ; il se tient pendant la rotation comme les autres (une place de plus
dans `labelOffsets`, après les vecteurs) ; les noms des sommets et des points évitent les droites. Écran
(`Solide.svelte`) : `polyline.solide-droite`, trait `--color-fig-bleu`, après les arêtes et avant les
flèches. PDF : `DROITE_STROKE` = `rgb(37, 99, 235)`, un `curve` par morceau. Nom accessible : « droite (AG) »,
« droite d égale à (IG) », jamais une position relative (la réponse).

**Plans donnés** (chantier [solides-3d](../archive/wip/solides-3d-progress.md), lot 7b, `solide-plans.test.ts`) —
polyèdres seulement, sommets nommés exigés. `plans: (BDE), P = (ACG)` (`SolideSpec.plans`, type `SolidePlan` :
`through` = indices de trois points, sommets puis points déclarés ; `name` : une majuscule puis `'` ou un
chiffre, ou `null`) ; parenthèses facultatives ; clé absente → pas de champ `plans`. Lecture (`readPlans`) : au
plus `SOLIDE_MAX_PLANS` = 2 ; erreurs : point inconnu, pas trois points, **trois points alignés**, nom mal
écrit, donné deux fois ou déjà celui d'un point, **même plan écrit deux fois** (`(ABC)` et `(BCD)` d'un cube),
solide rond, sommets sans nom, `section:` dans le même bloc. `plans:` va avec `droites:` et `tracer:` ; le
point où une droite perce un plan n'est jamais dessiné (ce serait la réponse). Scène : `SolideScene.plans`
(absent sans plans), par plan un `SolidePlanShape` : `fill`, le polygone où le plan coupe le solide
(`planeInSolid`, moteur de vue, polyèdre **convexe** : un sommet par sommet du solide posé dans le plan, un par
arête traversée, rangés dans l'ordre du tour) — le triangle BDE pour `(BDE)`, la face entière pour un plan qui
en contient une ; `border`, son bord en morceaux `SolideLine`, en tirets là où une face passe devant
(`hiddenStretches` côté par côté : un côté posé sur une face du fond est caché, comme une arête) ;
`cachees: non` → tout en plein. Le plan ne change ni le cadre, ni les arêtes, ni les noms des sommets. Nom :
« (P) » écrit **dans** le plan quand il y a la place, **à côté de son bord** sinon. La place se choisit une
fois, sur le dessin fixe (`layoutSolide`, `PlanSpot`) : `Draft.plans[].spots` range les points du plan (milieu
du polygone, points vers ses coins et ses côtés, `PLAN_NAME_TOWARD`) du plus dégagé au moins dégagé, et le
premier où le nom ne touche ni trait, ni point, ni étiquette déjà posée (`isFree`) est pris. Aucun (plan vu
presque par la tranche : `(BDE)` d'un cube en cavalière ; plan trop petit : face du dessus d'un `pave 1 1 6`) :
le nom se pose à côté d'un côté du polygone (`borderSpots`, les plus longs côtés d'abord, à `PLAN_NAME_ALONG`
du côté), vers l'extérieur du plan puis vers l'intérieur, tout contre le bord puis plus loin
(`PLAN_NAME_AWAY`) ; à défaut, dans le plan, là où il ne touche au moins aucune étiquette. Une figure tournée
relit ce choix sur le dessin fixe (`planSpots`) : le nom suit son point du plan, ou son point du bord à écart
fixe (ramené dans le cadre) ; il **n'entre pas dans `labelOffsets`**.
Les noms des points déclarés évitent le bord
des plans (second tour de places `POINT_NAME_FAR`, comme avec des droites). Écran (`Solide.svelte`) :
`polygon.solide-plan` sous les arêtes (translucide), `polyline.solide-plan-bord` après elles ; premier plan
`--color-fig-vert`, second `--color-fig-violet` (`.solide-plan-second`). PDF : `PLAN_FILLS`, `PLAN_STROKES`.
Nom accessible : « plan (BDE) », « plan P égal à (ACG) », jamais une position relative.

**Segments donnés et angles droits codés** (outil n° 72 de [outils-manquants](../wip/outils-manquants.md),
chantier [solide-segments](../archive/wip/solide-segments-progress.md), `solide-segments.test.ts`) — polyèdres seulement,
sommets nommés exigés, pas de `section:` dans le même bloc (`tracer:` va avec, outil n° 74). `segments: [EG], [AG]`
(`SolideSpec.segments`, type `SolideSegment` : `from`, `to`, indices de deux points, sommets puis points
déclarés ; crochets facultatifs) et `angles-droits: AEG` (`SolideSpec.rightAngles`, type `SolideRightAngle` :
`from`, `at` — la lettre du milieu, sommet de l'angle — et `to`) ; clés absentes → pas de champ. La clé
`angles-droits` porte un tiret : `KEY_LINE_REGEX` en accepte un entre deux mots. Lecture (`readSegments`,
`readRightAngles`) : au plus `SOLIDE_MAX_SEGMENTS` = 6 et `SOLIDE_MAX_RIGHT_ANGLES` = 3 ; erreurs : point
inconnu, pas deux (trois) points, points confondus, **segment qui est une arête** (« marquer: arete AE »), donné
deux fois, **angle qui n'est pas droit dans le solide** (cosinus au-delà de `RIGHT_ANGLE_COS`). Scène :
`SolideScene.segments` (absent sans l'une ni l'autre clé), une liste plate de morceaux `SolideLine` : les
segments, puis pour chaque angle droit les deux côtés d'un petit carré posé au sommet, dans le plan des trois
points (côté `RIGHT_ANGLE_SIZE` × la plus grande dimension, au plus le tiers du plus court côté de l'angle ; en
perspective, un parallélogramme). Tirets comme les droites (`hiddenStretches`), `cachees: non` → tout en plein ;
tout suit la rotation. Les noms des sommets et des points évitent les segments. Écran : `polyline.solide-droite`
(bleu des droites), après les droites et avant les flèches ; PDF : un `curve` `DROITE_STROKE` par morceau. Nom
accessible : « segment [AG] », « angle droit en E », jamais une longueur. **Piège de la cavalière** : dans un
cube (et un pavé de longueur égale à la hauteur), le dessin de la diagonale [AG] passe par F puis se couche
sur l'arête [FG], qui se voit : ce bout est dessiné en plein. Prendre [DF] (ou [CE], [HB]), ou `tourner: oui`.

**Point sur un segment par une fraction et segments gradués** (outil n° 65 de
[outils-manquants](../wip/outils-manquants.md), chantier `outil-espace`, `solide-tiers.test.ts`) — polyèdres
seulement, sommets nommés exigés. `points: M tel que AM = 1/3 AB` (`readAlong`) : `SolidePoint.along` =
`{ from, to, ratio }`, `of` vide, la fraction **réduite** `[p, q]` (réduite avant le contrôle : 5/20 est admis) avec 0 < p/q < 1 et q ≤ `SOLIDE_MAX_PARTS`
= 10, comptée depuis `from` (`solidePoints3` : `from + p/q × (to − from)`) ; deux points distincts quelconques,
sommets ou points déclarés avant (`J tel que IJ = 1/3 IG`) ; le premier membre doit être le premier point du
segment suivi du nom déclaré (sinon « M se place depuis A (ex. AM = 1/3 AB) »). Le point sert ensuite comme un
autre (milieu, vecteurs, geste, repère). Nom accessible : « point M tel que AM = un tiers de AB »
(`fractionWords` : « la moitié », « deux tiers », « trois quarts »). `graduer: AB 3, [EH] 4`
(`readGraduations`, `SolideSpec.graduations`, type `SolideGraduation` : `from`, `to`, `parts` de 2 à 10 ; au plus
`SOLIDE_MAX_GRADUATIONS` = 4 ; clé absente → pas de champ) : une **arête ou un segment de `segments:`**, sinon
refusé. Scène : `SolideScene.ticks`, un trait par graduation intérieure, en travers du segment projeté, de
longueur fixe à l'écran (`TICK_HALF` = 0,09 cm de part et d'autre), calculé après la mise à l'échelle ; aucun
quand le segment, vu presque par le bout, a des parts plus courtes que `TICK_HALF` ; suit la rotation. Écran : `line.solide-graduation` à bouts droits, après les
segments, dans `Solide.svelte` et dans la figure à geste `SolideGeste.svelte` (`graduer:` va avec `tracer:`) ; PDF : un `curve` noir `cap: "butt"` par trait. Nom accessible : « [AB] partagé en 3 parts égales ».

_Vérifié le 2026-12-08._

**Repère du solide et points par coordonnées** (chantier [solides-3d](../archive/wip/solides-3d-progress.md), lot 7c,
`solide-repere.test.ts`) — polyèdres seulement, sommets nommés exigés. `repere: A ; AB, AD, AE`
(`SolideSpec.repere`, type `SolideRepere` : `origin` et `axes`, le bout de chacun des trois vecteurs ; clé
absente → pas de champ) ; parenthèses autour facultatives. Lecture (`readRepere`) : une origine, trois
vecteurs entre points nommés **qui partent tous de l'origine**, pas dans un même plan (volume rapporté à la
taille du solide). Le repère s'appuie sur les sommets et sur les points déclarés sans coordonnées (milieu,
centre, intersection…) **avant le premier point à coordonnées** : jamais sur un point à coordonnées, ni sur un point déclaré après
(phrase dédiée, `pointsAfterCoords`). Refusé : solide rond, sommets sans nom, `section:` dans le même bloc ;
va avec `tracer:` (outil n° 74). Point par coordonnées : `points: M (1 ; 0,5 ; 1)` → `SolidePoint.coords` (le repère et `values`),
`of` vide, `label` « de coordonnées (1 ; 0,5 ; 1) » ; `solidePoints3` le place en origine + x × premier
vecteur + y × deuxième + z × troisième. Les éléments de `points:` se séparent aux virgules **hors
parenthèses** (`splitItems` : `0,5` reste entier) ; coordonnées séparées par `;`, virgule ou point décimal,
négatifs permis (`-` ou `−`), au plus 3 décimales. Refusé : coordonnées sans `repere:`, deux ou quatre
coordonnées, point qui dépasse le plan d'une face de plus de `DROITE_OVERHANG` × la plus grande dimension
(`solideHull`, `beyondFace` : le solide est convexe, sa boîte ne suffirait pas).
Un `repere:` mal écrit ne donne qu'une erreur, la sienne (les points à coordonnées se taisent). Le point sert
ensuite comme un autre dans `vecteurs:`, `droites:`, `plans:` et les milieux. Scène : les trois vecteurs du
repère sont trois flèches de `SolideScene.arrows`, après celles de `vecteurs:` et avant les petites flèches
des noms — la scène de `repere: A ; AB, AD, AE` est celle de `vecteurs: AB, AD, AE` ; rien de neuf à l'écran
ni au PDF, et tout suit la rotation. Nom accessible : « repère d'origine A », « point M de coordonnées
(1 ; 0,5 ; 1) ».

**Point d'intersection** (chantier [solides-3d](../archive/wip/solides-3d-progress.md), lot 7e,
`solide-intersection.test.ts`) — `points: K intersection (IG) (BDE)` (une droite et un plan, dans un ordre
ou dans l'autre) ou `K intersection (AG) (BH)` (deux droites) → `SolidePoint.meet` (`line` : les deux points
de la droite ; `other` : les trois points du plan ou les deux de l'autre droite), `of` vide, `label`
« intersection de la droite (IG) et du plan (BDE) » ou « intersection des droites (AG) et (BH) ». Les deux
groupes s'écrivent **entre parenthèses, avec les points** (pas avec le nom `d` ou `P` d'une droite ou d'un
plan) ; ni la droite ni le plan n'ont à figurer dans `droites:` ou `plans:`, et rien n'est dessiné d'eux.
Lecture (`readMeet`) ; `solidePoints3` place le point par `meetPoint`. Les points cités sont déclarés avant ;
le point sert ensuite comme un autre (milieu, vecteur, droite, plan, autre intersection, repère s'il est
déclaré avant le premier point à coordonnées). Refusé, avec une phrase : droite parallèle au plan ou dans le
plan, droites parallèles, confondues ou non coplanaires (« ne se coupent pas »), deux plans (leur
intersection est une droite), trois points alignés, deux points confondus, point hors du solide agrandi de la
marge des points à coordonnées (`beyondFace`), `section:` dans le même bloc (`tracer:` va avec, outil n° 74). Un point qui tombe
sur un sommet est accepté. Rien de neuf dans la scène, à l'écran ni au PDF : un point déclaré de plus.

**Repère de l'espace sans solide** (outil n° 73, lot [outil-solide-repere](../archive/wip/outil-solide-repere-progress.md),
`solide-repere-espace.test.ts`) — `forme: repere 4 4 4` : le nombre de graduations des abscisses, des
ordonnées et des cotes, entiers de 1 à `SOLIDE_REPERE_MAX` (10) ; `readRepereAxes`. Forme `repere` de
`SOLIDE_FORMS`, sans solide : quatre « sommets » O, I, J, K (`SOLIDE_REPERE_NAMES`, nommés d'office dans
`SolideSpec.names`) — en 3D (`polyhedronVertices`) O à l'origine, I vers l'œil (la fuyante, dessinée en bas à
gauche), J vers la droite, K vers le haut, le dessin des manuels. Les lignes sans objet (`NOT_ON_REPERE` :
`sommets:`, `repere:`, `marquer:`, `cotes:`, `section:`, `cachees:`, `graduer:`, `pose:`, `etages:`) donnent une erreur chacune et sont retirées. Les points à coordonnées se lisent dans
(O ; I, J, K) sans `repere:` (`frame`), positives ou nulles, dans la **boîte du repère** (`solideHull` : de 0 au
bout de chaque axe, sans marge) ; un point d'intersection hors de la boîte est refusé de même ; un point ne
peut pas s'appeler O, I, J ou K. Milieux, intersections, `vecteurs:`, `droites:`, `plans:`, `segments:`
s'écrivent comme sur un solide, O, I, J, K servant de points. Scène (`polyhedronDraft`) : trois axes de O
jusqu'à `REPERE_AXIS_OVERHANG` (0,6 unité) après la dernière graduation (`repereAxes`), un petit trait à chaque
unité (les `graduations` de la scène, comme `graduer:`), noms de I, J, K en travers de leur axe, du côté du bas
ou de la gauche (`besideAxis`) ; aucune graduation chiffrée. Droites et plans s'arrêtent à la boîte
(`chordInSolid`, `planeInSolid` sur `solideHull`, sans dépassement) ; aucune face, donc `hidden` faux et tout en
trait plein. `tourner: oui` : le centre est celui de la boîte, le cadre contient la boîte et les axes sous tous
les angles. Nom accessible : « Repère de l'espace (O ; I, J, K) en perspective cavalière, axes gradués jusqu'à
4, 4 et 4 », puis points, droites, plans. Rien de neuf dans `Solide.svelte` ni au PDF : la scène suffit.

**Vecteur à tracer avec droites, plans, repère, intersection** (outil n° 74, lot
[outil-solide-repere](../archive/wip/outil-solide-repere-progress.md), `solide-tracer-avec.test.ts`,
`SolideGeste.svelte.test.ts`) — `tracer:` va avec `droites:`, `plans:`, `segments:`, `angles-droits:`,
`repere:`, un point `intersection` et `forme: repere` : le lecteur ne les refuse plus ensemble (`section:` reste
refusé avec eux, `section:` + `tracer:` seuls restent permis). Rien ne change dans le calcul du geste
(`solide-gestes.ts`) : `solidePoints3` place déjà points à coordonnées et intersections, les points cliquables
sont les sommets nommés (O, I, J, K sur un repère sans solide) puis les points déclarés, K compris.
`SolideGeste.svelte` dessine les plans (teinte sous les arêtes, bord après), les droites et les segments comme
`Solide.svelte`, sur la figure de l'élève comme sur celle de la correction, `pointer-events: none` : seuls les
points se touchent. Les flèches du repère (`repere:`) sont des flèches de la scène, déjà dessinées. PDF : rien
de neuf, la scène suffit.

**Bouton « Agrandir »** (chantier [solide-agrandir](../archive/wip/solide-agrandir-progress.md),
`SolideAgrandir.svelte.test.ts`) — sous chaque figure de `Solide.svelte` (bloc sans geste, sans erreur), sans
réglage d'auteur : un bouton « Agrandir » (nom accessible « Agrandir la figure ») ouvre le même dessin dans une
fenêtre (`Dialog` de l'interface, titre lu « Figure agrandie »), aussi large que l'écran le permet sans dépasser
sa hauteur (`min(100%, (100dvh − 9rem) × largeur / hauteur)`). C'est le même `<svg>` dessiné une seconde fois
(snippet `figure`) depuis la même rotation : la grande figure s'ouvre sous l'angle de la petite, tourne si elle
tourne (doigt, souris, flèches, « Vue de départ »), et la petite garde l'angle laissé. Rien n'est replacé : noms,
traits et cotes grossissent avec le dessin. Une figure à tourner garde son cadre fixe : sur un téléphone, elle
gagne environ un tiers, une figure fixe presque le double (non vérifié le 2026-12-08). Fermeture : croix « Fermer », appui à côté, Échap (sur
une figure tournée, Échap ramène d'abord la vue de départ) ; le clavier revient sur le bouton. Un autre bloc
(nouvelle question) referme la fenêtre, qui ne se rouvre pas seule si le premier revient (`enlarged` : un
`$derived` remis à faux quand `node.source` change). **Pas de bouton** dans un choix à cocher, liste corrigée
comprise (contexte `figure-in-choice.ts`, posé par `ChoiceList.svelte` et `MultipleChoiceInput.svelte`, connu
dès le rendu serveur : un bouton dans un bouton casserait la page), ni dans un autre élément que l'on touche
(carte : `CLICKABLE_PARENT`, lu au montage), ni sur une figure à geste (`SolideGeste.svelte`), ni pour
` ```cubes `, ni au PDF ; le chat n'affiche pas ce bloc. Rien n'est enregistré. `createEspaceRotation` connaît les
deux `<svg>` (`figures`) : la dernière posée reçoit la capture du pointeur et le clavier, et la figure de la page
reprend la main à la fermeture.

**Figure que l'on peut tourner** (chantier [solides-3d](../archive/wip/solides-3d-progress.md), lot 2,
[ADR 0045](../adr/0045-figures-de-l-espace-qui-tournent.md), `solide-tourner.test.ts`,
`SolideTourner.svelte.test.ts`) — `tourner: oui | non` (éteint par défaut) → `SolideSpec.rotate` (`true`, ou
absent). Toutes les formes : polyèdres (cube, pavé, prisme, pyramide) avec sommets, `points:`, `vecteurs:`,
`marquer:`, `cachees:` ; cylindre, cône, boule (lot 3, plus bas) ; `section:` et `cotes:` (lot 4, plus bas) ;
figure à geste `tracer:` (lot 5, plus bas).
Une ligne `tourner:` qu'on ne peut pas suivre (valeur autre que `oui` / `non`) **ne met pas le bloc en erreur** : la phrase va dans `EspaceNode.rotationErrors` (jamais dans
`errors`), `rotate` reste absent, la figure se dessine fixe, à l'écran, au PDF et dans une case à geste ;
l'auteur lit la phrase au-dessus de la figure (`SolideRotationNote.svelte`, contexte des erreurs d'auteur). Un
bloc faux par ailleurs garde ses seules erreurs. Scène : `buildSolideScene(spec, vue)` (`vue` : `EspaceVue` du
moteur) dessine le polyèdre vu de là, avec les mêmes règles que le dessin fixe (tirets par `hiddenEdges`, noms
par `freeDirection` / `firstFree`), dans un **cadre fixe** : échelle du dessin fixe, centre du solide (pivot) au
milieu d'un carré de demi-côté
`max(plus grande distance centre → point, demi-étendue du dessin fixe) × échelle + TURN_PAD` (0,75 cm), où la figure tient sous tous les angles de la vue droite — `width` et `height` ne
dépendent pas de `vue`, la page ne bouge pas. À `VUE_DE_DEPART`, c'est le dessin fixe déplacé en bloc. Sans
`vue` (PDF, bloc sans la clé) : le dessin fixe, inchangé. Un vecteur vu par le bout se réduit à un point (pas de
division par zéro dans `arrowOf`). Écran : la vue est un état de `createSolideRotation`
(`solide-rotation.svelte.ts`, lot 5 ci-dessous), attaché au texte du bloc (`node.source`) — un autre bloc
repart de la vue de départ, rien n'est enregistré ni envoyé. Glisser (pointeur capturé, seuil de 4 px,
`touch-action: none` : la page ne défile pas sous le doigt) appelle `turnVue` (0,012 rad par pixel) ; au
premier mouvement, `oblique` descend de 1 à 0 en 250 ms (passage de la cavalière à la vue droite), immédiat si
l'appareil demande moins d'animations ; le SVG d'une figure à tourner ne rogne rien (`overflow: visible`).
Clavier : la figure est atteignable (`tabindex="0"`), les flèches tournent de 15°, Échap ramène à la vue de
départ. Sous la figure, une ligne de hauteur réservée : « Figure à tourner » au repos, le bouton « Vue de
départ » dès qu'elle a tourné (retour animé en 350 ms, le clavier reste sur la figure). Nom accessible : celui
du dessin fixe, plus « figure que l'on peut tourner ». Chat des élèves : rendu restreint, aucun bloc spécial,
donc pas de rotation.

**Vecteur à tracer sur une figure que l'on peut tourner** (lot 5, `SolideGesteTourner.svelte.test.ts`,
`solide-gestes.test.ts`, comportements 38 à 52 du journal) — `tourner: oui` vaut avec `tracer:`. L'état et les
gestes de la rotation (vue, glissement, clavier, passage, retour, noms tenus) vivent dans
`components/markdown/nodes/solide-rotation.svelte.ts` (`createSolideRotation`), partagé par `Solide.svelte` et
`SolideGeste.svelte` ; la ligne sous la figure (« Figure à tourner » / « Vue de départ ») est
`SolideVueDeDepart.svelte`. **Toucher ou glisser** : le pointeur n'est capturé qu'une fois le seuil de 4 px
passé — un toucher sans glissement garde sa cible et pose le point ; un glissement tourne la figure, même parti
d'un point, et le clic que le navigateur envoie ensuite est arrêté sur la figure, à la descente (`capture`),
avant le `onclick` du point. Anneaux, points choisis et flèche sont dessinés depuis la scène de la vue : ils
suivent. La réponse de la case reste `A/G` ; la vue n'y entre pas. Clavier : flèches et Échap remontent du point
à la figure (Tab, Espace et Entrée inchangés). **Deux points au même endroit de l'écran** : la zone de toucher
ne descend pas sous `HIT_MIN` (0,2 cm) ; là où deux zones se recouvrent, `solideTouchedPoint` pose le point le
plus près du doigt, et celui de devant s'ils en sont aussi près à 1 mm (`solidePointNearness` : profondeur vers l'œil dans la vue) — au clavier, chaque point reste lui-même.
`SolideGeste` crée **deux** rotations : la figure de l'élève (ou la bonne réponse seule, `solution`) et la
figure « Correction » tournent chacune de son côté, verrouillées comprises.

**Solides ronds que l'on peut tourner** (lot 3, `solide-ronds-tourner.test.ts`) — le dessin « à plat » d'un
cylindre, d'un cône ou d'une boule (ovales de rapport 0,3) est la vraie vue d'un œil placé à asin 0,3 ≈ 17,5°
au-dessus de l'horizontale, hauteurs non raccourcies. `turnedRoundDraft(spec, vue)` en part : inclinaison du
regard e = asin 0,3 + `vue.pitch` ; un cercle horizontal a pour petit axe r × sin e (signé : négatif, on regarde
par-dessous et le fond passe en bas) ; les hauteurs valent h × cos e × (1 + `oblique` × (1 / cos 17,5° − 1)) —
le passage (`oblique` 1 → 0) ne fait que raccourcir la hauteur d'environ 5 %, les ovales ne bougent pas.
`vue.yaw` ne change rien au dessin (solide de révolution ; accepté par David, Q5 du journal). Tirets :
cylindre, la moitié arrière du cercle du bas vu de dessus, celle du cercle du haut vu de dessous ; cône, l'arc
du fond entre les deux points de tangence vu de dessus, rien vu de dessous (disque de base entier) ; quand le
sommet tombe dans l'ovale (h cos e ≤ r |sin e|), les deux génératrices disparaissent et l'ovale est entier,
sans point ajouté au sommet (Q6) ; boule, le contour reste un cercle, la moitié arrière de l'équateur en
tirets. À `VUE_DE_DEPART` : `roundDraft`, trait pour trait, cotes et section comprises.
Bascule bornée : `turnVue(vue, dyaw, dpitch, tilt)` reçoit la bascule que le dessin ajoute à `vue.pitch`
(`VueTilt` : au repos et dans la vue droite) — `VUE_TILT` pour les polyèdres (0, puis `VUE_DROITE_PITCH`),
`SOLIDE_ROUND_TILT` pour les solides ronds (asin 0,3 dans les deux cas) ; `solideTilt(form)` choisit, et
`Solide.svelte` la passe : la figure s'arrête à la vue de dessus et à la vue de dessous. Cadre : rayon
`hypot(r, h / 2 / cos 17,5°)` autour du milieu de l'axe (boule : r), ou l'étendue du dessin fixe si elle est
plus grande.

**Solides coupés ou cotés que l'on peut tourner** (lot 4, `solide-sections-tourner.test.ts`, comportements 27
à 37 du journal) — `tourner: oui` vaut avec `section:` et `cotes:`, toutes formes. **Cotes** (Q1) : les
longueurs ne sont écrites qu'à la vue de départ (`yaw` 0, `pitch` 0, `oblique` 1, comparés par valeur) ; à
toute autre vue, `buildSolideScene` ne pose ni leur texte ni le trait de renvoi de la hauteur d'une pyramide.
Les traits qui les accompagnent (hauteur du prisme, de la pyramide, du cône ; rayon ; distance du plan) restent
dans `lines` et tournent (Q7) : en tirets, sauf le rayon du disque du haut d'un cylindre (plein vu de dessus,
en tirets vu de dessous). **Cadre** : le carré fixe, agrandi de la place que prennent les cotes à la vue de
départ (`layoutSolide(spec, VUE_DE_DEPART).coteMarks`, placées sans nom tenu) — il n'est plus forcément carré
ni centré sur le solide, mais ne change pas quand les cotes s'effacent. **Section** (Q8) : toujours dessinée
pareil, polygone teinté et contour plein épais, même derrière le solide. Pavé, cube : `boxSection` passe par la
projection de la vue, chaque point reste sur son arête. Solides ronds : `turnedRoundDraft` place un point du
solide par `place(x, y, z)` (tour `vue.yaw` autour de l'axe, puis inclinaison) — coupe horizontale du cylindre
et coupe de la boule : un ovale de même aplatissement que les bases (boule : centre à d × cos e au-dessus du
centre, sans étirement) ; coupe du cylindre parallèle à l'axe : rectangle qui tourne autour de l'axe (largeur ×
|cos yaw|), comme le rayon coté — seuls cas où `vue.yaw` change le dessin d'un solide rond. **Noms** : ceux des
points de la section (IJKL) sont tenus pendant la rotation comme les autres ; `labelOffsets` compte une place
par nom (sommets, section, points, vecteurs, droites, dans cet ordre), jamais pour une cote, et existe dès la vue de
départ d'une figure cotée. L'angle libre d'un nom (`freeDirection`) se calcule dans le repère du dessin fixe
(`fixedVertices`), figure tournée comprise : deux angles libres égaux (sommets D et F d'un pavé) sont
départagés par le dernier chiffre, qui doit être le même au repos que dans le dessin fixe — sinon le nom
changeait de côté dès qu'on ajoutait `tourner: oui` (pavé 4 × 2 × 3, F). De retour à la vue de départ pendant
que les noms se replacent, les cotes et le renvoi sont ceux du repos (`coteLabels`, `coteLines`) : rien ne saute.

**Noms tenus pendant la rotation** (demande de David après essai, 2026-11-26 : recalculés à chaque image, ils
sautaient d'un côté à l'autre de leur point). Une scène tournée rend `labelOffsets` : la place de chaque nom de
`labels` par rapport à son point d'attache (sommet, point déclaré, milieu du vecteur, bout de la droite) ;
absente du dessin fixe.
Redonnées à `buildSolideScene(spec, vue, held)`, ces places sont appliquées telles quelles au lieu d'être
cherchées (`nameAt`) ; toutes ou aucune (un nombre de places qui n'est pas celui des noms : placement habituel).
`solide-rotation.svelte.ts` : `holdNames()` au début d'un mouvement (glissement, flèche du clavier, retour à la vue de
départ) garde les places du moment ; `settleNames()` à l'arrêt (doigt levé, touche relâchée ou figure quittée,
fin du passage à la vue droite, fin du retour) fait glisser les noms en 150 ms vers les places de la vue, d'un
coup si l'appareil demande moins d'animations. Pendant la rotation, un nom tenu peut donc passer sur un trait.

**Vecteur à tracer** (chantier [solide-vecteur](../archive/wip/solide-vecteur-progress.md), lot 2,
`solide-gestes.test.ts`) — geste de l'élève, `tracer: vecteur AB + AD + AE`, puis `depuis A` facultatif
(origine imposée ; sans lui, origine libre : tout représentant est juste). Polyèdres seulement, sommets nommés
exigés ; `vecteurs:` peut l'accompagner (vecteurs donnés dessinés). Combinaison : au plus `SOLIDE_MAX_TERMS` = 6
vecteurs entre points nommés (sommets, points déclarés) **ou nommés dans `vecteurs:`** (`2 u - v`, `u + 1/2 AE` :
`u` remplacé par ses deux points), signes `+`/`-`, coefficients **entiers ou fractions irréductibles de
dénominateur 2, 3 ou 4** (D-SV2 : `2 AB`, `1/3 AE`, `3/2AB` ; tiers : `G centre BCD` ; `1/5`, `0` refusés,
`2/4` refusé avec « écrire 1/2 », la phrase de l'élève reprenant l'écriture de l'auteur) → `SolideSpec.task`
(`SolideTask` : `terms` = `coef`, `from`, `to`, `name` si écrit par son nom ; `origin` = indice ou `null`).
Refusé (message au prof, « Solide indisponible » pour l'élève) : solide rond, nom de point inconnu, nom de
vecteur absent de `vecteurs:` (« u : aucun vecteur de ce nom dans vecteurs: »), vecteur nul (un terme `AA`, ou la somme), extrémité qui ne tombe sur **aucun point
cliquable** depuis l'origine imposée (ou depuis aucun point si elle est libre), `depuis Z` inconnu, deux lignes
`tracer:` (clé répétée). Points cliquables (`solideClickablePoints`) : sommets **nommés**, puis points
déclarés — pas de milieux automatiques. Calcul en 3D (`utils/solide-gestes.ts`, tolérance relative 1e-9 à la
taille du solide). Question : une case `type: 'text'`, `construire: 'solide'` (« solide à geste »), `case: N`
posée par le générateur ; réponse de l'élève `A/G` (noms de l'origine puis de l'extrémité) ; réponse attendue
(`expectedSolideAnswer`) = les couples justes séparés par `|`, celui de la correction d'abord (`A/G`,
`A/B|D/C|E/F|H/G`) ; juge `isSolideAnswerCorrect` : l'un des couples. Correction (`solideSolutionVector`) :
depuis l'origine imposée, sinon depuis le premier point du premier vecteur de la combinaison (s'il la porte,
sinon le premier couple juste). Phrases (`solideVectorMistake`) : « Il faut placer l’origine et l’extrémité. »
(origine déjà posée, par l'élève ou d'office : « Il faut placer l’extrémité. ») ; « Ton origine et ton extrémité sont au même endroit. » ;
« Ta flèche va dans le mauvais sens. » ; « Ta flèche ne part pas de l’origine imposée. » ; sinon « Ta flèche
représente $\overrightarrow{AC}$, pas $\overrightarrow{AB}+\overrightarrow{AD}-\frac{1}{2}\overrightarrow{AE}$. »
(`combinationLatex`, formules `$…$` ; un vecteur nommé s'écrit $\vec{u}$, `w1` → $\vec{w_{1}}$). PDF : le solide seul ; `solved` ajoute la flèche juste aux vecteurs
donnés, en vert (dernière des flèches de `buildSolideScene`). **Corrigé dessiné** (`solution: oui` avec
`tracer:`, sans `case:`, outil 24) : `SolideSpec.solution` ; l'écran (`Espace.svelte` → `SolideGeste`
`solution`) et le PDF dessinent la flèche juste ; `findSolidesToBuild` l'écarte (aucune case). Énoncé d'évaluation : rien à masquer (la combinaison est la tâche).

À l'écran (`SolideGeste.svelte`, `Espace.svelte` l'aiguille dès que `spec.task` existe et que le bloc est sans erreur ;
`FillBlanksInput` et `BuildAnswer` reconnaissent `construire: 'solide'`) : le solide de `Solide.svelte`, et sur chaque
point cliquable un anneau avec une zone de toucher de rayon `HIT_RADIUS` (0,45 cm, réduit à la moitié de l'écart
entre deux points proches à l'écran) (`role="button"`, « Point A », `aria-pressed` ; « Point A, origine » ou
« Point A, extrémité » une fois posé). Toucher pose l'origine, puis l'extrémité ; boutons « Origine » / « Extrémité » (choix de ce
que pose le prochain toucher) et « Effacer » ; origine imposée : A posée d'office, ni toucher ni bouton
« Origine » / « Extrémité » (il n'y a rien à choisir), seul « Effacer » reste. La flèche de l'élève est dessinée par `solideArrowBetween` (bleu), dès que les deux bouts sont distincts.
Rien n'est émis avant un toucher (la case reste vide) et le cadre, le dessin, les noms ne donnent aucune réponse.
Faux : la phrase (`InlineMarkdown`, formules rendues) et un second dessin « Correction » avec la flèche juste en vert ;
bonne réponse / verso de la copie : la flèche juste seule (`solution`).

_Vérifié le 2026-12-08._

**Patron d'un solide** (chantier [solides](../archive/wip/solides-progress.md), lot 4 : affichage, § 9 du journal) —
`src/lib/ubumark/__tests__/espace/patron-*.test.ts` :

````text
```patron
solide: pave 4 2 3
forme: 7
sommets: A B C D E ? G H
faces: numeros
marquer: face 2, sommet A
cotes: cm
```
````

Même nœud `espace`, genre `patron`, lu par `parser/patron-parser.ts` (`PatronSpec` : `solid`, `dims`,
`dimsWritten`, `cells`, `layout`, `faux`, `turn`, `mirror`, `bottom`, `names`, `numbers`, `marks`, `cotes`).
`solide:` (obligatoire) : les mots et dimensions de ``solide (`readForm`), sans cône ni boule (ni prisme,
pyramide à base de 5 à 8 côtés : `PATRON_SOLIDS`) ; `cube` seul
→ dimension 1, sans cotes possibles. `forme:` : cube, pavé → `1` à `11` (`CUBE_NETS` : 1-6 « 1-4-1 », la croix
en 1 ; 7-9 « 2-3-1 » ; 10 « 2-2-2 » ; 11 « 3-3 ») ou `faux 1` à `faux 8` (`FALSE_CUBE_NETS`) ; cube → aussi une
**grille** en retrait (`X` / `.`, au plus 6 × 6 et 10 cases, reliée par les côtés) : sans `faux: oui` elle doit
se plier en cube, avec elle ne doit pas (refus situé dans les deux cas) ; prisme `1` (triangles sur le
rectangle du dessous) ou `2` (sur deux rectangles) ; pyramide (étoile), cylindre : `1`. `tourner: 0 | 90 | 180 |
270` (sens des aiguilles), `retourner: oui` (miroir) : le dessin déplacé **en bloc**, noms et numéros suivent.
`dessous: N` (cube, pavé) : la case N devient ABCD. `sommets:` : les noms des sommets **du solide** (ordre de
``solide), `-` sans nom, `?` une fois (« ? » partout où vient ce sommet) ; refusé sur un faux patron (deux sommets au même coin trahiraient le faux). `faces: numeros` ; `marquer:` `face N`,
`face <place>` (la case qui devient cette face, lue « face N » par le lecteur d'écran ; refusée sur un faux patron), `sommet X` (un point sur chaque coin X) ; `cotes:` comme
``solide. Calcul `utils/espace-patrons.ts` (pur, écran = PDF) : `patronNet` **déplie** le polyèdre de
``solide (`polyhedronVertices`, `solideTopology`) le long d'un arbre de faces — grille : le solide roule sur
les cases depuis la case du dessous (face racine vue de l'intérieur : A en bas à gauche, le patron se plie vers
le lecteur), elle se plie si 6 cases donnent 6 faces différentes (`notFolding` sinon) ; prisme, pyramide :
arbres fixes ; cylindre : rectangle 2πr × h et deux disques. Chaque coin sait sur quel sommet il vient ; deux
faces qui se chevauchent sur le dessin (`overlap`) → erreur. Faces numérotées dans l'ordre de lecture **avant**
`tourner:`. `buildPatronScene` : plus grand côté `PATRON_SIZE` = 6 cm, côté commun à deux faces → pli (trait fin
`PATRON_FOLD_STROKE`), sinon contour ; noms dans le plus grand angle libre hors des faces ; cotes : chaque
longueur différente une fois, sur le côté du contour le plus extérieur dont le texte ne touche pas une autre
étiquette, à défaut sur un pli (base de la pyramide), jamais 2πr (cylindre : rayon en tirets et h) ; prisme
isocèle : hauteur du triangle en tirets. Nom accessible (`patronLabel`) : « Assemblage de polygones à plier »,
puis numéros, marques, cotes — **jamais « patron » ni le nom du solide**. PDF : Typst natif. Fiche du catalogue
(les 11 patrons et 8 faux patrons dessinés) : `src/lib/block-catalog/patron.ts`.

_Gestes de l'élève_ (lot 5, § 10 du journal, `spec.task` : `PatronTask`, exclusifs ; `case: N` posé par le
générateur) — `__tests__/espace/patron-gestes.test.ts`. `designer: opposee | voisines | sommet A | face EFGH` :
l'élève touche des faces (une ou plusieurs, rien ne dit combien) ; les faces attendues (`task.faces`, ordre de
lecture) sont calculées **au parseur** par le pliage (`targetFaces`, `utils/patron-gestes.ts`) : `opposee` = la
face du solide sans sommet commun avec la face marquée (unique, sinon « pas de face opposée » : pyramide,
rectangle du prisme), `voisines` = une arête commune, `sommet A` = les faces qui contiennent A, `face EFGH` = la
face de ces sommets ; un sommet visé **écrit** sur le patron (`sommets:`) est refusé, ses coins donneraient la
réponse. `opposee` / `voisines` exigent **une** face marquée ; les noms se lisent dans `sommets:`, à
défaut les noms par défaut (ABCDEFGH, ABCDEF, SABCD, SABC) d'un sommet laissé sans nom ; refusé sur un faux
patron et le cylindre. `completer: 4` (1 à `PATRON_COMPLETE_MAX` = 3 cases, cube seulement, vrai patron) : les
cases retirées, les faces restantes reliées ; refusé avec `sommets:`, `faces: numeros`, `marquer:`, `cotes:`
(ils diraient où va la face). Les deux clés se repèrent aussi accentuées (`Compléter:`, `désigner:`),
comme le parseur les lit. Réponses (`patron-gestes.ts`, pur) : `designer:` → numéros des faces touchées,
croissants (`'2,4'`), juste si mêmes faces (`isDesignerCorrect`) ; `completer:` → le quadrillage de travail
(`completerFrame` : la grille **telle que dessinée**, tournée / retournée, recadrée sur les faces **données**
— un vide d'un seul côté montrerait la face manquante — et agrandie d'autant de cases que de faces retirées), `1` = donnée, `2` = posée (`'00000/00100/21110/00100/00000'`), juste si les 6 faces se
**plient en cube** où qu'elles soient (`isCompleterCorrect`, `cubeCellsFold`) — le juge ne compare jamais à la
case retirée ; `completerHasOtherSolutions` cherche une autre pose qui plie. Écran : `PatronGeste.svelte`
(faces = boutons « Face N » à bascule ; emplacements en pointillés = `completerSpots`, cases vides qui touchent
une face, compteur « Faces à poser » ; focus en trait, jamais `outline` dans un SVG en cm) ; `Espace.svelte` y
aiguille un patron à geste hors question (geste libre). PDF : `designer:` → le patron, corrigé (`solved`) :
faces attendues en gris foncé (la face de départ reste gris clair) ; `completer:` → faces données, autres cases du cadre en pointillés, corrigé : faces
retirées en gris. **Corrigé dessiné** (`solution: oui` avec `designer:` ou `completer:`, sans `case:`, outil 112) :
écran (`PatronGeste` `solution`) et PDF résolus, sans geste ni case, comme ``cubes.

**Opération posée en colonnes** (chantier [operations-posees](../archive/wip/operations-posees-progress.md),
addition, soustraction, multiplication, division en potence) — `src/lib/ubumark/__tests__/operation/` :

````text
```operation
calcul: 56,75 + 234 + 0,8
cases: aucune
```
````

`calcul:` (obligatoire) : 2 ou 3 termes pour `+`, 2 pour `−` (`-` et `–` acceptés), le premier le
plus grand, 2 facteurs pour `×` (`x` et `*` acceptés) ; virgule ou point, espaces de milliers
acceptés ; 10 chiffres au plus avant la virgule, 3 après ; 2 termes pour `÷` (`:` et `/` acceptés,
voir **Division**). Facultatives : `placer: oui` (l'élève place les nombres, voir **Nombres à
placer**), `cases: résultat | aucune` (défaut
`résultat` : cases du résultat à remplir ; `aucune` : opération résolue ; `termes` : les nombres
posés seuls, sans résultat ni retenues ni case, addition et soustraction seulement), `retenues: oui | non`
(cases de retenue, ou retenues écrites), `méthode: compensation | cassage` (soustraction seulement ;
compensation : petit 1 devant le chiffre du haut et contre celui du bas de la colonne suivante —
à remplir, une seule case par colonne, contre le chiffre du haut (en haut à gauche, à cheval sur
le trait, pas dans la rangée des retenues de l'addition, qui n'est pas dessinée), le 1 du bas suit ;
cassage : chiffre barré, nouvelle valeur au-dessus), `alignement: gauche | droite` (avec
`cases: termes` seulement : opération **mal posée exprès** pour un QCM « Quelle opération est bien
posée ? », une grille par choix d'un bloc ````choix ; `gauche` : chaque nombre commence à la
première colonne, `droite` : chaque nombre finit à la dernière, virgule ignorée, refusé avec des
entiers qui seraient bien posés ; la virgule est dessinée où elle tombe ; le bloc ne refuse pas une grille
mal posée identique à la bonne : `gauche` l'est quand les nombres ont autant de chiffres avant la
virgule, `droite` quand ils en ont autant après ; le modèle s'en garde par ses conditions, décision
Q3 du chantier `operation-alignement` ; modèles publiés : QCM « Quelle addition / soustraction est bien posée ? », CE2, CM1 et 6e, `scripts/questions/operation-bien-posee/` ; `scripts/questions/sonde-operations.ts` signale deux grilles identiques dans un énoncé : `gauche` = `droite` quand les nombres ont autant de chiffres en tout). Le bloc calcule lui-même résultat et retenues
(`operationResult`, chiffre par chiffre, jamais en flottant) : l'auteur ne les écrit pas. À
remplir, une addition a une colonne de plus que son plus long terme (la largeur ne trahit pas la
retenue finale). Virgules alignées ; carreaux vides à droite des décimaux plus courts, jamais de
zéro ajouté. Scène partagée `utils/operation-scene.ts` ; écran en grille HTML (carreaux de cahier),
PDF en `table` Typst native (sans les cases de retenue : l'élève écrit sur papier libre). Aucune
valeur attendue dans le DOM d'une case à remplir.

**Nombres à placer** (`placer: oui | non`, outil 119, journal
[outil-operation-placer](../archive/wip/outil-operation-placer-progress.md)) : addition et soustraction à
remplir seulement (refusé avec `cases: aucune` ou `termes`, avec `alignement:`, sur une
multiplication ou une division). La grille est celle de l'opération à remplir (colonne de la
retenue finale comprise), mais chaque nombre arrive **collé à gauche** : il commence à la colonne
du nombre qui a le plus de chiffres avant la virgule (`87` sous le `12` de `1 245`) ; des nombres
déjà bien placés ainsi arrivent **collés à droite** ; des nombres de même forme (autant de chiffres
avant et après la virgule, `45 + 37`) arrivent bien placés, le bloc laisse passer
(`operationPlacement`, `placedTermRow`). Chaque ligne a ses boutons ◀ ▶ (flèches ← → sur un
bouton), grisés par `aria-disabled` au bord de la grille (un bouton `disabled` perdrait le focus).
La virgule du résultat n'est pas dessinée : l'élève la pose comme pour une multiplication ; noms
accessibles neutres (« case 3 en partant de la droite »). **Valeur de la case** : le résultat seul
quand tous les nombres sont bien placés (juge ordinaire), sinon suivi du décalage de chaque ligne
par rapport à sa bonne place (`1332@0;-2`, `placedAnswer`) ; `''` quand rien n'est saisi et que les
nombres sont à leur place de départ. Le validateur juge fausse toute valeur d'opération qui porte
un `@` (`placementVerdict`, `@` illisible compris), sans remarque : la grille dit « Ce nombre est mal
placé : unités sous unités, virgule sous virgule. » et le corrigé montre le résultat et « (nombre
mal placé) », jamais les décalages. Une valeur au `@` illisible remet les lignes à leur place de
départ. Lecteur d'écran : après un décalage, « 87 : dernier chiffre en case 2 en partant de la
droite » (neutre). Correction à l'écran : lignes mal placées surlignées, le message, opération
résolue à côté. Retour sur la question : lignes remises où l'élève les avait laissées. Sans case
(aperçu, flash) : les nombres à leur place de départ, sans boutons. PDF : « Pose et calcule :
1 245 + 87 » au-dessus d'un quadrillage vide de la même taille. Fiche d'automatismes : corrigé
sans la ligne `placer:` (`cases: aucune`).

**Multiplication** : le facteur qui a le plus de chiffres (virgule ôtée) est posé en haut, égalité →
ordre écrit (6 chiffres au plus en haut, 3 en bas). Facteurs alignés à droite sur leur dernier
chiffre (pas virgule sous virgule), virgules à leur place ; une ligne de produit partiel par chiffre
non nul du bas, décalée de son rang, zéros de décalage écrits (la ligne d'un 0 est sautée), `+`
devant la dernière, second trait ; une seule ligne non nulle (`× 7`, `× 10`) → résultat directement
sous le trait. Résultat : décimales des deux facteurs réunies (`2,5 × 4` → `10,0`). À remplir : autant
de colonnes que les chiffres des deux facteurs réunis, virgule du résultat **non dessinée** (l'élève
la posera), produits partiels en cases d'aide (pointillés, une case de plus que le nombre du haut,
plus le décalage, zéros de décalage compris), une rangée de retenues au-dessus du haut et une pour
l'addition des produits partiels ; résolue : retenues de l'addition seules s'il y a des produits
partiels. Saisie dans une question (§ 11 du journal) : l'élève **pose la virgule** du résultat (« , »
ou « . » dans une case → virgule à droite de cette case, sans toucher à son chiffre ; une seule,
retapée → enlevée ; clavier `inputmode="decimal"`, même pour un produit d'entiers) ; les cases se
lisent avec sa virgule (`readOperationAnswer(…, comma)` ; virgule sans chiffre à sa gauche → 0
implicite ; case vide à droite du dernier chiffre ignorée si la virgule est à sa gauche, sinon
réponse vide) ; la valeur est jugée (`2,5 × 4` saisi `10` sans virgule : juste). Produits partiels
et retenues de leur addition saisissables, chiffres seuls, jamais jugés ni gardés. Noms accessibles
neutres (« Résultat, case 3 sur 5 en partant de la droite », « Produit partiel 1, case 2… ») : « chiffre
des unités » dirait où est la virgule. Correction : virgule mal placée surlignée, virgule oubliée →
sa place entourée (`wrongComma`) ; retour sur la question : réponse remise alignée à droite, virgule
comprise (`commaFromAnswer`), zéros de fin possiblement perdus (`10,0` → `10`).

**Division** (lot 3, § 12 du journal) : potence à la française — dividende en haut à gauche, diviseur
à droite, trait vertical sur toute la hauteur, trait sous le diviseur, quotient dessous. Diviseur
entier de 1 ou 2 chiffres, non nul ; dividende de 6 chiffres au plus, décimales comprises.
`quotient: entier | décimal` (défaut : `entier` si le dividende est entier — division euclidienne,
quotient et reste —, `décimal` s'il est décimal ; `entier` avec un dividende décimal refusé) ; un
quotient décimal doit s'arrêter au plus tard au millième (`10 ÷ 3` avec `quotient: décimal` refusé). `étapes: soustractions
| restes` (défaut `soustractions` : sous chaque dividende partiel, le produit soustrait avec `−` et
trait, puis le reste avec le chiffre abaissé ; `restes` : les restes seuls). `méthode:` et
`retenues:` refusés sur une division, `étapes:` et `quotient:` sur les autres opérations. Un 0 au
quotient ne fait pas de ligne (le chiffre suivant s'abaisse sur la même ligne) ; une ligne de reste
n'écrit pas ses zéros de tête (`06` → `6`). Quotient décimal résolu : zéros ajoutés au dividende,
plus clairs (`785,00`). À remplir : quotient en cases (autant que de colonnes du dividende), reste en
cases sous la zone (autant que de chiffres du diviseur ; euclidienne seulement), et à la place des
étapes une zone quadrillée libre dont la hauteur ne dépend que du dividende, du diviseur et d'`étapes:` (des
lignes prêtes trahiraient la longueur du quotient) ; quotient décimal : carreaux libres à droite du
dividende jusqu'au millième. Scène `utils/operation-division-scene.ts` (`buildDivisionScene`,
`divisionResult`) ; nom accessible « Division posée en potence ». Dessinée par
`OperationDivision.svelte` (appelé par `Operation.svelte`). Saisie dans une question (§ 12-13 du
journal) : une division **euclidienne porte deux cases** (quotient puis reste : `case: N` posé, le
reste est la case N + 1 ; `operationCaseCount`), une division décimale une seule (le quotient). Le
quotient se saisit **de gauche à droite** (le curseur passe à droite ; Retour arrière sur une case
vide efface celle de gauche) ; l'élève pose sa virgule comme au lot 2 ; lecture
(`utils/operation-division-answer.ts`, `readQuotientAnswer`) : cases vides à droite ignorées, zéros
de tête retirés, case vide au milieu → réponse vide, décimales de fin vides = 0 (`2,1` juste pour
`4,20 ÷ 2`). Le reste se saisit de droite à gauche (`readRemainderAnswer`) ; vide → réponse vide,
pas de 0 implicite. Zone des étapes et carreaux libres à droite du dividende : chaque carreau prend
un chiffre ou `−`, jamais jugé ni gardé ; flèches dans les quatre sens. Correction : chiffres faux du
quotient comparés case par case depuis la gauche (un zéro de tête écrit décale, jamais faux ;
`wrongQuotientDigits`), virgule absente ou mal placée surlignée (`wrongQuotientComma`), reste
(`wrongRemainderDigits`) ; potence résolue à côté. Noms accessibles neutres (« Quotient, case 1 sur 4
en partant de la gauche », « Reste, case 1 sur 2 en partant de la droite »).

Dans une question, un bloc à remplir porte **une** case (division euclidienne : deux) (clé `case: N`, posée par
`assignBlankIndices`, jamais écrite par l'auteur ; refusée avec `cases: aucune`). `Operation.svelte`
reçoit alors `answer` : cases du résultat saisies de droite à gauche (le curseur passe à gauche,
Retour arrière sur une case vide efface celle de droite, flèches ↑/↓ d'une rangée de cases à
l'autre, tout autre caractère ignoré), carreaux de
40 px, grille qui défile dans son cadre sur téléphone. Les cases se lisent comme un nombre
(`utils/operation-answer.ts`, `readOperationAnswer`) : cases de tête vides ignorées, décimales de fin
vides comptées 0 (`0,5 + 0,5`, élève « 1 » : juste), case vide au milieu, ou entre la virgule et le premier chiffre (`0,05 × 0,3` saisi
`_ _ , _ 1 5`), → réponse vide, la case surlignée, et la grille le dit (`onIncomplete`, aussi pour le quotient et le reste d'une division : verso « Ta réponse : incomplète », E113) ; zéros de tête et zéros décimaux de fin retirés (`1,0` → `1`), espaces de
milliers posés — jamais de remarque de forme que la grille impose. Petites cases de retenue (≈ 28 px) :
aide, jamais jugée ni gardée. Réponse fausse : chiffres faux surlignés (`wrongResultDigits`),
opération résolue à côté ; bonne réponse affichée (`showCorrectAnswers`) : opération résolue.

**Collection d'objets** (chantier [collection](../archive/wip/collection-progress.md), CP-001, CP-070,
CP-004 en partie) — `src/lib/ubumark/__tests__/collection/` :

````text
```collection
dizaines: 2 ; 3
unités: 8 ; 1
dessin: paquets
```
````

`dizaines:` (0 à 10) et `unités:` (0 à 100), au moins l'une des deux ; une valeur par collection,
séparées par `;` (1 à 3 collections ; ligne absente = 0) ; 100 objets au plus par collection.
Facultatives : `dessin: barres | paquets` (barres de dix cubes et cubes, ou 10 jetons entourés et
jetons ; défaut `barres`), `unités en: vrac | rangées` (rangées de 5 + 5 ; défaut `vrac`),
`légendes:` (une par collection, 40 caractères ; A, B, C d'office s'il y en a plusieurs), `taille:`
(2 à 12 cm, largeur d'une collection **pleine largeur** : une plus étroite garde la même échelle,
objets de même taille d'une collection à l'autre ; 8 cm à l'écran comme au PDF, 3 cm dans un choix
d'une case choix). Groupes de dix en haut, objets
isolés dessous ; groupement partiel (3 dizaines et 15 unités) accepté. Le vrac est tiré d'une graine
faite du contenu du bloc et du rang de la collection : même bloc → même dessin, à l'écran comme au
PDF ; deux objets restent à 1,5 objet l'un de l'autre au moins. Chaque objet de la scène
(`utils/collection-scene.ts`) porte sa valeur (1 ou 10) ; hasard, vrac,
décalage et toucher viennent de `utils/scene-commune.ts`, partagé avec la monnaie (instantanés
`collection-scene-figee.test.ts` : un objet déplacé d'un centième les fait échouer). À l'écran,
**toucher pour marquer** : un objet touché est barré (aide de comptage, non jugée, rien
d'enregistré, effacée à la collection suivante ; « Effacer les marques ») — classe `SceneMarks`
de `nodes/scene-marks.svelte.ts`, commune aux deux blocs. Nom accessible
« Collection d'objets », **jamais le nombre**. PDF en Typst natif, noir sur blanc ; un dessin
plus large que sa colonne (fiche à deux colonnes, ~8,5 cm) y est réduit en entier, proportions
gardées, un dessin qui tient garde sa taille (`fitToColumn`, V339, décision de David du 2026-12-21 ;
test compilé `collection-typst-colonne.test.ts`). Dans un choix d'une
case choix : `--collection-taille: 3cm` (comme l'horloge) ; série figée : `withChoiceCollectionSize`.

**Centaines et milliers** (chantier [collection-centaines](../archive/wip/collection-centaines-progress.md),
CE1-001 à 003, CE2-001, 002, 005) — `collection-centaines.test.ts` : `centaines:` (plaques de cent) et
`milliers:` (gros cubes de mille), écrites comme `dizaines:`, dans n'importe quel ordre. Un bloc qui en
écrit une est **grand** (`spec.large`) : plafonds `COLLECTION_LARGE_LIMITS` (milliers 9, centaines 40,
dizaines 30, unités 100, valeur 9 999 au plus), `dessin: paquets` refusé (matériel multibase seulement),
objets dessinés à moitié taille (`COLLECTION_LARGE_VIEW` : 4 plaques par rangée), 12 cm pleine largeur
par défaut (`--collection-defaut` à l'écran, sous `--collection-taille` du contexte). De haut en bas :
gros cubes, plaques, barres, cubes, chaque zone revenant à la ligne. Plaque : carré quadrillé 10 × 10 ;
gros cube : perspective cavalière, trois faces quadrillées — faces (`faces`) et traits (`lines`)
calculés par la scène, pour l'écran comme pour le PDF (`polygon` Typst). Un petit bloc garde sa graine
et son dessin d'avant (instantanés inchangés).

**Collection à construire** (chantier [construire](../wip/construire-progress.md), CP-002) —
`src/lib/ubumark/__tests__/collection/collection-construire.test.ts`,
`CollectionConstruire.svelte.test.ts` : `construire: 34` (1 à 9 999) remplace les quantités ; `dessin:`
choisit le matériel, `taille:` reste ; `milliers:`, `centaines:`, `dizaines:`, `unités:`, `unités en:`, `légendes:` sont refusées
(plan vide, objets rangés d'office). L'élève touche la réserve (« Ajouter une barre de dix », « Ajouter
un cube », ou paquet / jeton) pour poser un objet, touche un objet posé pour l'enlever ; « Enlever »
à côté de chaque bouton pour le clavier, « Tout enlever » ; 10 groupes et 100 objets isolés au plus.
Le total n'est jamais affiché ni dit (nom accessible « Ta collection »). Calcul pur
`utils/collection-construire.ts` (valeur, réponse `''` si vide, scène en `rangées`, réserve,
construction juste) ; dessin des objets partagé `CollectionObjets.svelte`. Dans une question, le bloc
porte une case (`case: N`, posée par le générateur) dont la réponse est la valeur posée, jugée comme
une case ordinaire ; la composition (2 barres + 14 cubes) vit dans le composant, redessinée en dizaines
et unités s'il est remonté avec une seule valeur. Faux : « Ta collection vaut 32. » (ou « est vide ») et
une construction juste à côté ; bonne réponse affichée : la construction juste seule. Hors question
(aperçu, cours) : le même geste, rien de jugé. PDF : la réserve en petit et un cadre vide en
pointillés, où l'enfant dessine. **À partir de 100** (`collection-centaines`, Q3) : réserve déduite de la
valeur (`reservePieces` : plaques dès 100, gros cubes dès 1 000 ; « Ajouter une plaque de cent », « un
gros cube de mille »), plafonds `buildLimits` (ceux d'un grand bloc), grand dessin ; `paquets` refusé.
Sous 100, rien ne change. Construction juste et redessin d'une réponse seule : du plus grand rang au
plus petit (`solutionBuild`, `buildFromAnswer(réponse, valeur)`).

**Pièces et billets** (chantier [monnaie](../archive/wip/monnaie-progress.md), CP-043, CP-042 ; CP-044 et
CP-071 en partie ; centimes : chantier [monnaie-centimes](../wip/monnaie-centimes-progress.md), CE1-054 à 057, 086) — `src/lib/ubumark/__tests__/monnaie/` :

````text
```monnaie
billets: ; 1×10
pièces: 10×1 ;
légendes: Léa ; Tom
```
````

`billets:` (5, 10, 20, 50, 100, 200, 500 €) et `pièces:` (1, 2 € ; 1, 2, 5, 10, 20, 50 c, écrites
`50c`, `50 c` ou `0,50`) : au moins l'une des deux, en liste
(`20 10 10`) ou comptée (`2×10`, `x` et `*` valent `×`, `0×10` admis), triées du plus grand au plus
petit ; ou `montant:` (0 à 1 000 €, écrit `3,45`, `3 € 45 c`, `3 € et 45 c` ou `345c`, milliers séparés ou non : `1 000`, jamais mêlé aux
deux autres) : le bloc choisit les coupures, « le moins d'objets » (`decomposeAmount`, glouton, exact
pour l'euro). Un ensemble par valeur séparée par `;` (1 à 3, vide admis, ligne absente = aucun) ;
1 000 € et 30 objets au plus par ensemble. Les valeurs du nœud sont en euros (`0.5` = 50 c) ; tout
calcul se fait en **centimes entiers** (`utils/monnaie-valeurs.ts` : `toCents`, `readAmount`,
`amountAnswer`, `amountWords`, `denominationLabel`, `denominationName`), jamais 0,449999 €. Messages
situés : coupure inconnue (avec la liste de ce qui existe, l'unité écrite sur **chaque** valeur — `5 c, 10 c, 1 €` —
car `5, 10 c` recopié en `réserve: 5 10 c` donnerait un billet de 5 € sans erreur), pièce écrite en billet ou
l'inverse (`pièces: 5` ajoute « pour 5 centimes, écris 5c »), plus de deux chiffres après la virgule, montant
resté en fraction (`{{eval:345/100}}` donne `\dfrac{69}{20}` : le message dit d'écrire `{{eval:…;d}}`).
Facultatives : `disposition: rangé | mélangé` (défaut `rangé` ; `mélangé` : billets dans un ordre
tiré, pièces en vrac), `légendes:`, `taille:` (comme la collection : 8 cm pleine largeur, même
échelle d'un ensemble à l'autre). Les ensembles se placent côte à côte s'ils tiennent, sinon l'un
sous l'autre. Pas de `prix:` : le prix va dans l'énoncé. **Rendu stylisé**
(aucun élément des vrais billets ni pièces, règles BCE : [journal § 6](../archive/wip/monnaie-progress.md)) :
plus la valeur est grande, plus la coupure est grande, centimes compris (toutes les pièces de centimes
plus petites que 1 €, contrairement aux vraies) ; valeur écrite au centre (`50 c`, `2 €`), répétée en
petit dans deux coins d'un billet (écarté du bord : `cornerInset`, pour `500`) ; la pièce de 2 € a un anneau ; pièces de centimes cuivre (1, 2, 5 c)
et dorées (10, 20, 50 c) — teinte claire de `--color-fig-marron` ; doré = `--color-fig-jaune` réchauffé
d'`--color-accent` en clair (sinon kaki), vieil or mêlé de `--color-fig-marron` en sombre (loin du jaune des
euros, `--color-primary`) ; au PDF deux
gris (`coinFamily`). Billets en haut, pièces dessous ; scène
`utils/monnaie-scene.ts` (hasard, vrac et toucher de `scene-commune.ts`, graine = ce qui se dessine),
marquage au doigt `SceneMarks`. Dessin en `overflow: visible`, comme la collection : sinon Chrome rogne au pixel le bord droit du cadre. Nom accessible « Pièces et billets » : les valeurs sont écrites
(l'enfant les lit), **jamais le total**. PDF en Typst natif, gris cernés de noir ; une légende a une colonne d'au moins 3 cm (si la rangée la tient), centrée, non justifiée. Dans un choix d'une
case choix : **10 cm**, pas 3 (à 3 cm les valeurs ne se lisent plus ; à 6 cm, un petit porte-monnaie restait illisible, décision du 2026-10-26) ; **tous les choix d'une case choix à la même échelle** : si la colonne est plus étroite que le plus large, ils sont réduits ensemble (`monnaieChoiceSize`, `utils/monnaie-choix.ts` : `--monnaie-taille: min(10cm, 100cqw / r)`, la colonne du choix en `container-type: inline-size`) ; un bloc à `taille:` donnée par l'auteur garde sa taille et n'entre pas dans ce calcul (l'auteur décide) ; au corrigé, l'étiquette d'un choix dessiné (« bonne réponse »… ; horloge et collection comprises) passe sous le dessin, pour lui laisser la même largeur ; série
figée : `withChoiceMonnaieSize` (10 cm ; au PDF, la page les tient).

**Monnaie à construire** (chantier [construire](../wip/construire-progress.md) § 6, CP-044, CP-071,
CP-045) — `src/lib/ubumark/__tests__/monnaie/monnaie-construire.test.ts`,
`MonnaieConstruire.svelte.test.ts`, `monnaie-centimes.test.ts` : `construire: 35` ou `construire: 3,45`
(1 c à 1 000 €) remplace les coupures ; `réserve: 1 2 5 10 20` (ou `2 1 50c 20c 10c`) donne les
coupures permises (défaut : 1, 2, 5, 10, 20, 50 €, plus les six pièces de centimes si la somme en a ;
existantes, une fois chacune) ; `taille:` reste ; `billets:`, `pièces:`, `montant:`, `légendes:`, `disposition:` sont
refusées (plan vide, rangé d'office) ; `réserve:` sans `construire:` aussi. Une somme qui ne se fait
pas avec la réserve en 30 objets au plus est une erreur située. L'élève touche la réserve (« Ajouter
un billet de 10 € », « Ajouter une pièce de 2 € », « Ajouter une pièce de 50 centimes ») pour poser une coupure, touche une coupure posée
pour l'enlever ; « Enlever » à côté de chaque bouton, « Tout enlever » ; bouton grisé si l'ajout passe
1 000 € ou 30 objets. La somme n'est jamais affichée ni dite (nom accessible « Ton argent »). Calcul pur
`utils/monnaie-construire.ts` (somme en centimes, réponse `35`, `3,45`, `2,2` ou `1 000` — écrite comme le juge ordinaire l'attend : ni zéro final (« zéros inutiles », faux en `zeros: 'strict'`) ni millier collé (« mal espacé » avec `spacesFromFourDigits`), test de bout en bout `generation-construire.test.ts` ; l'élève ne la lit pas, la correction dit « 2 € et 20 c » ; `''` si vide —, plafonds, construction juste « le moins
d'objets » **avec la réserve**, par programmation dynamique en centimes, par pas du plus grand diviseur commun : avec 2 et 5 €, 6 € = 3 × 2 €) ; dessin
des coupures partagé `MonnaieObjets.svelte`. Case, correction (« Tu as posé 32 €. », « Tu as posé 3 € et 45 c. », « Tu n'as rien
posé. ») et PDF (réserve en petit, cadre vide en pointillés) : ceux de la collection à construire. Copie corrigée et verso de la flash-card : `BuildAnswer.svelte` (`components/questions/`) montre le plan verrouillé **sans réserve** (`showReserve={false}`, sur les deux composants à construire) — la construction de l'élève, ou la construction juste seule ([questions.md](questions.md)).

_Vérifié le 2026-12-08._

### Cases à compléter

| Où                     | Écriture                                   | Test                                                                              |
| ---------------------- | ------------------------------------------ | --------------------------------------------------------------------------------- |
| Texte                  | `{{blank:N}}`                              | `src/lib/ubumark/__tests__/parser/markdown-parser.test.ts`                        |
| Formule                | `\placeholder[N]{}`                        | `src/lib/components/questions/__tests__/QuestionCard-champ-stable.svelte.test.ts` |
| ` ```loi `             | `P = 1/2 ; ?`                              | `src/lib/ubumark/__tests__/stat-chart/markdown.test.ts`                           |
| ` ```effectifs `       | `masquer: fréquences`                      | `src/lib/ubumark/__tests__/stat-chart/frequency-table-masks.test.ts`              |
| Cellule de tableau PDF | `$\text{……}$` s'écrit en texte, comme `……` | `src/lib/ubumark/generators/__tests__/trou-tableau-typst.test.ts`                 |

_Vérifié le 2026-12-08._

### Paramétrage (modèles de question)

`{{a}}` (variable), `{{random:1..10}}` ou `{{1..10}}` ou `{{a|b|c}}` (tirage), `{{eval:a+b}}`
(calcul), `{{blank:N}}` (case). Exemple : `'{{a}} + {{b}} = {{sum}}'` résolu en `'5 + 10 = 15'`
(`src/lib/ubumark/__tests__/parameterization/resolver/text-resolver.test.ts`). Une accolade LaTeX
collée à un marqueur (`\dfrac{{{a}}…}`) est lue comme groupe LaTeX
(`src/lib/ubumark/__tests__/parameterization/parser/triple-brace.test.ts`). Les variables se
résolvent dans l'ordre de déclaration (`resolveVariables`) ; `detectCircularDependencies` et
`validateVariables` refusent les cycles et références inconnues.

**Écriture d'un nombre calculé** (`{{eval:…}}`, `evaluateAstWithModifiers` dans
`src/lib/mathAST/eval/evaluate-with-modifiers.ts` ; décisions de David). Jamais la
notation JS (`3e-7`, `1e+22`) : le parseur LaTeX lit `e` comme la constante d'Euler. Le séparateur
décimal reste le point (la virgule est posée au rendu, `toFrenchDecimal`).

Règle : **jamais un chiffre faux ; notation scientifique seulement si demandée par `;sci` ou si le
résultat est approché et ≥ 10¹⁵** (`MAX_EXPANDED_MAGNITUDE`).

Une **grandeur** s'écrit dans une unité tapée, et une durée tapée en h et min en h-min-s
(`{2[h]}{30[min]}`) : règle dans [grandeurs.md](grandeurs.md#calculer--tidy-une-unité-tapée). La
**valeur d'une variable** reste UNE grandeur (`resolveVariables` passe `durations: 'single'` à
`resolveExpression`) : `t = {{eval:1[h]+30[min]}}` vaut `90[min]`, et
`{{eval:{{t}}*2}}` se calcule.

| Modificateur | `0.0000001*3`      | `10^22`                   | `10^22/3`                         |
| ------------ | ------------------ | ------------------------- | --------------------------------- |
| aucun        | `0.0000003`        | `10000000000000000000000` | `3.33333333333333 \times 10^{21}` |
| `;d`         | `0.0000003`        | `10000000000000000000000` | `3.33333333333333 \times 10^{21}` |
| `;sci`       | `3 \times 10^{-7}` | `10^{22}`                 | `3.33333333333333 \times 10^{21}` |

Un entier EXACT (calculé en rationnels : `10^22`, `2^80`, `factorial(18)` → `6402373705728000`)
s'écrit toujours en entier, quelle que soit sa taille, avec ou sans `;d`. Un résultat approché
≥ 10¹⁵ passe en notation scientifique (mantisse à 15 chiffres significatifs) : au-delà, les
chiffres d'un flottant seraient inventés. **Limite connue** : un résultat approché garde
15 chiffres significatifs, donc un décimal à 16 chiffres juste sous 10¹⁵ perd sa fin
(`{{eval:100000000000000.5}}` rend `100000000000001`). Un petit nombre est toujours développé (`0.0000003`).
Une fraction exacte reste une fraction ; `1 000 000` reste `1000000` (pas de détection de
puissance simple) ; mantisse 1 : `10^{-7}`. Aucune dépendance au niveau du modèle. `;sci` sur une grandeur écrit le nombre en syntaxe
maison (`0.0000003[m];sci` → `3*10^{-7}[m]`, `10^{-7}[m]`) ; avec `;hms` ou un calcul littéral,
c'est une faute d'auteur (« ;sci : … »). Un résultat non fini (`10^400`) lève « Résultat non
fini ». Un nombre JS réinjecté dans une expression relue (tirage `{{random:…}}`, règle de
validation `custom`) passe par `numberToLatexSafe` (`mathAST/common/numeric.ts`), jamais
`String(n)` (`String(3e-7)` = `3e-7`, relu 3e − 7). Tests :
`src/lib/mathAST/eval/__tests__/evaluate-with-modifiers-sans-notation-js.test.ts`.

**Décimales et arrondis**. Règle : **un zéro final ne s'écrit que s'il dit quelque
chose : arrondi, centimes, ou demandé par l'auteur.** Sans réglage, `1.5` reste `1,5`.

| Modificateur | Ce qu'il fait                                                  | Exemples                                                                      |
| ------------ | -------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| `;dN`        | au moins N décimales, **sans arrondir** (N de 1 à 15)          | `1.5;d2` → 1,50 · `4;d2` → 4,00 · `3.755;d2` → 3,755                          |
| `;aN`        | arrondit à N décimales et en écrit exactement N (N de 0 à 15)  | `2.675;a2` → 2,68 · `3.04;a1` → 3,0 · `-2.345;a2` → −2,35 · `2.6;a0` → 3      |
| `;pN`        | arrondit à N chiffres significatifs, tous écrits (N de 1 à 15) | `3.04;p2` → 3,0 · `0.00456;p2` → 0,0046 · `9.96;p2` → 10 · `0.0996;p2` → 0,10 |
| `;sci;pN`    | notation scientifique, mantisse à N chiffres                   | `1234;sci;p2` → 1,2 × 10³ · `3;sci;p2` → 3,0 × 10⁰                            |

`;d` seul garde son sens (écriture décimale). L'arrondi se fait **au plus proche, 5 vers
l'extérieur, sur la valeur exacte** (2,675 → 2,68, là où un calcul en flottants donnerait 2,67) ;
un résultat irrationnel (`sqrt(2);a4`) est arrondi depuis sa valeur à 15 chiffres. Les espaces de
groupement restent ceux du rendu (`1234;p2` → 1200, `123456;p2` → 120 000). Avec une grandeur :
`{{eval:(x)[m];a2}}` → 1,50 m, et `;[cm]` convertit **avant** d'arrondir (`1[min];[h];a2` → 0,02 h).
`;+` et `;()` lisent le signe écrit (`-0.001;a2,+` → +0,00). **Refusés** (erreur de tirage) : `;a`
avec `;p` ; `;dN` avec `;a` ou `;p` ; `;a`, `;p` ou `;dN` avec `;hms` ; `;sci` avec `;a` ou `;dN`
(arrondir avec `;pN`) ; `;a`, `;p` sans chiffre ; N hors bornes ; `;aN`, `;pN`, `;dN` sur un
calcul littéral.

**Euro** : une grandeur en euros (`€`, `euro`, `euros`, `EUR`) sans `;aN`, `;pN`, `;dN` ni `;sci`,
écrite avec UNE décimale, en prend deux : `(37/10)[€]` → 3,70 €, `12[€]` → 12 €, `4.25[€]` et
`3.755[€]` inchangés (tout est écrit). Un réglage écrit l'emporte (`12.345[€];p3` → 12,3 €). Ce
complément est fait sur le résultat du `{{eval}}` (`euroWriting`), pas dans l'écriture des unités
(`generateUnit`), qui sert aussi aux réponses des élèves.

`round(x, n)` (n entier de 0 à 15) : le même arrondi exact que `;aN`, mais la **valeur** seulement,
sans zéro d'écriture (`round(3.704, 2)` vaut 3,7). Les moitiés vont vers l'extérieur, `n = 0`
compris (`round(-2.5, 0)` = −3), alors que `round(x)` garde son comportement historique
(`round(-2.5)` = −2) : il ne change pas, à cause des modèles publiés. Calcul évalué et compilé
(`mathAST/eval/decimal-rounding.ts`) ; dans le chemin compilé, un `n` invalide (négatif, non
entier, > 15) donne NaN au lieu de lever.

**Avertissements** de `pnpm question:specs` (`checkTemplate`, sans effet sur le verdict) : des
euros qui gardent plus de deux décimales sans `;aN`, `;pN` ni `;dN` ; `;dN` sur une valeur qui a
plus de N décimales ; dans une case sans `precision`, une réponse attendue arrondie (`;aN`, `;pN` :
l'élève qui n'arrondit pas serait compté faux sans message) ou à décimales imposées (`;dN` :
l'élève qui recopie ces zéros serait en forme à améliorer), écrite dans l'attendu ou dans une
variable qu'il cite (`{{p}}`). Les deux premiers sont dits par les `{{eval}}` du tirage RETENU
(`collectEvalWarnings` / `warnEval`, `mathAST/eval/eval-warnings.ts` ; `generateInstance` écarte
ceux d'un tirage rejeté par une condition) ; au plus trois différents sont listés. Tests : `src/lib/questions/generator/__tests__/eval-ecriture-nombres.test.ts`,
`src/lib/mathAST/eval/__tests__/round-decimales.test.ts`,
`src/lib/questions/review/__tests__/ecriture-nombres-warnings.test.ts`.

_Vérifié le 2026-12-08._

## Le pipeline

```
source (TemplateMarkdown)
  │  resolveVariables + resolveText        (modèles de question seulement)
  ▼
ResolvedMarkdown
  │  parseMarkdown
  │    1. dedentIndentedFences            fences indentées de 1-3 espaces ramenées à la marge
  │    2. extractMathOutside              $…$ / ~…~ → placeholders §M:n§, HORS des blocs (blockLineRanges)
  │    3. parseBlocks                     blocs spéciaux d'abord, puis code, citations, listes, tableaux, paragraphes
  ▼
DocumentNode (AST)
  ├── écran : MarkdownRenderer.svelte
  │     cache (getCachedAST) → restrictDocument si mode restreint → mots cliquables (linkDocument)
  │     → nodes/*.svelte ; blocs dessinés : parser → spec → utils/*-scene.ts → SVG
  └── PDF : generateTypst (typst-generator.ts → generateBlock)
        → *-typst.ts (cetz, tabvar) ; courbe/figure/stats depuis la MÊME scène → typst.ts WASM
```

Points à retenir :

- **Deux tableaux de lignes.** `parseBlocks` reçoit `lines` (formules remplacées) et `originalLines`
  (texte intact) ; les blocs ` ```courbe `, ` ```figure `, statistiques et de code sont
  repérés dans les deux et **appariés par rang** — une formule `$$` sur plusieurs lignes placée
  avant décalerait sinon les indices.
- **Détails d'une correction au PDF** (ADR 0017, D8) : un encadré `> [!méthode|rappel|attention]`
  devient un `#block` à bord gauche coloré, fond pâle et titre dans la langue du document
  (`detailKindLabel` : Méthode / Rappel / Attention, Method / Reminder / Warning) ; le rappel est
  imprimé un peu plus petit, **à sa place** (pas en marge, contrairement au grand écran). Détails en
  ligne `[…]{.type}` : calcul en gris, les autres sur fond teinté (`wrapInlineDetail`). Le bord et le
  titre portent l'information : une photocopie en noir et blanc reste lisible. Une citation `>`
  ordinaire reste un `#quote`. Test : `src/lib/ubumark/generators/__tests__/encadres-typst.test.ts`.
- **Blocs de contenu en formule** (`\textcolor`, `\boxed` → `#text(…)[$…$];`, `#box(…)[$…$];`) :
  `;` final, comme pour `wrapInlineDetail` — sans lui, une `(` collée après le bloc
  (`\textcolor{…}{(x+3)}(4x-2)`) est lue par Typst comme les arguments de l'appel (« invalid number
  suffix ») et tout le PDF échoue. Typst consomme le `;` en math, dans les arguments (`bold`,
  `frac`) et en fin de ligne de matrice (`];;`). Tests : `typst-generator.test.ts` (« suivi d'une
  parenthèse »).
- **Cellule de tableau** : une chaîne (`TableCellNode.content`), relue à l'affichage. `$…$` et
  `~…~` y sont des formules, lues de gauche à droite (`$…$` d'abord : le `~` d'espace insécable
  d'un `$…$` n'ouvre rien ; `~~…~~` non plus). Un `\~` d'auteur, dés-échappé par l'extraction,
  est ré-échappé par le parseur (`restoreCellContent`) et affiché `~` — écran : `parseCellContent` de
  `TableNode.svelte` ; PDF : `processTableCellContent` (`typst-generator.ts`), qui convertit
  `~…~` comme un paragraphe (`customInlineMathToTypst`). Tests :
  `src/lib/ubumark/generators/__tests__/tilde-tableau-typst.test.ts`,
  `src/lib/components/markdown/__tests__/tilde-tableau.svelte.test.ts`.
- **Marques dans une cellule sans trou** (écran) : `**gras**`, `*italique*` /
  `_italique_` et `` `code` `` sont rendus comme dans un paragraphe (`tableCellMarkedInline`,
  `table-cell-inline.ts`), seulement si la cellule se lit comme UN paragraphe de texte et de
  formules portant au moins une marque. Sinon, rendu ordinaire ci-dessus : `- 3` ou `1. a` (lus
  comme listes), lien, trou, mention restent du texte — aucune cellule n'affiche de lien ni de
  champ, chat élève restreint compris. Deux gardes contre le parseur de paragraphe, plus large que
  CommonMark : une marque qui s'ouvre ou se ferme sur une espace (`3 * 4 * 5`) et un `_` ou un `*`
  dans un mot hors formule (`x_1`, `snake_case`, `a*b*c`, donc aussi `**un**deux`) laissent la
  cellule telle quelle. Les cellules à trous
  passent par `tableCellInlineNodes` (`FillBlanksInput`) ; le PDF n'est pas concerné. Tests :
  `src/lib/components/markdown/__tests__/gras-cellule-tableau.svelte.test.ts`.
- **Dans une liste**, un autre chemin : `parseContentWithCodeBlocks` et `textWithUnclosedBlocks`
  (`markdown-parser.ts`), avec `SPECIAL_BLOCK_KINDS` (variation, probtree, trig, line, qr, et la
  plupart des blocs plus récents jusqu'à `ranger` : la liste fait foi).
  Les formules du bloc y sont restaurées (`restoreMathPlaceholders`) avant le parseur du bloc.
- **Les nœuds dessinés portent `spec` (ou `null`) et `errors`** : `parseCourbeContent`,
  `parseFigureContent`, `parseStatChartContent(kind, source)` rendent **toujours** un nœud.
- **Scène partagée.** `buildCourbeScene`, `buildFigureScene`, `buildStatChartScene` sont appelées
  par le composant Svelte ET par le générateur Typst : l'écran et le PDF ne peuvent pas diverger
  sur les graduations, les points, les étiquettes.
- **Le rendu n'instancie rien** : `MarkdownRenderer` reçoit un contenu déjà résolu.

_Vérifié le 2026-12-08._

## Invariants

1. **Les formules ne sont pas extraites des blocs** (`extractMathOutside` + `blockLineRanges`) :
   un `$` dans un bloc de code ou un bloc spécial reste du texte du bloc. Un bloc de code affiche
   ses formules **exactement écrites** (`restoreRawMath`).
2. **Un bloc n'avale jamais la suite du document.** Un bloc spécial non fermé s'arrête à sa
   première ligne vide (`unclosedBlockEnd`) ; un ` ``` ` lointain ne le ferme que si le texte
   intermédiaire ne ressemble pas à un paragraphe (`bodyOpensParagraph`, `specialBlockEnd`). Règle
   volontairement **étroite** : une faute de frappe dans un bloc fermé ne doit pas le rendre non
   fermé (sinon son ` ``` ` de fin ouvre un bloc de code qui avale toute la fiche).
3. **Un bloc mal écrit ne disparaît pas.** variation / probtree invalides → bloc de code avec
   leur source ; courbe / figure / statistiques → nœud en erreur avec messages situés (`Ligne 2 : …`).
   Le prof voit le message (`showAuthoringErrors`, `authoring-errors.ts`), l'élève un cadre neutre.
4. **Une seule erreur Typst fait échouer tout le PDF** ([ADR 0004](../adr/0004-pdf-typst-et-jspdf.md)) :
   un générateur ne doit jamais émettre de Typst invalide ; en cas de doute, cadre neutre
   (`FIGURE_TYPST_UNAVAILABLE`).
5. **Rien de lourd dans le chunk des pages Markdown.** `figure-parser.ts` n'importe pas
   `geometry-core` ; `FigureBlock.svelte` charge `FigureBlockView.svelte` à la demande ;
   `typst-generator.ts` passe par `renderFigureTypst` (registre). Tout module qui appelle
   `generateTypst` pour un PDF importe `src/lib/ubumark/generators/figure-typst-setup.ts` — sinon
   chaque figure devient « Figure indisponible » sans erreur. Garde :
   `src/lib/ubumark/__tests__/figure/figure-typst-setup.test.ts`.
6. **Passe tardive sur l'AST d'un énoncé : ne pas changer sa forme.** Les rendus itèrent les nœuds
   avec l'indice comme clé ; une transformation arrivée après le premier affichage (mots cliquables)
   qui ajoute ou découpe des nœuds fait recréer les champs de réponse — l'élève perd sa saisie. On
   **annote** les nœuds existants (`TextNode.terms`), on ne les découpe pas. Garde :
   `src/lib/components/questions/__tests__/QuestionCard-champ-stable.svelte.test.ts`.
7. **L'AST en cache n'est jamais modifié** : `restrictDocument` et `linkDocument` rendent des copies.
8. **Mode restreint = liste blanche** (`ALLOWED_NODE_TYPES` dans `restricted-rendering.ts`) : le chat
   élève n'affiche aucun bloc spécial, ni vidéo, ni image hors stockage du projet. Un nouveau type de
   bloc y est donc exclu **par défaut** — ne pas l'ajouter à la liste sans décision de David.
9. **Budget de rendu par document** (`DOCUMENT_FIGURE_LIMITS`, `render-budget.ts`) en plus des
   limites par bloc (`FIGURE_LIMITS`, `COURBE_LIMITS`) : au-delà, cadre neutre.
10. **Langue du document** : décimaux « 0,3 » en français, « 0.3 » en anglais, à l'écran
    (`content-locale.ts`) comme au PDF (option `language` de `generateTypst`, `toLocaleDecimal`).
    Conventions de la virgule et du point partout sur le site : [ecriture-des-nombres.md](ecriture-des-nombres.md) ;
    en français, une virgule nue entre deux chiffres d'une formule (`0,05`) est décimale (ADR 0059).
    Espaces fines de groupement dès 5 chiffres, chaque côté de la virgule à part (`1024`,
    `30\,000`, `0{,}123\,45` ; règle du BIPM, `mathAST/digit-grouping.ts`) ; dès 4 pour une
    question réglée « Espaces dès 4 chiffres » (`content-digit-grouping.ts`). Même règle pour les nombres
    des légendes et résumés de simulation (`simulation-scene.ts`, `stat-chart-scene.ts`) et pour
    `\np` à l'import LaTeX (`importers/latex/converters/`).
    Courbe « selon n » (`MeanScene`, `.fréquence` de l'Atelier, `buildRunningFrequencyScene` de
    la calculatrice) : droite de référence facultative (`StatChart` et `stat-chart-typst.ts` la
    sautent si absente) ; la graduation du bord droit (`1000`, `10 000`) est alignée à droite
    à l'écran, sinon elle sortait du cadre.
    `withNormalCurve` (`simulation-scene.ts`, lois-post-bac L3g) : l'histogramme des moyennes
    ramené à une aire de 1 et la courbe N(μ ; σ²/n) par-dessus (`densityCurve`), pour le curseur
    du théorème central limite de l'Atelier ; `HistogramScene.samples` (de quoi retirer les
    échantillons) n'est posé que par l'Atelier, jamais par un bloc de document.
11. **`builders/` ne calcule rien** : le tableau affiché vient de la grille de `mathAST` qui écrit
    aussi la conclusion ; recalculer les ferait diverger.
12. **Valeur masquée `?` d'un bloc à geste** (chantier [fuite-enonce](../archive/wip/fuite-enonce-progress.md)) :
    l'énoncé envoyé pendant une évaluation notée remplace la valeur à trouver par `?`
    (`placer: A=? ; B=?` en ` ```line ` / ` ```courbe `, `tracer: ?` en ` ```courbe ` (vecteur : `tracer: vecteur u = ? depuis A`, seules les coordonnées masquées, `maskVectorValue`), `placer: M=? ; N=?` en ` ```trig `, `placer: ?` en ` ```horloge ` — `? s` pour une heure à secondes —,
    `construire: ?`, `colorier: ?`, `??1` et `?` dans un tableau de signes à compléter, `Natation = ?` pour une barre de `placer:`, `Notes = ? ; ? ; ? ;
? ; ?` pour une boîte à moustaches de `placer:`, `données:` compris). Les parseurs la
    lisent comme une valeur de remplacement (`utils/masked-value.ts`) : mêmes noms, même nombre de
    points ou de barres, même figure, aucune vérification de la valeur ; elle ne sert qu'au dessin
    de la solution, jamais montré avant la correction du serveur. Écrite par un auteur, elle est
    refusée par le générateur (`buildAnswerOf`). Monnaie à construire sans `réserve:` : l'énoncé masqué
    écrit la réserve par défaut de la somme (`defaultReserve`, pièces de centimes comprises si elle en a),
    sinon l'élève ne pourrait plus poser `3,45` (`maskMonnaie`, `masked-statement.ts`). Lot 2, des
    lignes réécrites : ` ```cubes ` `retrouver:` → `hauteurs: ? ? / 0 ?` (l'empreinte, vue de dessus
    donnée) et `vues: face 2 1 ; droite 1 2` (une hauteur par colonne de chaque vue donnée,
    `givenViews` ; `CubesGeste` les dessine telles quelles) : tout assemblage qui a ces vues étant
    juste, les hauteurs ne pouvaient pas partir ; ` ```patron ` `completer:` → le patron amputé en
    grille, déjà tourné et retourné, et `completer: ? ?` (`task.masked` faces à poser,
    `completerStart`) ; ` ```figure-a-completer ` → `verifier: ?` (sauf `verifier: mesure AOB` et `verifier: mesure AB`, laissés tels quels, leurs points calculés réécrits en coordonnées : `maskMeasureFigure` ; `gestes:` et `tracer:` d'une épure retirés) (`spec.masked`, l'outil ou la palette
    déduite écrits en `outils:`). Pas masqués : `dessiner:` des cubes (la perspective est la figure), `designer:` du
    patron (la tâche, dans la consigne). Gardes : `questions/__tests__/masked-statement.test.ts` et
    `masked-statement-lot2.test.ts`, `FillBlanksInput-enonce-masque.svelte.test.ts` (même HTML
    avec l'instance complète), `tests/integration/evaluation-notee-serveur.test.ts`.

_Vérifié le 2026-12-08._

## Comment étendre — nouveau bloc spécial

Modèle complet : ` ```effectifs ` / ` ```nuage ` (genres de `stat-chart`). Pour un genre statistique de plus, ajouter le mot à `STAT_CHART_KINDS` suffit au
repérage ; pour un **nouveau type** de bloc :

1. **Spécification TDD** (CLAUDE.md) : comportements en français, validés par David, avant tout code.
2. **Type** : `src/lib/ubumark/types/<bloc>.ts` (nœud avec `spec | null` et `errors`), ajout à
   l'union `BlockNode` de `src/lib/ubumark/types/ast.ts`.
3. **Parseur** `src/lib/ubumark/parser/<bloc>-parser.ts`, sur le patron de `figure-parser.ts` :
   `is<Bloc>BlockStart`, `find<Bloc>Blocks`, `parse<Bloc>Content(source)` (toujours un nœud),
   `parse<Bloc>(lines, start, end)`. Léger : aucun import lourd.
4. **Branchement** dans `markdown-parser.ts` : premier niveau (`parseBlocks`, avec appariement
   `lines` / `originalLines`), listes (`SPECIAL_BLOCK_KINDS`, `parseContentWithCodeBlocks`, `textWithUnclosedBlocks`),
   lignes protégées des formules (`block-ranges.ts`), règles de fermeture (`block-closure.ts`).
5. **Scène** `src/lib/ubumark/utils/<bloc>-scene.ts` : calcul pur, partagé écran / PDF.
6. **Rendu écran** `src/lib/components/markdown/nodes/<Bloc>.svelte` + aiguillage dans
   `MarkdownRenderer.svelte`, `nodes/ListNode.svelte` et `nodes/StaticBlockNode.svelte` ;
   `pnpm svelte:autofix` sur chaque `.svelte`.
7. **PDF** `src/lib/ubumark/generators/<bloc>-typst.ts` + `case` dans `generateBlock`
   (`typst-generator.ts`). Si le code est lourd : registre, comme la figure.
8. **Éditeur riche** : `markdown-import.ts` (aller-retour en `codeBlock` de son langage).
9. **Tests** (voir ci-dessous) puis `pnpm check:ubumark` sur un dossier témoin.

_Vérifié le 2026-12-08._

## Tests

Tous dans `src/lib/ubumark/**/__tests__/` (projet vitest `server`), composants dans
`src/lib/components/markdown/**/__tests__/` (`*.svelte.test.ts` : projet `client`). Ciblés uniquement :

```bash
pnpm test:server src/lib/ubumark/__tests__/stat-chart/markdown.test.ts
pnpm test:client src/lib/components/markdown
```

Pour un bloc, la batterie attendue (patron : `src/lib/ubumark/__tests__/courbe/`,
`src/lib/ubumark/__tests__/stat-chart/`) :

| Fichier type                                                                                                                                                                         | Ce qu'il verrouille                                                                     |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| `*-parser.test.ts`                                                                                                                                                                   | grammaire, erreurs situées                                                              |
| `markdown.test.ts` / `*-markdown.test.ts`                                                                                                                                            | reconnu par `parseMarkdown`, au premier niveau ET en liste ; aller-retour éditeur riche |
| `scene.test.ts`                                                                                                                                                                      | géométrie de la scène                                                                   |
| `typst.test.ts`, `src/lib/ubumark/generators/__tests__/`                                                                                                                             | Typst produit (texte ; `*-typst-compilation.test.ts` compilent pour de vrai)            |
| `src/lib/ubumark/__tests__/blocs-non-fermes.test.ts`, `blocs-speciaux-fermeture.test.ts`, `blocs-speciaux-listes.test.ts`, `fences-indentees.test.ts`, `formules-hors-blocs.test.ts` | invariants 1 à 3 pour tous les blocs                                                    |

⚠️ La plupart des tests Typst vérifient le **texte** produit, pas la compilation (sauf les
`*-typst-compilation.test.ts` et quelques autres, comme `coupures-colonnes.test.ts`). Avant de
publier du contenu, compiler la fiche complète (démarche : [fiches-exercices](../pratiques/fiches-exercices.md)).

_Vérifié le 2026-12-08._

## Contrôle d'auteur : `pnpm check:ubumark`

```bash
pnpm check:ubumark <dossier> [lettres de fonctions, ex. C,P]
```

Passe chaque `.md` du dossier : formules `~…~` et `$…$` en erreur rouge, lettres découpées (nom
de fonction non déclaré, `CM` lu `C·M`), grec sans antislash (`findBareGreekNames`), `\unit`
résiduel, blocs ` ```courbe ` / ` ```figure ` en erreur ou hors fenêtre, blocs ` ```horloge `,
` ```operation `, ` ```collection `, ` ```monnaie `, ` ```partage `, ` ```cubes `, ` ```solide `,
` ```patron ` et ` ```scratch ` en erreur (dans les choix d'un ` ```choix ` aussi).
`scripts/lib/controle-ubumark.ts` ajoute : commande inconnue de MathLive (`validateLatex`), bloc
refusé par son parseur (un `code-block` d'un langage de `SPECIAL_BLOCK_LANGUAGES`), et pour
` ```probtree ` la virgule décimale (`A:0,25` est lu « probabilité 0, issue 25 ») et une somme
différente de 1. Entre tildes, `4!=24` et `n!=n*(n-1)!`, lus « ≠ » par la syntaxe maison, sont signalés
(V392) : écrire `4! = 24`, ou `3 != 0` pour un vrai « différent de ». Sortie 1 si un problème. À lancer **avant** d'écrire des énoncés ou corrigés en base.

_Vérifié le 2026-12-08._

## Décisions

- [ADR 0004](../adr/0004-pdf-typst-et-jspdf.md) — PDF par Typst compilé en WASM dans le navigateur
  (jsPDF pour le tableau blanc seul) : une erreur Typst fait échouer toute la fiche.
- Décisions de détail (sans ADR) consignées dans les journaux archivés :
  [blocs non fermés](../archive/wip/blocs-non-fermes-progress.md),
  [fermeture](../archive/wip/ubumark-blocs-speciaux-fermeture-progress.md),
  [listes](../archive/wip/ubumark-blocs-speciaux-listes-progress.md),
  [fences indentées](../archive/wip/ubumark-fences-indentees-progress.md),
  [formules hors blocs](../archive/wip/ubumark-formules-hors-blocs-progress.md),
  [courbe](../archive/wip/bloc-courbe-progress.md), [figure](../archive/wip/bloc-figure-progress.md),
  [effectifs](../archive/wip/bloc-effectifs-progress.md), [nuage](../archive/wip/bloc-nuage-progress.md),
  [simulation](../archive/wip/bloc-simulation-progress.md),
  [tableau de signes](../archive/wip/tableau-signes-affichable-progress.md),
  [rendu des ensembles](../archive/wip/rendu-ensembles-progress.md),
  [boîte à moustaches](../archive/wip/boite-a-moustaches-progress.md). Historique : ils ne décrivent
  pas forcément le code actuel.

_Vérifié le 2026-12-08._

## Doutes et écarts connus

- Titres des encadrés : `Blockquote.svelte` lit la langue du contenu (`readContentLocale`) et appelle
  `detailKindLabel`, comme le PDF (L18). Test : `components/markdown/__tests__/encadre-langue.svelte.test.ts`.
- Typst : `#emph[…]`, `#strike[…]`, `#highlight[…]` d'un texte en ligne se terminent par `;`
  (L19), pour qu'un `(`, `[` ou `.lettre` collé après ne soit pas lu comme leur suite.
- **Option à geste dans un choix** (`- ```horloge` + `placer:`, ou un ` ```cubes ` / ` ```patron `
  à geste comme option d'un ` ````choix `) : le générateur masque le choix avant de chercher les
  gestes, d'où ni refus ni case (la spécification des gestes dit « refusé »). Trou relevé dans
  #2065, la décision revient à David (non vérifié le 2026-12-08).
- **Repère à placer / à tracer** (` ```courbe `, chantier points-repere), laissés
  tels quels : virgule décimale permise dans `placer:`, `grille:` et `tracer:`, jamais dans `x:` / `y:`
  (`x: -3, 3` est l'erreur type « virgule à la place du point-virgule » : l'accepter la rendrait
  ambiguë) ; tolérance de `isGridNode` (1e-9 × pas) : un pas irrationnel avec de grandes valeurs
  (`grille: pi/2`, `y: 1000 ; 1010`) peut refuser au prof une cible écrite en décimal, le juge n'est pas
  touché ; les juges de la droite et du vecteur ne vérifient pas que les points sont des nœuds (l'écran
  n'en pose pas d'autres) ; le corrigé imprimé d'une série d'automatismes dessine points et droite
  non verticale par réécriture du bloc (`serie-automatismes.ts`, comme la droite graduée à placer et
  la boîte à moustaches), vecteur à tracer et droite verticale par `solution: oui` ; l'horloge à
  régler et les barres à construire ont aussi leur corrigé imprimé, aiguilles et barres en vert
  (`horlogesARegler` de `serie-automatismes.ts`). Suivi : [outils-manquants.md](../wip/outils-manquants.md).
- ` ```ranger ` dans une liste : lu (`SPECIAL_BLOCK_KINDS`, `parseContentWithCodeBlocks`) et affiché
  (`ListNode`) depuis l'écart L89 ; ne sert qu'au cours, une question le refuse (« doivent être au
  premier niveau »).
- Blocs d'espace : la distance à l'axe d'un cylindre coupé parallèlement à l'axe est écrite contre son
  trait en tirets, en haut à gauche de son bout au centre de la base (écart V110). Quand
  l'ovale de la base est trop plat (petit rayon), son bord caché passe à cette place : la cote est alors
  renvoyée à droite du cylindre, reliée au trait par un trait fin (`Cote.sinonRenvoi`, écart E93). Restes hors chantier : voir l'en-tête
  du [journal archivé](../archive/wip/solides-progress.md).
- **Boîte à moustaches**, laissés après revue (#2151, #2162) : `données:`
  tirées au hasard de taille paire → médiane au demi, refusée sur un axe de 1 en 1 pour ce tirage (le
  générateur ne retente pas une autre graine ; dit dans la fiche). Décidés en écrivant le geste, à
  confirmer par David : un trait posé pour la première fois passe au suivant pas posé ; une seule boîte
  à construire → toute la hauteur du dessin la vise, plusieurs → sa bande et des boutons de boîte ;
  phrases « Ta médiane est à 12. », « Tu n’as pas placé le maximum. ». Hors périmètre : boîte
  verticale, moustaches aux déciles (option `moustaches: déciles` possible plus tard), séries en classes
  (non vérifié le 2026-12-08).
- Export `.tex` retiré (M8, décision de David).

_Vérifié le 2026-12-08._
