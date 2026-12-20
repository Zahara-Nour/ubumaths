---
rubrique: sous-le-capot
couvre:
  - src/hooks.server.ts
  - src/hooks.client.ts
  - src/app.d.ts
  - src/app.html
  - src/lib/utils/mathlive-styles.ts
  - src/routes/+layout.server.ts
  - src/routes/+layout.ts
  - 'src/routes/(protected)/+layout.server.ts'
verifie: 2026-12-08
---

# Comment le site est bâti

> Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Chiphre est un site web en trois morceaux :

- le **navigateur** de l'élève, du prof ou du parent, qui affiche les pages ;
- le **serveur**, chez l'hébergeur (Vercel), qui fabrique les pages et reçoit ce qu'on enregistre ;
- la **base de données** (Supabase), où tout est rangé : comptes, classes, travaux, résultats.

Le serveur et la base sont à **Paris**, parce que Chiphre garde des données d'élèves mineurs.

**Chaque page demandée passe par une suite de contrôles**, toujours dans le même ordre, avant
d'arriver à l'écran :

1. un numéro est donné à la demande, pour retrouver ses traces en cas d'erreur ;
2. si le site est **en maintenance**, la page de maintenance part tout de suite, sans même
   interroger la base (elle peut être figée à ce moment-là) ;
