# Rédiger une annale du bac

Un exercice = trois fichiers dans `data/annales-bac/<année>/`, de même base `<année>-<mois>-<centre>-j<jour>[-secours|-devoile|-groupe-1|-groupe-2]-ex<n>`,
ou `<année>-<mois>-sujet-zero-ex<n>` ; en 2021 seulement, `2021-03-j<jour>-ex<n>` (sans centre),
`2021-05-amerique-du-nord-ex<n>` et `2021-06-polynesie-ex<n>` (sans jour) :
`.md` (énoncé), `.sol.md` (correction), `.json` (classement). Modèles validés par David : `2025-05-amerique-du-nord-j1-ex1` à `ex4`.
`/data/` est ignoré par git : `git add -f`.

## Énoncé

- Le texte officiel, mot pour mot. Source de travail : `extern/banque-bac/<année>/tex/`, comparée au PDF officiel quand il existe
  (sinon à la version `typ/` et à l'image `tex/png/`). Une coquille évidente du sujet peut être corrigée : le noter dans le `.json`.
- Seule la mise en forme est la nôtre. Pas de barème, de numéro d'exercice ni de source dans le texte.
- Tableaux en Markdown, code en ` ```python `, arbres en ` ```probtree `, courbes en ` ```courbe `, autres dessins en ` ```figure `
  (syntaxe : `docs/systeme/ubumark.md`, chercher le bloc voulu, ne pas tout lire). **Chaque figure est refaite avec nos outils**,
  fidèle à l'officiel (mêmes points, noms, fenêtre), avec `description:`. Figure irréalisable : le signaler, ne pas la remplacer en silence.

- Sujets de 2021, exercice au choix : « Exercice A » = `ex4`, « Exercice B » = `ex5`, noté dans le `.json`. Ni « Commun à tous les candidats »,
  ni encadré « Principaux domaines abordés », ni consigne de choix dans l'énoncé.

## Correction

- Rédigée de zéro. **Ne jamais ouvrir ni reprendre un corrigé existant.**
- Voix d'un professeur : phrases courtes, chaque étape justifiée par le nom du théorème ou de la propriété, hypothèses vérifiées,
  conclusion claire. Seulement ce qu'un élève de Terminale connaît. Ni commentaire sur le barème, ni « facile », ni « il suffit de ».
- Mêmes numéros que l'énoncé. Récurrence en trois puces : **Initialisation.** / **Hérédité.** / **Conclusion.** Vrai-faux : `**Affirmation 1 : vraie.**`
- Résultats de calculatrice : dire « À la calculatrice » et arrondir comme demandé (`\approx`).
- **Tout calcul est vérifié par un script Python** (sympy ou numérique), valeurs approchées et arrondis compris.

## Écriture

- Listes numérotées Markdown `1.` ; sous-questions en `1.` avec 3 espaces de retrait (affichées a), b)). Un bloc dans un item suit son retrait.
- Décimales `0{,}12` ; milliers `1\,000` ; `\mathrm{e}^{x}` ; `\mathrm{d}x` ; `\geqslant`, `\leqslant` ; `\dfrac` ; `\overrightarrow{AB}` ;
  repère `(O\,;\vec{i},\vec{j},\vec{k})` (jamais `\imath`, flèche décalée) ; coordonnées `A(3\,;\,-3\,;\,-2)` et `\vec{u}\,(1\,;\,0\,;\,3)`.
- Système : `\begin{cases}x=3-2t\\ …\end{cases}` (jamais `\left\{\begin{array}`, accolade décentrée).
- Calcul en plusieurs lignes : `\begin{array}{rcl}…&=&…\end{array}`. Des fractions hautes sur deux lignes voisines se touchent :
  deux formules séparées.
- **Largeur d'un iPhone (393 px)** : pas de formule hors ligne plus longue qu'environ 35 signes ; couper avec un `array`. Aucune chaîne de trois fractions.
- Tableau de variations : valeurs longues nommées (`x_1`, `f(x_1)`) et données dans le texte.
- Après une flèche, une barre ou un vecteur, MathLive mange l'espace : `\overline{F}\,\cap\,S`, `\overrightarrow{AB}\,=`, `\vec{j}\,\cdot`.
- Nombre et unité ne doivent pas se couper en fin de ligne : `$94\,\%$`, `$40~\text{°C}$`, `$750\,000$`.
- Après un système : `\end{cases},\ t\in\mathbb{R}` (un `\quad,` laisse un grand trou). Deux formules `$$` de suite : un mot entre les deux.
- Dans un sous-item a), un paragraphe ou un tableau placé après une liste à puces est avalé par la dernière puce : des phrases
  ou des paragraphes à titre gras à la place de la liste.
