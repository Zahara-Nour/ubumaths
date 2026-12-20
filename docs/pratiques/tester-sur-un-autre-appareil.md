---
rubrique: claude
couvre:
  - 'scripts/lien/**'
  - 'scripts/relais/**'
  - 'src/lib/dev/supabase-relay.ts'
  - 'src/lib/utils/supabase-address.ts'
verifie: 2026-12-08
---

# Tester sur l'iPhone ou le MacBook

> Quand David demande « un lien pour tester sur mon téléphone / mon MacBook » : **`pnpm lien`**
> dans le worktree (ci-dessous). Le reste de la page explique ce que fait la commande, et les
> méthodes de secours (tunnel SSH, `--host`).

**David est presque toujours à distance** (iPhone ou MacBook, dit le 2026-11-22) : un essai
dans un navigateur doit pouvoir se faire par le lien du tailnet, pas seulement sur `localhost` du
Mac mini. Lui donner d'office le lien de `pnpm lien`, et vérifier ce qu'on lui demande d'essayer
par ce chemin-là.

Le serveur de dev tourne sur le Mac mini. Les autres appareils de David (iPhone, MacBook) le
joignent par **Tailscale** : adresse du Mac mini `100.79.226.105`, nom
`serveur.tail99357e.ts.net` (non vérifié le 2026-12-08 : réglage du tailnet, hors dépôt).

## En clair

### Ce que ça fait

Le site en cours de travail tourne sur le Mac mini, mais David l'essaie le plus souvent ailleurs :
sur son iPhone ou sur son MacBook. Une adresse comme `localhost:5176` ne marche que sur le Mac
mini lui-même. `pnpm lien` fabrique donc une **adresse en HTTPS**, comme celle d'un vrai site, qui
ne s'ouvre que sur les appareils de David : ils sont reliés au Mac mini par **Tailscale**, un
réseau privé entre ses machines (le « tailnet »). La commande donne le lien, un QR code à viser
avec l'iPhone, et rappelle les comptes fictifs.

Sur la page de connexion, trois boutons, « Prof », « Élève », « Admin », connectent d'un appui à
un compte fictif : rien à taper sur le téléphone. Ils n'existent que sur le serveur de dev, jamais
sur le site en ligne.

<!-- capture: /auth/login format=telephone zone="[data-slot=card]" -->

![La page de connexion du serveur de dev, avec sous le formulaire les trois boutons de comptes fictifs « Prof », « Élève », « Admin »](images/lien-comptes-fictifs.webp)

Le navigateur de l'iPhone ne parle qu'au serveur de dev : celui-ci **relaie** vers la base de
données locale tout ce que la page lui demande (connexion, images, mises à jour en direct). Un
seul lien suffit donc.

| Ce que Claude veut faire                           | Ce qu'il tape       |
| -------------------------------------------------- | ------------------- |
| donner à David un lien vers son serveur            | `pnpm lien`         |
| voir tous les liens ouverts, chantier par chantier | `pnpm lien --liste` |
| retirer son lien après l'essai                     | `pnpm lien --stop`  |

### Comment s'en servir

**Claude** : dès qu'il demande à David d'essayer quelque chose, lancer son serveur de dev dans
son worktree, puis `pnpm lien`, et donner le lien d'office. Après l'essai, `pnpm lien --stop`.
Pour regarder une page lui-même, il n'a pas besoin du lien : `pnpm voir`
([voir-une-page.md](voir-une-page.md)).

**David** : ouvrir le lien (ou viser le QR code), appuyer sur « Prof », « Élève » ou « Admin ».
Sur le MacBook, il peut aussi taper `tunnel <port>` dans un terminal, puis ouvrir
`http://localhost:<port>` (méthode de secours, plus bas).

### Les décisions et pourquoi

- **Réservé aux appareils de David** : le lien ne répond que sur le tailnet, jamais sur Internet
  (pas de `funnel` ; la commande vérifie chaque lien et retire celui qui serait ouvert à
  Internet). Par ce chemin, la limite d'essais de connexion ne s'applique pas : acceptable
  seulement parce que personne d'autre ne peut l'emprunter.
- **HTTPS, pas une simple adresse IP** : en HTTP sur une adresse IP, le navigateur jette le cookie
  de connexion (la connexion « ne fait rien ») et l'Atelier plante au premier objet créé.
- **Base locale seulement** : la commande refuse un serveur branché sur la vraie base. Sur un
  autre appareil, aucune donnée d'élève réel ne peut s'afficher.
