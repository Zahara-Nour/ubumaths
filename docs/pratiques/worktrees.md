---
rubrique: claude
couvre:
  - scripts/lib/lock.py
verifie: 2026-12-08
---

# Une copie du projet par session (worktrees)

> Résumé impératif : [CLAUDE.md](../../CLAUDE.md) §Worktrees. Ici : le pourquoi,
> la mise en place mesurée, les verrous et le dépannage.

---

## En clair

### Ce que ça fait

Plusieurs sessions de Claude travaillent en même temps sur Chiphre, chacune sur son chantier. Pour
qu'elles ne se marchent pas dessus, chacune a sa **propre copie** du projet sur le Mac mini, à
côté du dossier principal : un « worktree ». Une copie = un chantier = une branche = une session,
et le nom du chantier est partout le même (la copie, la branche, le journal du chantier).

Le dossier principal, lui, ne sert à aucun chantier : il reste sur `main`, propre et à jour, et
sert à la doc pure, aux mises en prod et aux mises à jour de la base en ligne.

Une copie sépare les fichiers, mais pas le reste de la machine : la mémoire, la base de données
locale et les adresses où tournent les serveurs de test sont communes. Pour cela, des
**verrous** : quand une session lance une grosse vérification, ou touche la base locale, une
autre qui voudrait faire pareil est refusée et attend son tour. Un verrou se libère tout seul à
la fin de la commande, même si elle plante : il n'en reste jamais un « oublié ».

Exemple : pendant qu'une session met le site en ligne, une autre a voulu publier une page de doc
sur `main`. Le verrou de la mise en prod l'a arrêtée ; elle a attendu la fin, puis publié.

### Comment s'en servir

**David** :

- lance chaque session sur un chantier nommé ; pour la reprendre après une pause, `/reprendre`
  suivi de ce nom ;
- garde pour lui le serveur de test à l'adresse habituelle (port 5173), que les sessions ne
  touchent jamais ;
- donne son accord avant qu'une copie qui contient encore du travail non enregistré soit
  effacée.

**Claude** :

- crée une copie neuve à partir de la dernière version de `main` pour chaque chantier, et dit au
  premier message où il travaille ;
- enregistre dès le premier commit le journal du chantier, avec en tête le bloc « Reprendre ici » :
  c'est le seul moyen pour une autre session de savoir où il en est ;
- lance son serveur de test sur une adresse libre à partir de 5176, et ne l'arrête que par son
  adresse ;
- quand un verrou le refuse, **attend** : il ne le contourne jamais ;
- retire la copie et la branche dès que la PR est fusionnée.

### Les décisions et pourquoi

- **Une copie par chantier** (septembre 2026) : avant, plusieurs chantiers dans un même dossier
  s'échangeaient des fichiers ; le 2026-09-12, une modification destructive de la base est
  partie dans la mauvaise PR.
- **Des verrous plutôt que des règles** : deux sessions ne se voient pas l'une l'autre, aucune ne
  peut savoir que l'autre est en train de vérifier ; seule une garde automatique peut arbitrer.
- **Des verrous tenus par le système de la machine, pas par un fichier** : deux essais avec des
  fichiers ont été jetés ; mesurés, ils laissaient parfois deux sessions passer en même temps.
- **Pas de moyen de forcer un verrou** : un refus s'attend.
- **Les copies à côté du dossier principal, pas dedans** : à l'intérieur, une copie apparaissait
  comme un fichier en attente, qu'un enregistrement trop large pouvait embarquer.

### Ce qu'on pourrait améliorer

- **La place** : chaque copie pèse plus d'un gigaoctet ; les copies restées après la fin d'un
  chantier s'accumulent tant que personne ne les retire.
- **L'outil de copie intégré à Claude** reste inutilisable : il range ses copies dans le dossier
  principal, qui ne les ignore pas encore.
- **La base locale est commune** : un seul chantier à la fois peut la modifier ; le verrou n'est
  qu'un filet, pas un planning.

## Le problème

