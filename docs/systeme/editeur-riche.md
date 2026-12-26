---
rubrique: contenus
couvre:
  - src/lib/components/rich-text/ImageGalleryModal.svelte
  - src/lib/components/CodeEditor.svelte
  - src/lib/components/rich-text/RestrictedRichText.svelte
  - src/lib/components/rich-text/config.ts
  - src/lib/components/rich-text/editor-config.ts
  - src/lib/components/rich-text/markdown-detection.ts
  - src/lib/components/rich-text/markdown-paste-extension.ts
  - src/lib/components/rich-text/text-color.ts
  - src/lib/components/rich-text/types.ts
  - src/lib/utils/sanitize.ts
  - src/lib/utils/sanitize-url.ts
  - src/lib/utils/sanitize-configs.ts
  - src/lib/utils/html-escape.ts
  - 'src/routes/(protected)/dev/editeur-riche/*.svelte'
verifie: 2026-12-08
---

# L'éditeur de texte

> Revérifiée en entier le 2026-12-08 (`verifie:`). Chaque section porte aussi sa propre date (« _Vérifié le AAAA-MM-JJ._ » en fin de section).
> Voisins, non recopiés ici : l'usage de `RichTextEditor` et `RichTextDisplay` est dans
> [composants-ui.md](../pratiques/composants-ui.md) ; la conversion TipTap ↔ markdown
> (`markdown-import.ts`, `markdown-export.ts`) et les extensions de `src/lib/extensions/` sont
> dans [ubumark.md](ubumark.md). `src/lib/components/rich-text/README.md` (en anglais) décrit
> la barre d'outils en détail.
> Banc d'essai (admin seul) : `/dev/editeur-riche` — modes chat et form côte à côte, réglages,
> import et export Markdown, onglet « Messagerie » (`Messagerie.svelte`, ex-`/demo/rich-text-editor-demo`).

## En clair

### Ce que ça fait

Partout où l'on écrit plus qu'une ligne dans Chiphre, c'est **le même éditeur de texte** : la
séance et les travaux du cahier de texte, l'énoncé d'un exercice, une énigme, une carte du
kanban, un bloc de texte du tableau blanc, un message, le chat, la question posée au tuteur, le
signalement d'une erreur dans une fiche. On y écrit du texte mis en forme **avec des formules**,
qu'on tape comme dans une réponse d'élève.

Une barre d'outils au-dessus, en sections qu'on ouvre une à une :

- **T (texte)** : gras, italique, barré, code ;
- **¶ (paragraphe)** : titres ;
- **+ (insertion)** : listes (à puces, numérotées, à cocher, en colonnes), couleur du texte (là
  où le texte s'enregistre en ubumark, voir plus bas), surlignage,
  lien, émojis, et les objets de maths : droite graduée, tableau de variations, arbre de
  probabilités, cercle trigonométrique, QR code ; une image, là où l'on peut en téléverser (les
  exercices) ;
