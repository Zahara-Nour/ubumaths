---
rubrique: claude
couvre:
  - scripts/releve-web-vitals.ts
  - src/lib/server/web-vitals/releve.ts
  - 'scripts/mesurer-page/**'
verifie: 2026-12-08
---

# La vitesse des pages : la mesurer, l'améliorer

> Écrit le 2026-10-11, après le premier diagnostic : FCP p75 de l'accueil à 3,4 s pour un TTFB de
> 0,5 s, que personne n'avait vu (corrigé par #1073).

> **Depuis novembre 2026, le détail par indicateur est payant chez Vercel** (constaté le
> 2026-11-21, offre Hobby : `vercel metrics vercel.speed_insights.*` répond « A subscription to
> Speed Insights Plus is required »). Le relevé du 2026-11-01 (#2094) est le dernier tiré de
> Vercel. Reste gratuit, à l'écran seulement : le « Real Experience Score » des 7 derniers jours,
> par page (`https://vercel.com/zaharanours-projects/chiphre/speed-insights` ; le projet Vercel
> s'appelle `chiphre`). **La source est désormais notre table `web_vital_samples`** (décision du
> 2026-11-21).

## En clair

### Ce que ça fait

Les « Core Web Vitals » sont les mesures de Google sur la vitesse ressentie d'une page : combien
de temps avant de voir quelque chose, avant que le gros du contenu soit là, combien de temps une
page met à réagir à un clic, et si la page saute pendant qu'elle se charge. Google s'en sert pour
classer les sites ; les élèves, eux, le sentent sur un vieux téléphone ou la Wi-Fi du collège.

Ces mesures de Google ne voient que **la première page d'une visite**, celle qu'on ouvre par un
lien, un favori ou un rechargement. Un élève qui passe ensuite de son tableau de bord à « Mon
travail » n'est pas chronométré par elles. Chiphre ajoute donc sa propre mesure, `NAV` : le
temps d'un changement de page dans le site, du clic à la page affichée. Exemple : l'élève clique
« Mon travail », la page apparaît 1,2 s plus tard : `NAV` = 1,2 s, orange (bon jusqu'à 1 s,
mauvais au-delà de 3 s).

Chiphre mesure ces chiffres **chez les vrais visiteurs** : à chaque visite, le navigateur envoie
ses mesures au serveur, avec le nom de la page et le type d'appareil, sans rien qui désigne le
visiteur. Elles sont gardées 90 jours. Le 1er de chaque mois, une tâche automatique fait le bilan
des 28 derniers jours et le publie dans une issue GitHub, page par page, en vert, orange ou rouge.

Exemple : le 2026-10-11, le premier diagnostic a montré que un quart des visiteurs attendaient 3,4 s
ou plus avant de voir le premier contenu de l'accueil, alors que le serveur répondait en 0,5 s. Le temps se
perdait dans le navigateur, à télécharger des fichiers inutiles d'abord. Corrigé par #1073.

### Comment s'en servir

**Claude** : lire l'issue du mois ; une page n'est « à regarder » que si un indicateur est rouge
sur au moins 10 mesures. Pour la diagnostiquer, séparer d'abord serveur (réponse lente) et
navigateur (réponse rapide, affichage lent), puis mesurer avant et après le correctif dans des
conditions de réseau lent.

**David** : rien à faire chaque mois. Il intervient seulement si le jeton du relevé doit changer :
il vit chez Vercel et chez GitHub, et changer un réglage de la prod est un geste que Claude ne
fait jamais.

### Les décisions et pourquoi

- **Nos propres mesures plutôt que celles de Vercel** (2026-11-21) : le détail par indicateur y
  est devenu payant. La table de Chiphre donne la même chose, gratuitement.
- **Des mesures réelles, pas celles du Mac** : un test sur le Mac mini mesure une machine rapide
  sur un bon réseau, pas un élève dans le bus.
- **Ni visiteur, ni navigateur, ni pages d'admin dans les mesures** : il s'agit d'enfants ; on
  garde le strict nécessaire pour savoir quelle page est lente.
- **Le bilan mensuel ne touche pas la base** : GitHub appelle une route du site qui ne rend que
  des chiffres calculés, par jours entiers, avec un jeton qui n'ouvre qu'elle. GitHub ne détient
  aucune clé de la base.
- **Pas de conclusion sur moins de 10 mesures** : sur une page peu visitée, une seule visite lente
  suffirait à la faire passer au rouge.
- **Une seule mesure `NAV` par visite, tirée au hasard** (2026-12-20) : plusieurs mesures d'une
  même visite, envoyées ensemble, laisseraient lire le chemin d'un élève dans le site (tableau
  de bord, puis Mon travail, puis le Grand Prix), à l'heure près. Une par visite suffit : avec
  quelques milliers de visites par mois, les pages fréquentées ont assez de mesures.
