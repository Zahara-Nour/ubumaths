---
couvre:
  - src/lib/seo/JsonLd.svelte
  - src/lib/seo/SeoHead.svelte
  - src/lib/seo/site.ts
verifie: 2026-12-08
---

# Référencement (SEO) : en-tête des pages et données structurées

> Revérifiée en entier le 2026-12-08 (`verifie:`).
> Voisins, non recopiés ici : la liste des pages proposées aux moteurs (`src/lib/seo/sitemap-pages.ts`)
> est dans [carte-des-fonctionnalites.md](carte-des-fonctionnalites.md) ; le plan du site
> (`src/routes/sitemap.xml/`) est dans [univers-chiphre.md](univers-chiphre.md).

## En clair

### Ce que ça fait

Le **référencement**, c'est ce que Chiphre dit aux moteurs de recherche (Google, Bing) et aux
réseaux sociaux, pour qu'on trouve ses pages publiques et qu'un lien partagé s'affiche proprement.

Chaque page publique annonce :

- un **titre**, celui de l'onglet et du résultat Google. Il dit d'abord ce qu'on fait sur la page,
  avec les mots qu'on taperait dans un moteur, puis finit par « | Chiphre » (« Grapheur en ligne :
  tracer des fonctions et des suites | Chiphre ») ;
- une **description** de deux lignes, celle qui s'affiche sous le titre dans Google ;
- son **adresse officielle**, toujours sur `www.chiph.re`. Une même page ouverte depuis un serveur
  de test ou par `chiph.re` sans `www` compte ainsi pour une seule ;
- une **image de partage** : quand on colle un lien Chiphre dans une messagerie ou un réseau
  social, c'est elle qui apparaît, avec le titre et la description.

Chiphre donne aussi aux moteurs un **plan du site** : la liste des pages à visiter. On y trouve
les pages fixes (accueil, outils, jeux, démonstrations, pages légales…), les articles du Shtam le
jour de leur parution, les sept villes du Royaume, une page par terme du glossaire, les
constructions publiées et les exercices que leur auteur a choisi d'**afficher sur Google**.

