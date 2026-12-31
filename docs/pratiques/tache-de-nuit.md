---
rubrique: claude
couvre:
  - 'scripts/nuit/**'
verifie: 2026-12-08
---

# La tâche de nuit

> **Une seule** tâche de nuit sur le Mac mini (décision de David du 2026-11-24). Elle commence par
> la **sauvegarde de la base** ([sauvegarde-de-nuit.md](sauvegarde-de-nuit.md), 2026-12-31), puis rejoue ce
> que personne ne rejoue le jour : les preuves des écarts, les vérifications à l'écran sur les six
> navigateurs, les gardes de doc, les failles des dépendances. C'est un **script** lancé par launchd,
> pas une session Claude (David, 2026-11-25) : il ne merge rien, n'ouvre aucune PR, n'analyse pas un
> rouge, il le signale. **Deux exceptions** : la PR des failles du lundi (décision de David du
> 2026-12-05, chantier `failles-auto`), qu'il ouvre et dont il active l'auto-merge si rien ne monte
> d'une version majeure ; le **tri du matin** (David, 2026-12-06) : une session Claude qu'il ouvre
> en fin de nuit pour trier les rouges nouveaux, qui ne merge jamais (§ « Tri du matin »).

```bash
pnpm nuit                    # le bilan de la dernière nuit
pnpm nuit --lancer           # joue la nuit (ce que launchd lance à 2 h) ; refusé si celle du jour est jouée
pnpm nuit --lancer --essai   # joue tout, sans barrer, commiter, garder comme veille ni notifier
```

Un second `--lancer` le même jour s'arrête (code 1, « déjà jouée ») : le bilan de 2 h sert de
veille à la nuit suivante, il ne s'écrase pas. Pour rejouer : `--essai`.

**Pas de rejeu contre la prod** (R13, abandonnée par David le 2026-11-27) : rejouer `test:verifs`
sur chiph.re après chaque `deploy:prod` ferait des rouges sans bug, car les tests dépendent du contenu
publié. Une page qui plante en prod est déjà vue par le contrôle des pages publiques de
`deploy:prod` (`scripts/check-production-health.ts`), et la nuit joue le code de `main`. Pour un
défaut propre au site construit (comme Lightning CSS et `light-dark()`), il faudrait jouer les tests
de la nuit sur un `build` + `preview` local, pas sur chiph.re.

Installation : `pnpm surveillance:installer` (avec la surveillance du Mac mini et le relevé des
durées ; `--desinstaller` retire les trois). Journal de launchd : `~/.local/state/nuit/launchd.log`.
Le plist passe le chemin du dépôt en argument de `bash -c 'cd "$1" && …'`, échappé pour le XML :
un chemin à `&` ou à guillemet ne casse rien.

## En clair

### Ce que ça fait

Chaque nuit à 2 h, le Mac mini fait d'abord la **sauvegarde de la base** du site (une copie chiffrée,
gardée 30 jours ; c'est la seule étape qui lit le site en ligne, et elle ne fait que lire), puis
rejoue seul ce que personne n'a le temps de rejouer le jour :

1. les **preuves des écarts** : chaque défaut connu a un petit test qui montre s'il est toujours
   là ; un défaut réparé est rayé du registre, et c'est le seul changement que la nuit enregistre
   dans le dépôt ;
2. les **vérifications à l'écran** : quelques centaines de pages ouvertes dans six navigateurs
   (ordinateur, Android, iPhone, Safari, Firefox, un vieux Firefox), sur une copie du site qui
   tourne sur la machine avec la base de données locale. Un test rouge est rejoué une seconde
   fois : vert au second essai, il est dit « instable » et ne compte pas comme rouge ;
3. les **gardes de la doc** : liens cassés, renvois vers du code qui n'existe plus ;
4. les **failles des dépendances** (les bibliothèques que le site utilise) ; le lundi, la nuit
   prépare elle-même la mise à jour qui les corrige, et la fait fusionner seule si elle ne change
   aucune bibliothèque de version majeure ; chaque nuit, elle relance aussi les mises à jour
   ordinaires restées bloquées, et nomme celles qui attendent depuis plus de 7 jours ;
5. la liste des **docs à revérifier**, celles dont le code a changé depuis leur dernière relecture.