- **`NAV` s'arrête quand la page est montée avec ses données du serveur** (2026-12-20) : ce
  qu'une page charge ensuite elle-même (derrière un squelette) n'est pas compté. Mesurer jusqu'au
  contenu final demanderait de toucher chaque page.
- **`NAV` est un peu optimiste** : un changement de page pendant lequel l'élève passe sur un autre
  onglet n'est pas compté (la visite est déjà envoyée), et c'est souvent un changement lent. Une
  redirection compte, sauf celle qui ramène à la page de départ.
- **Seuils de `NAV` à nous, 1 s et 3 s** (2026-12-20) : Google n'en donne pas. Au-delà d'une
  seconde, l'élève sent qu'il attend ; au-delà de trois, il reclique ou décroche.

### Ce qu'on pourrait améliorer

- **Les démarrages à froid du serveur** restent sans remède sur l'offre gratuite de Vercel : la
  première visite après un temps calme est plus lente.
- **La mise en page de base charge d'emblée** la barre latérale, les panneaux et les squelettes de
  chargement, même quand la page n'en montre pas.

## Les vraies mesures : notre table

Le navigateur de chaque visiteur envoie ses mesures (LCP, FCP, TTFB, INP, CLS, et `NAV`, à nous) à
`/api/web-vitals`, sous l'identifiant de route de la page, sans rien qui désigne le visiteur ;
le serveur les écrit dans `web_vital_samples`, gardées 90 jours (fonctionnement :
[surveillance-des-erreurs.md](../systeme/surveillance-des-erreurs.md)). C'est la source qui fait
foi : un Lighthouse sur le Mac mini mesure une machine rapide sur un bon réseau, pas un élève
sur la Wi-Fi du collège.

À savoir pour lire ces mesures :

- `route` est l'identifiant SvelteKit : l'accueil est `/(public)`, pas `/` ;
- **LCP, FCP et TTFB ne portent que sur la page d'arrivée** de la visite : une page qu'on
  ouvre surtout depuis l'intérieur du site (Grand Prix, Mon travail) y a peu de mesures, et
  celles-ci décrivent le démarrage du site sur cette page, pas son affichage habituel ;
  `NAV` couvre les changements de page, une mesure par visite ;
- une ligne par visite et par indicateur, envoyée au premier passage de l'onglet en
  arrière-plan ; pas de CLS sous Safari ; le CLS est rattaché à la page affichée à l'envoi ;
- TTFB et CLS suivent la définition de Google ; le journal des erreurs ne reçoit plus TTFB,
  FCP ni LCP (L213), son CLS est le cumul de la visite ;
- les pages d'admin et `/dev` ne sont pas mesurées ; la table n'enregistre pas le navigateur ;
- un p75 sur moins de 10 mesures ne permet pas de conclure.

L'admin peut lire la table en SQL (jamais dans l'ordre d'arrivée des lignes). Le relevé à la
demande, lui, ne demande que le jeton du relevé :

```bash
WEB_VITALS_RELEVE_TOKEN=… npx tsx scripts/releve-web-vitals.ts 28   # 1 à 90 jours
```

## Le relevé mensuel

`.github/workflows/web-vitals.yml`, le 1er du mois : `scripts/releve-web-vitals.ts` relève
28 jours, classe chaque indicateur selon les seuils de Google, et `NAV` selon les nôtres
(🟢 / 🟠 / 🔴), et publie une issue
« Core Web Vitals — relevé AAAA-MM » (la précédente est refermée). Une page est **à regarder**
si un indicateur est au rouge sur au moins 10 mesures de cet indicateur.