- **Le serveur de la session, et lui seul** : la commande ne lance aucun serveur, prend celui de
  son worktree et ne touche jamais aux liens des autres sessions (pas de `serve reset`). Chaque
  lien a son port, à partir de 8444.
- **Un relais plutôt qu'un second lien** : avant, la base locale avait son propre lien, à régler à
  la main au lancement du serveur. Le relais ne vit que dans le serveur de dev : rien sur le site
  en ligne.
- **Le Mac mini s'appelle `serveur`** : un certificat HTTPS inscrit le nom de la machine dans des
  registres publics, pour toujours. Son ancien nom contenait un prénom ; il a été changé avant.

### Ce qu'on pourrait améliorer

- **Un serveur lancé avant un `git pull`** montre un code d'avant : la commande prévient, mais ne
  le relance pas. Une page qui refuse de charger se règle en relançant le serveur.
- **Un lien reste ouvert tant qu'on ne le retire pas** : une session qui oublie `--stop` laisse
  son lien, à retrouver par `--liste`.
- **L'ancien lien de la base locale** (port 8443) n'est retiré par personne, au cas où un vieux
  serveur s'en servirait encore.
- **Une image oubliée par le relais** s'affiche cassée sur l'iPhone, pas sur le Mac mini : on ne
  le voit qu'en essayant à distance.

## `pnpm lien` : le lien en une commande

Dans le worktree, serveur de dev lancé **comme d'habitude, sans aucune variable** :

```bash
pnpm dev --port <n> --strictPort

pnpm lien            # publie CE serveur, rend le lien, un QR code et les comptes fictifs
pnpm lien --liste    # tous les liens du Mac mini, avec le chantier de chacun
pnpm lien --stop     # retire le lien de ce worktree (fait à la main compris), et lui seul
pnpm lien --port <n> # si deux serveurs tournent dans le worktree
```

Ce qu'elle fait :

- trouve le serveur lancé **depuis ce worktree** (jamais celui d'un autre dossier) et le publie par
  Tailscale Serve sur le premier port HTTPS libre à partir de 8444 ; un lien qui existe déjà est
  redonné tel quel ;
- ne publie que ce port-là : Supabase local est relayé par le serveur de dev (ci-dessous) ;
- joint Supabase à travers le relais et prévient s'il ne répond pas (`pnpm db:start`), ou si le
  serveur tourne sur un code d'avant le relais (branche en retard sur `main`) ;
- vérifie après coup que chaque lien est « tailnet only » (un lien ouvert par Funnel est retiré) ;
- s'arrête sans rien publier si l'état de Serve n'a plus la forme connue, ou si le port choisi
  vient d'être pris par une autre session ;
- avertit si le serveur a été lancé avant le dernier pull, merge, rebase ou reset de la branche
  (« serveur périmé », cf. plus bas) ;
- tient le registre des liens par chantier dans `.git/liens-tailnet.json` du dépôt principal
  (commun aux worktrees, jamais commité) : c'est lui qui permet à `--stop` et à `--liste` de
  reconnaître un lien dont le serveur est arrêté. Un lien fait à la main apparaît avec le chantier
  du serveur qui écoute derrière, ou « ? ».

### Se connecter sans rien taper

Sur le serveur de dev, la page de connexion (`/auth/login`) porte sous son formulaire trois boutons,
« Prof », « Élève », « Admin » : un appui connecte au compte fictif et mène au tableau de bord.
« Élève » prend `eleve01@local.test` (base remplie par `pnpm db:neuf`), à défaut
`student@local.test`. Pour changer de compte : se déconnecter, la page de connexion revient.

- Les boutons envoient le compte à l'action de connexion de la page, la même que le formulaire :
  aucune route nouvelle. Tous les comptes refusés (Supabase arrêté, base vide) : message sous les
  boutons, avec `pnpm db:start` et `pnpm db:neuf`.
- Cachés quand le serveur ne vise pas la base locale ; **absents du build** (chargés sous
  `import.meta.env.DEV`, garde de CI « Comptes fictifs absents du build »).
- Les comptes sont tenus à un seul endroit, `src/lib/dev/local-accounts.ts`, lu aussi par
  `pnpm voir --compte` et `pnpm lien`. Code : `src/lib/components/dev/DevAccountButtons.svelte` ;
  tests `src/lib/dev/__tests__/local-accounts.test.ts` et `e2e/verifs/connexion-dev.spec.ts`
  (`VERIFS_PORT=<port> pnpm test:verifs connexion-dev`).

Ce qu'elle refuse : le dépôt principal ; un serveur dont rien ne prouve qu'il vise la base locale
(`.env.local` absent, adresse de Supabase distante : même garde que `pnpm voir --compte`) ; un
serveur lancé à l'ancienne, avec `PUBLIC_SUPABASE_URL=https://<mac>.ts.net:8443` (elle donne la
ligne pour le relancer sans variable). Elle ne lance ni ne relance aucun serveur, et ne fait jamais
`funnel` ni `serve reset`.