Pour ces cinq étapes, elle travaille sur une copie du dépôt à elle, prise sur la dernière version de
`main` : jamais sur le site en ligne, jamais dans la copie de David ou d'une session.

Le matin, un **bilan** résume la nuit : les rouges nouveaux, les défauts réparés, les failles, les
docs à revoir. Si un test est devenu rouge, la nuit ouvre en plus une session de Claude, le **tri
du matin**, qui rejoue chaque rouge, dit s'il vient du test ou d'un vrai défaut, et prépare les
corrections.

Exemple : les nuits du 29 et du 30 novembre 2026 sont mortes en route, sans bilan. Les tests sur
Safari et iPhone faisaient garder à macOS des milliers d'images tant que l'écran (une télé en
veille) dormait, jusqu'à fermer la session de la machine. Depuis le 5 décembre, ces tests ne
gardent plus d'images, passent en dernier et s'arrêtent seuls si la machine commence à saturer ; le
reste de la nuit est sauvé, et une nuit morte est signalée dès le départ de la suivante.

### Comment s'en servir

**David** :

- reçoit une notification sur son téléphone **seulement** quand quelque chose de nouveau est
  rouge, ou quand une partie de la nuit n'a pas pu tourner (rappel tous les 7 jours tant que ça
  dure) ; le message dit combien, jamais quoi ;
- lit le bilan par `pnpm nuit`, ou laisse le tri du matin le faire ;
- fait fusionner la PR du tri du matin depuis une de ses sessions (le tri lui-même ne fusionne
  jamais), et relit la mise à jour des failles quand elle change une version majeure ;
- garde la machine allumée et sa session ouverte : sans elle, rien ne tourne la nuit.

**Claude** :

- ne touche jamais à la copie de la nuit (`ubumaths-wt-nuit`) : ni écriture, ni retrait ;
- au tri du matin, ne fusionne jamais rien, même tout vert, et prévient David à la fin ;
- pour essayer un changement de la nuit, la joue « à blanc » (rien rayé, rien enregistré, aucune
  notification), sur une seule page s'il veut.

### Les décisions et pourquoi

- **Une seule tâche de nuit** (David, 2026-11-24) : tout ce qui se rejoue la nuit passe par elle,
  et donne un seul bilan.
- **Un script, pas une session de Claude** (David, 2026-11-25) : il signale un rouge, il ne
  l'analyse pas et ne fusionne rien. Seules exceptions : la mise à jour des failles du lundi
  (2026-12-05) et le tri du matin (2026-12-06), qui lui ne fusionne jamais.
- **Pas de rejeu sur le site en ligne** (abandonné par David le 2026-11-27) : les tests dépendent
  du contenu publié, ils y seraient rouges sans bug ; une page qui plante en ligne est déjà vue
  par la mise en prod.
- **Prévenir peu** : un rouge déjà rouge la veille ou un test instable ne réveillent pas le
  téléphone. Une notification qu'on reçoit chaque jour finit par ne plus être lue.
- **Le tri du matin quel que soit le nombre de rouges** (2026-12-10) : un plafond de 15 laissait
  les grosses nuits sans tri, alors que ce sont celles qui en ont le plus besoin.
- **La nuit ne fait jamais le ménage à l'aveugle** : une copie sale, un fichier de verrou oublié,
  elle s'arrête et le dit plutôt que d'effacer ce qui pourrait être le travail de quelqu'un.

### Ce qu'on pourrait améliorer

- **Tester le site construit pour de vrai** : la nuit joue la version de développement ; un
  défaut qui n'apparaît qu'une fois le site construit (il y en a eu un avec les couleurs du
  thème sombre) lui échappe.
- **Deux nuits mortes de suite** : seule la seconde est dite dans un bilan ; la première ne l'est
  que par une notification.
- **Les tests datés** : un test dont le décor a passé (tournoi fini, semaine changée) est sauté,
  pas rejoué, tant que la base locale n'a pas été remplie de nouveau.
- **Ce qui se passe vraiment en production** (macOS, notifications) n'a pas été rejoué en test :
  les chiffres des incidents passés ne sont pas vérifiés.

## Ce qu'elle joue

