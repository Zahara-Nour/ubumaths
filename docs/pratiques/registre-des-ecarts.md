---
rubrique: claude
couvre:
  - 'scripts/ecarts/**'
  - 'scripts/lots/**'
  - 'tests/ecarts/**'
verifie: 2026-12-08
---

# Le registre des défauts connus

> Revérifiée en entier le 2026-12-08 (`verifie:`).

> Un **écart** est un défaut connu et pas encore corrigé : bug, code mort, commentaire faux,
> décision qui attend. Ils vivent tous dans **un seul fichier**,
> [docs/ecarts/registre.md](../ecarts/registre.md), une ligne par écart, chacune avec sa **preuve
> rejouable**. Décision de David du 2026-11-24 (journal :
> [ecarts-a-trier-progress.md](../archive/wip/ecarts-a-trier-progress.md)).

Ce qui n'y va pas : les vérifications que **seul David** peut faire (vrai téléphone, imprimante,
prod connectée, service extérieur, relecture de contenu) vivent dans
[verifications-manuelles.md](../wip/verifications-manuelles.md) : ce sont des choses à regarder, pas
des défauts. Une vérification qui échoue produit un écart, qui entre ici. Une vérification qu'une
**session** peut faire elle-même (en local, `pnpm voir`, Chrome, `pdftoppm`) et qu'elle ne fait pas
tout de suite n'y va pas non plus : elle entre ici comme écart **E**, preuve « à la main », pour
qu'un lot la prenne (David, 2026-12-17 ; E114 à E119).

N'y va pas non plus **une erreur prévue d'un modèle publié qui vaut la bonne réponse sur certains
tirages** (exemple : « (a n)² au lieu de a n² » quand a = 1) : l'élève qui fait l'erreur y trouve la
bonne réponse, il est jugé juste et aucun message n'est perdu (`expected-errors.ts`). Les tirages
restent tels quels (David, 2026-12-19, lot `modeles-erreurs-prevues`). Pour un modèle **neuf**,
l'éviter à l'écriture reste la règle, puisque ça ne coûte rien.

## En clair

### Ce que ça fait

Le registre est **la liste de tous les défauts connus du site qui ne sont pas encore corrigés** :
un bug que voit un élève, un bug qui ne s'est pas encore montré, du code qui ne sert plus, un
commentaire devenu faux, une décision qui attend David. Un seul fichier, une ligne par défaut, et
chaque ligne dit comment **vérifier que le défaut est toujours là**. Le 2026-12-19, il compte
163 écarts ouverts et 578 fermés.

Exemple : la ligne V34 dit que le nombre complexe x + iy s'affiche à l'envers (iy + x). Sa preuve
est un petit test qui attend le bon affichage : il échoue tant que le défaut existe. Le jour où
quelqu'un corrige l'affichage, le test réussit ; la tâche de nuit le voit et barre la ligne
d'elle-même.

### Comment s'en servir

**David** :