À l'inverse, certaines pages sont **interdites aux robots** : tout ce qui demande un compte
(tableaux de bord, connexion), et les pages de mise au point. Les pages qu'on ouvre par un lien
personnel (cahier de textes et cours partagés, carnet de liaison, invitation d'un élève) ne sont
pas interdites, mais elles portent la consigne **« ne pas garder cette page »** : un robot qui
trouverait leur lien les lirait sans les ranger dans ses résultats.

Enfin, Chiphre **ferme tout le site aux robots qui entraînent les intelligences artificielles**
(ceux d'OpenAI, d'Anthropic, de Google pour Gemini, d'Apple, de Meta…). Les robots qui cherchent
une réponse à une question et **citent la page** (ChatGPT ou Claude quand ils cherchent sur le
web, Perplexity) restent admis.

Pour trois sortes de pages, Chiphre ajoute des **données structurées** : des informations rangées
pour que Google les comprenne sans lire la page. L'accueil dit « ceci est le site Chiphre, voici
son logo » ; un article du Shtam dit « article satirique, paru tel jour, dans le périodique Le
Shtam » ; la page des parents donne sa foire aux questions.

### Comment s'en servir

**Le prof** : un exercice n'est sur Google que si deux cases sont cochées dans son formulaire.
« Corvée publique » le rend lisible par qui a son lien ; « Afficher sur Google », grisée tant que
la première n'est pas cochée, le propose aux moteurs. Cocher cette seconde case ouvre une fenêtre
qui prévient : n'importe qui pourra le lire et le copier, et le retirer de Google prendra
plusieurs jours. Décocher « publique » décoche aussi « Afficher sur Google ».

<!-- capture: /dashboard/teacher/contenu/exercices/new compte=prof zone="div.rounded-lg.border.p-4:has(button[role=checkbox])" -->

![Les deux cases de visibilité d'un exercice : « Corvée publique » et « Afficher sur Google », grisée tant que l'exercice est privé](images/seo-visibilite-exercice.webp)

Un exercice public non coché, ou un exercice ouvert par un lien de partage, reste hors de Google :
sa page demande aux moteurs de ne pas la garder. Une construction, elle, va dans le plan du site
dès qu'elle est publiée, sans seconde case.

**Le Shtam** : rien à faire. Un article entre dans le plan du site le jour de sa date, jamais
avant.

**David, comme admin** : le site est déclaré dans la Search Console de Google (l'outil de Google
qui montre ce qu'il a trouvé et les recherches qui mènent au site). Rien ne s'y règle depuis
Chiphre.

### Les décisions et pourquoi

- **Une seule adresse officielle, celle de la prod** (2026-10-05). Même servie depuis une
  préproduction, une page donne `www.chiph.re` comme adresse : sinon Google rangerait l'adresse
  d'un déploiement de test. Les paramètres d'adresse (`?depuis=…`) ne font pas une autre page.
- **« Public » ne veut pas dire « sur Google »** (2026-10-11 et 12). David ne veut pas qu'on
  reprenne son travail sans qu'il l'ait choisi : un exercice public se partage par son lien, et
  il faut une seconde case, confirmée par une fenêtre d'alerte, pour qu'il soit proposé aux
  moteurs.
- **Les robots d'entraînement des IA sont fermés, ceux de recherche ouverts** (2026-10-29). Les
  premiers prennent le contenu sans rien rendre ; les seconds citent la page et amènent des
  lecteurs. Pas de fichier spécial pour les IA : il n'a aucun effet sur Google.
- **Le glossaire, une page par terme** (2026-10-29). Une page par définition peut répondre à une
  recherche précise (« définition de la médiane »), une page unique non.
- **Les constructions publiées vont sur Google** (2026-12-09), sans case à part.
- **Une date de modification seulement quand elle est vraie**. Le plan du site en donne une aux
  articles, exercices, termes du glossaire et constructions. Dater les pages fixes du jour où le
  robot passe apprendrait à Google à ne plus croire ces dates.
- **Le titre dit ce qu'on fait, avec un seul séparateur avant « Chiphre »**. C'est gardé par un
  test sur les pages fixes du plan du site (pas sur les articles, termes du glossaire, villes ou
  constructions, qui suivent la règle sans test). Deux exceptions : l'accueil, qui commence par
  « Chiphre », et les articles, qui finissent par « — Le Shtam ».

### Ce qu'on pourrait améliorer

- **Avant de cocher le premier exercice** : la page d'un exercice n'annonce pas d'adresse
  officielle. Elle répond pourtant à deux adresses, par son nom et par son identifiant : Google
  pourrait y voir deux pages. C'est sans effet tant qu'aucun exercice n'est coché. Cette page
  écrit aussi son titre à la main, hors de la règle commune (elle n'est pas parmi les pages fixes
  que le test parcourt).
- **La page d'accord des parents** (celle du lien reçu par courriel) affiche le nom de l'enfant
  mais ne demande pas aux moteurs de ne pas la garder, contrairement aux autres pages ouvertes par
  un lien personnel (registre des écarts, 2026-12-19).
- **Données structurées des exercices, des outils et du glossaire** : reportées par David le
  2026-10-05 ; Google ne reçoit donc ni le niveau ni le sujet d'un exercice public.
- **Auteur des articles du Shtam** : il est donné comme une personne (la signature de l'article,
  un personnage du Royaume). « La Rédaction du Shtam », comme organisation, a été proposé, sans
  réponse.
- **Les titres et descriptions des outils**, à revoir d'après les recherches qui mènent vraiment
  au site (relevé de la Search Console, prévu après le chantier du 2026-10-29).

## À quoi ça sert

Une page publique dit aux moteurs et aux réseaux sociaux ce qu'elle est : un titre, une
description, son adresse canonique, une image de partage. Trois fichiers portent ça :

| Fichier                      | Rôle                                                                   |
| ---------------------------- | ---------------------------------------------------------------------- |
| `src/lib/seo/site.ts`        | Domaine canonique, nom, logo, image par défaut ; trois fonctions pures |
| `src/lib/seo/SeoHead.svelte` | Le `<svelte:head>` d'une page : titre, description, canonique, partage |
| `src/lib/seo/JsonLd.svelte`  | Une balise `<script type="application/ld+json">` (données schema.org)  |

## Comment c'est construit

### `site.ts`

- `SITE_URL = 'https://www.chiph.re'`, `SITE_NAME = 'Chiphre'`, `SITE_LOGO = '/logo.png'`,
  `DEFAULT_OG_IMAGE = '/og-image.png'` (1200 × 630, dans `static/`).
- `absoluteUrl(path)` : préfixe un chemin par `SITE_URL`. **Toujours le domaine de prod**, même
  servi depuis une préproduction : sinon Google indexerait l'adresse d'un déploiement de test.
- `canonicalUrl(pathOrUrl)` : la même adresse sur `SITE_URL`, quelle que soit son origine (serveur
  local, aperçu Vercel, `chiph.re` qui redirige en 308 vers `www`) ; chemin, requête et fragment
  gardés. Sert aux QR codes ([qr-codes.md](qr-codes.md)).
- `toJsonLdScript(data)` : `JSON.stringify` puis `<`, `>`, `&` échappés en `<`… Le JSON relu
  est identique, mais un titre d'article ne peut ni fermer la balise ni ouvrir un commentaire.
- `toPlainText(text)` : texte ubumark → texte brut (formules `~…~` et `$…$` aplaties, `\pi` → π,
  fractions en a/b, imbriquées comprises, avec parenthèses autour d'un terme composé, `\sqrt{2}` →
  √2, gras retiré). Sert à la description d'un article du Shtam, au glossaire et à l'infobulle de la
  grille des points de l'analytique prof (V122).

### `SeoHead.svelte`

Props : `title`, `description`, `type` (`website` par défaut, `article` pour le Shtam), `image`
(chemin dans `static/`, défaut `DEFAULT_OG_IMAGE`), `noindex`. Écrit `<title>`, `description`,
`<link rel="canonical">`, Open Graph (`og:*`, locale `fr_FR`, image 1200 × 630 et son `alt`),
`twitter:card = summary_large_image`, et `<meta name="robots" content="noindex">` si demandé.

L'URL canonique est `absoluteUrl(page.url.pathname)` : **le chemin seul**, la query string est
ignorée (`?depuis=…` ne fait pas une autre page).

Utilisé par 55 fichiers de `src/routes/(public)/` (accueil, Shtam, chiffrement, outils, jeux, pages
légales, `/a-propos`, `/upsilon`, page d'un terme du glossaire `/glossaire/[slug]`…) et par `src/lib/components/kingdom-tour/AudienceView.svelte`
(pages `/eleves`, `/parents`, `/professeurs`).

### Règle des titres

Le titre d'onglet d'une page du plan de site dit d'abord ce qu'on y fait, avec les mots qu'on
tape dans un moteur (« Grapheur en ligne : tracer des fonctions et des suites »), puis finit par
` | Chiphre`. Un seul séparateur avant le nom du site. Deux exceptions : l'accueil, qui commence
par le nom du site, et les articles du Shtam, qui finissent par « — Le Shtam ».

Garde : `src/lib/seo/__tests__/titres-pages.test.ts`. Toute page de `SITEMAP_PAGES` passe par
`SeoHead` (ou `AudienceView`), n'écrit aucun `<title>` à la main, et n'emploie aucun autre
séparateur ; les titres des démonstrations (`demoSeo`) et des trois pages de présentation suivent
la même règle.

### `JsonLd.svelte`

Prend `data: Record<string, unknown>`, rend `{@html toJsonLdScript(data)}` dans `<svelte:head>`.
Trois appelants :

- `src/routes/(public)/+page.svelte` : `WebSite` + `Organization` (nom, URL, logo) ;
- `src/routes/(public)/shtam/[slug]/+page.svelte` : `SatiricalArticle` (titre tronqué à 110
  caractères, date, auteur, éditeur, `isPartOf` le périodique Le Shtam) ;
- `src/lib/components/kingdom-tour/AudienceView.svelte` : `FAQPage` (`faqJsonLd` de
  `src/lib/kingdom-tour/views.ts`), pour une vue qui a une FAQ (`/parents`).

### Ce qui n'est pas dans `src/lib/seo/`

- `static/robots.txt` : interdit `/dashboard/`, `/auth/`, `/api/`, `/dev` (`/dev$` et `/dev/`, pour épargner un futur `/devoirs`), `/aide-ecriture`, et les pages de démo
  (`/geometry-demo`, ancienne adresse redirigée, `/construction-demo`, `/test-`, `/slides/`, `/blockly`) — la vitrine `/demo` est ouverte (chantier demo-debug, phase 7) ; interdit tout le site aux robots d'**entraînement** des IA (`GPTBot`, `ClaudeBot`, `CCBot`, `Google-Extended`, `Applebot-Extended`…) en laissant passer ceux de recherche et de réponse, qui citent la page (`OAI-SearchBot`, `ChatGPT-User`, `Claude-SearchBot`, `PerplexityBot`) ; annonce `https://www.chiph.re/sitemap.xml`.
- En-tête HTTP `X-Robots-Tag: noindex, nofollow` posé par les pages à jeton (cahier de textes,
  cours : `src/routes/(public)/cahier/[token]/`, `src/routes/(public)/cours/[token]/`).

## Tests

- `src/lib/seo/__tests__/site.test.ts` : URL absolue, JSON-LD relisible, aucun texte ne ferme la
  balise, formule ubumark en texte brut, logo carré d'au moins 512 px.
- `src/lib/seo/__tests__/SeoHead.svelte.test.ts` : balises écrites ; type `article` et `noindex`.

## Pièges

- **Ne pas passer une URL absolue à `image`** : `absoluteUrl` préfixe toujours `SITE_URL`.
- **`robots.txt` bloque l'exploration, pas l'indexation.** Une page `Disallow` n'est pas lue,
  donc son `noindex` non plus. Les pages de mise au point qui ont aussi un `noindex`
  (sous `/dev`, réservé à l'admin : `/dev/structure`, `/dev/cadres`, `/dev/erreurs/page` et d'autres) le doublent par précaution.
- `SeoHead` écrit `<title>` : une page qui l'utilise ne doit pas en ajouter un second dans son
  propre `<svelte:head>`.

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.
