---
rubrique: sous-le-capot
couvre:
  - src/routes/+error.svelte
  - 'src/lib/error-page/**'
  - 'src/lib/components/error-page/**'
  - 'src/routes/(protected)/dev/erreurs/page/**'
  - src/lib/server/maintenance.ts
  - src/lib/utils/connexion-perdue.ts
verifie: 2026-12-08
---

# La page d'erreur

> Revérifiée en entier le 2026-12-08 (`verifie:`). Les poids mesurés au build (chunk, page de maintenance) n'ont pas été remesurés.

## En clair

### Ce que ça fait

Quand quelque chose ne va pas (adresse qui n'existe pas, page réservée, serveur en panne), Chiphre
affiche **une seule et même page d'erreur**, partout sur le site, tableaux de bord compris. Elle
reprend l'idée de l'ancienne page 404 d'ubumaths.fr : une **spirale des décimales de π** qui tourne
lentement autour de Père Ubu.

Ce qu'on y lit, de haut en bas :

- **« Erreur 404 »** (ou le code de l'erreur), puis un **titre en français propre à chaque cas** :
  « Page introuvable », « Accès refusé », « Connexion requise », « Le serveur a trébuché »…
  Quand le site sait dire plus précis (« Exercice introuvable »), c'est ce titre-là qui s'affiche,
  dans la page et dans l'onglet.
- **Une phrase sur π, toujours vraie** : le code de l'erreur se retrouve dans les décimales de π, à
  une place exacte. « Le nombre 404 apparaît à la 1 272ᵉ décimale de π, mais la page, elle, reste
  introuvable. » Les trois chiffres sont colorés en ambre dans la spirale. Chaque code a sa
  phrase, avec sa chute.
- **Pour une adresse introuvable**, jusqu'à trois pages proches : « Tu cherchais peut-être
  Glossaire ? ». Chiphre propose la page parente de l'adresse, ou ses pages filles, ou une page dont
  le nom ressemble à une faute de frappe près (majuscules, accents et « / » final ignorés).
- **Un bouton pour repartir** : « Se connecter » si la page demande une connexion, « Réessayer »
  si le serveur a eu un problème ou si la demande a pris trop de temps, sinon « Retour à
  l'accueil ». Le lien « Retour à l'accueil » est toujours là, et « ← Page précédente » aussi
  quand on arrive d'une page de Chiphre.
- Pour une panne, le message brut est **replié sous « Détails techniques »** : il peut contenir
  des noms tirés de la base de données, qui n'ont pas à s'afficher en grand devant un élève.

<!-- capture: /legal statut=404 format=ordi -->

![La page d'erreur sur ordinateur, pour l'adresse /legal qui n'existe pas : à gauche la spirale des décimales de π autour de Père Ubu ; à droite « Erreur 404 », le titre « Page introuvable », la phrase sur la 1 272ᵉ décimale de π, trois pages proposées (Mentions légales, Confidentialité, Conditions d'utilisation) et le bouton « Retour à l'accueil »](images/page-erreur-404-suggestions.webp)

**Connexion perdue.** Quand la connexion Internet tombe pendant qu'on travaille, Chiphre ne parle
plus de panne du serveur. Un formulaire **reste affiché avec ce qu'on a tapé**, et un message dit :
« Connexion perdue : ta demande n'a peut-être pas abouti. Vérifie ta connexion, puis réessaie. »
Si c'est le chargement d'une page qui échoue, la page d'erreur s'intitule « Connexion perdue »,
sans code ni phrase sur π, avec un bouton « Réessayer ».

**Maintenance.** Pendant une mise à jour qui fige la base de données, toutes les adresses de
Chiphre répondent par une page de la même famille (spirale, 503 en ambre) : « Maintenance en
cours », avec l'heure de retour prévue si elle a été donnée.

<!-- capture: /une-page-absente statut=404 -->

![La même page d'erreur sur téléphone : la spirale de π en haut, puis « Erreur 404 », « Page introuvable » et la phrase sur π ; le bouton est juste en dessous](images/page-erreur-404-telephone.webp)

### Comment s'en servir

**L'élève, le prof, le visiteur** : rien à faire. On lit le titre, et on suit l'une des pages
proposées ou le bouton. Sur un tableau de bord, où l'erreur s'affiche sans menu ni barre
latérale, ce sont les boutons qui ramènent au site.

<!-- capture: /dev/erreurs/page/500 compte=admin statut=500 -->

![La page d'erreur d'une panne du serveur, sur ordinateur : « Erreur 500 », « Le serveur a trébuché », « Le nombre 500 tient bon jusqu'à la 6 238ᵉ décimale de π ; le serveur, lui, a trébuché bien avant. », le bouton « Réessayer » et le lien « Retour à l'accueil »](images/page-erreur-500.webp)

**L'admin** :

- **Voir tous les cas** : page « Page d'erreur : tous les cas » (outils de développement, admin
  seulement). Chaque lien ouvre la vraie page d'erreur avec le vrai code : fautes de frappe et
  pages proposées, message précis en titre, chaque code, codes rares, panne avec ses détails
  techniques. En développement, on y trouve aussi un plantage et une coupure de connexion simulés.
- **Suivre les erreurs** : les plantages survenus dans le navigateur et les pages introuvables arrivent
  dans la surveillance des erreurs ([surveillance-des-erreurs.md](surveillance-des-erreurs.md)) ;
  les pages introuvables et les coupures comme simples avertissements.
- **Mettre le site en maintenance** : `pnpm maintenance:on`, puis `pnpm maintenance:off` ;
  `pnpm maintenance:status` dit où on en est. L'heure de retour affichée se règle à part
  (variable `MAINTENANCE_UNTIL` chez l'hébergeur). Pendant la maintenance, personne ne passe, admin
  compris, sauf la personne qui fait la mise à jour, par un lien secret donné par la commande.

### Les décisions et pourquoi

- **Une seule page pour toutes les erreurs** : même allure partout, et des boutons qui ne
  disparaissent jamais, même sous les tableaux de bord où le menu est masqué.
- **La blague est devenue vraie** : l'ancienne page parlait d'une 2 567 241ᵉ décimale où l'on trouve
  en fait un 9. Chaque rang affiché est **recalculé par un test**, qui refait π à 7 000 décimales.
  Le rang de 404 a aussi été vérifié auprès d'un calcul de Google.
- **Un texte par code**, avec des phrases choisies par David : l'ancienne page disait « Page
  introuvable » même quand le serveur plantait.
- **Un message précis passe avant le titre général** (« Exercice introuvable »), sauf s'il n'est
  qu'une formule passe-partout (« Not Found », « Accès refusé ») : le titre français reste alors.
- **« ← Page précédente » ramène là d'où l'on vient**, alors que partout ailleurs un retour mène à
  la page parente (confirmé par David le 2026-10-11) : l'adresse demandée n'existe pas, on n'en
  peut pas tirer de page parente fiable, et l'endroit utile est la page qui portait le lien cassé.
  Le lien n'apparaît que si l'on vient de Chiphre, pour ne jamais faire quitter le site.
- **Connexion perdue plutôt qu'« Erreur 500 »** (2026-12-11) : David a cru à une panne du serveur
  en créant un chapitre pendant une coupure, et sa saisie était perdue. Le message dit
  « **peut-être** pas abouti », choisi par David : le navigateur ne sait pas si la demande est
  partie avant la coupure, et promettre « rien n'a été envoyé » ferait créer des doublons.
- **La page de maintenance n'est pas la page d'erreur** : elle doit tenir pendant qu'on fige la base,
  donc ne dépend de rien (ni base, ni connexion, ni ressource externe). Elle garde pourtant la même
  allure.
- **Légère et fluide** : la page est préparée dès l'ouverture de n'importe quelle page du site, donc
  elle doit peser peu. La spirale est dessinée une fois, puis seulement tournée ; elle ne tourne
  pas si l'appareil demande de réduire les animations. Elle suit le thème clair ou sombre
  (l'ancienne image était invisible en mode sombre).

### Ce qu'on pourrait améliorer

- **Les codes trop loin dans π ne sont pas colorés** : la spirale s'arrête vers 1 660 chiffres, et le
  500 n'apparaît qu'à la 6 238ᵉ décimale. La phrase reste affichée.
- Un élève déjà sur le site au début d'une maintenance, qui change de page, voit la page d'erreur
  503 ordinaire, **sans l'heure de retour**.
- **Un lien cliqué pendant une coupure** n'affiche pas « Connexion perdue » mais la page « Aucune
  connexion Internet » du navigateur.
- Les échanges que certaines pages font elles-mêmes, hors des formulaires ordinaires, **gèrent les
  coupures chacune à sa façon**, sans le message « Connexion perdue ».
- Le poids de la page, mesuré à sa création, n'a pas été remesuré depuis.

## À quoi ça sert

Une seule page pour toutes les erreurs du site, rendue par `src/routes/+error.svelte` (il n'y en a
pas d'autre : toute erreur, même sous `/dashboard`, arrive ici). Elle reprend la page 404 de
l'ancien site ubumaths.fr — la spirale des décimales de π qui tourne et sa question « As-tu
regardé à la 2 567 241ème décimale ? » — avec trois changements de fond :

- **la blague est devenue vraie.** La 2 567 241ᵉ décimale de π est un 9 (…0959 0848…), pas un 404.
  La page cite désormais la **vraie** première apparition du code dans π : 404 commence à la
  1 272ᵉ décimale (…684710**404**753464…), et ces trois chiffres sont colorés dans la spirale ;
- **chaque code a son texte** : l'ancienne page disait « Page introuvable » même quand le serveur
  plantait ;
- **une sortie claire** : un bouton d'action au lieu d'un lien caché dans l'image, et suggestions
  de pages proches pour une 404.

## Ce que voit l'utilisateur

1. La spirale de π (thème clair ou sombre), Père Ubu au centre, immobile. Sur grand écran (`lg`),
   deux colonnes — spirale à gauche, texte à droite — pour tout voir sans défiler.
2. « Erreur 404 » et le titre (`<h1>`) propre au code (`describeError`,
   `src/lib/error-page/error-copy.ts`). Aucune explication dessous : le titre, la phrase sur π et
   les actions suffisent.
3. Pour une erreur 4xx, le message précis (`error(404, 'Exercice introuvable')`) **remplace le
   titre** (« Exercice introuvable » au lieu de « Page introuvable », onglet compris), sauf s'il
   n'est qu'une formule générique (« Not Found », « Unauthorized », « Accès refusé »…, liste
   `GENERIC_MESSAGES`, comparée sans casse ni accents) : le titre français reste alors.
4. Pour un code de la table π : « Le nombre {code} {`piVerb`} Nᵉ décimale de π{`piTwist`}. » — le
   verbe porte sa préposition (« à la », « jusqu'à la », « dès la »), la chute sa ponctuation
   d'attache. Pas d'extrait des décimales en clair : le code est déjà coloré dans la spirale. Les
   phrases, choisies par David :

   | Code | Titre                 | Phrase                                                                                                           |
   | ---- | --------------------- | ---------------------------------------------------------------------------------------------------------------- |
   | 400  | Demande impossible    | Le nombre 400 est bien formé à la 1 174ᵉ décimale de π ; ta demande, elle, ne l'est pas.                         |
   | 401  | Connexion requise     | Le nombre 401 se présente à la 1 197ᵉ décimale de π ; ta page, elle, voudrait que tu en fasses autant.           |
   | 403  | Accès refusé          | Le nombre 403 a été autorisé à s'installer à la 723ᵉ décimale de π ; toi, sur cette page, tu ne l'es pas.        |
   | 404  | Page introuvable      | Le nombre 404 apparaît à la 1 272ᵉ décimale de π, mais la page, elle, reste introuvable.                         |
   | 408  | Délai dépassé         | Le nombre 408 arrive dès la 145ᵉ décimale de π ; ta demande, elle, a mis trop de temps.                          |
   | 410  | Page disparue         | Le nombre 410 a un bail éternel à la 162ᵉ décimale de π ; cette page, elle, a rendu les clés.                    |
   | 429  | Trop de demandes      | Le nombre 429 a attendu jusqu'à la 1 229ᵉ décimale de π ; toi, quelques secondes suffiront.                      |
   | 500  | Le serveur a trébuché | Le nombre 500 tient bon jusqu'à la 6 238ᵉ décimale de π ; le serveur, lui, a trébuché bien avant.                |
   | 503  | Service indisponible  | Le nombre 503 est de service à la 837ᵉ décimale de π ; cette page, elle, est hors service pour quelques minutes. |
   | 4xx  | Demande impossible    | Le nombre 413 apparaît à la 1 075ᵉ décimale de π ; ta demande, elle, n'a pas abouti.                             |
   | 5xx  | Le serveur a trébuché | Le nombre 502 apparaît à la 31ᵉ décimale de π ; le serveur, lui, a perdu le fil.                                 |

   503 dit « cette page » et non « Chiphre » : une 503 de route (glossaire, Mathémo) laisse le reste
   du site debout. Les deux dernières lignes sont les replis des codes rares (405, 413, 415, 422 ;
   501, 502, 504). Un code absent de la table π (418…) n'a pas de phrase.

5. Pour une 404 : une phrase « Tu cherchais peut-être A, B ou C ? », jusqu'à trois pages proches
   en liens.
6. Un seul bouton plein : « Se connecter » (401) ou « Réessayer » (5xx, 408, 429), sinon « Retour
   à l'accueil ». Le reste en simples liens : « Retour à l'accueil » (toujours présent) et
   « ← Page précédente » (seulement s'il ramène sur Chiphre). Pour un compte connecté, « Un souci ? »
   à côté : le signalement porte le code de l'erreur ([surveillance-des-erreurs.md](surveillance-des-erreurs.md)).
7. Repliés sous « Détails techniques » : le message et le début de la pile d'une erreur
   inattendue côté client (`App.Error.detail`), ou le message d'une erreur 5xx — il peut venir
   brut de la base (noms de tables) et n'a pas à s'afficher en grand devant un élève.

8. Coupure réseau : voir [Connexion perdue](#connexion-perdue) ci-dessous.

Onglet : « {titre} | Chiphre » (« Page introuvable | Chiphre », « Exercice introuvable |
Chiphre »…), `noindex`. SvelteKit renvoie le bon code HTTP.

## Connexion perdue

Quand la connexion tombe, `fetch` n'obtient aucune réponse et lève une `TypeError` (« Failed to
fetch » sous Chrome, « Load failed » sous Safari, « NetworkError when attempting to fetch
resource. » sous Firefox). SvelteKit la range en erreur sans code HTTP et affichait sa page
d'erreur avec **500** : le 2026-12-11, David a cru à une panne du serveur en créant un modèle de
chapitre pendant une coupure, alors que la demande n'était jamais partie, et la saisie était
perdue.

- `handleError` (`src/hooks.client.ts`) reconnaît la coupure (`isNetworkError`,
  `src/lib/utils/connexion-perdue.ts`), la journalise en avertissement (vraie coupure : l'envoi
  échoue sans bruit ; `fetch` bloqué par CORS ou un bloqueur sous le même message : le journal le
  garde), et rend
  `{ message: 'Connexion perdue', connexionPerdue: true }`.
- **Formulaire** (`use:enhance` et `applyAction`, toujours ceux de `#lib/utils/enhance.ts`) : il reste sur la
  page, la saisie est gardée, le bouton redevient cliquable, et un toast dit « Connexion perdue :
  ta demande n'a peut-être pas abouti. Vérifie ta connexion, puis réessaie. »
- **Page d'erreur** : titre « Connexion perdue », la même phrase dessous, bouton « Réessayer » ;
  ni « Erreur 500 », ni phrase sur π, ni « Détails techniques ». Elle apparaît quand un `load`
  du navigateur (`+page.ts`) lève la coupure. Un **lien** cliqué pendant la coupure ne l'affiche
  pas : SvelteKit, faute de données, laisse le navigateur charger la page lui-même, et c'est sa
  page « Aucune connexion Internet » qui s'affiche (vu à l'écran le 2026-12-11, Chromium).
- **« peut-être »**, choisi par David le 2026-12-11 : le navigateur ne sait pas si le serveur a
  reçu la demande avant la coupure ; promettre « rien n'a été envoyé » ferait réessayer et créer
  un doublon quand la réponse seule s'est perdue.
- Hors champ : les `fetch` écrits à la main (`form-action.ts`, appels d'API) gèrent leurs
  erreurs eux-mêmes.

## Carte du code

| Fichier                                         | Rôle                                                                                                                                                                                                              |
| ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/routes/+error.svelte`                      | La page                                                                                                                                                                                                           |
| `src/lib/error-page/error-copy.ts`              | Titre, phrase sur π (`piVerb`, `piTwist`), actions, détail technique                                                                                                                                              |
| `src/lib/error-page/pi-status.ts`               | Table code → première apparition dans π (rang, chiffres voisins)                                                                                                                                                  |
| `src/lib/error-page/pi-decimals.ts`             | 1 800 premières décimales, pour la spirale                                                                                                                                                                        |
| `src/lib/error-page/pi-spiral.ts`               | Géométrie de la spirale (pure, testée)                                                                                                                                                                            |
| `src/lib/error-page/suggestions.ts`             | « Tu cherchais peut-être… »                                                                                                                                                                                       |
| `src/lib/components/error-page/PiSpiral.svelte` | Rendu SVG de la spirale                                                                                                                                                                                           |
| `src/lib/error-page/pi-spiral-svg.ts`           | La même spirale en texte SVG, pour la page de maintenance                                                                                                                                                         |
| `src/lib/server/maintenance.ts`                 | Page de maintenance (HTML autonome, même famille)                                                                                                                                                                 |
| `src/routes/(protected)/dev/erreurs/page/`      | Démo : tous les cas, vraie erreur par code                                                                                                                                                                        |
| `src/hooks.client.ts` (`handleError`)           | Selon `kind` : `unknown` (exception) → `detail` + erreur journalisée, sauf coupure réseau → `connexionPerdue` + avertissement ; `framework` 404 → journalisé en avertissement ; `app` (`error(...)` voulu) → rien |
| `src/lib/utils/connexion-perdue.ts`             | Reconnaître une coupure réseau ; textes « Connexion perdue »                                                                                                                                                      |
| `src/lib/seo/sitemap-pages.ts`                  | Pages candidates aux suggestions (leur `title` est le texte du lien)                                                                                                                                              |

## Invariants

- **`+error.svelte` est préchargé sur toutes les pages** : SvelteKit importe le layout racine ET
  l'erreur racine au démarrage (`default_error_loader`, `client.js`). Il doit rester léger. La
  spirale y est importée **statiquement** malgré tout : rendue par le serveur, elle est visible dès
  le HTML. Chargée à la demande (première version), elle apparaissait en retard. Coût mesuré au
  build : chunk préchargé de 4,6 Ko à 6,2 Ko gzip (les 1 800 décimales se compressent bien). La
  table de `pi-status.ts` reste précalculée, pas calculée.
- **Rotation fluide** : la spirale est une couche à part (`will-change: transform`) — dessinée une
  fois, puis seulement tournée, au lieu de redessiner ~1 660 chiffres à chaque image.
- **Les boutons ne doivent jamais disparaître** : le layout racine masque en-tête et barre
  latérale sous `/dashboard`, une erreur y est donc rendue sans aucune navigation.
- **Tout chiffre affiché est vrai.** `pi-status.test.ts` recalcule π (formule de Machin, en
  BigInt, 7 000 décimales) et vérifie chaque ligne de la table — rang de la **première**
  apparition et chiffres voisins — ainsi que `PI_DECIMALS`. Le rang de 404 a aussi été vérifié
  contre l'API pi.delivery de Google.
- **Mouvement réduit** : avec `prefers-reduced-motion`, la spirale ne tourne pas.
- **Couleurs** : la spirale est en `currentColor` (suit le thème), le code en ambre ; l'ancien PNG
  (chiffres noirs sur fond transparent) était invisible en mode sombre.
- **« Page précédente »** n'apparaît qu'après une navigation interne (`afterNavigate`, `from`) ou
  une arrivée depuis une page du site (`document.referrer`) : `history.length` compte aussi
  l'onglet neuf, et le bouton aurait fait quitter le site.
- **Exception à la règle `BackLink`** (CLAUDE.md, règle 7 ; [composants-ui.md](../pratiques/composants-ui.md#backlink--bouton-retour-obligatoire)),
  confirmée par David le 2026-10-11 : « Page précédente » reste un `history.back()`. L'adresse
  demandée n'existe pas ou n'est pas ouverte : on n'en peut pas lire une page parente fiable, et
  l'endroit utile est bien celui d'où l'élève vient (le lien cassé). Les pages parentes passent
  déjà par « Tu cherchais peut-être… ».

## La spirale

Spirale logarithmique : à chaque tour, le rayon est multiplié par 0,92 et la taille des chiffres
suit le rayon. L'angle entre deux chiffres est donc constant et l'écart entre deux tours reste
proportionnel aux chiffres : rien ne se chevauche. Réglages (`DEFAULT_SPIRAL_OPTIONS`) choisis pour
que le 404 tombe vers la mi-rayon, encore lisible, et que la spirale s'arrête autour du disque
de Père Ubu (~1 660 chiffres). Les codes situés au-delà (500 : 6 238ᵉ décimale) ne sont pas
colorés dans la spirale ; la phrase reste affichée.

## Page de maintenance

Le mode maintenance (`pnpm maintenance:on`, `src/lib/server/maintenance.ts`) ne passe **pas** par
`+error.svelte` : il coupe la requête avant Supabase et l'authentification, et doit tenir pendant
qu'on fige la base. Sa page est donc du HTML autonome — ni JS, ni base, ni ressource externe —
mais de la même famille : spirale de π avec le 503 en ambre (`piSpiralSvg`,
`src/lib/error-page/pi-spiral-svg.ts`, même géométrie que `PiSpiral.svelte`), Père Ubu intégré
dans la page (`?inline`, ~45 Ko), « Erreur 503 », « Maintenance en cours », « Le nombre 503 est de
service à la 837ᵉ décimale de π ; Chiphre, lui, est hors service le temps d'une mise à jour. »,
l'heure de retour prévue si `MAINTENANCE_UNTIL` est fixé, et « Réessayer » (simple lien vers la
même adresse). Poids : ~175 Ko, ~64 Ko compressés.

Un élève déjà sur le site au début de la maintenance, qui navigue, voit en revanche la page
d'erreur 503 de l'application (« …cette page, elle, est hors service pour quelques minutes »),
sans l'heure de retour.

## Page de démonstration

`/dev/erreurs/page` (ex-`/test-erreur`, admin seul ; `src/routes/(protected)/dev/erreurs/page/`) liste tous les cas, chacun avec ce qu'on doit
voir : fautes de frappe et suggestions, message précis en titre, chaque code de la table, repli
sur la famille, message brut d'une 5xx. `/dev/erreurs/page/<code>?message=…` lève une vraie erreur
HTTP (code 400-599 et message validés par Zod). `/dev/erreurs/page/plantage` lève une exception
inattendue, **en dev seulement** (404 en prod, pour ne pas polluer le journal des erreurs) : suivi
depuis la démo, il montre la pile sous « Détails techniques » ; en chargement complet, le rendu
serveur sans pile. `/dev/erreurs/page/plantage?coupure` lève la `TypeError` d'une coupure
(« Failed to fetch ») : suivi depuis la démo, il montre la page « Connexion perdue ». Exclue par `robots.txt`, `noindex`.

## Comment étendre

- **Un nouveau code dans la table** : calculer sa première apparition (le test donne la méthode),
  ajouter la ligne dans `PI_STATUS_OCCURRENCES` ; le test la vérifie.
- **Un nouveau texte pour un code** : `COPY_BY_STATUS` dans `error-copy.ts` — `title`, `piTwist`
  (obligatoire, ponctuation d'attache comprise) et `piVerb` si « apparaît à la » ne convient pas ;
  une ligne dans le tableau ci-dessus et dans `error-copy.test.ts`.
- **Une page à suggérer** : l'ajouter à `SITEMAP_PAGES` (publique et pérenne), avec son `title`.

## Tests

- `src/lib/error-page/__tests__/` : π (contre un calcul indépendant), spirale et son texte SVG,
  suggestions, textes (une ligne par code).
- `src/lib/server/__tests__/maintenance.test.ts` : page de maintenance (503 coloré dans la
  spirale, image intégrée, aucune ressource externe) et comportement du mode.
- `src/__tests__/hooks-client-erreurs.test.ts` : message affiché sans pile, `detail`, 404 en
  avertissement, coupure réseau marquée et journalisée en avertissement.
- `src/lib/utils/__tests__/connexion-perdue.test.ts` et `enhance.test.ts` : la coupure reconnue
  sous chaque navigateur (et pas un bogue du code), le formulaire et `applyAction` qui gardent la
  page.
- `src/lib/__tests__/messages-erreur-en-francais.test.ts` : messages 4xx en français (garde).

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.
