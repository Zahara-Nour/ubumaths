# Chantier `ecarts-verifs-pdf-editeur` — vérifications à l'écran E116 à E119

## Reprendre ici

_Mis à jour le 2026-12-20, ouverture._

- **État** : E116, E117, E118 regardés (détail dans le journal) ; sept défauts à inscrire au registre à la fin du lot. E119 à faire.
- **Prochaine action** : E119 (séances), puis inscrire les défauts (`pnpm ecarts ajouter` depuis main), barrer E116 à E119, clore.
- **En attente de David** : rien.
- **Pièges** : lignes détaillées des vérifications : `git show ed589a513e:docs/wip/verifications-manuelles.md`. Ce qui se voit bien : barrer ; ce qui cloche : nouvel écart V ou L (`pnpm ecarts ajouter` depuis main). Base locale seulement, comptes fictifs. Serveur du worktree : port 5177 (`env -u PUBLIC_SUPABASE_URL pnpm dev --port 5177 --strictPort`). Outils de la session hors dépôt (scratchpad) : config Playwright `pw.config.ts` + `*.verif.ts` qui importent `e2e/verifs/helpers/` ; fiches « LotPdf … » du prof local.
- **Worktree** : `../ubumaths-wt-ecarts-verifs-pdf-editeur`, branche `fix/ecarts-verifs-pdf-editeur`.

## Écarts du lot

| Écart | Zone               | État       |
| ----- | ------------------ | ---------- |
| E116  | PDF des blocs      | à vérifier |
| E117  | fiches             | à vérifier |
| E118  | éditeur de modèles | à vérifier |
| E119  | séances            | à vérifier |

## Journal

### 2026-12-20 — E116 (PDF)

Fiches « LotPdf geste », « LotPdf operations », « LotPdf série », « LotPdf espaces » posées sur la base locale (exemples du catalogue des blocs, série figée par `buildSerie`), PDF téléchargés par l'onglet PDF, lus avec `pdftoppm`.

