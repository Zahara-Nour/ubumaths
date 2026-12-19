---
couvre:
  - 'scripts/retours/**'
  - 'src/lib/dev/**'
  - 'src/lib/components/dev/**'
verifie: 2026-12-08
---

# Bouton « Signaler » : envoyer un retour depuis la page (serveur de dev)

> Quand David teste sur l'iPhone ou le MacBook et dit « regarde mon retour » : **`pnpm retours`**
> dans le worktree du serveur qu'il regardait. Le retour dit la page, l'écran, le compte et les
> erreurs de console ; pour l'image, refaire la page avec la commande `pnpm voir` qu'il propose.

## En clair

### Ce que ça fait

Quand David essaie une page en cours de travail (sur l'iPhone par le lien du tailnet, ou sur le
MacBook), il peut dire à Claude ce qui ne va pas **depuis la page elle-même**, sans copier
d'adresse ni faire de capture d'écran. Un petit bouton « Signaler », en bas à gauche, ouvre une
case en haut de l'écran : « Que se passe-t-il sur cette page ? ». On écrit une phrase, ou rien, et
on appuie sur « Envoyer ».

Le retour arrive sur le Mac mini, dans le dossier de la session qui a lancé ce serveur. Il emporte
ce que David n'a pas à décrire :

- l'adresse de la page ;
- la taille de l'écran et le navigateur ;
- le compte connecté (toujours un compte fictif : la base est locale), ou « visiteur » ;
- les erreurs que la page a rencontrées en coulisse depuis son chargement (les 50 dernières), avec
  leur heure. Elles partent même si la note est vide.

Il n'y a **pas d'image** de l'écran : Safari ne sait pas se photographier. À la place, Claude refait
la même page, au même format et avec le même compte, par `pnpm voir` : le retour propose la
commande toute prête.

Ce bouton n'existe **que sur les serveurs de travail**. Élèves et profs ne le voient jamais : il
n'est même pas dans le site en prod. À ne pas confondre avec le bouton « Signaler un problème » des
tableaux de bord, qui existe en prod et envoie un signalement à l'admin
([surveillance-des-erreurs.md](../systeme/surveillance-des-erreurs.md)).

### Comment s'en servir

**David** :

1. Sur la page qui pose problème, appuyer sur « Signaler ». La case annonce ce qui partira (« le
   compte connecté et 2 erreurs de console »).
2. Écrire ce qu'il voit, ou rien, puis « Envoyer ». L'annonce « Retour envoyé » confirme.
3. Dire « regarde mon retour » à la session qui lui a donné le lien.

**Claude** : `pnpm retours` dans le dossier du serveur que David regardait. Il lit le dernier retour
(l'avant-dernier : `pnpm retours 2` ; les dix derniers d'un coup : `pnpm retours --liste`), puis
refait la page avec la commande `pnpm voir` proposée.

### Les décisions et pourquoi

Mis en place le 2026-11-22, avec `pnpm voir` et `pnpm lien`, pour que David puisse tester à
distance :

- **Absent du site en prod**, par construction : le bouton n'est chargé que sur le serveur de
  travail, et une vérification automatique, à chaque modification du code, contrôle qu'il n'en
  reste aucune trace dans le site construit.
- **Retours refusés si le serveur vise la vraie base** (le bouton disparaît alors) : un retour porte
  l'adresse du compte connecté, qui ne doit jamais être celle d'un vrai élève.
- **Seuls le lien du tailnet, le tunnel du MacBook et le Mac mini lui-même peuvent déposer un
  retour** ; ni un autre appareil du réseau de la maison, ni un autre site ouvert dans le même
  navigateur : Claude lit la note comme un message de David, personne d'autre ne doit pouvoir en
  écrire une.
- **La case s'ouvre en haut** : en bas, le clavier de l'iPhone la cacherait.
- **Les 200 derniers retours sont gardés**, les plus anciens effacés.

### Ce qu'on pourrait améliorer

- **Pas d'image** : Claude refait la page, mais pas l'état exact de l'écran (une fenêtre ouverte,
  un défilement, une réponse tapée) ; à décrire dans la note.
- Les erreurs comptent **depuis le chargement de la page**, pas depuis l'écran en cours : après
  quelques clics, celles d'un écran précédent se mêlent aux autres (l'heure aide à trier).
- Le retour arrive **dans le dossier du serveur regardé** : sans dire quelle session a donné le
  lien, il faut le chercher.
- Le bouton peut **gêner les tests automatiques** qui cliquent près de lui sur un petit écran (vu
  au tri de la tâche de nuit, décembre 2026).

## Utilisation

```bash
pnpm retours            # le dernier retour de CE worktree
pnpm retours 2          # l'avant-dernier
pnpm retours --liste    # les dix derniers, une ligne chacun
```

> `src/lib/dev/` porte aussi le relais de Supabase local (`supabase-relay.ts`), sans lien avec le
> bouton : [tester-sur-un-autre-appareil.md](tester-sur-un-autre-appareil.md#le-relais-de-supabase-local).

## Ce que voit David

Sur le **serveur de dev seulement**, un petit bouton « Signaler » en bas à gauche de toutes les
pages. Un appui ouvre une case de texte **en haut de l'écran** (en bas, le clavier de l'iPhone la
cacherait). « Envoyer » écrit le retour sur le Mac mini ; la note est facultative.