- `\widehat{OAB}` : le chapeau est décalé à l'écran (défaut connu du rendu) ; l'écrire quand même.
- Norme : `\lVert\vec{n}\rVert` (`\left\|` n'affiche qu'une barre). `\\[2ex]` n'espace pas les lignes d'un `array`.
- `probtree` : aucune virgule dans une probabilité (`0.25`), sinon le bloc sort en code brut **sans que `check:ubumark` le dise** ;
  branche sans poids : `R:\;`.
- `courbe` : `nom=` = une lettre latine ou `\mathcal{C}`, avec indice ; `sur [a ; b]` dessine un rond aux bornes visibles : borne hors fenêtre.
- Trop larges sur iPhone : `P(…)=P(…)×P_…(…)=…×…=…` sur une ligne ; une longue équation suivie de `&\iff&`.
- `variation` : jamais `{,}` (la virgule coupe la colonne), écrire `6.5` ; case vide `+inf: \;, bottom` (`\,` est coupé par sa virgule, sans erreur).
- `courbe` : aire entre deux courbes `aire: f ; g ; 0 ; pi/2 hachures` (ou `aire: f ; 0 ; 2`) ; jamais de fausse fonction pour dessiner
  des hachures ou placer un nom. 10 fonctions au plus ; pas d'indice dans un nom de point (`A0`).
- `courbe` : fonctions de `x` seulement ; point décimal dans `points:`. `\vec{n}_1` et `\vec{n}\,'`, jamais `\vec{n_1}`.
- Dans une sous-question a), une formule hors ligne n'a que 300 px environ.
- Limite à droite : `\lim\limits_{\begin{array}{c}x\to2\\x>2\end{array}}` (`\substack` n'est pas rendu, et le contrôle ne le dit pas).
- `figure` : ni `courbe()` ni `aire()` ; `segment(point(x, y, visible=faux), …)`. `probtree` : racine nommée par `root: V_1` puis une ligne vide.
- `variation`, borne ouverte : `domain: ]2, …`, `2: ||` (signe), `2: ||, right, +inf, top` (variation).
- Le point final après une formule en bout de ligne peut passer seul à la ligne : le mettre dans la formule.
- Un tableau Markdown après une liste à puces sort en texte brut (non signalé par le contrôle) : remplacer les puces par des lignes « – … ».
- `\Big[{-}2{,}5` (sinon le moins est espacé comme une soustraction) ; `\mathcal{V}_1` perd sa cursive : `V_1`.
- Défaut du sujet lui-même : énoncé gardé, noté dans le `.json`, et signalé à l'élève par une `*Remarque :*` courte.
- `cases` : deux lignes voisines en `\dfrac` se touchent, écrire `\tfrac`. Bloc de code dans un item : 35 caractères par ligne environ.
- `figure` : vecteurs `texte(x, y, "i⃗")` (flèche combinante) ; couleurs entre guillemets.
- Du gras dans de l'italique perd le gras : fermer l'italique avant. `\vec{n}\,\cdot`, jamais `\vec{n}\cdot` (point collé à la flèche).
- « : » ou virgule après une formule en bout de ligne peut aussi passer seul à la ligne : tourner la phrase autrement.
- Python : `ln` n'existe pas dans le module `math` (c'est `log`). Énoncé gardé, `*Remarque :*` dans la correction.
- `variation`, borne ouverte sans limite demandée : `0: ||, right, \;, top` (`0: ||` seul ne dessine pas la double barre).
- Tableau sans en-tête (`| | |`) : une ligne grise vide s'affiche, mettre la première ligne en en-tête. `\mu` sort dans une autre police.
- Espace insécable (U+00A0) devant `: ; ? »` et après `«` : permis, évite un signe seul à la ligne ; en tenir compte dans `?fin=`.
- `courbe` : axes toujours gradués, et le nom peut tomber sur une tangente. Sinon, bloc `figure` avec `graduations: non`, la courbe en
  petits segments (`pour k de …`) et des `texte(…)` ; `axes: oui` y écrit déjà le O. Modèle : `2024-05-amerique-du-nord-j1-ex3`.