- **Σ (formule)** : une formule dans la ligne, un bloc de formule centré, un calcul aligné sur
  plusieurs lignes, et des modèles tout prêts (fraction, racine, puissance… : quatre ou neuf
  selon l'endroit) ;
- **⋯ (plus)**, là où la barre est complète : citation, bloc de code, ligne horizontale, et les
  morceaux d'un modèle de question (variable `{{x}}`, nombre tiré, case à remplir).

À droite : **l'œil** ouvre un aperçu à côté du texte, **la gomme** efface tout, et le dernier
bouton passe en plein écran. Dans la zone de texte, un petit bouton en haut à droite montre le
texte en **markdown** (le texte brut, avec ses `**gras**` et ses `$formules$`), qu'on peut
modifier directement.

Selon l'endroit, la barre est plus ou moins garnie : le tableau blanc n'a que le texte (avec la
gomme et le plein écran) ; le cahier et le kanban ont le texte, les paragraphes, l'insertion et
quatre modèles de formules ; partout ailleurs (exercices, messages, chat, tuteur), la barre est
complète, avec seulement quatre modèles de formules pour un signalement d'erreur. Dans le texte
de la séance du cahier (pas dans les travaux), un bouton **« Activité »** de plus range un
passage dans un encadré (Cours, Exercices, Évaluation, Automatismes, Correction) ;
voir [Cours et chapitres](cours-et-chapitres.md).

<!-- capture: /demo/editeur format=ordi -->

![La page de démonstration de l'éditeur : on écrit en haut, la même phrase apparaît dessous telle qu'on la lit dans un message, dans le cahier de texte et dans un énoncé](images/editeur-riche-demo.webp)

**Coller un texte** marche comme on l'attend : un texte copié d'un traitement de texte ou d'une
page web garde sa mise en forme (gras, listes, titres) ; un texte brut écrit en markdown (par
exemple une réponse de Claude) est converti, ses `**gras**` et ses formules deviennent du vrai
gras et de vraies formules.

**Afficher sans risque ce qu'un élève a écrit.** Un message d'élève, son signalement d'erreur
dans une fiche, ce qu'il écrit dans le chat sont lus par d'autres. Ils s'affichent en mode
**restreint** : texte, gras, listes et formules simples, mais ni image venue d'un autre site, ni
vidéo, ni couleur, ni formule qui porterait un lien ou un style caché. Un lien n'est gardé que
s'il mène à une page web ordinaire, à une adresse mail ou à une page de Chiphre : un lien piégé
qui lancerait un programme devient inerte. Un texte qui ne se lit plus s'affiche « [contenu
illisible] » au lieu de casser la page.

### Comment s'en servir

**Le prof** :

- **Écrire une séance, un travail, un énoncé** : taper le texte ; **Σ** pour une formule (ou un
  modèle tout prêt) ; **+** pour une liste, un lien, un tableau de variations, une droite
  graduée… ; **l'œil** pour voir le rendu à côté pendant qu'on écrit.
- **Reprendre un texte écrit ailleurs** : le coller. Un texte venu de Claude ou d'un fichier
  markdown est converti tout seul ; pour retoucher la syntaxe à la main, le bouton du mode
  markdown, en haut à droite de la zone de texte.
- **Ajouter une image à un exercice** : **+**, puis l'image ; une fenêtre montre les images déjà
  téléversées, ou en téléverse une nouvelle.
- **Essayer l'éditeur sans rien enregistrer** : la page de démonstration « L'éditeur de texte »
  (adresse `/demo/editeur`, ouverte à tous).

<!-- capture: /dashboard/teacher/cahier-texte/44444444-4444-4444-8444-444444444444/2026-12-15 compte=prof zone="main [data-slot=card]" -->

![Le texte d'une séance du cahier de texte, dans l'éditeur : barre d'outils avec le bouton « Activité », et deux encadrés Cours et Exercices](images/editeur-riche-cahier.webp)

Le prof écrit aussi ses messages avec lui, et sa réponse quand il refuse un signalement d'erreur.

**L'élève** : le même éditeur pour écrire un message, dans le chat, au tuteur, ou pour signaler
une erreur dans une fiche. Dans le chat et avec le tuteur, **Entrée** envoie, **Maj + Entrée**
va à la ligne.

**L'admin** : un banc d'essai complet (adresse `/dev/editeur-riche`) montre l'éditeur dans ses
deux usages (un message qu'on envoie, un texte qu'on enregistre), avec tous ses réglages.

### Les décisions et pourquoi

- **Un seul éditeur pour tout** : une même façon d'écrire une formule partout, et une
  correction profite à tous les endroits. La barre change selon l'endroit, pas l'éditeur.
- **Les contenus du prof sont enregistrés en ubumark** (le markdown de Chiphre), pas en HTML :
  le cahier de texte et les énigmes depuis novembre 2026. Un texte lisible, qu'on peut relire et
  corriger à la main, et que l'écran et le PDF lisent de la même façon.
- **Le texte d'un élève lu par d'autres passe par l'affichage restreint** (audit du
  2026-10-03) : avant, il passait par l'affichage complet, où une image externe (qui peut servir
  à pister le lecteur), une vidéo ou une formule stylée passaient. Les auteurs de confiance (prof,
  admin) gardent l'affichage complet.