Elle part du dépôt principal mais **travaille dans un worktree à elle**, `../ubumaths-wt-nuit`,
détaché sur `origin/main` et remis à jour chaque nuit (créé à la première nuit ; `.env` et
`.env.local` recopiés du dépôt principal). Ce worktree n'est le chantier de personne : ne rien y
écrire, ne pas le retirer.

| Étape                      | Commande                                                                                                                        | Besoin                      |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | --------------------------- |
| 0. Sauvegarde de la base   | `pnpm sauvegarde --lancer --json=…`, depuis le dépôt principal, avant la préparation du worktree                                | prod en lecture, Docker     |
| 1. Preuves des écarts      | `pnpm ecarts rejouer --barrer --json=…`                                                                                         | les fichiers seulement      |
| 2. Vérifications à l'écran | `pnpm test:verifs:tout` (quatre navigateurs, puis WebKit à part, sous garde), puis les rouges de chaque partie une seconde fois | serveur de dev, base locale |
| 3. Gardes de doc           | `docs:check-links`, `docs:check-refs --strict`, `docs:check-a-jour --couverture`                                                | les fichiers seulement      |
| 4. Failles                 | `gh api …/dependabot/alerts`, `gh pr list`, `gh pr comment` ; le lundi : `pnpm audit --fix`, `pnpm install`, `gh pr create`     | `gh` connecté, réseau       |
| 5. Docs à revérifier       | `pnpm docs:a-reverifier --json --max 10`                                                                                        | les fichiers seulement      |

- **Sauvegarde de la base** (2026-12-31) : jouée **en premier**, pour qu'une nuit qui meurt ensuite
  ait quand même la sienne, et depuis le dépôt principal (il porte le lien vers le projet Supabase).
  Délai : 150 minutes. Son bilan tient en une ou deux lignes, des nombres seulement (« Sauvegarde de
  la base : … »). Un échec, une sauvegarde suspecte ou une répétition de restauration ratée est une
  **panne** : notifiée la première nuit, rappelée tous les 7 jours. Jamais jouée en `--essai`, ni
  quand `NUIT_ETAT` est posé (tests du script), ni avec `NUIT_SAUVEGARDE=non` : seule la vraie nuit
  lit la prod. Détail : [sauvegarde-de-nuit.md](sauvegarde-de-nuit.md).