- `courbe` : `ln(x^2)` trace aussi la branche x < 0, écrire `2*ln(x)`. Intégrale : `=\,\Big[…\Big]_0^{\pi}\;-\;n\,J_n` (signes collés sinon).
- `\dots` sort en code brut sans alerte : `\cdots` ou `\ldots`. Une adresse web longue déborde. Deux intégrales voisines d'un `array` se touchent.
- `probtree` dans une sous-question a) avec de longues étiquettes (`G_{n+1}`) sort de l'écran : le placer au niveau de la question.
- `variation` : un libellé de ligne long fait défiler le tableau sur iPhone. Unité composée : `\text{mg}{\cdot}\text{L}^{-1}`.
- `courbe` : points séparés par des virgules (`points: M(-2 ; 0), N(0 ; 2)`) ; repère orthonormé = largeur de fenêtre égale aux 4/3 de la hauteur.
- `variation`, limites des deux côtés d'une double barre : `-2: ||, -inf, bottom, -inf, bottom`.
- `]{-}\infty` (moins espacé sinon) ; `\overline{D}\,\cap\,S` ; exposant en fraction minuscule : `\mathrm{e}^{1/6}`.
- `?fin=` pris au milieu d'une sous-question cache les suivantes et sort le code en brut : partir du numéro de la question.
- `figure` : `e` est réservé (pas une variable de boucle) ; 400 objets au plus, points cachés compris ; l'ordre d'écriture est l'ordre de
  dessin ; une couleur hexadécimale trop sombre est refusée. Empilement, boucles imbriquées : modèle `2024-09-polynesie-j1-ex3`.
- `array` : pour écarter deux lignes de fractions, une ligne `\;\\` entre elles.
- `variation` : une borne `ln(k)` sort coupée et les flèches disparaissent, sans alerte : `\ln k`, dans `domain:` comme dans la clé.
- `figure`, beaucoup de courbes : `polygone` sans remplissage refermé hors de la fenêtre (modèle `2024-01-sujet-zero-ex7`) ; point visible
  sans nom : `etiquette="aucune"`.
- `barres` avec `valeurs: oui` : 8 barres dépassent l'écran d'un iPhone → les dessiner en `figure`
  (modèle `2024-11-amerique-du-sud-j2-ex1`). Tableau à compléter : « … » dans les cases (colonnes invisibles sinon).
- `$A{+}$` (blanc avant le signe sinon).
- `probtree` à trois niveaux : plus large que l'écran d'un iPhone, il défile (accepté).
- `variation` à quatre bornes : dépasse souvent dans une question ; tableau de signes de ce genre → une phrase. Point de passage au
  milieu d'une montée : `1: 0, center`. `\sqrt{\mathrm{e}}` passe dans `domain:` et en clé.
- `array` à trois colonnes avec un produit scalaire ou un long membre de gauche (`&\iff&`) : déborde dans une sous-question ; une colonne
  `{l}`, ou réduire d'abord et conclure en phrase.
- `\times\;\text{aire}` (collé sinon) ; `V\,\cap\,\overline{L}`, `\overrightarrow{AB}\,=\,\overrightarrow{CD}`, `\cdot\,\vec{u}` : l'espace des deux côtés.
- Espace insécable juste après une formule : n'empêche pas « : » de passer seul à la ligne (elle marche entre deux mots). Énumération : la virgule
  dans la formule (`$A,$ $B,$`). `$n\text{-ième}$` pour ne pas couper.