Le script ne lit pas la base. Il appelle `GET /api/web-vitals/releve?days=28`
(`src/lib/server/web-vitals/releve.ts`), qui ne rend que des **résultats calculés** : nombre de
mesures par indicateur, pour tout le site et par page, et p75 à partir de 5 mesures (en dessous,
le centile serait presque la mesure elle-même) ; jamais les lignes, ni date, ni type d'appareil.
La période est faite de **jours entiers (UTC), sans la journée en cours** : le résultat ne
change qu'une fois par jour, et appeler la route en boucle ne dit pas quand une mesure est
arrivée. Une mesure du jour n'apparaît donc que le lendemain. Le calcul se fait sur le serveur
(pas de fonction SQL) ; au-delà de 100 000 lignes, il porte sur un échantillon pris au hasard
et le relevé le dit.

**Jeton.** La route exige `Authorization: Bearer <WEB_VITALS_RELEVE_TOKEN>`, un jeton dédié
(32 caractères au moins) qui n'ouvre qu'elle : GitHub n'a aucune clé de la base. Il vit à deux
endroits, avec la même valeur : variable d'environnement de **production** sur Vercel, et secret
du dépôt GitHub. Sans la variable sur Vercel, ou avec une valeur trop courte, la route répond
503 (le reste du site n'est pas touché). Pour le changer :
`openssl rand -hex 32`, le poser aux deux endroits, puis redéployer (une variable Vercel n'est
lue qu'au déploiement suivant). Le script appelle `https://www.chiph.re` et refuse toute
redirection, pour que le jeton ne parte pas ailleurs.

## Diagnostiquer une page au rouge

1. **Lire la répartition** : p50 / p75 / p90, par type d'appareil (mobile, tablette, ordinateur : la table ne garde pas le navigateur). Un p50 bon et un p75
   mauvais = une queue de distribution (premières visites, réseaux lents), pas un cas général.
2. **Séparer serveur et navigateur** : TTFB élevé → serveur (démarrage à froid, appels Supabase
   en série, redirections — le TTFB de web-vitals les inclut) ; TTFB bas mais FCP haut →
   navigateur (CSS bloquantes, polices, JS préchargé qui vole la bande passante).
3. **Agent `vercel:performance-optimizer`** en lecture seule pour le diagnostic, puis l'agent
   `performance-optimizer` du projet pour le correctif (SvelteKit, Safari TDZ, requêtes).
4. **Mesurer avant/après en labo** : build de production servi localement derrière un proxy
   HTTP/2 + brotli (sans lui, HTTP/1.1 et 6 connexions faussent tout), réseau lent simulé
   (1,5 Mb/s, RTT 150 ms) et moyen (4 Mb/s, RTT 80 ms, CPU ×4), cache vide, 3 passes, médiane.
   Outils : `scripts/mesurer-page/index.mjs` (médiane de FCP, LCP, JS téléchargé ; utilisable sur la
   prod, il n'envoie aucune mesure) et `relais.mjs` (HTTP/2 + brotli devant `vite preview`).
5. **Confirmer en prod** : une à deux semaines de Speed Insights après le déploiement.

## Ce qui a déjà été fait

- **#1073** : préchargement réservé au CSS, cache des fichiers de `static/`, CSS MathLive chargé
  par Vite dans les seuls composants de maths (cf.
  [architecture-generale.md](../systeme/architecture-generale.md#premier-affichage--préchargement-et-css)).
- **Socle sans moteur de maths** (2026-12-26) : le bouton « Un souci ? », présent sur toutes les pages,
  tirait la correction des réponses et mathAST (542 Ko compressés sur 764) ; socle à 224 Ko, gardé par
  `src/lib/utils/__tests__/socle-sans-moteur-de-maths.test.ts`.
- **`/automaths/test`, écran de départ avant le moteur** (2026-12-26) : rendu par le serveur, moteur et
  forme en `import()` ; LCP du Contrôle blanc en labo 5,2 s → 0,4 s (cf.
  [evaluations.md](../systeme/evaluations.md)).
- **Fluid Compute** est actif (réglage Vercel, non vérifiable dans le dépôt) ; les fonctions tournent à Paris (`cdg1`, imposé par
  `vite.config.ts`, options de `sveltekit()` — le `iad1` des réglages du projet n'est qu'un défaut remplacé).
- **Restent ouverts** : démarrages à froid de la connexion (plan Hobby, pas de préchauffage),
  layout racine qui importe d'emblée barre latérale, panneaux et skeletons.

Revérifiée en entier le 2026-12-08 (`verifie:`) : code et CI confrontés ; les réglages et offres Vercel (Hobby, Speed Insights, Fluid Compute, `iad1`) ne se lisent pas dans le dépôt, non vérifiés.