## Ce qui est écrit

Un fichier par retour dans `.captures/retours/` du worktree (ignoré par git), nommé par sa date de
réception. Il contient :

- la note (2 000 caractères au plus) ;
- l'adresse de la page, la taille de l'écran et sa densité, le navigateur ;
- le compte connecté (adresse et rôle : des comptes fictifs, la base est locale), ou « visiteur » ;
- les **50 dernières** erreurs vues depuis le chargement de la page : `console.error`, exceptions
  non rattrapées, promesses rejetées, avec leur heure. Au-delà de 50, le nombre d'erreurs écartées.

**Pas d'image de l'écran** : Safari ne sait pas se photographier. `pnpm retours` affiche la
commande [`pnpm voir`](voir-une-page.md) qui refait la même page, au même format (`--ordi` à partir
de 1 024 px de large) et avec le même rôle de compte.

Les 200 retours les plus récents sont gardés, les plus anciens effacés.

## Limites

- Un objet passé à `console.error` est résumé (3 niveaux, 20 entrées par niveau), jamais écrit
  en entier ; un message est coupé à 2 000 caractères.
- Les erreurs sont gardées **depuis le chargement de la page**, pas depuis l'arrivée sur l'écran
  en cours : une navigation interne ne vide pas la liste (l'heure de chaque erreur permet de trier).
  Une erreur survenue avant le démarrage de l'appli dans le navigateur n'est pas vue.
- Le retour arrive dans le worktree **du serveur regardé** : `pnpm retours` se lance là.
- Sur le MacBook par le tunnel SSH comme sur l'iPhone par le lien du tailnet
  ([tester-sur-un-autre-appareil.md](tester-sur-un-autre-appareil.md)), le bouton marche pareil.

## Ce qui n'existe pas en prod

- **La route** `POST /__dev/retours` n'est pas une route SvelteKit : c'est un middleware du
  serveur de dev de Vite (`scripts/retours/plugin.ts`, `apply: 'serve'`). Elle n'est ni dans le
  build ni sur Vercel.
- **Le bouton** et la collecte des erreurs ne sont chargés que sous `import.meta.env.DEV`
  (`src/routes/+layout.svelte`, `src/hooks.client.ts`), remplacé par `false` au build.
- **Garde** : étape « Bouton signaler absent du build » de la CI (`quality.yml`), qui cherche
  l'adresse de la route, l'identifiant du bouton et le nom du tampon d'erreurs dans tout le build,
  sauf dans les `.md` de `docs/` embarqués pour la page admin des docs (fichiers dont la première
  ligne est `// docs/….md?raw` : du texte qui parle de l'outil, pas le code ; décision de David
  du 2026-12-08). La garde des comptes fictifs (ci-dessous) les ignore de la même façon.

Le même dossier (`src/lib/dev/`, `src/lib/components/dev/`) porte un autre outil du serveur de dev,
sans lien avec le bouton : la connexion en un geste aux comptes fictifs
([tester-sur-un-autre-appareil.md](tester-sur-un-autre-appareil.md#se-connecter-sans-rien-taper)),
avec sa propre garde de CI, « Comptes fictifs absents du build ».

## Refus de la route

- **Connexion venue d'une autre machine** : seules les connexions par l'adresse de bouclage passent
  (navigateur du Mac mini, tunnel SSH, `tailscale serve`). Un serveur lancé avec `--host 0.0.0.0`
  écoute aussi sur le réseau local : un appareil de ce réseau ne peut pas déposer de retour, dont
  la note serait lue ensuite comme un message de David. Conséquence : le bouton ne marche pas par
  l'adresse IP du Mac mini, seulement par le lien du tailnet ou le tunnel.
- **Base qui n'est pas locale** (`PUBLIC_SUPABASE_URL` ni `localhost` / `127.0.0.1`, ni le Mac
  mini par le tailnet) ou variable `VERCEL` posée : 403, rien n'est écrit. Le bouton est alors
  caché. Raison : le retour porte l'adresse du compte connecté, qui ne doit être que fictive.
- **Requête venue d'un autre site** : l'en-tête `Origin` doit être celui du serveur lui-même, et le
  corps du JSON. Un autre site ouvert dans le même navigateur ne peut pas écrire sur le Mac mini.
- **Serveur joint sous un autre nom** que `localhost` / `127.0.0.1` ou le Mac mini par le tailnet
  (`*.ts.net`) : 403.
- **Corps de plus de 1 Mo**, JSON illisible, champ inconnu ou hors bornes (Zod, objets stricts).
- Le nom du fichier ne reprend rien de l'entrée ; le compte rendu de `pnpm retours` retire les
  caractères de contrôle du terminal, les caractères invisibles et ceux d'inversion du sens d'écriture.

Revérifiée en entier le 2026-12-08 (`verifie:`).
