---
couvre:
  - 'src/lib/almanach/**'
  - 'src/lib/ciphers/**'
  - 'src/lib/components/almanach/**'
  - 'src/lib/components/ciphers/**'
  - src/lib/config/lore.ts
  - 'src/lib/server/shtam/**'
  - src/lib/server/sitemap-exercises.ts
  - src/lib/server/sitemap-glossary.ts
  - src/lib/server/sitemap-constructions.ts
  - 'src/routes/(public)/almanach/**'
  - 'src/routes/(public)/chiffrement/**'
  - 'src/routes/(public)/shtam/**'
  - 'src/routes/(public)/+page.server.ts'
  - 'src/routes/sitemap.xml/**'
verifie: 2026-12-08
---

# Univers Chiphre : Cabinet Noir, Almanach, Shtam, lore

> Revérifiée en entier le 2026-12-08 (`verifie:`). Le **contenu éditorial** (personnages, pays, voix, calendrier)
> vit dans [docs/Chiphres/](../Chiphres/README.md) — le Compendium fait foi ; cette doc ne décrit que
> le **code** qui le sert. Rédiger un article : [shtam-articles.md](../pratiques/shtam-articles.md).

## À quoi ça sert

Quatre pièces publiques, sans compte, qui habillent la plateforme de l'univers pataphysique
(Jarry / Ubu) :

- le **Cabinet Noir de Turingrad** (`/chiffrement`) : établis de chiffrement et défis ;
- l'**Almanach des Chiphres** (`/almanach`, date de l'accueil et du tableau de bord) ;
- le **Shtam** (`/shtam`) : la gazette parodique, chaque article fermé par son **Vrai du faux** ;
- le **lore de l'interface** (`src/lib/config/lore.ts`) : le vocabulaire des boutons et menus.

Termes ([CONTEXT.md](../../CONTEXT.md)) : Chiphre (marque, singulier), chiphres, Mathres, Shtam,
Vrai du faux (§ « La plateforme ») ; Cabinet Noir, chiffrer / déchiffrer / décrypter, chiffre (un)
(§ « Le Cabinet Noir »). ⛔ « crypter ». Le **contenu mathématique** (énoncés, corrections) n'est
jamais rebrandé : seul le décor l'est.

## Carte du code

### Cabinet Noir (`src/lib/ciphers/`, 100 % client, aucune donnée en base)

| Fichier                                                    | Rôle                                                                                                 |
| ---------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| `src/lib/ciphers/alphabet.ts`                              | A-Z normalisé (`normalizeText`), `mapLetters`, `CipherResult` / `CipherStep`                         |
| `caesar.ts`, `atbash.ts`, `substitution.ts`, `polybius.ts` | Chiffres du collège                                                                                  |
| `scytale.ts`                                               | Transposition, sans bourrage (`scytaleCandidates` pour décrypter)                                    |
| `affine.ts`, `vigenere.ts`, `hill.ts`, `rsa.ts`            | Chiffres du lycée, avec leurs attaques (`affineBruteForce`, `kasiski`, `hillRowAttack`, `factorize`) |
| `modular.ts`                                               | `gcd`, `modInverse`, écriture des réductions modulo 26                                               |
| `frequency.ts`                                             | `letterFrequencies`, `FRENCH_FREQUENCIES`, `chiSquared`, `caesarBruteForce`                          |
| `solver.ts`                                                | Décryptage manuel d'une substitution (`applyGuesses`, `guessConflicts`)                              |
| `errors.ts`, `outcome.ts`                                  | `CipherInputError` (message français affiché) ; `attempt` → `CipherOutcome`                          |
| `dispatches.ts`                                            | Les Dépêches du Czar : `DISPATCHES` (neuf messages, un par chiffre), `checkAnswer`, `isUnlocked`     |
| `dispatch-progress.ts`                                     | Progression et indices en `localStorage` seulement (`PROGRESS_KEY`, `HINTS_KEY`)                     |
| `tool-link.ts`                                             | Lien d'une dépêche vers l'établi (`?decrypter=…`, `MAX_URL_MESSAGE`)                                 |