- tape `/prendre-lot` pour qu'une session corrige un paquet d'écarts, ou `pnpm ecarts lancer`
  pour en ouvrir plusieurs à la fois (jusqu'à 6 lots en même temps), sans rien faire d'autre ;
- tranche les écarts D (décisions produit) et fait les gestes dont certains écarts dépendent
  (secret dans Vercel, mise en prod) ; ces gestes sont dans `verifications-manuelles.md`.

**Claude** :

- inscrit tout défaut qu'il voit et ne corrige pas tout de suite, par `pnpm ecarts ajouter`,
  avant la fin de sa session : un journal de chantier finit aux archives, le registre reste ;
- ne donne jamais un numéro à la main et ajoute depuis le dépôt principal à jour, pour que deux
  sessions ne prennent pas le même numéro ;
- ne liste aucun écart dans une doc de `docs/systeme/` : elle renvoie au registre.

### Les décisions et pourquoi

- **Une seule liste** (David, 2026-11-24) : avant, les défauts étaient éparpillés dans les
  journaux et les docs, et se perdaient à l'archivage.
- **Une preuve par ligne** : on sait à tout moment si un défaut est encore vrai, sans relire le
  code. Une ligne n'est jamais fermée sur une preuve qui ne marche plus.
- **« Clos » = disparu pour les utilisateurs** (David, 2026-11-29) : une correction mergée qui
  attend encore un geste de David reste ouverte.
- **Barré, jamais effacé** : on garde la trace de ce qui a été corrigé, et un numéro n'est jamais
  réutilisé.
- **Un fichier à part pour la répartition** (`ecarts-lots.md`, David, 2026-12-04) : le registre
  dit quels défauts existent, l'autre fichier dit quelle session s'en occupe.

### Ce qu'on pourrait améliorer

- **Les preuves « à la main »** (décisions, papiers RGPD) ne se vérifient jamais seules : il faut
  penser à les fermer.
- **Les « Points non vérifiés »** restés dans quelques docs système attendent encore d'être
  rangés : au registre, en « À savoir », ou supprimés.
- **Une preuve par commande peut être verte à tort** si elle est mal écrite (un fichier renommé
  fait disparaître le mot cherché) : la doc donne la bonne façon, rien ne la vérifie.

## Vue d'ensemble

Il y a **une liste** (le registre) et **plusieurs chantiers** qui travaillent dessus. Un chantier
a son journal `docs/wip/<sujet>-progress.md` ; le journal raconte l'avancement, il ne liste pas
les écarts.

### Le parcours d'un écart

1. **Trouvé** : par un test de `pnpm test:verifs`, par une revue (`code-reviewer`,
   `security-auditor`), par une lecture du code, ou par David à l'écran.
2. **Inscrit** aussitôt au registre par `pnpm ecarts ajouter`, même si personne ne le corrige ce
   jour-là. Un défaut relevé par une revue et laissé hors de la PR entre au registre **avant** la
   fin de la session : un journal de chantier finit aux archives, le registre non.
3. **Corrigé** par une PR, dans le chantier qui le prend.
4. **Barré** : à la main avec le numéro de la PR, ou par la tâche de nuit quand sa preuve passe
   au vert. Jamais effacé.

**« Clos » veut dire que le défaut a disparu pour les utilisateurs, pas que le code est écrit**
(décision de David du 2026-11-29, après L78). Un écart dont la PR est mergée mais qui attend un
geste de David (secret dans Vercel, réglage chez un fournisseur, `deploy:prod`) reste ouvert, état
`en attente de David (<le geste>, voir verifications-manuelles.md)`. Le geste lui-même s'écrit
dans [verifications-manuelles.md](../wip/verifications-manuelles.md), seule liste des gestes de
David ; le registre n'y renvoie que par cet état. `rejouer --barrer` ne barre pas une ligne dont
l'état commence par `en attente de David`, même à preuve verte : le bilan la signale « pas
barré ». La session qui constate le geste fait (et le vérifie) barre la ligne et retire celle de
`verifications-manuelles.md`, dans le même commit.

### Qui fait quoi (depuis le 2026-12-04)

**Une liste, une commande** (décision de David du 2026-12-04). Le registre dit quels écarts
existent ; [`docs/wip/ecarts-lots.md`](../wip/ecarts-lots.md) dit qui s'en occupe : chaque écart
ouvert y est à une seule place (un lot, un chantier en cours, « Attend David », « Suspendus ou
reportés », ou « À ranger » tant que personne ne l'a classé). Pour traiter des écarts, de tout
type, E des vérifications à l'écran compris, David tape **`/prendre-lot`** : la session range
d'abord les écarts neufs, puis prend le premier lot libre (skill `prendre-lot`).

| Qui                             | Rôle                                                                         | Effet sur le registre |
| ------------------------------- | ---------------------------------------------------------------------------- | --------------------- |
| `verifs-auto`, la tâche de nuit | tests qui ouvrent les pages ; un rouge confirmé devient un écart E           | ajoute des écarts E   |
| les revues, toute session       | inscrivent ce qu'elles laissent hors de leur PR                              | ajoutent              |
| un lot `ecarts-<lot>`           | corrige les écarts de son lot (`/prendre-lot`)                               | barre                 |
| un chantier qui porte un écart  | le corrige dans son fil, ou le remet dans un lot s'il finit sans le corriger | barre                 |

Avant le 2026-12-04, les écarts E passaient par le chantier `ecarts-a-trier` et les autres par les
lots : ce chantier et son dossier `ecarts-tri/` sont archivés.

### Ce qu'une doc système contient

Une doc de `docs/systeme/` décrit ce que fait le code. Elle ne liste **aucun écart** : sa section
« Écarts connus », quand elle en a une, tient en un renvoi au registre. Deux rubriques peuvent
suivre ce renvoi :

- **« À savoir (voulu) »** : un fait vrai et voulu, qui ressemble à un défaut mais n'en est pas un
  (« pas de QR pour l'Atelier »). Il reste dans la doc, écrit comme une description.
- **« Points non vérifiés »** : des points restés là au retrait des sections (2026-11-26), que
  personne n'a retrouvés au registre ni vérifiés dans le code. Chacun finit soit au registre, soit
  en « À savoir », soit supprimé ; on n'en ajoute pas de nouveau.

Les anciennes listes (`ecarts-a-trier.md`, sa recollecte) sont dans `docs/archive/wip/` et ne font
plus foi.

_Vérifié le 2026-12-08._

## Une ligne

```
- V35 · bug visible · mathAST · le i passe devant √3 · preuve : test tests/ecarts/mathast.test.ts › V35 · à faire (décision du 2026-11-03)
```

Six champs séparés par `·` entouré d'espaces (aucun champ ne contient ce séparateur) :

| Champ       | Contenu                                                                    |
| ----------- | -------------------------------------------------------------------------- |
| Identifiant | une lettre et un numéro (`V35`, `L28 bis`) ; jamais réutilisé              |
| Type        | fixé par la lettre, tableau ci-dessous                                     |
| Domaine     | la zone du code ou du produit (`mathAST`, `fiches`, `grapheur`…)           |
| Constat     | ce que voit l'élève ou le prof, en une phrase                              |
| Preuve      | `preuve : …`, une des trois formes ci-dessous                              |
| État        | texte libre : `à faire`, `en attente de David`, `suspendu avec le tuteur`… |

| Lettre | Type                   |
| ------ | ---------------------- |
| V      | bug visible            |
| L      | bug latent             |
| M      | code mort              |
| C      | commentaire périmé     |
| D      | décision produit       |
| T      | RGPD                   |
| E      | vérification à l'écran |

Une ligne close est barrée et datée, jamais effacée :

```
- ~~L9 · bug latent · PDF · … · à faire~~ · clos le 2026-11-25 (preuve verte)
```

_Vérifié le 2026-12-08._

## Les trois preuves

Une preuve dit si l'écart est **encore vrai**. Elle est rouge tant qu'il l'est, verte quand il a
disparu.

| Forme                                            | Rejouée | Verte quand                                                        |
| ------------------------------------------------ | ------- | ------------------------------------------------------------------ |
| `preuve : test tests/ecarts/<f>.test.ts [› nom]` | oui     | au moins un test joué, tous verts                                  |
| ``preuve : commande `…` ``                       | oui     | la commande sort en 0 (lancée par `sh` à la racine, 2 min au plus) |
| `preuve : à la main`                             | jamais  | (décision de produit, papier RGPD : fermée à la main)              |

- **Test de preuve** : il affirme le comportement **attendu**, donc il est rouge aujourd'hui. Il
  vit sous `tests/ecarts/`, que seul le projet vitest `ecarts` joue (`vite.config.ts`, présent
  seulement quand `ECARTS_PREUVES=1`) : ni la CI, ni `test:server`, ni `test:changed` ne le voient.
  `› nom` retient les tests dont le nom complet contient ce mot entier (`V3` ne trouve pas `V35`) ;
  sans nom, tout le fichier (`› V35` retient aussi un test nommé « V35 bis »). Un test de preuve est du code : il arrive par une branche et une PR.
  À la correction de l'écart, le test devient un test ordinaire, à côté du code corrigé.
- **Commande** : pour ce qui se lit sans test (`test -f …`). Sortie 126 ou 127, ou commande
  tuée : preuve cassée, pas un rouge. ⚠️ Une négation peut être verte à tort : `! grep -q x f`
  sort en 0 si `f` n'existe plus (grep sort en 2). Toujours affirmer d'abord ce qui doit exister :
  `test -d src/lib && ! grep -rq "<nom>" src/lib`.
- **Écart qui demande une vraie base** (RLS, fonction SQL, trigger) : le projet `ecarts` n'a pas
  de base, donc la preuve est une **commande sur un marqueur**. Le test vit dans
  `tests/integration/ecarts-<domaine>.test.ts`, en `it.fails`, et son nom porte le marqueur
  « écart L82 » ; la ligne du registre dit
  `` commande `f=tests/integration/ecarts-<domaine>.test.ts; test -f "$f" && ! grep -q "écart L82" "$f"` ``.
  Tant que l'écart est vrai, `it.fails` est vert en CI ; à la correction il devient rouge, et la
  PR qui corrige retire `.fails` et le marqueur. ⚠️ Un `it.fails` est vert dès que son corps lève,
  quelle qu'en soit la raison : la sonde tourne dans un `beforeAll`, le corps ne porte qu'une
  affirmation, et un **témoin** (test ordinaire, même geste sur un cas permis) l'accompagne. La
  commande ferme aussi la ligne si le test est renommé ou supprimé sans correction : ne retirer
  le marqueur qu'avec `.fails`. Même
  principe que les écarts E, marqués dans les specs de `e2e/verifs/`.
- **Écart qui demande un navigateur** (composant monté, réactivité d'un store) : le projet
  `ecarts` tourne sous Node, donc même forme que pour la base. Le test vit à côté des tests de
  composants (`src/**/__tests__/ecarts-<domaine>.svelte.test.ts`, projet `client`), en
  `it.fails`, avec le marqueur « écart L41 » dans son nom, un témoin et une seule affirmation ;
  la ligne du registre porte la même commande sur ce fichier. Avant de le commiter, le jouer une
  fois sans `.fails` (sur une copie) et lire le message : il doit échouer sur l'affirmation, pas
  sur le montage (lot coquille, 2026-11-27).
- **Chaque preuve est jouée seule**, l'une après l'autre : un vitest par preuve, limité aux tests de
  son nom, 2 min au plus (comme les commandes). Au délai, elle est tuée avec tous ses processus et
  dite cassée (« arrêtée au délai »), les autres gardent leur verdict. Avant (L249), un seul test
  qui bouclait faisait perdre toutes les preuves par test de la nuit.
- **Preuve cassée** : délai dépassé, fichier absent, aucun test de ce nom, fichier qui ne se charge pas, commande
  introuvable. Une ligne n'est **jamais** fermée sur une preuve cassée ; elle sort à part dans le
  bilan, à réparer.

_Vérifié le 2026-12-08._

## Commandes

```bash
pnpm ecarts                    # les écarts ouverts, par type
pnpm ecarts rejouer            # rejoue les preuves, affiche le bilan, n'écrit rien
pnpm ecarts rejouer V35 L9     # seulement ceux-là
pnpm ecarts rejouer --barrer   # barre en plus les lignes à preuve verte (sauf « en attente de David »)
pnpm ecarts rejouer --json=<f> # écrit en plus le bilan dans <f>, pour un script
pnpm ecarts ajouter V --domaine mathAST --constat "…" --preuve "à la main" [--etat "en attente"]
pnpm ecarts lancer [<lot>…] [--essai]   # range, réserve, ouvre une session par lot (voir plus bas)
```

- `ajouter` donne le numéro : le suivant du plus grand jamais donné pour la lettre, lignes closes
  et ligne « Derniers numéros » comprises (les écarts fermés avant le registre n'y ont pas de
  ligne). Ne jamais écrire un numéro à la main. **Ajouter depuis le dépôt principal, après
  `git pull --rebase`**, et commiter aussitôt : deux branches qui ajoutent chacune de leur côté
  donneraient le même numéro (le conflit sur « Derniers numéros » le montre au merge).
- La ligne ajoutée va sous la dernière ligne de la liste ; le reste du fichier ne bouge pas.
- `rejouer --barrer` et `ajouter` modifient le registre sans commiter : c'est un commit de doc,
  direct sur `main`.

### `pnpm ecarts lancer` : plusieurs lots en parallèle

Pour lancer plusieurs `/prendre-lot` à la fois sans que David ait rien à faire (décision du
2026-12-05). Code : `scripts/ecarts/lancer/` ; git et tmux : `scripts/lots/effets.ts`, commun avec
`pnpm outils lancer`.

1. **Ranger d'abord.** S'il y a des écarts à ranger sur `origin/main`, la commande ouvre une
   fenêtre tmux `ecarts-rangement` (Claude, Remote Control, `/prendre-lot --ranger`), attend que
   `main` n'ait plus rien à ranger (lecture toutes les 20 s, 15 min au plus), puis ferme la
   fenêtre. Au-delà de 15 min, elle ferme la fenêtre, lance quand même et prévient David
   (`pnpm prevenir geste`) ; les écarts restants attendent le rangement suivant. L'attente ne
   vérifie qu'une chose : chaque écart ouvert est cité dans `ecarts-lots.md` ; le choix de sa
   place reste celui de la session.
2. **Réserver** les lots nommés, ou les premiers lots libres jusqu'à 6 en cours, avec les règles
   de la skill : un seul lot mathAST (tableau mathAST, ou « mathAST » dans les Notes), lot sauté
   si ses Notes **commencent** par « attend » (le mot plus loin dans la note ne compte pas), `formatdate` seulement quand aucun autre lot n'est en
   cours ou libre (un lot libre qui « attend » le retient aussi). Un commit de `docs/wip/ecarts-lots.md` construit sur `origin/main`, poussé
   avant tout travail ; le dépôt principal n'est jamais touché.
3. **Ouvrir** pour chaque lot le worktree `../ubumaths-wt-ecarts-<lot>` (branche
   `fix/ecarts-<lot>`) et une fenêtre tmux `ecarts-<lot>` (session `main`) : Claude, Remote Control,
   `/prendre-lot <lot>`. La skill reconnaît le lot déjà réservé et le worktree créé : elle ne range
   pas et ne réserve pas. La fenêtre s'ouvre en `zsh -ilc` (`lancementZsh`,
   `scripts/lots/commandes.ts`) : sans `-i`, `~/.zshrc` n'est pas lu, `SUPABASE_ACCESS_TOKEN` manque
   et le MCP Supabase de la session répond « Unauthorized » (L240).

`--essai` montre les écarts à ranger, les lots choisis et les commandes, sans rien écrire.

- Le bilan a quatre parties : preuves vertes, preuves cassées, toujours ouverts, à la main.
  `rejouer` sort en 0 même avec des preuves rouges ou cassées : c'est le bilan qui le dit.
- `--json=<fichier>` : une ligne par écart rejoué (`id`, `outcome` parmi `green`, `red`, `broken`,
  `manual`, `detail` s'il y en a un). C'est ce que lit la [tâche de nuit](tache-de-nuit.md), qui
  rejoue les preuves chaque nuit, barre les vertes et pousse le commit sur `main`.
- Avant de barrer, le registre est relu : une ligne ajoutée pendant le rejeu n'est pas perdue,
  une ligne fermée ou dont la preuve a changé entre-temps n'est pas barrée.
- Registre mal formé (champ manquant, type qui ne va pas avec la lettre, identifiant en double) :
  la commande s'arrête en nommant la ligne. Sorties : 0 fait · 1 registre absent ou mal formé,
  ajout refusé, `rejouer <id>` sur un identifiant inconnu ou déjà clos · 2 usage.

Code : `scripts/ecarts/` (`logique.ts` décide, `index.ts` lance, `lancement.ts`
borne une preuve dans le temps), tests `scripts/__tests__/ecarts.test.ts` et
`ecarts-lancement.test.ts`.

_Vérifié le 2026-12-08._