- Deux `\dfrac` dans le texte sur deux lignes voisines se touchent : `\tfrac`, ou une des deux hors ligne. `\bigl(…\bigr)+1` colle le signe.
- Code en ligne : pas dans du gras (les astérisques sortent), ni dans un tableau (les accents graves s'impriment dans le PDF).
- `figure` : `texte(k, …, "{k:.0f}")` en boucle sort en code brut, un `texte` par graduation ; `graduations: oui` saute des nombres dans une
  grande fenêtre ; le fond d'un `texte` efface la courbe dessous ; le « O » de `axes: oui` chevauche une graduation trop proche.
  Flèche courbe : modèle `2023-08-caledonie-j2-ex4`.
- Lignes de programme citées par leur numéro : un commentaire `# ligne 5` (ou `# L1`), le bloc ne les numérote pas.
- PDF officiel « agrandi » : texte et ordre des réponses parfois adaptés ; garder la source et noter l'écart.
- `\dbinom{5}{1}` (deux nombres d'un chiffre) : parenthèses minuscules, écrire « le coefficient binomial « 1 parmi 5 » ». `D\,\cap\,\overline{A}` aussi.
- `figure` : `trait="pointille"` presque invisible sur iPhone, prendre `tirets` et une couleur ; pas de `rtexte` ; l'étiquette d'un point entre deux
  arêtes serrées les efface : `etiquette="aucune"` et un `texte` un peu plus loin. Courbe nommée avec un prime : `figure` (`courbe` le refuse).
- Un tableau de loi à 5 colonnes dans une sous-question est coupé sur iPhone : le mettre en colonnes (une ligne par valeur).
- Après un vecteur seul, la virgule ou le point reste hors de la formule (il passe sous la flèche sinon).
- `\mathcal{A}` s'affiche comme un A droit : nommer une aire `S`. Produit scalaire de trois termes dans une sous-question : le couper en `array`.
- Étude de signe cas par cas dans une sous-question : pas de liste à puces suivie d'un paragraphe (avalé par la dernière puce).
- **Tableaux dans le PDF** (colonne de 9 cm) : au-delà de 7 ou 8 colonnes, ou avec des titres longs, les cases se chevauchent sans que rien
  ne le signale. Une ligne par valeur, ou deux tableaux l'un sous l'autre. Pas d'italique dans une cellule (les astérisques s'impriment).
- `courbe` : pas de `nom=\Gamma` (bloc `figure` et `texte(…, "Γ")`) ; le pas de `grille:` commande les graduations écrites (0,5 et non 0,25).
- `figure` : le bord d'un triangle grisé recouvre des tirets tracés avant lui ; une étiquette posée où la courbe coupe l'axe est barrée.
- `\;\text{aire}`, `\times\;\text{hauteur}` : l'espace fine ne suffit pas. Fraction dans une fraction hors ligne : `\tfrac` à l'intérieur.
- Programme écrit par nous : l'exécuter tel quel (`from math import exp` compris).
- `{-}` seulement juste après un crochet ouvrant : après `\,;\,`, il ajoute un blanc. Point après un indice ou un prime en bout de ligne
  (`$A'$.`) : le mettre dans la formule. « : » après une formule : `$n\;:$`.
- `figure` : une boucle qui trace une courbe compte 3 objets par tour (130 tours au plus) ; courbe raide près de 0 : pas quadratique ;
  repère orthogonal : diviser les ordonnées dans les formules et écrire les graduations en `texte`. Un nombre posé sur la courbe l'efface.
- `variation` en réponse de QCM : un court texte dans l'item (« Tableau 1 : »), une ligne vide, puis le bloc ; flèches sans valeurs `0: \;, bottom`.
- `courbe`, `taille: grande` : graduations minuscules sur iPhone quand la fenêtre est haute ou large, essayer `moyenne` ou `figure`.
- Liste interrompue par un paragraphe : reprendre à `3.`, le numéro est gardé.
- **Titre : ni la réponse, ni la méthode** (limite, nombre d'inflexions, coefficients à trouver, « par deux volumes »), sauf si l'énoncé les donne.
- Loi binomiale en Terminale complémentaires : `TCOMP-297` (`TCOMP-298` est la loi géométrique). Croissances comparées : pas de point `TCOMP`.
- `\*` dans un tableau Markdown : barre oblique affichée et italique, sans alerte. Affichage d'un logiciel : bloc de code sans langage.
- `courbe`, nuage d'une suite : `u(0) = 2 ; u(n+1) = ln(3*u(n)^2+1) pour n de 0 à 13   noir`. `aire:` prend la couleur de la première courbe.
  Un seul style interrompu, `pointillé` ; plusieurs styles de traits → `figure`, un segment par tiret (`trait="tirets"` ne donne rien sur de petits
  segments ; `trait="pointille"` se voit avec `epaisseur=3` et une couleur vive).
- `figure`, courbe économe : nommer les points (`p0`, `p1`…) puis `segment(p0, p1)`, 2 objets par pas au lieu de 3. Ellipse : `polygone` de 30 points.
  Point en croix sur une courbe : deux petits `segment`. Graduations « 0,05 » : 1,7 unité libre à gauche de l'axe.
- `variation`, borne ouverte à droite : `domain: ]-inf, \dfrac{3}{2}[` puis `\dfrac{3}{2}: ||, left, +inf, top`.
- Énumération : `$X_1,X_2,\ldots,X_n$` en une seule formule (`$X_1,$ $X_2,$` laisse de grands blancs) ; points à longues coordonnées : liste à puces.
- Signe collé après un crochet ou une grande parenthèse : `\Big]_a^b\;=\;`, `\bigr)\;<\;`. `\cap\;\overline{H}` espace mieux que `\,`.
- Intégration par parties : annoncer le membre de gauche dans la phrase, la ligne entière est trop large.
- « 3 parmi 5 » à écrire en formule : `\begin{pmatrix}5\\3\end{pmatrix}`. Formule dans du gras : elle n'est pas en gras.
- Question « laquelle de ces courbes… » : même style de trait pour toutes les courbes, sinon le dessin désigne la réponse.

## Contrôles

1. `pnpm check:ubumark data/annales-bac/<année>` : 0 problème.
2. Aperçu : `pnpm voir "/apercu-annales/<base>"` (image iPhone ; lire les tranches). Les formules du bas d'une page longue ne sont pas
   dessinées par la capture : `?fin=<texte de la correction>` (encodé ; texte exact, sinon correction vide) montre la suite à partir de ce texte.
   Question qui s'ouvre sur une sous-question : `4.%0A%20%20%201.%20On%20calcule` (retour à la ligne compris). `.captures/voir/` est commun à tous.
   Page longue entière d'un coup : capture Chromium, fenêtre de 393 × 6500.
   LaTeX brut ou blancs partout = machine chargée : relancer la capture. `?fin=` : un début de phrase, pas un numéro seul.
3. Relire la correction en élève : chaque question a sa réponse, rien n'est utilisé avant d'être établi.

## Classement (`.json`)

```json
{
	"title": "Connexions stables à un réseau",
	"category": "application",
	"format": "classic",
	"themes": ["probabilites-conditionnelles", "loi-binomiale", "concentration"],
	"points": ["TSPE-506", "TSPE-616"],
	"tags": [],
	"official": "25-MATJ1AN1",
	"notes": []
}
```

- `title` : évoque le sujet de l'exercice, jamais la source ; 60 caractères au plus ; deux annales n'ont pas le même titre.
- `category` : `application` (un seul domaine, guidé), `synthese` (plusieurs chapitres mêlés), `recherche` (la démarche n'est pas donnée), `technique` (rare au bac).
- `format` : `classic`, `mcq`, `true_false`.
- `points` : tout ce que l'exercice fait vraiment travailler, pas ce qu'il frôle. Points `TSPE-…` ; un point `1SPE-…` quand une
  question entière en relève ; des points `TCOMP-…` **seulement si le programme de Tle complémentaires couvre TOUT l'exercice**.
  De préférence des points « savoir_faire » ; 3 à 10 par exercice.
- `themes` : clés des thèmes ; ceux des questions, pas des outils de passage.
- `tags` : `python` s'il y a un programme à lire ou à écrire, `tableur` s'il y a une feuille de calcul.
- `official` : code du sujet officiel comparé, ou `null` si aucun PDF officiel n'a été trouvé.
- `notes` : écart au texte officiel, hésitation de classement, figure impossible.

## Importer une nouvelle année

Méthode rodée sur 2021–2026 (443 exercices), une PR par année :

1. **Relevé** : sujets de l'année dans `extern/banque-bac/<année>/`, moins ceux déjà en prod. Centre ou nom de fichier neuf : l'ajouter
   à `scripts/annales/lecture.ts`, avec son test.
2. **PDF officiels** : Eduscol et education.gouv.fr, à chercher par code (`<aa>-MATJ<jour><centre>1` : `AN` Amérique du Nord, `G1`
   Centres étrangers, `JA` Asie, `ME` Métropole, `PO` Polynésie, `NC` Calédonie, `AS` Amérique du Sud, `LR` La Réunion, `AG` Antilles).
   Ces sites refusent parfois les téléchargements automatiques : une seule passe, sinon `"official": null`. Les PDF des sites de
   révision reprennent la même transcription que nos sources : ils ne prouvent rien.
3. **Page d'aperçu** `/apercu-annales/<base>` : temporaire, jamais commitée, donc **à réécrire** (elle affiche énoncé et correction
   d'un fichier, `?fin=<texte>` montre la correction à partir de ce texte).
4. **Rédaction** : `brief-redacteurs.md`, un `pedagogy-expert` par paire de sujets.
5. **Relecture** par des relecteurs qui n'ont rien écrit : ils refont tous les calculs et comparent les énoncés aux sources.
6. **PDF** : une fiche et un corrigé par sujet, `scripts/fiches/rendu-fiche.ts` puis `scripts/fiches/compile-prod.mjs`
   (`--polices-corrige`), toutes les pages regardées : des défauts invisibles à l'écran n'apparaissent que là.
7. **Import** : essai avec `--locale` (relancer doit créer 0 exercice), simulation sur la prod, puis `--publier` par David.

## Import

`pnpm annales <année>` : simulation (rien d'écrit) ; `--publier` : écrit en prod, David seul ; `--locale` : base locale.
Une annale déjà en base est sautée, **jamais mise à jour** : après l'import, une correction se fait dans l'éditeur (ou par
migration de données), et dans ces fichiers pour garder la trace.
