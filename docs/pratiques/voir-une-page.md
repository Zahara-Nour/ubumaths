---
rubrique: claude
couvre:
  - 'scripts/voir/**'
verifie: 2026-12-08
---

# Comment Claude regarde une page

> Quand il faut **voir** une page du serveur de dev (rendu sur téléphone, erreurs de console) et
> que David n'est pas devant le Mac mini : `pnpm voir <page>`, lire l'image, la lui envoyer.
> Remplace Claude dans Chrome, qui ne marche pas à distance avec une adresse locale
> ([pourquoi](tester-sur-un-autre-appareil.md#les-deux-pièges)).

## En clair

### Ce que ça fait

Claude ne voit pas l'écran du Mac mini, et David est souvent loin. Pour savoir à quoi ressemble
une page qu'il vient de modifier, Claude lance `pnpm voir` : la commande ouvre la page dans un
navigateur invisible, en **format iPhone** par défaut, et en tire une **image** et un **compte
rendu**. L'image montre la page entière, de haut en bas. Le compte rendu donne l'adresse où la
page a fini, son titre, les **erreurs** affichées dans la console et les **requêtes qui ont
échoué**.

Claude lit l'image, comme le ferait David, et peut la lui envoyer. Le compte rendu lui montre en
plus ce que l'image ne montre pas : une page bien dessinée peut cacher une erreur.

| Ce que Claude veut voir               | Ce qu'il tape                        |
| ------------------------------------- | ------------------------------------ |
| la page sur un iPhone courant         | `pnpm voir /atelier`                 |
| la page sur un petit iPhone (SE)      | `pnpm voir /atelier --petit`         |
| la page sur un grand écran            | `pnpm voir /atelier --ordi`          |
| la page vue par un prof connecté      | `pnpm voir /dashboard --compte prof` |
| la page dans Chrome plutôt que Safari | `pnpm voir /atelier --chrome`        |

La page photographiée est celle du serveur de dev de **la session qui demande** : son code à elle,
pas celui d'une autre session qui travaille à côté.

### Comment s'en servir

**Claude** : après une modification visible, lancer son serveur de dev, puis `pnpm voir <page>`,
avec `--compte prof`, `eleve` ou `admin` si la page demande d'être connecté. Lire l'image (ses
tranches, quand la page est longue) et le compte rendu avant de dire que la page est bonne.

**David** : rien à faire. Il reçoit l'image quand Claude la lui envoie. Pour ce qu'une image ne
dit pas (le clavier, le toucher, une page qui réagit), il essaie lui-même sur l'iPhone, par le
lien de `pnpm lien`.

### Les décisions et pourquoi

Mis en place le 2026-11-22, premier des outils pour travailler à distance (avant `pnpm lien`,
`pnpm prevenir` et le bouton « Signaler ») :

- **Pas Claude dans Chrome** : l'extension pilote le Chrome de l'appareil où David est assis. Loin
  du Mac mini, une adresse locale y désigne le MacBook, où rien n'écoute.
- **Format iPhone et moteur de Safari par défaut** : un téléphone est l'écran le plus étroit,
  celui où une mise en page se casse d'abord.
- **La commande ne lance jamais de serveur** : elle prend celui que la session a lancé, ou dit
  quelle commande taper. Elle ne photographie donc pas par erreur le code d'une autre session.
- **Le serveur local seulement** : tout autre site est refusé, et une page qui veut partir ailleurs
  est retenue. L'outil ne sert pas à aller voir le site en ligne.
- **Connexion seulement sur la base locale**, avec des comptes fictifs : si le serveur peut viser
  la vraie base, `--compte` est refusé. Aucune donnée d'élève réel ne peut finir dans une image.
- **Images découpées en tranches de 1 600 pixels** : une image très haute est réduite à la lecture
  et devient illisible.
- **Un pixel d'image par pixel de page** : sinon l'image d'un iPhone pèserait neuf fois plus, sans
  rien montrer de plus.

### Ce qu'on pourrait améliorer

- **L'image ne montre que l'arrivée sur la page** : pas de clic, pas de saisie. Un menu ouvert ou
  une réponse tapée ne se voient pas.
- **Le bas d'une page peut être faussé** : pour tout montrer d'un coup, la commande agrandit la
  fenêtre, et un élément calé sur la hauteur de l'écran paraît plus haut que sur un vrai
  téléphone. Le haut de la page (environ 660 pixels) reste fidèle.
- **Une page très longue est coupée à 6 000 pixels** ; la coupure est signalée.
- **Ce n'est pas un vrai iPhone** : même moteur que Safari, mais ni le clavier, ni les barres, ni
  les bords de l'écran. Un défaut de clavier se vérifie sur l'iPhone de David.

## Utilisation

```bash
pnpm voir /atelier                      # format iPhone, moteur de Safari (WebKit)
pnpm voir /dashboard --compte prof      # connecté : prof, eleve ou admin (comptes fictifs)
pnpm voir /shtam --ordi                 # grand écran (1440 × 900)
pnpm voir /atelier --petit              # petit téléphone : iPhone SE, 375 px de large
pnpm voir /atelier --chrome             # Chromium au lieu de WebKit
pnpm voir /atelier --port 5177          # si deux serveurs tournent dans le worktree
```

> WebKit démarre sous macOS 27.2.1 (relevé du 2026-12-05 : WebKit 27.2, page ouverte en
> 0,7 s ; non revérifié le 2026-12-08). L'avertissement du 2026-11-30 (« WebKit ne démarre plus ») datait sans doute de la
> session graphique tombée ce jour-là (WindowServer planté par WebKit : voir
> [tache-de-nuit.md](tache-de-nuit.md)).

## Ce qu'elle fait

1. Trouve le serveur de dev lancé **depuis ce worktree** (le process `node` qui écoute et dont le
   dossier de lancement est la racine du worktree). Elle **n'en lance jamais** : sans serveur, elle
   donne la commande et s'arrête.
2. Ouvre la page dans un navigateur sans écran (Playwright), attend la fin du chargement (calme
   réseau, 10 s au plus, puis polices).
3. Écrit dans `.captures/voir/` (ignoré par git) :
   - `<date>-<page>-<format>-<moteur>[-<compte>].png` : la page entière, un pixel par pixel CSS ;
   - `…-partie-N.png` : la même image en tranches de 1 600 px quand elle est plus haute. **Lire
     les tranches** : une image très haute est réduite à la lecture et devient illisible ;
   - `….json` : adresse finale, titre, erreurs de console (exceptions comprises), requêtes en
     échec (réseau, ou réponse ≥ 400).
4. Affiche le même compte rendu dans le terminal.

## Limites

- **Page très longue** : image coupée à 6 000 px, signalée (`cut` dans le compte rendu).
- **Page qui renvoie vers la connexion** : signalé ; relancer avec `--compte`.
- **Hauteur de la page** : l'appli défile dans un cadre intérieur, pas dans la fenêtre. La commande
  agrandit donc la fenêtre du navigateur de ce qui reste à faire défiler : un élément dimensionné
  sur la hauteur de l'écran (`h-screen`, `vh`) paraît plus haut que sur un vrai téléphone. Les
  660 premiers pixels sont fidèles (non vérifié le 2026-12-08) ; pour un doute sur le reste, le vrai iPhone fait foi.
- **Élève** : `eleve01@local.test` (base remplie par `pnpm db:neuf`), à défaut
  `student@local.test` (seed de base, sans classe ni activité). Le compte utilisé est affiché.
- WebKit de Playwright n'est pas Safari d'iOS : même moteur, pas le même clavier ni les mêmes
  barres. Un bug de clavier ou de zone de sécurité se vérifie sur l'iPhone
  ([tester-sur-un-autre-appareil.md](tester-sur-un-autre-appareil.md)).
- **Cartes qui se retournent en miroir** : WebKit de Playwright ignore `backface-visibility: hidden`
  (le rendu sans carte graphique ne gère pas la 3D). Une carte recto-verso montre son verso à
  l'envers dès le chargement, même une carte minimale sans notre code ; Safari d'iPhone montre le
  recto (vérifié par David le 2026-12-20, écarts E108 et E112). Pour une carte retournée, la capture
  `--chrome` fait foi.

## Refus

- **Autre site que le serveur local** (`https://…`, `//hôte`, autre port) : refusé avant tout.
- **`--compte` sans preuve que le serveur vise la base locale** : refusé. Il faut
  `PUBLIC_SUPABASE_URL` locale dans `.env.local`, et **aucune** adresse de Supabase distante, ni
  dans `.env.local`, `.env.development`, `.env.development.local`, ni dans la commande qui a lancé
  le serveur. Le serveur publié pour l'iPhone par `pnpm lien` est un serveur ordinaire (Supabase
  local y est relayé, cf. [tester-sur-un-autre-appareil.md](tester-sur-un-autre-appareil.md)) :
  `--compte` y marche. Seul un serveur lancé à l'ancienne, avec l'adresse de Supabase du tailnet
  dans la commande, est refusé : le relancer sans variable.
- **Redirection de la page vers un autre site** : coupée (elle apparaît dans les requêtes en échec).
- **Navigateur absent** (Playwright mis à jour) : la commande dit quoi lancer
  (`pnpm exec playwright install webkit`).

## Code

`scripts/voir/logique.ts` (tout ce qui se décide sans navigateur, testé par
`scripts/__tests__/voir.test.ts`) · `scripts/voir/index.ts` (pilotage du navigateur, vérifié en
lançant la commande) · `scripts/voir/navigateur.ts` (lancement, connexion, attente du chargement,
garde de la base locale ; partagé avec `pnpm doc:captures`, cf.
[captures-de-la-doc.md](captures-de-la-doc.md)) · `scripts/voir/serveurs.ts` (serveurs de dev du Mac et leur environnement,
partagé avec `pnpm lien`, cf. [tester-sur-un-autre-appareil.md](tester-sur-un-autre-appareil.md)).

Revérifiée en entier le 2026-12-08 (`verifie:`).