- **Preuve verte** : la ligne est barrée dans le [registre](../ecarts/registre.md), commitée et
  poussée sur `main` (`docs(ecarts): preuves vertes de la nuit…`). C'est le **seul** commit de la
  tâche. `main` a bougé pendant la nuit : une reprise, une seule. Push toujours refusé : le bilan
  dit « pas poussés sur main », les lignes seront barrées de nouveau la nuit suivante (le commit
  resté local est abandonné au `git checkout` de la nuit d'après). Commit refusé par un hook : le
  registre est remis comme il était, pour que le worktree reste propre.
- **Vérifications à l'écran** : le serveur de dev du worktree, port 5190, **lancé et arrêté par la
  tâche elle-même** (pas par Playwright, qui ne sait pas arrêter celui qu'il lance par pnpm) ; la
  **base locale**, dont des décors sont remis à zéro pendant la suite. Un test à `test.fail()`
  (écart connu) qui échoue comme prévu est **vert**. Les fichiers qui partagent des élèves se
  passent un verrou rangé pour toute la machine (`~/.local/state/verifs/verrous/`) : une session
  qui joue `test:verifs` dans un autre worktree au même moment attend son tour, et la nuit aussi.
- **Navigateurs de Playwright** : avant la suite, `playwright install` (chromium, webkit, firefox) ;
  déjà là, rien n'est téléchargé. Sans lui, une montée de Playwright laissait la nuit sans
  vérifications jusqu'à une installation à la main (nuit du 2026-12-27). Les navigateurs des autres
  versions restent (`PLAYWRIGHT_SKIP_BROWSER_GC=1`), des worktrees s'en servent : à effacer à la
  main si le disque se remplit (`~/Library/Caches/ms-playwright`). Installation en échec : la suite
  est lancée quand même, et si elle ne peut pas tourner le bilan dit les deux causes.
- **Second essai des rouges** : après la suite, ses seuls rouges sont rejoués une fois, deux à la
  fois (`--last-failed --workers=2`, délai de 2 h). Un test vert au second essai est **instable** :
  listé à part dans le bilan, il ne compte pas comme rouge et ne notifie pas (la suite sur six
  navigateurs en une fois fait des rouges de charge). Rouge deux fois : rouge. Second essai qui ne
  peut pas tourner : les rouges restent rouges et le bilan le dit. Pas de second essai quand
  les seuls rouges sont des fichiers qui ne se chargent pas.
- **WebKit à part, en dernier, sous garde** (David, 2026-12-05). Le Mac mini n'a qu'une
  télé, toujours en veille : écran endormi, WindowServer garde chaque image que WebKit capture
  pour une trace (25 par seconde), jusqu'au réveil de l'écran, puis abandonne et ferme la
  session graphique (nuits du 29 et du 30 novembre tuées ; Playwright #43066, défaut de macOS,
  sans correctif). Depuis, les traces de WebKit n'ont plus de captures (`traceFor`,
  `e2e/verifs/projets.ts`, pour les trois configs Playwright) : mesuré le 2026-12-05, 24 tests
  WebKit, aucune image gardée. Par prudence, la nuit joue d'abord ordi-chrome, ordi-firefox,
  android et firefox-390, puis ordi-safari et iphone à part : **pas joués** si WindowServer garde
  déjà plus de 5 000 images qu'au début de la nuit, **arrêtés** s'il en garde plus de 20 000
  pendant (`webkitHold`, `webkitRunaway`, `scripts/nuit/logique.ts`, compteur de
  `ioclasscount IOSurface` relu toutes les 30 s). Le bilan le dit (« ⚠️ WebKit : … ») ; le
  reste de la nuit est gardé. `NUIT_VERIFS` qui nomme ses `--project` : joués tels quels, en
  une fois, sans garde.
- **Décor daté de la base locale** : un test dont le décor a passé (tournoi fini, semaine
  changée…) se dit sauté, avec la date du remplissage, au lieu d'être rouge
  (`e2e/verifs/helpers/decor-date.ts`) ; `pnpm db:neuf` le remet au jour.
- **Failles** (étape 4, la dernière). Chaque nuit : relevé des alertes Dependabot ouvertes du
  dépôt (total, et graves = `high` + `critical`) et de la PR des failles ouverte (branche
  `chore/failles-*`) avec l'état de sa CI : verte, rouge, en cours. **Le lundi** (jour de la
  nuit), **si aucune PR des failles n'est ouverte** : `pnpm audit --fix` écrit des planchers
  `overrides` dans `pnpm-workspace.yaml` ; rien de changé : rien d'autre. Un paquet **épinglé à une
  version exacte** (`parse5: 7.2.1`) n'est jamais relevé (`liftedPins`, `restorePins`) : le plancher
  qui l'annulerait est retiré, et le bilan dit « épinglé, à trier : parse5 7.2.1 (high, GHSA-…) » ;
  s'il ne reste rien d'autre, aucune PR (#4746, 2026-12-28). Sinon `pnpm install
--no-frozen-lockfile`, puis **fusion des planchers** (`audit --fix` en écrit un par avis : 7 pour
  `tar` une fois) : dans un paquet qu'il a touché, un plancher est retiré quand un autre couvre
  les versions qu'il relève et mène au moins aussi haut (`coveredOverrides`), ancien plancher
  compris, avec le commentaire juste au-dessus de lui. La nuit réinstalle et garde la fusion si
  `pnpm-lock.yaml` n'a aucune version nouvelle et que chaque version disparue a une version plus
  haute du même paquet (`lockRegressions`) ; sinon elle remet la liste complète et le dit dans la
  PR. Ensuite : branche `chore/failles-<date>`, commit de `pnpm-workspace.yaml` et
  `pnpm-lock.yaml`, push, `gh pr create` (le texte liste chaque faille corrigée, paquet, gravité,
  version corrigée, et les planchers posés). **Auto-merge** (`gh pr merge --auto --merge`)
  seulement si aucun plancher ne force une version **majeure** nouvelle (`tar` 7 → 8) ; sinon la
  PR reste ouverte et le bilan dit « à relire : tar 7 → 8 ». Une clé neuve de `overrides` se
  compare à la plus basse version installée (lue dans l'audit d'avant) parmi celles que son sélecteur
  prend (`semver@>=7.0.0 <7.8.6` ne se compare pas à la 5.7.2 : fausse alerte de #4376). Seconde garde : les majeures résolues dans
  `pnpm-lock.yaml` avant et après `pnpm install` (un plancher `>=` peut résoudre plus haut que sa
  valeur ; `0.x` compte la mineure) ; une majeure apparue pour un paquet déjà là est « à relire ».
  Un plancher sans numéro (`workspace:*`, `latest`) est aussi à relire. `audit --fix` qui échoue
  sans rien changer alors qu'une faille était corrigeable fait échouer l'étape ; `gh pr create`
  refusé après le push : la branche distante est supprimée. Dans tous les cas, le
  worktree est remis sur `origin/main` (`reset --hard`, propre), la branche locale supprimée (un worktree sale
  bloquerait la nuit suivante ; resté sale, l'étape est en panne, notifiée). `pnpm install` en échec : worktree remis propre, étape en panne.
  Une PR rouge n'est **pas** une panne : la ligne du bilan le dit, sans notification. `--essai` :
  relevé fait, et le lundi le bilan montre ce que `audit --fix` changerait, puis le worktree est
  remis propre ; aucun commit, push ni PR. Voir aussi [failles-de-dependances.md](failles-de-dependances.md).
- **Mises à jour de dépendances** (même étape, David, 2026-12-26). Chaque nuit, la tâche écrit
  `@dependabot rebase` sur les PR de Dependabot rouges, en conflit, ou vertes sur une CI de plus de
  7 jours (`toRelaunch`) : Dependabot les remet sur `main`, leur CI rejoue, et l'auto-merge des patch
  et mineures joue s'il est vert. Une PR rouge d'une cause corrigée depuis sur `main` ne reste donc
  plus bloquée. Le bilan nomme les PR de mise à jour ouvertes depuis plus de 7 jours (failles
  comprises), avec leur état. Une majeure reste à relire. `--essai` : dit lesquelles, n'écrit rien.
  Relance refusée par GitHub : dite au bilan, pas une panne. **Une relance n'est dite faite que si
  Dependabot l'a lue** : il met un 👍 sur le commentaire. La nuit l'attend une minute, renvoie la
  relance une fois, puis écrit « ⚠️ relance pas lue par Dependabot : #n » (`relaunchUntilRead`).
  Les relances partent une par une : à la même seconde, il n'en a lu qu'une sur quatre
  (2026-12-26) ; seule, une relance peut se perdre aussi (#4685, 2026-12-27, cause inconnue).
- Une étape qui échoue n'arrête pas les suivantes.

## Le bilan

Un fichier par nuit, **hors dépôt** : `~/.local/state/nuit/AAAA-MM-JJ.json` (60 nuits gardées).
`pnpm nuit` affiche la dernière :

```
Nuit du 2026-11-26 (main abc1234)

Rouges nouveaux (1)
  test rouge : iphone › atelier.spec.ts › barre de l'Atelier

Écarts : 268 ouverts
  clos cette nuit (2) : L9, M41
  entrés au registre depuis la veille (1) : E83

Vérifications à l'écran : 812 verts, 1 rouge, 2 instables, 40 sautés
  rouge : iphone › atelier.spec.ts › barre de l'Atelier
  instable (vert au second essai) : android › carnet.spec.ts › première page
  instable (vert au second essai) : ordi-firefox › tortue.spec.ts › répéter 360 fois

Gardes de doc : 3 vertes

Failles : 23 ouvertes (19 graves) · PR des failles : #3702 en cours

Mises à jour ouvertes depuis plus de 7 jours : 1
  #3534 chore(deps): bump chalk from 5.6.2 to 6.0.1 (verte, 12 jours)
  relancées : #4466

Docs à revérifier : 48 (code modifié après leur date verifie:)
  systeme/geometrie/README.md — revérifiée le 2026-12-08, 71 fichiers modifiés depuis
  …
  … et 38 autres
```

La ligne « Failles » : `PR des failles : #n verte | rouge | en cours | ouverte cette nuit
(auto-merge | à relire : …) | aucune`. Les bilans écrits avant le 2026-12-05 n'ont pas ce champ
(`failles`, facultatif) : ils restent lisibles. « Mises à jour » (2026-12-26, facultatif) : absent
quand rien n'attend ni n'a été relancé ; jamais notifié.

« Docs à revérifier » (étape 5, 2026-12-13) : les docs dont le code a changé après leur date
`verifie:`, les dix plus touchées et le total ([docs/README.md § Doc revérifiée](../README.md#doc-revérifiée--verifie)).
C'est un **signal, jamais un rouge** : ni rouge nouveau, ni notification, ni tri du matin ; une
commande en échec l'écrit « pas relevées : <cause> » dans le bilan, sans panne notifiée. Champ
`reverifier`, facultatif : les bilans d'avant restent lisibles.

La première nuit (aucune nuit d'avant), le bilan l'écrit en tête : « Première nuit : tout rouge
compte comme nouveau. »

Traces et captures des tests rouges : `~/.local/state/nuit/sorties/verifs/`, celles du second
essai dans `sorties/verifs-second-essai/` (de la dernière nuit seulement).

## Quand David est prévenu

Seulement d'un **rouge nouveau**, par `pnpm prevenir geste "bilan de la nuit à lire (3 rouges
nouveaux)" --session tache-de-nuit` ([prevenir-david.md](prevenir-david.md)) ; le message dit
combien, rien du contenu (ntfy est un service extérieur).