- **Les liens : une liste de ce qui est permis, pas de ce qui est interdit** (pages web,
  adresses mail, pages de Chiphre) : une liste d'interdits oublie toujours une astuce.
- **Coller depuis un traitement de texte garde la mise en forme** (correction de l'écart V118) :
  avant, une liste ou un mot en gras collés depuis Word devenaient du texte brut.
- **La barre ne propose que ce que l'enregistrement garde** (David, 2026-12-21, écart V322) :
  ni souligné, ni indice, ni exposant, ni alignement du paragraphe, qu'ubumark ne sait pas écrire
  (avant, ils disparaissaient en silence à l'enregistrement). Pour H₂O ou x², une formule.
- **La couleur du texte s'écrit `[mot]{.rouge}`**, avec les noms de la palette des figures
  ([ADR 0042](../adr/0042-texte-colore-dans-la-prose.md)) : les 8 couleurs de la barre en font
  partie. L'éditeur retient le nom, jamais une teinte : changer une teinte du thème ne touche à
  aucun texte enregistré. Une couleur collée depuis Word, hors palette, s'enregistre sans couleur.
  Une formule en ligne prise dans la sélection garde sa couleur (`[$x$]{.orange}`). Trois cas
  s'enregistrent **sans couleur**, faute d'écriture qu'ubumark sache relire : un texte lié (le
  lien relu ne porte pas de couleur), un texte ou une formule qui contient un crochet (`a]b`,
  `$]0;1[$` : ubumark ne relit pas de crochet échappé).
  Pas de bouton couleur dans un message ni dans le chat : leur affichage restreint n'en montre
  aucune.
- **Les encadrés du cahier n'ont pas de raccourci clavier** (David, 2026-12-08).
- **Le nettoyeur de HTML, lourd, est tenu à l'écart des pages ordinaires** (mesuré le
  2026-11-21) : tant que l'affichage des contenus en dépendait, 79 pages sur 338 le chargeaient à
  chaque ouverture, pour rien.
- **Un texte qui contient `{{` et `}}` n'est plus effacé** (2026-11-08) : un ancien réglage du
  nettoyeur faisait disparaître tout ce qui se trouvait entre les deux, formules comprises
  (`Bonjour {{prénom}}, ta note est {{note}}.` devenait `.`).

### Ce qu'on pourrait améliorer

- La fenêtre des images n'existe que pour les exercices : ni le cahier ni un message ne
  permettent de placer une image dans le texte (un message a seulement ses pièces jointes).

## À quoi ça sert

Profs et élèves écrivent du texte mis en forme avec des formules : messages, chat, cahier de
textes, fiches, énigmes, cartes du kanban, blocs du tableau blanc. Un seul éditeur,
`RichTextEditor.svelte` (TipTap + MathLive), sert tous ces endroits. Ce document couvre ce qui
l'entoure : sa configuration, le collage de markdown, la galerie d'images, le mode markdown brut,
et la façon d'**afficher** sans risque un contenu écrit par quelqu'un d'autre.

## Comment c'est construit

### Configuration de l'éditeur

- `types.ts` : `RichTextMode` (`'chat' | 'form'`), `EditorPreset` (`minimal | standard | full`),
  `ToolbarConfig`, palettes, modèles de formules, `ImageUploadConfig`, `GalleryImageInfo`.
- `config.ts` : palettes `TEXT_COLORS` (8 noms de la palette des figures, valeur
  `var(--color-fig-…)`) et `HIGHLIGHT_COLORS` (7 dont « Aucun »),
  `EMOJI_CATEGORIES`, modèles de formules `MATH_TEMPLATES_FULL` (9) et `MATH_TEMPLATES_BASIC`
  (4), et `EDITOR_PRESETS`. Un preset choisit les sections de la barre d'outils et le jeu de
  modèles ; `RichTextEditor` prend `preset = 'full'` par défaut, une prop `toolbar` explicite
  l'emporte. Appelants : `minimal` (tableau blanc), `standard` (cahier de textes, cartes du kanban),
  `full` (exercices).