Interface : `src/lib/components/ciphers/` (`CipherWorkbench.svelte` = trois onglets Chiffrer ·
Déchiffrer · Décrypter, `DispatchCampaign.svelte`, une attaque par chiffre du lycée). Pages :
`src/routes/(public)/chiffrement/` — accueil, `depeches/`, et une page par chiffre (`cesar`,
`atbash`, `substitution`, `scytale`, `polybe`, `affine`, `vigenere`, `hill`, `rsa`).

### Almanach (`src/lib/almanach/`)

| Fichier                                                 | Rôle                                                                                                                      |
| ------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/almanach/calendar.ts`                          | Grégorien ↔ pataphysique : `civilToPataphysical`, `toPataphysicalDate`, `fromPataphysicalDate`, fêtes (`FEASTS`), formats |
| `src/lib/almanach/palettes.ts`                          | Ambiance du mois (halo, traits d'Ubu, clair / sombre) : `MONTH_PALETTES`, `paletteCssVars`                                |
| `src/routes/(public)/almanach/`                         | Page de l'Almanach + convertisseur (`AlmanachConverter.svelte`)                                                           |
| `src/lib/components/almanach/AlmanachHeaderDate.svelte` | Date du jour dans l'en-tête du tableau de bord                                                                            |

Appelants : `src/routes/(public)/+page.server.ts` (ambiance de l'accueil),
`src/routes/(protected)/dashboard/+layout.server.ts` (`almanachToday`), la page `/almanach`.

### Shtam (`src/lib/server/shtam/`, serveur seulement)

| Fichier                                   | Rôle                                                                                                                                                                                         |
| ----------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/server/shtam/articles/<slug>.md` | Un article : en-tête YAML, corps ubumark, section `## Le vrai du faux` obligatoire                                                                                                           |
| `src/lib/server/shtam/articles.ts`        | `ARTICLE_SOURCES` (glob embarqué au build), `parseArticle`, `frenchSpacing`, `publishedArticles`, `findPublishedArticle`, `pickRandomArticle`                                                |
| `src/lib/server/shtam/present.ts`         | `todayIsoInParis`, `toSummary` (avec la date de l'Almanach), `toArticleView`, `toFrontArticle` / `frontPageParts` (image et extrait de la une), `toEdition`, `pageOfArticle`, `pageCountFor` |
| `src/routes/(public)/shtam/`              | Le journal (`?page=N`), `ShtamFullArticle.svelte` (un article en entier), `[slug]/` (l'article seul), `ShtamFooter.svelte` (avertissement « gazette parodique »)                             |

**Le journal `/shtam`** se lit comme un vrai journal qu'on feuillette. La **page 1 (la une)** porte le
bandeau (numéro = nombre d'articles parus, date du jour en Almanach et en grégorien, « Prix : 1 gidouille »,
jamais en phynances, qui sont de l'argent réel), le dernier article paru (titre, chapeau, image,
début du corps en deux colonnes) et les trois suivants en titres. Les **pages 2 et suivantes**
(`?page=N`) portent **tous** les articles en entier, deux par page, avec leur vrai du faux ; la une
y renvoie (« suite page N », ancre `#<slug>`). Image de la une : la première du corps, sinon celle du
vrai du faux, où sont toutes les figures aujourd'hui. Extrait : les premiers paragraphes jusqu'à environ
500 caractères, arrêté avant tout bloc (liste, tableau, code…). Page hors bornes ou mal formée → 404 ; `?page=1` → 308 vers `/shtam`. Les ancres `?page=N#slug` glissent quand un article paraît (rang, pas slug) : le lien stable d'un article reste `/shtam/<slug>`.
Pages intérieures en `noindex` : chaque article a déjà sa page indexée. Pas de `<header>` dans ces
pages : `app.css` y force tout à 1rem ; titres du bandeau et de la une agrandis par une classe locale
qui l'emporte sur `main h1` / `main h2`.

Autres lecteurs : l'accueil et `/royaume` (`pickRandomArticle` : un lien vers un article paru) et
`src/routes/sitemap.xml/+server.ts` (articles parus seulement). Le même plan liste aussi les
exercices cochés « Afficher sur Google » (`is_public AND search_indexed`, lus par un client anonyme
via `src/lib/server/sitemap-exercises.ts`, `lastmod` = `updated_at`) et les pages du glossaire
(`/glossaire/<slug>`, sauf renvois nus, via `src/lib/server/sitemap-glossary.ts`, détail dans
[dictionnaire.md](dictionnaire.md)) et les constructions publiées (`/constructions/<id>`, lues en
anonyme par `get_public_constructions` via `src/lib/server/sitemap-constructions.ts`, `lastmod` =
`updated_at`, à défaut `created_at`) ; une panne de la base le sert sans eux, jamais en 500. Il
liste enfin les sept pages des villes du Royaume (`/royaume/<ville>`, liste fixe `CITIES`, voir
[carte-des-fonctionnalites.md](carte-des-fonctionnalites.md)).

### Lore de l'interface

`src/lib/config/lore.ts` : l'objet `lore` (actions, navigation, libellés : « Empocher », « Mon
Cabinet », « Marché Polonais »…) et `galopin(gender)`. Clés en anglais, valeurs en français ; près
de 280 fichiers l'importent.

## Invariants

- **Cabinet Noir** : aucune donnée ne quitte l'appareil (pas de base, progression en
  `localStorage`, tout reste jouable si le stockage est refusé). Le texte chiffré d'une dépêche est
  **calculé** depuis le clair et la clé (`dispatchCiphertext`) : il ne peut pas diverger de la
  réponse attendue. Alphabet A-Z normalisé ; ce qui n'est pas une lettre traverse inchangé.
  Polybe : J fusionné avec I (assumé). Une erreur qui n'est pas une `CipherInputError` est un bug
  et remonte.