| Cette nuit                                                     | Notification                         |
| -------------------------------------------------------------- | ------------------------------------ |
| un test vert la veille est rouge, ou un test neuf arrive rouge | oui                                  |
| un test déjà rouge la veille                                   | non                                  |
| un test instable (vert au second essai)                        | non (il est dans le bilan)           |
| une preuve cassée, une garde de doc rouge                      | oui la première nuit, non ensuite    |
| une preuve verte barrée                                        | non (elle est dans le bilan)         |
| des lignes barrées mais pas poussées                           | oui, puis un rappel tous les 7 jours |
| une étape n'a pas pu tourner (failles comprises)               | oui, puis un rappel tous les 7 jours |
| la sauvegarde de la base a échoué, ou est suspecte             | oui, puis un rappel tous les 7 jours |
| la PR des failles est rouge                                    | non (la ligne du bilan le dit)       |
| première nuit                                                  | oui s'il y a un rouge                |
| la nuit d'avant est morte en route, sans bilan                 | oui, dès le départ de la suivante    |

« La veille » d'une étape = la dernière nuit où elle a tourné : une nuit en panne ne fait pas
oublier ce qui était rouge avant elle.

**Rappel d'une panne qui dure** (David, 2026-11-25) : une panne notifiée le 1er qui dure encore
renotifie le 8, puis le 15 (`rappel (panne depuis le …) : …`), Mac éteint entre-temps compris (le
rappel part dès que 7 jours sont passés). Chaque bilan garde les pannes notifiées cette nuit-là
(`outages`). Une nuit saine entre deux : la panne suivante est neuve. Pour le registre pas poussé,
une nuit sans ligne à pousser ne coupe pas la panne (on ne sait pas si le push passerait). Une panne
déjà longue de 7 jours quand la règle est arrivée (bilans sans `outages`) rappelle dès la première
nuit qui la lit : son début compte comme notifié.