L'ancien lien de Supabase (port 8443 du tailnet, d'avant le relais) n'est plus publié. Tant qu'il
existe, `pnpm lien` ne le reprend pas et `--stop` ne le retire pas : un serveur d'une autre session
lancé à l'ancienne s'en sert peut-être encore.

## Le relais de Supabase local

Le navigateur appelle Supabase lui-même (connexion, temps réel, images). Son adresse,
`http://127.0.0.1:54321`, ne désigne le Mac mini que sur le Mac mini. En dev sur la base locale,
le navigateur passe donc par le serveur de dev : tout ce qui arrive sous **`/__dev/supabase`**
(API, auth, stockage, WebSocket du temps réel) est relayé vers Supabase local. Un seul port à
joindre, la même page marche sur le Mac mini, par le tunnel SSH et par le lien du tailnet, et
`pnpm voir --compte` marche sur le serveur qui sert aussi l'iPhone.

- **Dev et base locale seulement.** Le relais est un réglage du serveur de dev de Vite
  (`scripts/relais/plugin.ts`) : rien dans le build, dans `vite preview` ni en prod. Il n'existe
  que si `PUBLIC_SUPABASE_URL` est une adresse de bouclage en HTTP : un worktree sans `.env.local`
  (adresse de la prod) n'a pas de relais, et rien n'y change. Dans le même cas seulement, le
  serveur de dev accepte les noms du tailnet (`*.ts.net`).
- **Le serveur garde l'adresse directe** (`http://127.0.0.1:54321`). Seul le client du navigateur
  (`src/routes/+layout.ts`) prend celle du relais, sur l'origine de la page.
- **Le cookie de session garde son nom.** `supabase-js` déduit le nom du cookie de l'adresse de
  Supabase (`sb-127-auth-token` pour la base locale). Le navigateur, qui n'a plus la même adresse
  que le serveur, reçoit ce nom imposé (`browserSessionCookie`) : sans lui, la connexion « ne fait
  rien », et une session ouverte avant le relais serait perdue.
- **Adresses de fichiers** (`#lib/utils/supabase-address.ts`) : une adresse fabriquée côté
  serveur ou dans un composant avec `PUBLIC_SUPABASE_URL` (image de question, lien signé d'une
  pièce jointe, PDF) passe par `toBrowserAddress` au moment d'être rendue au navigateur, **après**
  les contrôles d'origine (`isProjectStorageImage`), qui portent sur l'adresse d'origine. Une
  adresse que le navigateur fabrique après un envoi et qui s'enregistre passe par
  `toStoredAddress` : en base, toujours l'adresse directe, jamais celle d'un appareil. Les deux
  rendent l'adresse telle quelle en prod.
- **Supabase local arrêté** : le relais répond 502, « Supabase local ne répond pas : pnpm db:start ».
- **`--host 0.0.0.0`** : un appareil du réseau local qui joint le serveur de dev joint aussi la
  base locale à travers lui. Rien de nouveau : le port 54321 écoute déjà sur toutes les interfaces
  du Mac mini, et la base locale ne contient que des données fictives (David, 2026-11-22).
- Une adresse du stockage **lue en base** et mise telle quelle dans un `<img src>` (carte VIP,
  galerie d'images) passe aussi par `toBrowserAddress` au rendu. Un endroit oublié donne une image
  cassée à distance seulement, jamais en prod : l'y ajouter.

Tests : `scripts/__tests__/relais.test.ts`.

Code : `scripts/lien/logique.ts` (décisions, testées par `scripts/__tests__/lien.test.ts`) ·
`scripts/lien/index.ts` (commandes `tailscale`, vérifiées en vrai) · `scripts/voir/serveurs.ts`
(serveurs de dev du Mac, partagé avec `pnpm voir`).

## Les deux pièges

1. **Le cookie de session exige HTTPS ou `localhost`.** Hors `localhost`, SvelteKit pose les
   cookies en `Secure`. Sur `http://100.79.226.105:<port>`, le navigateur jette le cookie : la
   connexion « ne fait rien » (côté serveur : « login successful » puis « Profile missing »).
   `crypto.randomUUID` n'existe pas non plus en HTTP sur une adresse IP (commit c05eadaa1, tableau de
   variations, 2026-10-12). ⚠️ **L'Atelier plante alors au premier objet créé** (rien ne se trace, l'expression
   disparaît de sa carte, 2026-11-14) : même page publique, l'Atelier se teste en HTTPS (Tailscale
   Serve) ou par le tunnel SSH, jamais par `http://100.79.226.105`.
