---
rubrique: claude
couvre:
  - '.claude/skills/**'
verifie: 2026-12-08
---

# Les marches à suivre de Claude (skills)

Ce que tu peux taper dans Claude Code sur ce projet, et quand. Les fichiers eux-mêmes sont des
consignes pour l'agent : `.claude/skills/<nom>/SKILL.md` pour les skills du projet (versionnés),
`~/.claude/skills/<nom>/SKILL.md` pour tes skills personnels (hors dépôt, valables dans tous tes
projets, voir [en bas](#skills-personnels-hors-dépôt)).

Un skill ajouté ou modifié n'est vu qu'**au démarrage d'une session** : `/clear` ou nouvelle session.

## En clair

### Ce que ça fait

Un **skill** est une marche à suivre écrite pour Claude : quand David tape `/<nom>` ou dit une
phrase qui y correspond, Claude charge ces consignes et suit la démarche du projet au lieu
d'improviser. Le projet en a 16 (dans le dépôt, donc partagés par toutes les sessions), et David
en a un personnel, `llm-council`, valable dans tous ses projets. Cette doc dit, pour chacun, ce
qu'il fait et quand le taper.

Exemple : après un `/clear`, David tape `/reprendre doc-en-clair`. Claude ne relit pas tout le
journal du chantier, seulement son bloc « Reprendre ici », vérifie qu'il dit vrai (worktrees,
PR), résume en cinq lignes l'état et la prochaine action, puis enchaîne si rien n'attend David.

### Comment s'en servir

**David** :

- tape le skill qui va avec ce qu'il veut faire : `/prendre-lot` pour les écarts, `/reprendre`
  et `/relancer` autour d'un `/clear`, `/couvrir-niveau`, `/series-chapitre`, `/automatismes`…
  pour le contenu ; les familles de skills sont décrites plus bas ;
- dit « note-le dans le skill » quand un goût ou un refus revient (le Shtam, par exemple) ;
- lance lui-même toute écriture en production que prépare un skill (`--publier`, SQL dans
  Supabase).

**Claude** :

- suit un skill dès que la demande y correspond, même sans la commande tapée ;
- met cette doc à jour dans la même PR qu'un skill ajouté ou changé ;
- sait qu'un skill modifié ne sera vu qu'à la session suivante.

### Les décisions et pourquoi

- **Des skills plutôt que des commandes** : les quatorze anciennes commandes ont été retirées le
  2026-10-10 ; aucune n'avait servi en 60 jours, et plusieurs prescrivaient des gestes devenus
  faux.
- **Une seule porte par sorte de travail** : `/prendre-lot` pour tous les écarts (depuis le
  2026-12-04), `/prendre-outil` pour les outils manquants ; deux sessions ne prennent pas le même
  travail.
- **Les skills légers tournent sur un modèle moins cher** (`relancer`,
  `menage-contexte` en Sonnet, `exporter-session` en Haiku). Pas `reprendre` : elle enchaîne sur
  le travail, qui se ferait alors sur ce modèle.
- **La production reste à David** : aucun skill n'y écrit seul, sauf `db:migrate` aux 4 conditions
  de `CLAUDE.md` ; `trier-nuit`, lancé par une
  tâche planifiée, ne merge jamais.

### Ce qu'on pourrait améliorer

- **Les dix premières décisions d'architecture** (ADR 0001 à 0010) ont été reconstruites de
  mémoire le 2026-09-28 : une date ou une nuance peut être fausse, et rien ne dit qu'elles ont
  été vérifiées depuis.
- **Le skill personnel `llm-council`** n'est pas dans le dépôt : il n'existe que sur le Mac de
  David, et une autre machine ne l'aurait pas.

---

## `domain-modeling` — le vocabulaire et les décisions

Fait vivre deux fichiers :

- **[`CONTEXT.md`](../../CONTEXT.md)** — le glossaire : un terme, un sens, les termes bannis.
- **[`docs/adr/`](../adr/README.md)** — tes décisions figées, une fiche chacune, avec ce qui a été écarté.

Le skill se déclenche **tout seul** quand la discussion touche au vocabulaire ou à une décision
d'architecture. Taper `/domain-modeling` le force.

### Les trois moments

**1. Au démarrage d'une fonctionnalité (phase 0)**

```
/domain-modeling je veux que les élèves puissent rendre une fiche en photo
```

Claude relit le glossaire et les ADR du sujet, puis pose un **tour de questions numérotées**, chacune
avec sa recommandation :

```
❓ Q1 — « Rendre » : nouvelle notion, ou étape de l'affectation existante ?
➡️ Étape de l'affectation : couvre aussi les élèves inscrits en retard (ADR 0005).

❓ Q2 — Élève archivé : peut-il rendre une fiche reçue avant sa sortie ?
➡️ …
```

Tu réponds (« Q1 oui, Q2 non »). Les termes tranchés entrent dans `CONTEXT.md` au fil de l'eau, puis
vient le tour suivant. Quand plus rien n'est ouvert, Claude le dit et **attend ton feu vert** avant de
coder.

**2. Quand un mot flotte, en cours de route** — rien à taper. Un terme ambigu (« publier », « la
compétence ») ou banni → Claude demande lequel tu veux dire. Une description que le code contredit →
Claude montre la contradiction au lieu de te suivre.

Pour trancher un mot à froid : « on appelle ça comment ? », « ajoute _X_ au glossaire ».

**3. Quand tu tranches quelque chose d'important** — si la décision est difficile à défaire,
surprenante sans contexte et issue d'un vrai choix, Claude propose : « je l'écris en ADR ? ». Tu peux
aussi le demander : « note ça en ADR ».

Si Claude re-propose un jour une option écartée par un ADR, il doit le dire (« contredit l'ADR 0001,
parce que… ») ; c'est toi qui rouvres ou non.

### Ce que tu relis toi-même

- `CONTEXT.md` : c'est **ton** glossaire. Une définition fausse → le dire, tu fais foi.
- Les fiches de `docs/adr/` : les dix premières (0001 à 0010) ont été reconstruites à partir des
  mémoires de Claude le 2026-09-28 — une date ou une nuance peut être à corriger (non vérifié le 2026-12-08).

---

## `doc-a-jour` — la doc suit le code, dans la même PR

Se déclenche quand `pnpm docs:check-a-jour --depuis origin/main` signale une doc à mettre à jour,
avant d'ouvrir une PR qui touche du code couvert (en-tête `couvre:`), ou quand tu demandes de
remettre une doc d'accord avec le code. Il fait relire le diff passage par passage, vérifier chaque
symbole cité dans le code, et sinon écrire `Doc-inchangée: <raison>` dans un commit. Pour une zone
encore sans doc (liste `trous` de `scripts/doc-a-jour.config.ts`), il fait écrire la doc **d'abord**.

---

## `shtam` — écrire et relire les articles du Shtam

Se déclenche **tout seul** dès qu'on parle d'un article du Shtam (titre, chapô, chute, vrai du faux,
illustration) ; `/shtam` le force. Il renvoie à la charte (Compendium §IX) et au format
([shtam-articles.md](shtam-articles.md)), et garde ce qu'ils ne disent pas :

- **tes goûts** : le mot à deux sens proposé en tête de chaque lot, les titres en deux propositions
  qui se répondent, les chapôs compréhensibles sans l'article ;
- **tes refus** : absurde sans logique, personnification, sujet trop abstrait, Czar rattaché à la
  Russie ;
- **la relecture** : pas de commit pendant les allers-retours ; à ta validation, journal + commit +
  vérifs locales + push direct sur `main` (ta dérogation, pour le Shtam seulement).

Un goût nouveau ou un refus qui se répète → le dire (« note-le dans le skill »).

---

## `fiches-exercices` — créer les fiches d'un thème pour un niveau

Se déclenche dès qu'on demande une fiche d'exercices (technique, applications, ou un thème pour un
niveau) ; il refuse de travailler sans **grade** et **thème** précisés.

- **Avant tout travail**, il interroge la base de production en lecture seule : si les deux fiches
  (technique et applications) existent déjà pour ce niveau et ce thème, il s'arrête et te demande
  quoi faire.
- Il suit la démarche de [fiches-exercices.md](fiches-exercices.md), modèle par tâche compris.
- Rien n'est écrit en production sans ton accord (`--publier`).

## `couvrir-niveau` — couvrir un niveau en modèles de questions

Se déclenche sur « couvre le CE1 », « complète les modèles de 6e », « quels points du niveau X
n'ont pas de modèle » ; il refuse de travailler sans **niveau**.

- Il suit la démarche de [couvrir-un-niveau.md](couvrir-un-niveau.md), tirée du chantier du CP :
  relevé en lecture seule, vérification de l'existant contre les bornes, classement des points
  sans modèle, **proposition des outils qui manquent** (nouveaux blocs, gestes de réponse, en
  chantiers à part), lots avec phase 0 (page à cocher), migration nœud + tag, relecture dans
  `/dev/modeles`, publication.
- Rien n'est écrit en production par lui : `create-questions --publier` et la publication, c'est
  toi qui les lances.

## `idees-rubrique` — une rubrique d'ailleurs par session

`/idees-rubrique <niveau> <rubrique>` (ou « prends la rubrique fonctions de Seconde ») : la session
réserve la rubrique dans [idees-ailleurs-repartition.md](../wip/idees-ailleurs-repartition.md), puis
reprend les idées d'exercices d'une autre plateforme pour compléter nos modèles. Elle fait le relevé
dans le code source, la phase 0 avec toi, le gros lot (modèles neufs et variations de modèles publiés,
réservés eux aussi), la relecture dans `/dev/modeles` et la publication.

- Plusieurs sessions tournent en même temps, une par rubrique. C'est la démarche du chantier
  `ensembles-2de`, appliquée à n'importe quel niveau.
- Jamais le nom de la plateforme dans un commit (le hook le refuse), une branche ou une PR.

## `automatismes` — un bloc des automatismes du lycée

`/automatismes` seul : la session te liste les blocs des automatismes du lycée (libres, pris, publiés) et
te demande lequel prendre (`/automatismes proportions` le prend directement). Elle le mène ensuite comme
le bloc « calcul numérique et algébrique » : 2de, 1re et Tle d'un coup, relevé ligne du BO par ligne,
questions de structure et phase 0 avec toi, points ⚙ et renvois, un gros lot, relecture dans
`/dev/modeles`, publication. Elle ne s'arrête que là où il te faut trancher ou écrire en prod.

## `chapitres-niveau` — les modèles de chapitre d'une année

`/chapitres-niveau <niveau>` (ou « crée les modèles de chapitre de la 1re spé ») : la session refait pour un
autre niveau ce qui a été fait pour la Terminale spécialité. Elle relève les modèles de chapitre et les points
du programme en prod, puis te soumet deux choses à valider : le découpage de l'année (ordre, titres, durées,
renommages) et la répartition des points entre les chapitres (la rubrique du BO, plus des exceptions). Elle
écrit le SQL qui crée les modèles, que tu passes toi-même dans Supabase, puis la migration qui relie les points
aux modèles. Elle finit par le journal d'année, où `/series-chapitre` prend ensuite les chapitres dans l'ordre.