## Tri du matin

Décision de David du 2026-12-06 (chantier `verifs-auto`). En fin de nuit, après le bilan et avant
la notification, s'il y a au moins un **test rouge** ou une **preuve cassée** nouveaux (les pannes
d'étape et les gardes de doc ne se trient pas en rejouant), la nuit ouvre une session Claude :

- worktree `../ubumaths-wt-trier-nuit-<date>` sur `origin/main`, branche `test/verifs-nuit-<date>`
  (`preparerWorktree` de `scripts/lots/effets.ts`, `.env` et `.env.local` recopiés) ;
- fenêtre tmux `trier-nuit-<date>` dans la session `main` (`NUIT_TMUX`), comme `pnpm ecarts
lancer` : `pnpm install` dans le worktree, puis `claude '/trier-nuit <date>'` depuis le dépôt
  principal, nommée et sous Remote Control ; le `PATH` de la tâche est complété de `~/.local/bin`
  (launchd part d'un `PATH` minimal) ; la fenêtre lit `~/.zshrc` (`zsh -ilc`, jeton Supabase) ;
- la skill [`/trier-nuit`](../../.claude/skills/trier-nuit/SKILL.md) rejoue chaque rouge seul
  (jamais WebKit), le classe, corrige les tests, inscrit les vrais défauts au registre, écrit la
  section de la nuit dans [`docs/wip/trier-nuit-progress.md`](../wip/trier-nuit-progress.md), ouvre
  la PR, **ne merge jamais**, et prévient David à la fin.

| Cas                                           | Ce que fait la nuit                                                                                           |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| aucun test rouge ni preuve cassée nouveaux    | rien, aucune ligne au bilan                                                                                   |
| au moins un, quel qu'en soit le nombre        | ouvre la session ; bilan « session … ouverte » (seuil de 15 retiré le 2026-12-10)                             |
| une fenêtre `trier-nuit-…` d'une nuit d'avant | n'en ouvre pas une seconde ; raison dite                                                                      |
| worktree ou tmux refusé                       | « ⚠️ Tri du matin : pas ouvert, … » au bilan ; tmux refusé : worktree et branche restent, à retirer à la main |

Seuls comptent les rouges nouveaux de la nuit (`newReds`), pas ceux d'une notification d'hier
restée en attente. La garde contre un second tri est le nom de la fenêtre tmux : une fenêtre
`trier-nuit-…` fermée sans PR ne bloque plus la nuit suivante (son worktree daté reste).

La notification de la nuit le dit en fin de phrase : « tri du matin ouvert », « pas de tri du
matin », « tri du matin en panne ». La ligne est gardée dans le bilan (`triage`). Avec `--essai`,
la nuit écrit la commande qu'elle lancerait sans rien ouvrir ; `NUIT_TRI=non` coupe le tri (tests
du script).