Un worktree isole le **répertoire de travail**. Il n'isole ni la RAM, ni Docker,
ni les ports. Et deux sessions travaillant dans deux worktrees ne voient **rien**
l'une de l'autre — c'est précisément le but.

Conséquence : **aucune discipline ne peut arbitrer entre elles**, puisqu'aucune
ne sait ce que fait l'autre. Là où le conflit est silencieux et coûteux, il faut
donc une garde mécanique ; ailleurs, une règle courte suffit.

## Ce qui est isolé, ce qui ne l'est pas

| Ressource                                   | Isolée ?                        | Conséquence                                                                                                          |
| ------------------------------------------- | ------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| Répertoire de travail, fichiers non suivis  | ✅                              | Le piège « un fichier untracked suit la branche » disparaît                                                          |
| Cache `.svelte-kit`, `node_modules`, `.env` | ✅                              | Changer de chantier n'invalide plus le cache du typecheck                                                            |
| Branche courante                            | ✅ (git refuse le doublon)      | Garde-fou gratuit                                                                                                    |
| `git stash`, refs, hooks                    | ❌ (`.git` commun)              | Un stash de hook n'est pas attribuable à un chantier                                                                 |
| **RAM, CPU, cache de typecheck**            | ❌                              | Un seul gros process à la fois → verrou `typecheck` (`check:incremental`, `check`, `build`, `lint`, `types:cliquet`) |
| **Supabase local**                          | ❌ (`project_id` + ports figés) | Deux piles pour tout le dépôt (dev, test) → verrous `supabase` et `supabase-test`                                    |
| **Ports dev (5173-5180)**                   | ❌                              | Collision, et `kill:servers` tue tout                                                                                |

---

## Les règles

