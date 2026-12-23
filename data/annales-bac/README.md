# Rédiger une annale du bac

Un exercice = trois fichiers dans `data/annales-bac/<année>/`, de même base `<année>-<mois>-<centre>-j<jour>[-secours]-ex<n>` :
`.md` (énoncé), `.sol.md` (correction), `.json` (classement). Modèles validés par David : `2025-05-amerique-du-nord-j1-ex1` à `ex4`.
`/data/` est ignoré par git : `git add -f`.

## Énoncé

- Le texte officiel, mot pour mot. Source de travail : `extern/banque-bac/2025/tex/`, comparée au PDF officiel quand il existe
  (sinon à la version `typ/` et à l'image `tex/png/`). Une coquille évidente du sujet peut être corrigée : le noter dans le `.json`.
- Seule la mise en forme est la nôtre. Pas de barème, de numéro d'exercice ni de source dans le texte.
- Tableaux en Markdown, code en ` ```python `, arbres en ` ```probtree `, courbes en ` ```courbe `, autres dessins en ` ```figure `
  (syntaxe : `docs/systeme/ubumark.md`, chercher le bloc voulu, ne pas tout lire). **Chaque figure est refaite avec nos outils**,
  fidèle à l'officiel (mêmes points, noms, fenêtre), avec `description:`. Figure irréalisable : le signaler, ne pas la remplacer en silence.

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

## Contrôles

1. `pnpm check:ubumark data/annales-bac/2025` : 0 problème.
2. Aperçu : `pnpm voir "/apercu-annales/<base>"` (image iPhone ; lire les tranches). Les formules du bas d'une page longue ne sont pas
   dessinées par la capture : `?fin=<texte de la correction>` (encodé, `*` permis) montre la suite à partir de ce texte.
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