## Pannes

Une étape qui n'a pas pu tourner est dite avec sa cause dans le bilan (« pas jouées : … ») :

- **préparation** (les quatre étapes) : `.env.local` absent du dépôt principal (le serveur de dev
  parlerait à la base distante : la tâche n'y va pas), `git fetch` en échec après 1 h 30 d'essais
  (internet coupé : un essai de 2 minutes toutes les 5 minutes, 18 fois, puis la panne dit
  « (18 essais) » ; un `.lock` laissé par un git tué arrête les essais aussitôt, la panne nomme le fichier, la tâche ne l'efface pas ; chaque essai raté est écrit dans `launchd.log` ; défaut 12, nuit du 2026-12-02 tuée par une coupure d'une heure), `pnpm install` en
  échec, ou worktree de la nuit **pas propre** : la tâche ne fait jamais le ménage à l'aveugle,
  regarder `git -C ../ubumaths-wt-nuit status` ;
- **vérifications à l'écran** : port 5190 déjà pris (un serveur déjà là serait réutilisé par
  Playwright, ce ne serait pas le code de `main`), serveur qui ne démarre pas (base locale
  arrêtée : `pnpm db:start`), suite arrêtée au bout de 4 heures (la commande et toute sa
  descendance sont arrêtées, navigateurs compris ; le serveur de dev l'est par la tâche), fichier
  de test qui ne se charge pas (une ligne « erreur de chargement », rouge) ;
- **failles** : `gh` pas connecté ou sans accès aux alertes, réseau coupé, `pnpm audit` illisible,
  `pnpm install` ou `git push` refusé : la cause est dans le bilan, le worktree est remis propre ;
- **panne réparée dans la journée** (`.env.local` remis, port libéré…) : le bilan de 2 h existe,
  `--lancer` est refusé jusqu'au lendemain ; `--lancer --essai` vérifie la réparation sans rien
  barrer ni notifier ;
- **une autre nuit tourne déjà** (`~/.local/state/nuit/verrou`) : la seconde s'arrête, code 1. Un
  verrou dont le processus a disparu, ou vieux de plus de 8 heures, est repris. La nuit n'attend
  aucun autre verrou (ni `supabase`, ni `typecheck`) : seuls les verrous d'élèves partagés entre
  fichiers de vérifications la font attendre ;
- **erreur imprévue** : les quatre étapes sont dites en panne avec le message, jamais un silence ;
- **notification pas partie** (réseau coupé) : `pnpm nuit` le dit, et les mêmes rouges sont
  renvoyés la nuit suivante ;
- **nuit tuée en route** (2026-11-29 : WindowServer a planté à 2 h 31, la session graphique s'est
  fermée et launchd a arrêté la nuit, `exit code 143` dans `launchd.log`) : pas de bilan, pas de
  notification ce soir-là. Le verrou reste (`<pid> <date>`, `essai` en plus pour un essai) :
  `pnpm nuit` écrit en tête « ⚠️ La nuit du … est morte en route, sans bilan ». La nuit suivante
  le notifie **dès son départ** (`nuit du 29 nov. morte en route, sans bilan` ; défaut 11, 2026-11-30 :
  si elle ne le disait qu'à sa fin, deux nuits mortes de suite ne laissaient aucun message), puis le
  met dans son bilan (`died`) ; sa notification de fin ne le redit pas. Si celle du départ n'est pas
  partie, la fin la reprend (`nuit du … morte en route ; bilan …`), puis la nuit d'après
  (`diedPending`). Jamais `29/11` : `pnpm prevenir` refuse une barre oblique (ni chemin ni adresse),
  la notification n'est jamais partie jusqu'au 2026-11-30. Un essai tué en route ne compte pas ; un
  essai lancé après une nuit morte laisse son verrou en place (la nuit suivante la dit toujours).
  Limite : deux nuits mortes de suite, seule la seconde est dite par le bilan (la première l'a été
  par la notification de départ de la seconde, et par `pnpm nuit` le matin d'entre les deux). Cause : `launchd.log`, puis les rapports
  de plantage de macOS (`/Library/Logs/DiagnosticReports/`). ⚠️ Tant que la session graphique
  n'est pas rouverte (connexion à l'écran ou à distance), **aucune** tâche launchd ne tourne :
  ni la nuit, ni la surveillance de la machine ;
- **Mac éteint à 2 h** : launchd rejoue la tâche au réveil. Aucune nuit depuis plus d'un jour :
  `pnpm nuit` l'écrit en tête (« Aucune nuit jouée depuis le … »).

## Essayer

```bash
NUIT_REF=feat/ma-branche NUIT_VERIFS="carnet.spec.ts" pnpm nuit --lancer --essai
```

`--essai` joue les quatre étapes sans rien barrer, commiter, pousser, ouvrir de PR ni notifier, et écrit `essai.json`, qui
ne sert jamais de veille. `NUIT_REF` : le commit joué (`origin/main` par défaut). `NUIT_VERIFS` :
arguments de Playwright en plus, pour ne jouer qu'un fichier ; s'il nomme des projets
(`--project=iphone`), ils remplacent ceux de la nuit. Aussi `NUIT_ETAT` (dossier des
bilans), `NUIT_WORKTREE`, `NUIT_PORT`, `NUIT_TMUX` (session tmux du tri du matin, `main`),
`NUIT_TRI=non` (pas de tri du matin), `NUIT_SAUVEGARDE=non` (pas de sauvegarde de la base ; le ménage des 30 jours reste fait). `NUIT_FAILLES_FORCER=1` : joue la PR des failles un autre jour
que le lundi (avec `--essai` : voir ce que `audit --fix` changerait, sans rien ouvrir).
`NUIT_SEULEMENT=failles`, avec `--essai` seulement : ne joue que l'étape des failles (les trois autres
sont dites « sautées ») ; ex. `NUIT_SEULEMENT=failles NUIT_FAILLES_FORCER=1 pnpm nuit --lancer --essai`.

Code : `scripts/nuit/` (`logique.ts` décide, `index.ts` lance ; lus par le typecheck, `tsconfig.json`),
tests `scripts/__tests__/nuit.test.ts` (règles, et le script lui-même : bilan affiché, second
lancement refusé). Plist : `scripts/surveillance-machine-installer.sh`, testé par
`scripts/__tests__/surveillance-installer.test.ts` (`SURVEILLANCE_SANS_LAUNCHCTL=1` écrit les
plists sans les charger).

_Vérifié le 2026-12-08 contre `scripts/nuit/`, `scripts/surveillance-machine-installer.sh` et `e2e/verifs/projets.ts` (les chiffres des incidents passés et le comportement de launchd, de WindowServer et de ntfy en production ne se rejouent pas : non vérifiés)._