1. **Le dépôt principal reste sur `main`.** Il sert aux commits 100 % doc, au
   `deploy:prod`, au `db:migrate` d'après-merge et à la lecture. **Jamais de chantier
   dedans** — c'est ce qui garantit qu'il est toujours propre et à jour.
   Son `main`, son index et ses fichiers non suivis sont **partagés** par
   toutes les sessions : commit de doc d'un seul tenant (`pull --rebase` →
   `add <ses fichiers>` → commit → push), arrêt et David si le pull ou le push
   échoue, rien d'inachevé laissé dedans — voir
   [git-workflow.md § 2](git-workflow.md#2-le-dépôt-principal-partagé).
2. **Un worktree = un chantier = une branche = une session.** Je ne travaille
   jamais dans deux worktrees dans la même session, et j'annonce où je suis
   (`git worktree list` + `pwd`) au premier message.
3. **Emplacement : frère du dépôt**, `../ubumaths-wt-<sujet>`. ⚠️ Pas dans le
   dépôt (voir « Pourquoi pas `EnterWorktree` » plus bas).
4. **`docs/wip/<sujet>-progress.md` commité au premier commit.** Laissé non
   suivi, il est invisible des autres sessions et meurt avec un
   `worktree remove --force`. C'est le seul point de rendez-vous entre sessions.
   En tête, un bloc **`## Reprendre ici`** (≤ 15 lignes, réécrit à chaque PR mergée,
   l'historique reste en dessous) :

   ```markdown
   ## Reprendre ici

   _Mis à jour le AAAA-MM-JJ, après #NNNN._

   - **État** : … · **Prochaine action** : … · **En attente de David** : … · **Pièges en cours** : … · **Worktree / branche** : …
   ```

5. **Ports** : ⛔ jamais de serveur de dev dans le dépôt principal ; dans un worktree, un port libre à partir de 5176 (`--strictPort` échoue si le port est pris : prendre le suivant). Jamais 5173, celui de David. `pnpm dev` refuse de démarrer dans le dépôt principal (`scripts/garde-dev-depot-principal.sh`).
   ⛔ **`pnpm kill:servers` est interdit depuis un worktree** : il tue les ports
   5173→5180 **et** Supabase (54321) (`scripts/kill-servers.sh`), donc le serveur de l'utilisateur et la base
   de dev de toutes les sessions.
6. **Fin de vie** dès la PR mergée (voir plus bas). Un worktree fantôme, c'est
   696 Mo et une branche morte de plus.

**Convention Supabase** : un seul chantier « base » à la fois sur la base de dev. Le verrou
n'est qu'un filet, pas un ordonnanceur. Les tests d'intégration, eux, ne gênent plus personne :
ils tournent sur la pile de test, que chaque lancement remet d'accord avec SA branche (reconstruite
si elle porte la migration d'une autre session, [tests.md § 4](tests.md#4-écrire-un-test-dintégration)).

---

## Mise en place d'un worktree neuf

```bash
git fetch origin
git worktree add -b <type>/<sujet> ../ubumaths-wt-<sujet> origin/main
cd ../ubumaths-wt-<sujet>
cp ../ubumaths/.env ../ubumaths/.env.local .
pnpm install --prefer-offline
```

- La base est **`origin/main`**, jamais le HEAD local, qui peut être en retard.
- ⚠️ `.env`, `.env.local` et `node_modules` sont gitignorés : ils **ne suivent
  pas** le worktree. Sans eux, le hook pre-commit (oxlint + prettier) échoue.
- Coût réel mesuré le 2026-09-15 : `pnpm install --prefer-offline` = **5,2 s**
  (store pnpm + clone copy-on-write APFS). Le disque n'est pas le facteur
  limitant — la RAM l'est.

---

## Les trois verrous (et un quatrième, `deploy`)

Implémentation : `scripts/lib/lock.py`, appelé par `scripts/check-incremental.sh`
(qui se ré-exécute sous le verrou), par `scripts/gros-process.sh` (`pnpm check`,
`build`, `lint`, `types:cliquet` ; pas de verrou en CI ni sur Vercel), par `scripts/with-db-lock.sh` et par
`scripts/pile-de-test.sh`.

| Verrou          | Pris par                                                                                                                    | Ce qu'il évite                                                            |
| --------------- | --------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| `typecheck`     | `pnpm check:incremental`, `pnpm check`, `pnpm build`, `pnpm lint`, `pnpm types:cliquet`                                     | Deux typechecks concurrents (un seul gros process à la fois)              |
| `supabase`      | `db:start`, `db:stop`, `db:reset`, `db:neuf`, `db:a-jour`, `db:seed-riche`, `db:dev-accounts` (base de **dev**)             | Deux commandes qui réécrivent la base de dev en même temps                |
| `supabase-test` | `test:integration(:watch)`, `test:definer-guard`, `db:types(:verifier)`, `db:test:stop`, `db:test:reset` (pile de **test**) | Deux suites sur la même pile, ou une reconstruction au milieu d'une suite |

**Où ils vivent** : `<répertoire git commun>/.locks/<nom>`, c'est-à-dire
`.git/.locks/` du dépôt principal — le seul endroit que tous les worktrees
partagent. Un verrou posé dans le worktree ne verrouille rien.

⚠️ `git rev-parse --git-common-dir` rend un chemin **relatif** (`.git`) depuis le
dépôt principal et **absolu** depuis un worktree. D'où `--path-format=absolute` :
sans lui, le verrou atterrit à deux endroits différents selon l'appelant, paraît
fonctionner, et ne protège rien.

Un quatrième verrou, `deploy`, est pris par `scripts/deploy-prod.sh` (`pnpm deploy:prod`) ; `pr:merger` et
`scripts/garde-deploy-en-cours.sh` le lisent (`lock.py --tenu deploy`) pour refuser un merge, un commit
ou un push vers `main` pendant la mise en prod.

### Le verrou est tenu par le NOYAU, pas par un fichier

C'est `flock(2)` sur un descripteur ouvert, pas la présence d'un fichier.
Conséquence directe : **le noyau relâche le verrou à la mort du processus**,
SIGKILL et OOM compris. Il n'existe donc jamais de verrou « périmé », donc
jamais de reprise à faire, donc aucune course à protéger.

⚠️ **Un fichier qui traîne dans `.locks/` n'est pas un verrou.** Le fichier n'est
qu'un support ; son contenu (PID, worktree, heure) n'est qu'un message pour
l'humain. Le supprimer ne débloque rien et ne casse rien.

Deux implémentations en shell pur ont été écrites puis jetées avant celle-ci,
parce que sans primitive noyau il faut détecter les verrous périmés et les
reprendre — et cette reprise est intrinsèquement racée : on supprime par CHEMIN,
sans pouvoir garantir que le fichier est encore celui qu'on vient de juger
périmé. **Mesuré, verrou périmé + 6 concurrents : 2 détenteurs simultanés**, y
compris avec `O_CREAT|O_EXCL`, puis avec publication par lien dur et verrou de
vol. Avec `flock`, le même banc donne 1 détenteur sur 5 essais sur 5.

Le descripteur survit à `exec()`, donc le verrou couvre toute la vie de la
commande lancée. `check:incremental` se ré-exécute lui-même sous le verrou
(argument `--verrou-tenu`), ce qui lui évite tout `trap`.

⚠️ **Nuance importante : « à la mort du processus » veut dire du DERNIER
détenteur du descripteur.** Tout enfant forké par la commande hérite du
descripteur verrouillé, donc un enfant survivant garde le verrou après la mort
de son parent. Cas réel : vitest tué par l'OOM killer en laissant un worker.
Le refus détecte alors que le PID déclaré est mort et renvoie vers
`lsof <fichier de verrou>` plutôt que vers un `kill` inopérant. C'est la
sémantique de `flock(1)`, et elle échoue du bon côté : elle refuse, elle ne
laisse pas passer deux détenteurs.

**Comportement** :

- Refus en **exit 2**, avec le PID, l'heure de prise et **le worktree
  détenteur** — la seule information qui rend le refus actionnable, l'autre
  session étant invisible. (Dans une fenêtre de quelques microsecondes après la
  prise, la fiche n'est pas encore écrite et le message reste générique ;
  l'exclusion, elle, est déjà acquise.)
- **Jamais de verrou silencieusement absent** : python3 manquant, répertoire git
  commun introuvable, fichier impossible à ouvrir → la commande **n'est pas
  exécutée**. Vérifié : sans python3 dans le `PATH`, exit 127 et aucun effet.
- Le code de sortie de la commande est propagé tel quel (`exec`), stdin compris
  — `db:dev-accounts` garde sa redirection `< …sql`.
- **Un refus s'attend, il ne se contourne pas.** Il n'y a pas de `FORCE=1` sur
  ces verrous, et c'est délibéré.

**Ce qu'ils ne couvrent pas** : `db:migrate`, qui vise la **production** et se
lance depuis `main` après merge (`db:types`, lui, lit la pile de test sous le
verrou `supabase-test`, depuis le worktree) ; `db:status` (lecture
seule) ; et les serveurs de dev (règle 5).

**Pourquoi la sentinelle de ré-exécution est un argument, pas une variable
d'environnement** : une variable se propage à tous les enfants sans que personne
ne la retape. Déjà posée dans l'environnement, elle aurait fait tourner
`check:incremental` **sans verrou et en silence** — le dernier chemin de ce
genre. `--verrou-tenu` doit être écrit sur la ligne de commande : le
contournement redevient un geste délibéré et visible dans l'historique du shell.

Conséquence assumée : une invocation imbriquée de `check:incremental` se refuse
elle-même en exit 2 au lieu de tourner sans verrou.

### Un run interrompu n'écrit aucun verdict

`check:incremental` vérifie le code de sortie de `svelte-check`, et refuse
d'écrire un verdict dans deux cas :

- **tué par un signal** (code ≥ 128 : 130 = Ctrl-C, 137 = OOM) — sa sortie est
  tronquée, et « aucune ligne ERROR » n'y veut rien dire ;
- **échec sans rapport** (code non nul, aucune ligne `COMPLETED`) : `npx`
  introuvable, `tsconfig.check.json` illisible, worktree neuf sans
  `node_modules`… Rien n'a été vérifié.

Sans ces gardes, les deux cas tombaient dans la branche « aucune erreur » et
affichaient `✓ ? FILES 0 ERRORS` avec un code 0 — un faux vert, que la garde 3
rejouait ensuite comme vérité. Les `?` étaient le seul indice, et personne ne
lit un `?` sur un run vert. Vérifié en renommant `tsconfig.check.json` : refus
explicite, code 1, aucun verdict écrit.

### Garde retirée : Supabase allumé

`check:incremental` refusait de tourner quand la pile Supabase locale était
allumée (`ALLOW_DB=1` pour passer outre) : sur l'ancien laptop de 8 Go, elle
étranglait le typecheck (15 min puis tué). **Retirée le 2026-09-29** : sur le
Mac mini (M6, 24 Go), le scénario exact — édition sous `src/routes`, Supabase ET
serveur de dev allumés — a pris 47 s, swap +0. `pnpm check`, `build` et `lint`,
eux, partagent depuis le 2026-10-10 le verrou de `check:incremental` (`scripts/gros-process.sh`) : un second lanceur sort en exit 2.

### L'état de rejeu reste local — et doit le rester

`check:incremental` rejoue son dernier verdict si rien n'a changé. Cet état
(`.svelte-kit/.check-incremental/`) est **local au worktree**, volontairement :
partagé, un worktree rejouerait le « 0 erreur » calculé sur un **autre arbre
source** sans rien vérifier. Un faux vert est pire que pas de garde.

---

## Fin de vie

```bash
git worktree remove ../ubumaths-wt-<sujet>
git branch -d <type>/<sujet>
git worktree list   # vérifier qu'il a bien disparu
```

`git worktree remove` **refuse** s'il reste du travail non commité. C'est voulu :
ne pas `--force` sans avoir regardé ce qui allait être détruit.

---

## Dépannage

| Symptôme                                                  | Cause                                                     | Remède                                               |
| --------------------------------------------------------- | --------------------------------------------------------- | ---------------------------------------------------- |
| `⛔ … tourne déjà` mais rien ne tourne visiblement        | L'autre session est dans un autre worktree — c'est le but | Le message nomme le worktree ; attendre              |
| Le détenteur est un processus zombie                      | Processus vivant mais bloqué                              | `kill <PID>` indiqué dans le message                 |
| `kill <PID>` sans effet, le refus persiste                | Un enfant forké survivant tient le descripteur hérité     | `lsof <fichier de verrou>` puis tuer l'enfant        |
| `git worktree list` montre un worktree supprimé à la main | Dossier effacé sans `git worktree remove`                 | `git worktree prune`                                 |
| Tests d'intégration en échec sans test en échec           | Reconstruction concurrente, **ou** GoTrue dégradé         | Le verrou exclut la 1ʳᵉ cause → `pnpm db:test:reset` |
| `?? .claude/worktrees/` dans `git status`                 | Un worktree a été créé **dans** le dépôt                  | Le déplacer en frère (voir ci-dessous)               |

---

## Pourquoi pas le tool natif `EnterWorktree`

Il crée les worktrees dans `.claude/worktrees/`, qui est **dans** le dépôt, et
`.claude/` est **suivi** par git (34 fichiers au 2026-12-20) sans aucune règle d'exclusion.

Mesuré le 2026-09-15 : un worktree créé là apparaît en `?? .claude/worktrees/`
dans le `git status` du **dépôt principal** — donc balayable par un `git add -A`.
C'est exactement le piège qui a envoyé une migration destructive dans la mauvaise
PR le 2026-09-12, et que les worktrees sont censés supprimer.

Pour l'utiliser un jour, il faudrait d'abord ajouter `.claude/worktrees/` au
`.gitignore`. En attendant : `git worktree add` en frère du dépôt.

_Vérifié le 2026-12-08._