- **Almanach** : la source de vérité du calendrier est le Compendium, section VIII (An 1 =
  23 août 1896 ; 7 mois de 52 jours ; Cloche du Grand Reset le 22 août ; Surnuméraire le 18 mars
  des années bissextiles). Fonctions pures ; la date du jour est celle de la **requête** à Paris
  (pages `prerender = false`). Contraste traits / corps d'Ubu ≥ 4,5:1 (7 mois × 2 thèmes), testé.
- **Shtam** : un brouillon (`draft: true`) ou un article daté du futur **n'atteint jamais le
  navigateur** : filtrés côté serveur, même 404 qu'un slug inconnu, absents du sitemap ; pages
  jamais prérendues (un article daté de demain paraît demain, sans rebuild). Le **Vrai du faux** est
  obligatoire (`parseArticle` lève sinon). Titre sans formule (`~`) : il sert aussi au `<title>`.
  Auteur dans une liste fermée (`AUTHOR_LABELS`). Slug kebab-case (`SLUG_PATTERN`), validé par Zod.
  Espaces insécables posées à la lecture (`frenchSpacing`, sur titre, chapeau, corps et vrai du
  faux) : les articles s'écrivent avec des espaces ordinaires, code et formules `~…~` non touchés.
- **Rien du Collège** (de ’Pataphysique) dans le contenu : règle éditoriale du Compendium.

## Comment étendre

- **Un article du Shtam** : suivre [shtam-articles.md](../pratiques/shtam-articles.md) (fichier,
  en-tête, voix, Vrai du faux). Aucune autre déclaration : le glob le prend au build.
- **Un chiffre** : module pur dans `src/lib/ciphers/` rendant un `CipherResult` (étapes affichées),
  erreurs de saisie en `CipherInputError`, tests d'aller-retour ; page sous
  `src/routes/(public)/chiffrement/` montée sur `CipherWorkbench` ; éventuellement une dépêche
  (`DispatchKey`, `CIPHER_PATHS`) et un `seeAlso` du dictionnaire (`SEE_ALSO_PATHS`, dans
  `src/lib/dictionary/model.ts`, + contrainte SQL, voir [dictionnaire.md](dictionnaire.md)).