## `series-chapitre` — le bloc « Je vérifie que j'ai compris » d'un chapitre

`/series-chapitre <niveau> <chapitre>` (ou « fais les séries du chapitre X ») : la session refait pour un
autre chapitre ce qui a été fait pour « Quantifier le hasard » en 1re spé. Elle te soumet quatre choses à
valider : le découpage (parties, groupes, types), la composition de chaque série (page à cocher), la
phase 0 des modèles qui manquent (surtout Cours et Méthodes) et leur relecture. Elle génère ensuite le
fichier des séries (dans `scripts/series/chapitres/`), le simule contre la prod et l'essaie en local. C'est toi qui
lances l'écriture en prod (`creer-series-chapitre.ts --publier`), qui enregistre les séries, les rattache
au modèle de chapitre et les publie dans les chapitres de classe qui lui sont liés.

Les pièges rencontrés sont à part, dans [series-chapitre-pieges.md](series-chapitre-pieges.md), rangés par étape :
la session lit la section au début de l'étape, et y ajoute ses leçons en fin de chapitre (2026-12-22).

## `objectifs-chapitre` — les objectifs d'un chapitre et leurs questions

`/objectifs-chapitre <niveau>` (ex. `1spe`) prend le prochain chapitre libre de l'année ; `/objectifs-chapitre
1spe-derivation` prend celui-là. Pour en mener plusieurs de front, `pnpm objectifs lancer 1spe` ouvre jusqu'à trois
sessions, chacune sur son chapitre ; [`objectifs-lots.md`](../wip/objectifs-lots.md) dit qui fait quoi. La session
refait pour un autre chapitre ce qui a été fait pour le second degré de 1re spé. Elle te soumet la liste des
objectifs, puis leurs deux paquets de modèles (« M'entraîner » et « Me tester »), la relecture des modèles neufs,
et enfin le retrait des séries que les objectifs remplacent. Tu lances les écritures en prod :
`publier-lot.ts`, `creer-objectifs-chapitre.ts` et `retirer-series-remplacees.ts` (dans `scripts/objectifs/`),
chacune après une simulation. Skill à part de `/series-chapitre` (décision du 2026-12-27) : il passe après elle.

## `reprendre` — repartir d'un chantier après un `/clear`

`/reprendre <sujet>` (ou « reprends », « on en était où ? ») : la session retrouve le journal
`docs/wip/<sujet>-progress.md` (d'après l'argument, sinon le worktree ou la branche, sinon elle te
liste les chantiers actifs) et n'en lit **que le bloc « Reprendre ici »**, puis te dit en 5 lignes
l'état, la prochaine action et ce qui t'attend. Un journal sans bloc en reçoit un au passage.
Si rien ne t'attend et que le bloc dit vrai, elle enchaîne sur la prochaine action sans demander
ton go ; sinon elle pose la question et s'arrête. Elle tourne sur le modèle de la session : un
`model: sonnet` dans son en-tête vaudrait jusqu'à ton message suivant, donc aussi pour le travail
enchaîné (décision du 2026-12-22).

Le but est d'économiser des tokens : une session qui s'étire sur plusieurs PR relit tout son
historique à chaque message. Après chaque merge, la session met le bloc à jour et te propose
`/clear` + `/reprendre <sujet>` (règle de `CLAUDE.md` § Worktrees, 2026-10-19).

## `relancer` — préparer le `/clear`

`/relancer` (ou « prépare le /clear ») : avant de vider la session, elle vérifie que tout ce qui
compte survit au `/clear` : travail du chantier commité et poussé (worktree et dépôt principal,
sans pousser les commits d'une autre session), PR et CI notées, serveurs de la session arrêtés,
bloc « Reprendre ici » relu et réécrit s'il ment (un seul titre, numéros de PR vérifiés), journal
commité. Puis elle te donne les deux lignes à taper, `/clear` et `/reprendre <sujet>` : Claude ne
peut pas lancer lui-même ces commandes de l'interface. En **Sonnet**.
Créée le 2026-10-29.

---

## `prendre-lot` — la seule porte pour traiter les écarts

`/prendre-lot` (ou « prends un lot », « traite les écarts ») dans une session neuve, pour **tous**
les écarts du registre, E des vérifications à l'écran compris. Elle lit
[`docs/wip/ecarts-lots.md`](../wip/ecarts-lots.md), où chaque écart ouvert est à une seule place ;
elle **range** d'abord les écarts neufs (ouverts au registre, absents du fichier), puis prend le
premier lot libre, le **réserve** par un commit poussé avant tout travail et ouvre son chantier
(`ecarts-<lot>` : worktree, branche, journal). `/prendre-lot <nom>` pour choisir toi-même. Elle
refuse de prendre un lot quand six sont déjà en cours, ou un deuxième lot mathAST. À la fin du
lot elle l'écrit « fait » et te propose `/clear` puis `/prendre-lot` pour le suivant ; un lot
interrompu se reprend par `/reprendre ecarts-<lot>`. Créée le 2026-11-28, seule porte depuis le
2026-12-04.

## `trier-nuit` — le tri du matin

Ouverte par la tâche de nuit, en fin de nuit, quand il y a des tests rouges ou des preuves
d'écarts cassées nouveaux (au plus 15) : session `trier-nuit-<date>`, tmux, Remote Control. Elle
lit `pnpm nuit`, rejoue chaque rouge seul (jamais WebKit), le classe (défaut du test, vrai défaut,
rouge de charge, question), corrige les tests sans changer l'attendu, inscrit les vrais défauts au
registre, écrit la section de la nuit dans `docs/wip/trier-nuit-progress.md`, ouvre la PR et te
prévient. **Elle ne merge jamais** (tâche planifiée). `/trier-nuit` à la main trie la dernière nuit.
Créée le 2026-12-06 ; doc : [tache-de-nuit.md](tache-de-nuit.md) § « Tri du matin ».

## `prendre-outil` — un lot d'outils manquants

`/prendre-outil <lot>` (ou « prends un lot d'outils » ; `pnpm outils lancer` ouvre la session d'elle-même) :
comme `prendre-lot`, mais pour les outils « À faire » de [`docs/wip/outils-manquants.md`](../wip/outils-manquants.md).
Elle lit [`outils-lots.md`](../wip/outils-lots.md), réserve le lot s'il ne l'est pas (`pnpm outils reserver <lot>`,
réservation poussée avant tout travail), ouvre le chantier `outil-<lot>` (worktree, branche `feat/outil-<lot>`,
journal) et mène les outils un par un : phase 0, tests, PR.

## `classiques-chapitre` — les grands classiques d'un chapitre

`/classiques-chapitre <lot>` (ou `pnpm classiques lancer`, trois sessions à la fois) : écrit les fiches « Grands
classiques » et « Pour aller plus loin » d'un chapitre du lycée. Elle lit [`classiques-lots.md`](../wip/classiques-lots.md),
réserve le chapitre, part de la liste du niveau **que tu as validée**, fait rédiger et vérifie, puis ouvre la PR ;
l'écriture en prod (`pnpm classiques:creer <dossier> --publier`) reste à toi. Créée le 2026-12-24.

## `exporter-session` — la conversation en Markdown

`/exporter-session` (ou « exporte la session ») : relit la transcription de la session en cours
(`~/.claude/projects/<dossier>/<session>.jsonl`) et en écrit une version Markdown lisible dans
un dossier `session-transcripts` sous `docs` : tes messages et les réponses de Claude, sans sorties de commandes ni
rapports d'agents. Elle tourne en **Haiku** et prend l'identifiant de la session en cours, jamais « la
transcription la plus récente » (une autre session parallèle l'emporterait).

---

## Les commandes du projet : retirées le 2026-10-10

Les quatorze commandes de `.claude/commands/` (`/feature`, `/fix`, `/pr`, `/check`…) ont été retirées.
Aucune n'avait été lancée en 60 jours, et plusieurs prescrivaient des gestes devenus faux : `/pr`
lançait l'ancien `check:fast`, qui meurt sur le tas V8, et `/check` enchaînait `check`, `lint` et `build`.
Le déroulé de référence est dans [CLAUDE.md](../../CLAUDE.md) et
[git-workflow.md](git-workflow.md) ; il suffit de dire ce qu'on veut (« corrige ce bug », « ouvre la PR »).

Elles restent dans l'historique git (`git log --diff-filter=D -- .claude/commands`) si l'une
devait revenir.

---

## `menage-contexte` — alléger `CLAUDE.md` et la mémoire

`/menage-contexte` (ou « fais le ménage dans CLAUDE.md / la mémoire ») : la session traite
**toujours les deux ensemble**, pour voir aussi les doublons entre eux. Elle mesure (plafonds :
`CLAUDE.md` 15 Ko, `MEMORY.md` 10 Ko), repère les liens morts, les mémoires non indexées, les
projets marqués clos, les chemins cités qui ont disparu, puis lit les deux fichiers et te propose
une liste numérotée : archiver, fusionner, raccourcir, déplacer. **Elle ne touche à rien avant ta
réponse**, ne supprime jamais une mémoire sans ton « oui » sur ce fichier, et ne retire jamais une
règle de `CLAUDE.md` (elle en déplace seulement le détail ou le pourquoi). Elle
tourne en **Sonnet** pour ce tour ; l'application se fait au tour suivant.

---

## Skills personnels (hors dépôt)

Installés dans `~/.claude/skills/`, ils ne sont ni versionnés ni partagés : seul ton compte les voit,
dans tous tes projets. Pour en installer un, donner à Claude le lien du dépôt : il lit le `SKILL.md`
en entier avant de le copier.

### `llm-council` — passer une décision au crible de cinq conseillers

Installé le 2026-10-21 depuis [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council)
(méthode « LLM Council » de Karpathy). Que des consignes, aucun script.

- **Le lancer** : `/llm-council`, ou « council this », « pressure-test this », « stress-test this »
  suivi d'une vraie décision à enjeu (pas une question à réponse unique).
- **Ce qu'il fait** : lit `CLAUDE.md` et la mémoire pour le contexte ; cinq conseillers répondent en
  parallèle (le contradicteur, les principes premiers, l'expansionniste, le regard extérieur, le
  pragmatique) ; cinq relecteurs jugent leurs réponses anonymisées ; un président rend le verdict
  dans le chat (accords, désaccords, angles morts, recommandation, première action).
- **Coût** : **11 agents** par conseil. Le skill ne fixe aucun modèle ; suivant `CLAUDE.md`
  § Quand utiliser un agent, la session passe `model: sonnet` aux conseillers et relecteurs, et
  réserve Opus au président.
- Ne remplace ni la phase 0 ni les ADR : une décision issue du conseil reste à trancher par toi.

---

Revérifiée en entier le 2026-12-08 (`verifie:`).