- `editor-config.ts` : `createEditorExtensions({ headingLevels })` construit la liste des
  extensions TipTap (StarterKit sans souligné, listes, colonnes, code, liens, couleurs,
  tâches, tableaux, images, vidéo, formules, variables de modèle, liens de ressource,
  tableaux de variations, droites graduées, arbres de probabilité, cercles trigonométriques,
  encadrés `ActivityCallout`, pastilles `CurriculumPoint`, pastilles automatiques `ReferencePoints`, `MarkdownPaste`). **La liste est mise en cache par clé** (`h<niveaux>-v33`) : les extensions
  qui portent un plugin ProseMirror ne doivent exister qu'une fois, sinon deux éditeurs sur la
  même page lèvent « duplicate keyed plugin ». `getEditorProps({ minHeight })` donne les classes
  `prose` de la zone d'édition. Appelants : `RichTextEditor` (les deux fonctions) et `RichTextDisplay` (`createEditorExtensions`).

### Encadrés (`src/lib/extensions/activity-callout-extension.ts`)

Extension `ActivityCallout`, sans nœud propre : deux attributs (`callout`, `activity`) sur la
citation de StarterKit et une vue de citation (étiquette non éditable en tête). Dans **tous** les
éditeurs, un encadré `> [!rappel|méthode|attention]` garde son type et montre son étiquette.
Dans le texte de la séance du cahier seulement (`activityCallouts` de `RichTextEditor`, écrit
dans `storage.activityCallout.enabled` : extensions partagées entre les éditeurs de la page) :

- `/` **en début de ligne**, hors d'une citation → menu des 5 types (Cours, Exercices,
  Évaluation, Automatismes, Correction), filtré à la frappe sans accent (`activityItemsForQuery`) ;
  Entrée : la ligne devient l'encadré. Au milieu d'une phrase, `/` reste un `/`.