3. Chiphre regarde **qui est connecté**, en vérifiant la connexion auprès du service de comptes ;
4. une **ancienne adresse** (par exemple l'ancienne page de connexion) renvoie vers la nouvelle ;
5. Chiphre lit le **profil** de la personne (élève, prof, parent, admin) ; si la base ou le
   service de comptes ne répond pas, la page dit « Serveur lent » et propose de réessayer,
   **sans déconnecter** personne ;
6. un compte **pas encore approuvé** ne peut rien enregistrer, hormis se déconnecter, changer son
   mot de passe, faire signer l'accord des parents, ou exporter et supprimer ses données ;
7. un **mot de passe provisoire** doit être changé avant d'aller plus loin ;
8. pour un élève, Chiphre note sa **présence du jour**, au plus une fois par jour et seulement
   si son compte est approuvé : c'est ce qui permet au Palotin de fêter son retour après une
   longue absence ;
9. le prof devenu **admin un moment** (l'élévation) est reconnu ;
10. les **zones réservées** sont gardées : les pages de développement pour l'admin seul (le prof y
    est envoyé vers l'élévation), l'aide à l'écriture pour le prof seul (« Accès réservé au
    professeur ») ;
11. un envoi venu d'un **autre site** est refusé ;
12. la page part avec des **consignes de sécurité** pour le navigateur ;
13. si quelque chose a planté en route, l'erreur est **notée** pour qu'on la voie.

Une fois ces contrôles faits, Chiphre sait qui demande quoi, et toutes les pages s'appuient sur
ce résultat : aucune ne refait la vérification de son côté.

**Il y a trois sortes d'adresses** :

| Sorte                | Qui y entre                                                                                                 |
| -------------------- | ----------------------------------------------------------------------------------------------------------- |
| les pages publiques  | tout le monde : accueil, cours partagés par lien, carnet…                                                   |
| les pages protégées  | une personne connectée, au compte **approuvé**                                                              |
| les adresses d'envoi | celles qu'appellent les pages pour enregistrer ; chacune vérifie le rôle et le contenu de ce qu'elle reçoit |

Sur les pages protégées, la règle est le **refus par défaut** : un compte en attente va sur la
page d'attente, tout autre compte qui n'est pas approuvé est déconnecté. Ce qui est réservé au
prof ou à l'admin se vérifie ensuite page par page.

**Une page arrive déjà dessinée.** Le serveur l'envoie toute prête, pour qu'elle s'affiche vite ;
puis le navigateur « prend la main » et la rend vivante (boutons, saisie, mises à jour). Pour que
ce premier affichage soit rapide :

- le navigateur ne reçoit d'avance **que la mise en forme** de la page, pas tout le programme qui
  la fait vivre ; ce programme arrive juste après ;
- l'habillage des formules mathématiques n'est chargé **que sur les pages qui en ont** ;
- le réglage **« Lecture facilitée »** est appliqué avant que la page apparaisse : le texte ne
  change plus de police sous les yeux ;
- les fichiers fixes du site sont **gardés par le navigateur** au lieu d'être redemandés à chaque
  visite : les polices 30 jours, les images, sons et feuilles de style 1 jour.

**La connexion n'est jamais crue sur parole.** Quand le navigateur annonce « je suis connecté »,
Chiphre redemande au serveur de vérifier. Sur un appareil partagé, si un autre élève se connecte,
les **réponses en cours gardées dans le navigateur** par le précédent sont effacées avant tout
affichage.

**Les clics rapides s'affichent tout de suite.** Quand le prof distribue des gidouilles à coups de
« +1 » ou de « −1 », le nombre change à l'écran à chaque clic ; Chiphre attend une demi-seconde de calme, puis
enregistre tous les clics d'un coup. Si l'enregistrement échoue, le nombre revient en arrière et
un message le dit.

Pas d'image ici : cette doc décrit le chemin d'une page, pas un écran. Les écrans qu'elle cite
sont dans [la connexion et les comptes](auth.md) et [la page d'erreur et la
maintenance](page-erreur.md).

### Comment s'en servir

**L'élève, le prof, le parent** : rien à faire. Ce qu'ils peuvent croiser :

- la **page de maintenance**, pendant une mise à jour de la base ;
- une page « **Serveur lent** » si la base ne répond pas : on reste connecté, le bouton
  « Réessayer » suffit ;
- la page « **En attente d'approbation** » tant que le prof n'a pas approuvé le compte ;
- la demande de **changer son mot de passe** après un mot de passe provisoire.

**David** :

- **Mettre le site à jour** : `pnpm deploy:prod`, toujours à sa demande. Il emporte d'un coup tout
  le travail fini depuis la dernière fois et crée une nouvelle version. Un travail fini et rangé
  (une PR fusionnée) **ne part pas en ligne tout seul**.
- **Mettre le site en maintenance** : `pnpm maintenance:on`, puis `pnpm maintenance:off`
  (détail dans [la page d'erreur](page-erreur.md)).

### Les décisions et pourquoi

- **Base et serveur en Europe, à Paris** (décidé le 2026-06-13, fait le 2026-06-15) : la base
  était aux États-Unis, ce qui n'allait pas avec le RGPD pour des mineurs. Tout nouveau service
  qui touche des données d'élèves doit être hébergé en Europe.
- **Un seul prof, l'école comme frontière** (2026-06-17) : le prof voit tous ses élèves ; une
  classe est un dossier pour s'organiser, pas une barrière. Ce qui met des élèves en relation
  (amis, échanges, classements) s'arrête à l'école.
- **Les réponses sont corrigées dans le navigateur** (2026-09-13) : revérifier chaque réponse sur
  le serveur coûterait cher pour un risque étroit, puisqu'un élève qui tricherait n'embellirait
  que ses propres statistiques, jamais celles d'un autre. Les **évaluations notées** et le **Grand Prix**, eux, sont corrigés par le serveur.
  Les compétences « acquises » que voit le prof reposent aussi sur cette correction du navigateur
  (2026-09-30) : elles sont **indicatives**, et la question sera réétudiée.
- **La mise en ligne se fait à la main** (2026-10-10) : avant, chaque fusion partait en prod,
  jusqu'à 45 fois par jour ; l'hébergeur gratuit a saturé (site gelé dix heures le 2026-09-30), et
  rien ne partait en ligne sur une vraie décision de David. Le travail continue sur la branche
  de travail ; seul `pnpm deploy:prod` met à jour le site.
- **Ne précharger que la mise en forme** (2026-10-11) : le navigateur préchargeait aussi une
  centaine de morceaux de programme, qui ralentissaient l'arrivée de la mise en forme. Sur réseau
  lent, la page apparaît maintenant **trois à sept fois plus vite** ; elle devient cliquable un
  dixième à trois dixièmes de seconde plus tard.
- **Le morceau de départ du site reste petit** (moins de 100 Ko) : au-delà, Safari sur iPad
  plantait au chargement. Une vérification automatique refuse toute version qui le dépasse.
- **Une base en panne ne déconnecte personne** : on affiche « Serveur lent » plutôt que de faire
  croire à l'élève qu'il est sorti de son compte.
- **La maintenance passe avant la base** (2026-06-13) : sa page doit tenir pendant qu'on fige la
  base, donc elle ne l'interroge pas.
- **Les données de travail ne passent pas d'un compte à l'autre** (2026-10-13), pour qu'un élève
  ne voie jamais les réponses d'un camarade sur un ordinateur de la salle.

### Ce qu'on pourrait améliorer

- **Les compétences acquises** reposent sur la correction du navigateur : un élève qui sait s'y
  prendre peut les faire passer en « acquises ». C'est accepté pour l'instant et doit être
  réétudié.
- **La limite des 100 Ko pour Safari** contraint ce qui se charge au départ : toute nouveauté qui
  touche le cadre commun du site doit se charger à part.
- **Les droits fins se vérifient page par page** : une nouvelle page réservée au prof qui
  oublierait sa vérification ne serait pas rattrapée par les contrôles communs.
- Le registre des écarts n'a aucun écart ouvert sur cette zone.

## À quoi ça sert

Vue d'ensemble pour s'orienter : où vit quoi, comment une requête traverse l'application
(hooks → layouts → page ou endpoint), ce qui se joue entre SSR et hydratation (dont la contrainte
Safari TDZ), et le motif « UI optimiste + envoi groupé ». **Chaque module de `src/lib` a sa doc** :
la carte module → doc est dans [docs/README.md](../README.md#module-de-srclib--sa-doc) — ce
document n'en redécrit aucun. Vocabulaire : [CONTEXT.md](../../CONTEXT.md). Règles : [CLAUDE.md](../../CLAUDE.md).

## Carte du code

```
src/
├── hooks.server.ts     # handle = sequence(...) : peuple event.locals, une fois par requête
├── hooks.client.ts     # surveillance d'erreurs, Web Vitals, détection de gel, lecture des formules (navigateur)
├── app.d.ts            # App.Locals : supabase, safeGetSession, user, profile, requestId, adminSupabase… ; App.Error.detail, App.Error.connexionPerdue
├── routes/
│   ├── +error.svelte       # page d'erreur de tout le site, préchargée partout (cf. page-erreur.md)
│   ├── +layout.server.ts   # racine serveur : renvoie user/profile (lus dans locals), cookies sb-*
│   ├── +layout.ts          # racine universelle : crée le client Supabase (imports DYNAMIQUES, cf. TDZ)
│   ├── (public)/           # pages sans authentification
│   ├── (protected)/        # authentification requise
│   ├── api/                # endpoints +server.ts
│   └── sitemap.xml/        # +server.ts du plan du site
└── lib/
    ├── components/         # ui/ = Shadcn ; MySelect, MyCheckbox…
    ├── server/             # code serveur seulement → serveur.md
    ├── stores/             # état partagé (.svelte.ts, runes), dont le temps réel → realtime.md
    ├── types/              # database.ts (généré) + database-helpers.ts (types dérivés)
    ├── utils/
    └── <module>/           # mathAST, questions, geometry-core, srs, games… → docs/README.md
```

Ordre dans un fichier : Imports → Types → Constantes → Variables → Functions → Components.

## Une requête, de bout en bout

### 1. Les hooks serveur

`src/hooks.server.ts` enchaîne, dans cet ordre : `requestIdHandle` → `maintenanceHandle` (avant
Supabase, pour fonctionner base gelée) → `supabaseHandle` (`src/lib/server/supabase.ts` :
`locals.supabase`, `locals.safeGetSession` vérifié par `getUser()`) → `redirectHandle`
(`src/lib/server/redirectHandle.ts` : anciennes adresses, dont `/login` et `/cas`) →
`userProfileHandle` (`src/lib/server/userProfileHandle.ts` : `locals.user`, `locals.profile` ;
base ou auth indisponible → 503 sans déconnexion) → `accountStatusHandle` (compte non
approuvé : 403 sur API et écritures) → `passwordChangeHandle` (mot de passe provisoire à
changer) → `studentPresenceHandle` (présence de l'élève, une fois par jour, pages seulement :
retour après une pause fêté par le Palotin) → `adminElevationHandle` → `reservedAreasHandle` (`/dev`
admin seul, `/aide-ecriture` prof seul) →
`csrfHandle` → `securityHeadersHandle` → `errorMonitoringHandle`. Détail de chaque maillon :
[auth.md](auth.md#la-chaîne-de-handles) · ce que les hooks font pour tous les endpoints :
[serveur.md](serveur.md#17-ce-que-les-hooks-font-pour-tous).

**`locals` est la source unique d'identité** : les `load` et les endpoints lisent
`locals.user` / `locals.profile`, sans refaire la vérification.

### 2. Les groupes de routes

Les parenthèses créent des groupes de layout SvelteKit, absents de l'URL
(`(protected)/dashboard/+page.svelte` → `/dashboard`).

| Groupe         | Garde                                                                                                     |
| -------------- | --------------------------------------------------------------------------------------------------------- |
| `(public)/`    | aucune                                                                                                    |
| `(protected)/` | `src/routes/(protected)/+layout.server.ts`, avant toute route enfant                                      |
| `api/`         | par endpoint : `requireAuth` / `requireRole` / `requireRoles` (`src/lib/server/middleware/auth.ts`) + Zod |

La garde de `(protected)/` : `requireUserOrRedirect(user)` (`src/lib/server/auth.ts`, redirige vers
`/auth/login`), profil obligatoire (sinon 500 + `logError`), puis **refus par défaut** sur
`profile.status` (`pending` → `/auth/pending-approval` ; tout autre statut que `approved` →
`signOut()` + `/auth/login?error=…`). Elle renvoie aussi l'état du consentement
(`getConsentStatus`). Les rôles plus fins se vérifient dans la page ou l'endpoint. Statuts,
rôles et élévation : [auth.md](auth.md).

### 3. Les endpoints

Conventions (garde de rôle, validation Zod, choix du client Supabase, erreurs, limites de
débit, journalisation) : [serveur.md](serveur.md#1-conventions-dun-endpoint-et-dune-action).
`GET` lit ; `POST` / `PATCH` / `DELETE` écrivent. Zod : [qualite.md](../pratiques/qualite.md#input-validation-with-zod).

## SSR et hydratation

Deux `load` racine, dans l'ordre :

1. **`src/routes/+layout.server.ts`** (serveur) : renvoie `user` et `profile` tels que les hooks
   les ont posés dans `locals`, les seuls cookies `sb-*`, et le catalogue des cartes VIP si une
   session existe.
2. **`src/routes/+layout.ts`** (universel : SSR puis navigateur) : crée le client Supabase
   (`createServerClient` à partir des cookies en SSR, `createBrowserClient` dans le navigateur),
   `depends('supabase:auth')`. Les composants utilisent ce client (`data.supabase`). Dans le
   navigateur, il vérifie d'abord à qui appartiennent les données de travail de l'élève gardées
   dans `localStorage` (`enforceWorkDataOwner`, `src/lib/utils/work-data.ts`) : celles d'un autre
   compte sont effacées et la page rechargée ([conformite/rgpd.md](conformite/rgpd.md)).

**Flux d'auth réactif** : `onAuthStateChange` ne consomme **jamais** la session du rappel (non
vérifiée) ; il appelle `invalidate('supabase:auth')`, qui relance le `load` racine et la
vérification serveur. `SIGNED_IN` du même utilisateur (HMR, retour sur l'onglet) est ignoré, et
`TOKEN_REFRESHED` n'invalide que toutes les 30 min au plus (`REFRESH_INTERVAL_MS`), via
`sessionStorage`, et jamais quand une nouvelle version de l'appli a été déployée depuis le
chargement de l'onglet ([coquille-et-caches.md](coquille-et-caches.md#onglet-resté-ouvert-pendant-un-déploiement)).
Si l'import de `$app/navigation` échoue (fichier supprimé par un déploiement), la connexion ou la
déconnexion recharge la page entière.

### ⚠️ Safari/WebKit TDZ — le chunk du layout racine

Le chunk du layout racine doit rester **< 100 Ko**, sinon iPad/Safari lève
`Cannot access 'universal' before initialization`.

- `@supabase/ssr` et `$app/navigation` sont importés **dynamiquement** dans
  `src/routes/+layout.ts` (`await import(...)`). Jamais d'import statique lourd dans ce fichier.
- Garde CI : `.github/workflows/quality.yml`, après le build, refuse un `nodes/0.*.js` de plus de
  `102400` octets.

Détail : [safari-webkit-tdz.md](../pratiques/safari-webkit-tdz.md).

### Premier affichage : préchargement et CSS

- **Seul le CSS est préchargé.** Le premier handle de `src/hooks.server.ts` passe
  `preload: ({ type }) => type === 'css'` à `resolve` : sans lui, l'en-tête HTTP `Link` de
  chaque page préchargeait aussi ~94 chunks JS (189 Ko brotli sur l'accueil) qui disputaient la
  bande passante aux CSS bloquantes (FCP p75 de l'accueil 3,4 s pour un TTFB de 0,5 s, octobre
  2026). Le JS arrive ensuite en cascade d'imports : hydratation un peu plus tardive, mesurée à
  +0,1 à +0,3 s en labo pour un FCP divisé par 3 à 7 sur réseau lent.
- **Le CSS de MathLive n'est plus chargé sur toutes les pages.** `src/app.html` ne le référence
  plus ; `src/lib/utils/mathlive-styles.ts` importe `mathlive/static.css` depuis le paquet (à
  jour, haché, immuable), et chaque composant qui rend des maths importe ce module. Les polices
  KaTeX restent déclarées dans le document, comme `<math-field>` l'exige à son montage. Le
  plugin Vite `mathliveFontDisplay` (`vite.config.ts`) corrige le `font-display:"swap"` entre
  guillemets que MathLive écrit (invalide : le texte restait invisible jusqu'à 3 s).
- **Un seul script inline dans `src/app.html`**, avant `%sveltekit.head%` : il lit le réglage
  `easyReading` du navigateur et pose la classe `lecture-facilitee` sur `<html>` avant le premier
  affichage (sinon le texte passait d'Inter à Luciole au chargement). Cf.
  [coquille-et-caches.md](coquille-et-caches.md) § Réglage « Lecture facilitée ».
- **Cache de `static/`** : règles `headers` de `vercel.json` (polices 30 j, images, sons et CSS
  1 j, avec `stale-while-revalidate`) ; ces fichiers étaient revalidés à chaque visite.

## Motif : UI optimiste + envoi groupé

Pour les mises à jour fréquentes (compteurs, quantités) : la mise à jour s'applique tout de suite
à l'écran, les clics s'**accumulent** pendant 500 ms, puis un seul envoi part ; en cas d'échec,
on retire le delta accumulé et on affiche un toast d'erreur. Référence vivante :
`src/routes/(protected)/dashboard/teacher/gamification/rewards/+page.svelte`
(`debouncedUpdateStudent`, `debouncedUpdateStudentBonus`, `debouncedUpdateClass`, cache prof
`updateGidouillesOptimistic`). UI optimiste seule (sans regroupement), avec retour arrière :
`src/routes/(protected)/dashboard/student/inventory/+page.svelte`.

Réactivité : **événement → handler → mise à jour du state → mise à jour du DOM** ; `$effect`
réservé aux effets de bord ([svelte-typescript.md](../pratiques/svelte-typescript.md)).

## Systèmes volumineux (pointeurs)

- **Questions** (`src/lib/questions/`, API publique `src/lib/questions/index.ts` :
  `generateInstance`, `resolveVariables`… ; génération dans `src/lib/questions/generator/`) →
  [questions.md](questions.md). Agent : `pedagogy-expert`.
- **mathAST** (`src/lib/mathAST/`) → [mathast/](mathast/README.md). Invariants structurels
  stricts ; agent : `mathast-expert`.

## Serveur de développement

Jamais dans le dépôt principal : dans un worktree, `pnpm dev --port 5176 --strictPort` (5176 et suivants ; 5173 est celui de David, jamais). Règles et autres commandes : [CLAUDE.md](../../CLAUDE.md), [commandes.md](../pratiques/commandes.md).

## Décisions

- Branche `production` et mise en prod manuelle : [ADR 0021](../adr/0021-branche-production-mise-en-prod-manuelle.md).
- Autres décisions d'architecture : [docs/adr/](../adr/).

## Écarts connus

Les écarts de cette zone sont au [registre des écarts](../ecarts/registre.md) : `pnpm ecarts`. Un écart s'écrit là-bas, jamais ici.