2. **Le navigateur appelle Supabase lui-même.** L'adresse `PUBLIC_SUPABASE_URL` de `.env.local`
   (`http://127.0.0.1:54321`, la base LOCALE) désigne, sur un autre appareil, cet appareil. Réglé
   par le relais (ci-dessus) : le navigateur passe par le serveur de dev.

**Claude dans Chrome, David à distance** : l'extension pilote le Chrome de l'appareil où David
est assis (le MacBook), pas celui du Mac mini. Une adresse `localhost`, `127.0.0.1` ou `[::1]`
y désigne le MacBook, où rien n'écoute : la page ne s'ouvre pas (constat de David, 2026-11-22 ;
non reproduit). Deux voies : `pnpm voir <page>` ([voir-une-page.md](voir-une-page.md)), qui se
passe de Chrome ; ou donner à Chrome le lien de `pnpm lien`, jamais une adresse locale.

⛔ Jamais `.env` (base de PROD) pour ces essais : données d'élèves mineurs. Toujours `.env.local`.

## Quelle méthode

| Appareil | Page                    | Méthode                                          | État                         |
| -------- | ----------------------- | ------------------------------------------------ | ---------------------------- |
| MacBook  | avec ou sans connexion  | tunnel SSH (ci-dessous)                          | ✅ utilisé souvent           |
| iPhone   | sans connexion (public) | `--host 0.0.0.0`, `http://100.79.226.105:<port>` | ✅ utilisé (pages publiques) |
| iPhone   | avec connexion          | Tailscale Serve (HTTPS) : `pnpm lien`            | ✅ réussi le 2026-10-27      |

### MacBook : tunnel SSH