- **Vu bon** : figure de départ seule des blocs à geste (symétriques #2226 et #2233, barres #1908, échelle #1947 : axe muet et ligne « Une graduation vaut », boîte #2151 : axe et nom seuls, cubes #2003, solides #2027, patrons #2037) ; série avec QCM en cases ☐ et corrigé ☑ (#1855) ; tableau de signes à compléter : cases vides à l'énoncé, rempli au corrigé (#2297, PDF) ; démonstration à ranger : étiquettes puis places numérotées (#2341, #2349) ; cote de la hauteur de la pyramide 6a770d04 à droite, au bout de son trait fin, aucune arête dans le texte (#2427, deux tirages) ; opérations posées, horloges (#1716) ; espaces du BIPM au PDF : 7900, 30 000, 0,1234, 0,123 45, 1 234 567,891 (#1642, écrits `0.12345` ou `0{,}12345`).
- **Brouillons QCM du lycée (#1855)** : les 16 d'octobre ne sont plus tous brouillons ; les 13 brouillons à case choix de la base locale (Tle expertes) tirent 30 graines chacun sans échec, une case choix, attendu dans les choix.
- **Défauts** (à inscrire) : (1) bloc `collection` : « Comparer deux collections » et « construire: 1205 » sortent de la colonne et de la page dans une fiche à deux colonnes (style par défaut) : largeurs fixes en cm (`collection-typst.ts`, 16 cm et 12 cm) ; (2) corrigé d'une série : `{{solution:html}}` collé au texte qui suit (« Faux« Le dé est équilibré… », modèle 76489a29 ; 262 modèles de la base locale ont `{{solution:html}}` suivi d'un caractère) ; (3) Atelier : réponses de la console non groupées (`12345*10` → 123450, `0,123456+1000` → 1000,123456) et effectifs de `.simuler` non groupés (« 20179 fois ») ; le tableur garde l'écriture tapée sans format (voulu, `formatShown`).

### 2026-12-20 — E118 (éditeur de modèles)

- **#2382** : un modèle « Graphes et matrices » (1820cab8, `capitalPairs: product`) s'ouvre avec « Deux majuscules collées (AB) désignent : Un produit (A × B) » (le libellé « déclaré dans le modèle » n'existe plus : `describeCapitalPairs` ne sert plus qu'au choix « Selon le contexte ») ; Dupliquer (mêmes appels que le bouton) garde `product` et le nœud (copie effacée) ; liste admin : filtres Branche / Notion, pastille de rangement (« Non rangé »), plus de thème ni domaine ; cartes du paquet de révision d'Élève 01 nommées par le titre du modèle. Cahier de texte « titre (niv. N) » : libellé retiré depuis (commit 1b87c29d5d, menus Activités retirés), sans objet.
- **#2297, page à cocher** : cellules cachées du tableau de signes encadrées en pointillés et remplies de la réponse (`page-a-cocher.ts` sur la base locale, brouillon effacé).
- **#1635** : formules des libellés des points de Tle spé rendues (f(x) = k, ℝ, x ↦ x ln x, f″) dans « Points de programme » d'un exercice.
- **#2065** : message « Une horloge à placer doit être au premier niveau de l'énoncé (ni dans une liste, ni dans une citation) » dans l'aperçu et l'éditeur d'un modèle ; dans l'éditeur d'exercice (aperçu), `- ```cubes` et `1. ```horloge` s'affichent dans l'item. Éditeur de cours : même éditeur (`RichTextEditor`), pas ouvert à part. Les 4 modèles publiés (options de choix) : couverts par le test de #2065, pas rouverts.
- **Outil 113** : « Fraction irréductible (−12/5 ; décimal refusé) » dans la liste « Forme requise » (surcharges de variation), enregistrée `reducedFraction` en base.
- **Défauts** (à inscrire) : (4) un « @ » isolé au-dessus de « Aperçu de la question » dans l'éditeur de modèle (`QuestionPreview.svelte`, ligne `@ <Card.Root>`, depuis le commit « feat: SRS ») ; (5) l'éditeur d'exercice plante (500, `countExistingImages`, `ExerciseForm.svelte:162`) sur une variation sans `solution_md`, que le schéma de l'API permet (`solution_md` optionnel) ; prod non lue (MCP sans jeton).

### 2026-12-20 — E117 (fiches)

- **#1348, lot ZIP des corrigés** : NON. L'onglet « Lot » (`PdfPreview.svelte`, `generateBatchPdfs`) tire pour chaque élève `generateSimpleInstance(ws, level)` : copie générique, sans l'ordre mélangé de l'élève (`shuffle_exercises` n'est appliqué que par `worksheet-copy.ts`, portée affectation). La page « Copies par élève » suit l'ordre de chaque élève mais n'imprime que les énoncés. Défaut à inscrire (6). Vu dans le code, pas par un ZIP.
- **#1389, #1396, cahier partagé à jeton** : `/cahier/<jeton>/fiche/d6c03510…` (« Second degré · Applications ») : fiche dans son style (Fiche élève, deux colonnes), menus Taille du texte et Lecture facilitée, bouton Télécharger, pas de « Fiche + corrigé ».
- **#2505** : seul `JournalContent` pose `projectMediaOnly` (cahier élève, cahier public, travail à faire) ; une page de cours ne passe pas par lui : l'image externe y reste une image. Vu dans le code.
- **Défaut** (7) : décimal écrit avec une virgule nue dans une formule (`$-0,05x^2+1,8x+2$`, `$0,12345$`) : « −0, 05 » à l'écran et au PDF, et les chiffres après la virgule groupés comme un entier (« 0, 12 345 » ; `toLocaleDecimal('0,12345')` → `0,12\,345`). Contenu concerné dans la base locale : la fiche « Second degré · Applications » (exercice « Lancer de javelot »).