- **Un terme d'interface** : l'ajouter à `lore` (en accord avec le Compendium et
  `docs/Chiphres/lexique-pataphysique.md` ; en cas de divergence, le Compendium prime).

## Le lore en vitrine

Pour une page de présentation, un texte d'accueil, une description SEO : ce qu'on peut reprendre du
Compendium (`docs/Chiphres/lore-pataphysique.md`, § = ses sections), et ce qu'on ne reprend pas.
Les fonctionnalités à présenter, et ce qu'il ne faut pas en promettre :
[carte-des-fonctionnalites.md](carte-des-fonctionnalites.md). Relevé du 2026-10-11.

**Utilisable** (canon 🟢, ou 🟡 décidé par David) :

- **Le Royaume** (§ II) : « La scène se passe en Pologne, c'est-à-dire nulle part » (Jarry). Capitale
  **Sandomir**, ville **en spirale**, le Trône Royal au centre « comme le cœur d'une gidouille »
  (décision du 2026-10-06).
- **Les six Provinces** (§ II, fiches détaillées), une par domaine du programme :

  | Province    | Domaine                      | Capitale              | Gouverneur         | Devise                                                      |
  | ----------- | ---------------------------- | --------------------- | ------------------ | ----------------------------------------------------------- |
  | Nombrilie   | Nombres et calculs           | Empoche-les-Bains     | Mère Ubu           | « Patron, la soustraction ! »                               |
  | Bedonstan   | Géométrie                    | Lobatchevsk           | Professeur Achras  | « La route est droite, mais la courbe est forte »           |
  | Yoyolande   | Fonctions                    | Sinusborg             | Bougrelas          | « Plus ça monte, moins ça descend »                         |
  | Pifométrie  | Probabilités et statistiques | Bonneteau-sur-Vistule | Cheval à Phynances | « Jamais trois sans deux »                                  |
  | Glitchistan | Algorithmique                | Turingrad             | Bosse-de-Nage      | « Aux grands maux les grands Reset ! »                      |
  | Patatovie   | Logique et ensembles         | Cracovenn             | Docteur Faustroll  | « L'infini n'en finit pas d'en finir, surtout vers la fin » |

  Turingrad est aussi la ville du **Cabinet Noir** (nom tenu par CONTEXT.md, absent du Compendium).

- **Les personnages et leurs voix** (§ III, § IX « La règle des cinq voix ») : Père Ubu (« Merdre ! »,
  « Cornegidouille ! », « De par ma chandelle verte ! », « Tudieu ! »), Mère Ubu, Capitaine Bordure,
  Bougrelas, Conscience, Monsieur Prudhomme, Tristan Bernard, le Czar Alexis (« Galopinski »), la
  Rédaction du Shtam (Cotice, Giron, Pile, Merdranpo). Une voix par paragraphe, jamais mélangées.
- **« Chaque page du site est un lieu du Royaume »** (§ IV) : l'idée d'une visite. Les noms de lieux
  du tableau du § IV que l'interface **n'emploie pas** (Arène des Polonais, Cabaret des Mots
  Tordus…) ne s'introduisent pas sur une vitrine seule : le visiteur ne les retrouverait nulle part.