Sur le Mac mini, un serveur ordinaire (sans `--host`, sans rien changer à l'environnement) :
celui d'un worktree, sur 5176 ou au-delà (jamais le dépôt principal).

Sur le **MacBook** (commande que David tape lui-même) :

```bash
ssh -L <port>:localhost:<port> david@100.79.226.105
```

Un seul port suffit depuis le relais ; la fonction ci-dessous transporte encore 54321, sans
effet et sans gêne.

puis ouvrir `http://localhost:<port>`. Raccourci sur le MacBook (fonction dans `~/.zshrc`) :
`tunnel <port>` (5175 si on n'en donne pas ; fonction de David, non vérifiée le 2026-12-08) :

```zsh
# Tunnel vers le serveur de dev du Mac mini (Chiphre) : tunnel [port], 5175 par défaut
tunnel() {
	local port=${1:-5175}
	echo "→ http://localhost:${port}"
	ssh -L "${port}:localhost:${port}" -L 54321:localhost:54321 david@100.79.226.105
}
```

⚠️ `${port}` avec accolades : en zsh, `"$port:localhost"` lit `:l` comme un modificateur
(minuscules) et donne `5175ocalhost` (« Bad local forwarding specification »).

« bind [127.0.0.1]:54321: Address already in use » = un ancien tunnel tourne encore sur le
MacBook. Sans gravité : il mène au même Supabase, le nouveau port de l'appli marche. Pour
nettoyer : `untunnel` (ci-dessous), `exit` dans l'ancien terminal, ou
`lsof -nP -iTCP:54321 -sTCP:LISTEN` puis `kill <pid>`.

Fermer tous les tunnels vers le Mac mini (à côté de `tunnel`, dans `~/.zshrc`) :

```zsh
# Ferme tous les tunnels ouverts vers le Mac mini (lancés par `tunnel`)
untunnel() {
	local pids
	pids=$(pgrep -f 'ssh -L.*david@100\.79\.226\.105')
	if [[ -z $pids ]]; then
		echo "Aucun tunnel ouvert."
		return
	fi
	echo "Fermeture : $(echo $pids | tr '\n' ' ')"
	kill ${=pids}
}
```

Le navigateur se croit sur `localhost` : cookie accepté,
Supabase joint par le relais du serveur de dev. « channel N: open failed: connect failed » = aucun serveur
sur ce port au Mac mini : relancer le serveur, ou donner le bon port.

### iPhone, page publique : `--host`

```bash
pnpm dev --port <n> --strictPort --host 0.0.0.0
```

Lien : `http://100.79.226.105:<n>/<page>`. Suffit pour une page sans compte (`/demo/…`). Toute
page derrière une connexion échoue (piège 1).

### iPhone, page avec connexion : Tailscale Serve

> `pnpm lien` fait tout ce qui suit. Les commandes à la main restent pour comprendre, ou en
> secours.

Serve publie un port du Mac mini en **HTTPS, sur le tailnet seulement** (jamais `funnel`, qui
ouvre à Internet). Il faut l'activer une fois dans la console Tailscale (lien donné par
`tailscale serve` la première fois, à ouvrir par David).

```bash
# 1. L'appli, sans variable (le relais et le nom du tailnet sont d'office)
pnpm dev --port <n> --strictPort

# 2. Son port en HTTPS sur le tailnet (un port libre : cf. plus bas)
tailscale serve --bg --https=<port libre> http://localhost:<n>

# Arrêter après l'essai : ce lien-là seulement, jamais `tailscale serve reset`
tailscale serve --https=<port libre> off
```

Lien : `https://serveur.tail99357e.ts.net/<page>`. Comptes locaux :
`supabase/seed/dev_accounts.sql` (`teacher@local.test` / `local-teacher`…).

✅ Vérifiée de bout en bout le 2026-10-27 (connexion prof, droite à placer au doigt). Rien à
corriger dans les commandes ; deux points de mise en route :

- **Activation, une fois pour toutes (faite le 2026-10-27).** La page d'activation propose deux
  cases : « HTTPS certificates » (obligatoire) et « Tailscale Funnel » (**à décocher**).
- **Le nom de la machine est public.** Un certificat HTTPS inscrit le nom dans les registres
  publics de Certificate Transparency (crt.sh), sans retour possible. Le nom ne donne aucun accès
  (il ne répond que sur le tailnet), mais il ne doit rien dire : le Mac mini a été renommé
  `serveur` dans la console Tailscale avant l'activation (son nom d'avant contenait un prénom).
- `tailscale serve`, lancé sans terminal (agent, tâche de fond), reste muet tant que Serve n'est
  pas activé : le lancer par `script -q /dev/null tailscale serve …` pour voir le lien
  d'activation.
- Vérifier avant de donner le lien : `tailscale serve status` affiche **(tailnet only)** sur le
  port.
- **Le port 443 est peut-être celui d'une autre session** (`tailscale serve status` le montre).
  Ne pas le reprendre : publier son serveur sur `--https=10000` (lien
  `https://serveur.tail99357e.ts.net:10000/`), et ne jamais faire `tailscale serve reset`, qui
  couperait le lien de l'autre. Arrêter le sien seul : `tailscale serve --https=10000 off`.
- **Avant de pointer Serve sur un port, vérifier qu'il sert SON serveur** :
  `lsof -nP -iTCP:<port> -sTCP:LISTEN`, puis le dossier du processus
  (`lsof -p <pid> | awk '$4=="cwd"'`). Les worktrees occupent 5176 et au-delà, sans ordre fixe.
- **« Failed to fetch dynamically imported module » qui résiste au rechargement forcé**, alors que
  les modules répondent en 200 : le serveur de dev tourne depuis avant un `git pull` ou un merge
  (2026-11-19). Relancer un serveur neuf et y pointer Serve.

## Limiteur de connexion

Sous `pnpm dev`, une connexion venue de `127.0.0.1` ne compte pas (`skipsLoginRateLimit`,
`docs/systeme/auth.md`). Le tunnel SSH et Serve arrivent en `127.0.0.1` : ils contournent le
limiteur. C'est acceptable parce qu'ils restent privés : **jamais de tunnel public** (ngrok,
`tailscale funnel`…). Depuis une autre IP (`--host`), le limiteur s'applique : 100 essais par IP
en 15 min.

_Vérifié le 2026-12-08 contre `scripts/lien`, `scripts/relais`, `src/lib/dev` et `src/lib/utils/supabase-address.ts` ; les adresses et réglages du tailnet et de Tailscale sont hors dépôt (non vérifiés)._