- bouton « Activité ▾ » de la barre → commande `setActivityCallout` : sélection → ses paragraphes
  passent dans l'encadré ; ligne vide → elle devient l'encadré ; ligne écrite → encadré vide
  inséré après ; dans une citation → son type change (pas d'encadré dans un encadré). Le menu
  rend le focus à l'éditeur en se fermant (sinon la première lettre tapée se perdait).
- clic sur l'étiquette d'un encadré d'activité → changer de type, ou « Retirer l'encadré » (le
  contenu reste, en texte normal).
- **aucun raccourci clavier** (décision de David du 2026-12-08).

Tests : `src/lib/extensions/__tests__/activity-callout-extension.svelte.test.ts` ; à l'écran,
`e2e/verifs/cahier-encadres.spec.ts`.

### Pastilles de points (`src/lib/extensions/curriculum-point-extension.ts`)

Nœud `curriculumPoint` en ligne, **atomique** (on l'efface d'un bloc), attributs `id` et `label` ;
markdown `[[point:<uuid>|<repère>]]` ([ubumark.md](ubumark.md)). Registré dans **tous** les
éditeurs : un markdown qui en contient doit s'importer partout. La page de la séance passe le
catalogue des points (prop `pointCatalog` de `RichTextEditor`, écrit dans
`storage.curriculumPoint.catalog` et `storage.resourceLink.points`) : la pastille montre alors
l'intitulé **actuel** du point (`describePastille`), complet au survol. Au-delà de 40 caractères
visibles, la pastille garde le début, « … » et la fin à partir d'un mot entier (`pointLabelParts`
de `src/lib/curriculum/point-catalog.ts`, D52 : deux points au même début restent distincts) ; une
formule `$…$` compte pour ce qu'elle montre, n'est jamais coupée, et s'affiche rendue par MathLive
(`src/lib/extensions/point-label-dom.ts`, après la liste blanche `isSafeLatex`, sinon en texte ;
V277). Un point archivé porte « · archivé », un point introuvable est barré ; les vues se redessinent quand le
catalogue change (`storage.curriculumPoint.refresh`). Sans catalogue, le repère écrit. `[[` propose
« Point du programme » seulement avec un catalogue, et `[[point:` cherche dans celui-ci, sans
réseau ([cours-et-chapitres.md](cours-et-chapitres.md#couverture-du-programme)). Styles :
`.curriculum-point` dans `src/app.css`.

Tests : `src/lib/extensions/__tests__/curriculum-point-extension.svelte.test.ts`,
`src/lib/components/rich-text/__tests__/curriculum-point-roundtrip.test.ts` ; à l'écran,
`e2e/verifs/cahier-pastilles.spec.ts`.

### Pastilles automatiques (`src/lib/extensions/reference-points-extension.ts`)

Extension `ReferencePoints`, sans nœud : un plugin ProseMirror pose, après chaque référence
`[[type:uuid|…]]` du texte (`referencePositions`, lue sur le texte de chaque paragraphe entier :
un libellé en partie en gras coupe la référence en plusieurs nœuds texte, V278), une **décoration** avec les points qu'elle
apporte (`describeAutoPoints`) : rien n'est écrit dans le document, le markdown est inchangé. Les
points viennent de `storage.referencePoints.pointsByReference` (prop `referencePoints` de
`RichTextEditor`, dernier calcul du serveur) et leurs intitulés de `storage.referencePoints.catalog`
(le `pointCatalog`) ; `refreshReferencePoints(editor)` redessine après un changement. Sans calcul
ou sans catalogue (tout éditeur hors du cahier) : rien. Deux pastilles au plus
(`AUTO_POINTS_SHOWN`), puis « +N » (survol, ou un appui au toucher, déplie) ; liste vide :
« aucun point ». Intitulés coupés et formules comme les pastilles manuelles. Styles : `.reference-points`, `.curriculum-point--auto` dans `src/app.css`.

Tests : `src/lib/extensions/__tests__/reference-points-extension.svelte.test.ts` ; à l'écran,
`e2e/verifs/cahier-pastilles-auto.spec.ts`.

### Coller du markdown (`markdown-paste-extension.ts`, `markdown-detection.ts`)

Extension TipTap `MarkdownPaste`, branchée par `editor-config.ts`. Au collage :

1. lit `text/plain` et `text/html` du presse-papiers ; `shouldConvertMarkdownPaste` décide (V118) :
2. `containsMarkdownSyntax(text)` : faux si le texte contient une balise HTML (`isHtmlContent`),
   sinon additionne les poids des motifs reconnus (titres, gras, italique, code, listes, liens,
   formules…) et compare au seuil `MARKDOWN_THRESHOLD = 3` ;
   puis `isTrivialHtmlWrapper(html)` : un HTML **riche** (balises de mise en forme, listes, titres,
   liens, tableaux, images, gras ou italique en style) part au collage natif, qui garde la mise en
   forme d'un traitement de texte ou d'une page web ; une simple enveloppe (`<pre>`, couleurs et
   police d'un éditeur de code, classes seules) laisse lire le texte comme du markdown ;
3. `normalizeMarkdownIndentation` retire l'indentation commune ;
4. `markdownToTipTap` (ubumark) convertit, puis `editor.commands.insertContent` ; les encadrés
   d'activité (`> [!cours]`…) ne sont lus que si l'éditeur les active
   (`editor.storage.activityCallout.enabled`, le texte de la séance du cahier).

Si le texte n'est pas jugé markdown, ou si la conversion est vide, le collage natif de TipTap
s'applique.

### Images : `ImageGalleryModal.svelte`

Fenêtre qui montre les images déjà téléversées (`GalleryImageInfo[]`) et propose d'en choisir
une ou d'en téléverser une nouvelle. Montée par `RichTextEditor` seulement si l'appelant fournit
`imageUpload` (`ImageUploadConfig` : `uploadFn`, `listExistingImages` facultatif). Fournisseur :
`src/lib/components/exercises/ExerciseRichTextEditor.svelte` (`MarkdownEditor.svelte` a sa propre
prop `imageUpload`, mais ne monte pas cette fenêtre).

### Mode markdown brut : `CodeEditor.svelte` (`language="markdown"`)

Éditeur CodeMirror 6 (markdown, numéros de ligne, thème `oneDark`), modules chargés à la
demande. `RichTextEditor` l'affiche quand on bascule en mode markdown : le contenu passe par
`tipTapToMarkdown` à l'aller et `markdownToTipTap` au retour. Le même composant, sans langage,
sert à `/dev/latex-vers-ubumark` ([utilitaires-et-demos.md](utilitaires-et-demos.md)).

### Afficher un contenu écrit par un autre : `RestrictedRichText.svelte`

Pour un texte écrit par un **élève** et lu par d'autres (messagerie, signalements de fiches). `RichTextDisplay` monte l'éditeur complet en lecture seule : vidéo et
image externes, `\htmlStyle`, couleur de texte y passaient (audit du 2026-10-03).
`RestrictedRichText` convertit le JSON TipTap en markdown (`tipTapToMarkdown`) et le rend par
`MarkdownRenderer` en mode `restricted`. Un ancien contenu HTML est réduit à son **texte**, lu
dans un document inerte (`DOMParser`). Un JSON malformé s'affiche `[contenu illisible]` au lieu
de planter. 8 appelants (messagerie, signalements de fiches, page `/demo/editeur`). Le chat n'y passe pas :
`ChatMessageList.svelte` appelle `MarkdownRenderer` en mode `restricted` après `tipTapToMarkdown`.

### Nettoyer du HTML : `sanitize.ts`, `sanitize-url.ts`, `sanitize-configs.ts`, `html-escape.ts`

| Fonction                          | Ce qu'elle fait                                                                 | Appelants                                                                                                                                      |
| --------------------------------- | ------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `sanitizeHtml`                    | DOMPurify (`isomorphic-dompurify`), liste blanche de balises et d'attributs     | `CellOutputs.svelte` (sorties HTML du notebook)                                                                                                |
| `sanitizePlainText`               | retire toute balise, garde le texte                                             | `ReportErrorDialog.svelte`                                                                                                                     |
| `sanitizeUrl` (`sanitize-url.ts`) | lien inchangé si schéma `http`, `https`, `mailto` ou relatif ; sinon `'#'`      | rendu markdown : `InlineRenderer`, `ParagraphNode`, `HeadingNode`, `HintReference`, `ImageDisplay`, `VideoDisplay`, `utils/errorMonitoring.ts` |
| `NOTIFICATION_SANITIZE_CONFIG`    | 13 balises, aucun attribut : config partagée serveur / client des notifications | `server/sanitization.ts`, `utils/sanitize-notification.ts`                                                                                     |
| `escapeHtml` (`html-escape.ts`)   | échappe `< > & " '` ; `null`/`undefined` → `''`                                 | `server/notifications.ts`, `auto-notifications.ts`, marché, rendu markdown, courriel de consentement, géométrie                                |

`sanitizeUrl` décide sur la forme que lira le **navigateur** : espaces et caractères de contrôle
de tête retirés, tabulations et retours à la ligne supprimés partout (`java\nscript:` devient
`javascript:`). Liste **blanche** de schémas, pas liste noire.

`sanitizeUrl` vit dans son propre fichier, **sans aucun import** : `sanitize.ts` importe
`isomorphic-dompurify`, qui charge jsdom côté serveur (~640 modules, ~140 ms, ~70 Mo mesurés le
2026-11-21). Tant que le markdown importait `sanitizeUrl` de `sanitize.ts`, 79 pages sur 338
chargeaient jsdom à leur rendu serveur. Garde : `markdown-sans-dompurify.test.ts` suit les imports
statiques de `MarkdownRenderer.svelte` et échoue si l'un mène à `isomorphic-dompurify`.

## Pièges

- **`sanitizeHtml` garde `style`, `class`, `img` et `src`.** Une image externe (pixel de suivi)
  et du CSS en ligne passent. Pour un contenu d'élève lu par d'autres : `RestrictedRichText`,
  pas `sanitizeHtml`.
- **Ne jamais instancier une extension à plugin ProseMirror hors de `createEditorExtensions`.**
  Ajouter une extension : l'ajouter dans `createExtensionsInternal` **et** changer la clé de
  cache (`-v30` → `-v31`), sinon un module déjà chargé garde l'ancienne liste.
- La détection markdown est heuristique : un texte avec une seule marque faible n'est pas
  converti, un texte qui contient une balise HTML ne l'est jamais.

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### Historique utile

- **`transformMathHtml`, `sanitizeHtmlWithMath`, `linkifyResourceReferences` — retirés le
  2026-11-08** : le HTML du cahier de texte (TipTap → `<math-field read-only>`, références en
  liens) n'avait plus de lecteur depuis le passage du cahier en ubumark (chantier cahier-ubumark,
  lignes converties) et celui de la carte « cahier » de `/demo/editeur` à `JournalContent`.
  Historique utile si un rendu HTML revenait : l'ancienne transformation par expressions
  (`[^>]*` sur les attributs) laissait passer un **XSS stocké au rendu serveur** (jsdom n'échappe
  pas `>` dans une valeur d'attribut ; audit de #2425) — transformer dans l'arbre DOM rendu par
  DOMPurify, jamais sur le texte HTML.
- **`SAFE_FOR_TEMPLATES` retiré le 2026-11-08** (`sanitizeHtml`, `NOTIFICATION_SANITIZE_CONFIG`) :
  DOMPurify effaçait tout de `{{` au dernier `}}`. Mesuré : `<p>Bonjour {{studentName}}, ta note
est {{score}}.</p>` → `<p> .</p>` ; `$\sqrt{\frac{1}{2}}$ fin` → `$ fin` (aperçus des modèles de
  messages, liste du prof comprise ; notifications ; notebook). Le réglage ne protège que d'un
  moteur de gabarits qui relirait le HTML dans le navigateur (Angular, Vue) : aucun dans l'app,
  Svelte ne relit pas `{@html}`. Prod au 2026-11-08 : 0 modèle de message, 0 notification
  concernée. Garde : `describeTextesAccolades` (`sanitize-attack-vectors.ts`), à côté de la suite
  d'attaque, serveur et navigateur.
- **Deux points faibles notés par l'audit de #2425 — clos le 2026-11-08** :
  - `<math-field>` accepté dans le HTML : `sanitizeHtml` n'autorise plus aucune balise MathLive
    (`math-field`, `math-inline`, `math-display`, attributs `read-only` / `disabled`). MathLive lit
    leur texte comme du LaTeX, où `\htmlStyle`, `\class`, `\cssId`, `\htmlData`, `\href` posent
    style, classe, identifiant, données ou lien. Aucun appelant de `sanitizeHtml` (sorties HTML
    du carnet) n'en produit (grep), et la prod n'en contenait pas au
    2026-11-08 (0 carnet sur 2, 0 modèle de message). Garde : `describeSansMathLive`
    (`sanitize-attack-vectors.ts`).
  - `\href` de MathLive (0.111.4, mesuré dans son code le 2026-12-08) : au rendu, une adresse autre que `http:`
    ou `https:` lève une erreur (`javascript:` ne passe pas) ; au clic dans un `math-field`,
    `openUrl` n'ouvre que `http:`, `https:`, `file:`. Reste un lien externe : seuls des auteurs
    de confiance (prof, admin) écrivent des formules rendues en mode normal. Tout contenu d'élève
    lu par un autre passe par une liste blanche ou le rendu restreint, qui refuse `\href` et les
    commandes à attributs : chat (`MarkdownRenderer` restreint), signalements d'erreur (description),
    carnet d'élève lu par un autre (`isForeignStudentNotebook`), réponses d'élèves
    (`student-answer-safety.ts`), Atelier (`safe-latex.ts`).
- **Énigmes : HTML enregistré, lu comme du markdown — corrigé le 2026-11-08** (vu le
  2026-10-25) : `RiddleForm.svelte` écrit désormais en ubumark (chantier cahier-ubumark, PR 4).
  Les 2 énigmes de prod, des essais en HTML, n'ont pas été converties : David les a supprimées après le déploiement (v0.77.0, 2026-11-08).