- **Formules** : sous-titre canon « les Chiphres de la Chandelle Verte » (§ V, repris par
  `/a-propos`) ; slogan canon « l'Académie Pataphysique des Chiphres, sise au Royaume de Pologne »
  (§ XI, repris par `/royaume`) ; « Un décor savoureux ; une pédagogie rigoureuse. » (manifeste,
  `/a-propos`). « Les maths de la chandelle verte » (dans le titre de l'accueil, après le nom du site) est un héritage d'Ubumaths,
  absent du Compendium.

**Interdit** :

- **« Mathres »** sur une vitrine, une page légale, un certificat (`discipline` dans `src/lib/config/lore.ts`, mot d'usage interne seulement),
  même si le § IX le recommande ailleurs : dire « maths » ou « mathématiques ».
- **Rien du Collège de ’Pataphysique** (calendrier de 13 mois, Satrapes, easter egg
  « pataphysique », carte du Crocodile Vice-Curateur, Ordre de la Gidouille).
- **§ IX « Ce qu'il NE faut JAMAIS écrire »** : « Bravo », XP, level, boss, score, streak,
  leaderboard, émojis 🔥💯🚀, le « mauvais Disney » (« Le voyage de tes rêves commence ici »).
- **Le Czar** n'est jamais rattaché à un pays réel (ni Russie, ni Moscou, ni « russe »).
- **Le Shtam** ne parodie ni personne vivante ni institution réelle nommée.
- **Des jurons hors canon** (« Hornphynance », « Hornstrompe », « palotron » ; le mot de Jarry est
  « palotin ») : retirés du code le 2026-10-12 (D15), garde
  `src/lib/config/__tests__/jurons-canon.test.ts`.

**En suspens dans le Compendium** (ne pas s'en servir avant décision) : les « Patanautes Yllustres »
(présentés comme remplaçants des Patacesseurs, mais classés « non libre » plus loin), Mousched-Gogh
et Quatrezoneilles (Palotins « à définir »), les huit Axiomes (un seul écrit), le trait du corps d'Ubu
pour la Patatovie, les seuils de l'Ordre de la Grande Passoire, « Madame la Financière ».

## Tests

| Test                                                     | Prouve                                                                                                                            |
| -------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/ciphers/__tests__/` (17 fichiers)               | Chaque chiffre (aller-retours), attaques, dépêches, progression, lien d'outil                                                     |
| `src/routes/(public)/chiffrement/__tests__/`             | Pages rendues, campagne des dépêches, ouverture de l'établi depuis une dépêche                                                    |
| `src/lib/almanach/__tests__/`                            | Conversion dans les deux sens, palettes, contraste du héros                                                                       |
| `src/routes/(public)/almanach/__tests__/`                | Chargement serveur, page, convertisseur                                                                                           |
| `src/lib/server/shtam/__tests__/articles.test.ts`        | En-tête, Vrai du faux obligatoire, filtrage brouillon / futur, vrais articles valides                                             |
| `src/routes/(public)/shtam/__tests__/`                   | Une, pages intérieures, 404 indiscernable, rendu                                                                                  |
| `src/routes/sitemap.xml/__tests__/server.test.ts`        | Ni brouillon ni article futur ; exercices cochés Google seulement ; panne → sans eux ; villes du Royaume ; constructions publiées |
| `src/lib/server/__tests__/sitemap-constructions.test.ts` | Une page par construction publiée, datée ; panne → liste vide                                                                     |

## Décisions et journaux

Pas d'ADR propre. Décisions consignées dans les journaux de chantier :
[chiffrement-progress.md](../wip/chiffrement-progress.md) (section autonome, trois onglets, J = I,
scytale sans bourrage, 100 % client) ·
[almanach-progress.md](../archive/wip/almanach-progress.md) ·
[shtam-progress.md](../archive/wip/shtam-progress.md) ·
[shtam-relecture-progress.md](../archive/wip/shtam-relecture-progress.md). Lore de l'interface :
spec archivée [sprint1-lexique-spec.md](../archive/wip/sprint1-lexique-spec.md).

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.

### Points non vérifiés

- Le journal du chiffrement est encore sous `docs/wip/` alors que les lots sont livrés : à archiver comme ceux de l'Almanach et du Shtam (à confirmer par David : récits des dépêches à relire).
- Shtam : 54 articles dans le dépôt, dont 22 parus au 2026-12-08 et 32 datés du futur (parution programmée jusqu'au 2027-03-29).
- « lexique » : le mot désigne le lore (`lore.ts`, `docs/Chiphres/lexique-pataphysique.md`), mais le module des mots cliquables s'appelle `src/lib/dictionary/` (voir [dictionnaire.md](dictionnaire.md)).
