---
rubrique: claude
couvre:
  - 'scripts/sauvegarde/**'
verifie: 2027-01-02
---

# La sauvegarde de nuit de la base

> Demandée par David le 2026-12-08, avant d'inscrire ses classes entières : de quoi retrouver la
> base après un piratage ou une erreur. Décisions : une sauvegarde **par nuit**, **sur le Mac mini
> seulement**, gardée **30 jours**, chiffrée par un mot de passe du **trousseau** ; une **répétition
> de restauration par semaine**, dans la base de test. L'offre gratuite de Supabase n'a aucune
> sauvegarde : celle-ci est le seul filet.

```bash
pnpm sauvegarde                     # l'état : sauvegardes gardées, dernière répétition
pnpm sauvegarde --lancer            # la sauvegarde du jour (ce que la tâche de nuit lance)
pnpm sauvegarde --lancer --essai    # tout le parcours sur la base LOCALE, dossier d'essai effacé à la fin
pnpm sauvegarde repeter             # rejoue la répétition sur la dernière sauvegarde
```

## En clair

### Ce que ça fait

Chaque nuit à 2 h, avant tout le reste de la [tâche de nuit](tache-de-nuit.md), le Mac mini fait une
copie complète de la base du site et la range, chiffrée, dans un dossier daté :
`~/Sauvegardes/chiphre/2026-12-31/`. La copie contient :

- la structure de la base et toutes ses données, comptes compris ;
- les réglages posés en dehors des tables du site (celui qui crée le profil d'un élève à son
  inscription, les règles d'accès aux fichiers) ;
- la liste des tâches automatiques de la base et celle des migrations déjà jouées ;
- tous les fichiers déposés (images des questions et des exercices, documents de chapitre…).

Elle ne fait que **lire** le site en ligne, jamais écrire. Aucun fichier en clair n'est gardé :
tout est chiffré au fil de la lecture.

Avant d'être gardée, la sauvegarde est **contrôlée** : elle doit contenir des comptes et des
profils, et ne pas avoir fondu depuis la veille. Les sauvegardes de plus de 30 jours sont ensuite
supprimées.

Une fois par semaine, la nuit fait en plus une **répétition** : elle ferme la base de test du Mac
mini au réseau, y remet la sauvegarde, compte les lignes de chaque table, les compare à celles de la
sauvegarde, puis reconstruit la base de test de zéro. Une sauvegarde qu'on n'a jamais restaurée ne prouve rien.

Exemple : l'essai du 2026-12-31 sur les vraies données a pris 2 min 38. 99 comptes, 314 tables,
104 104 lignes et 409 fichiers ont été sauvegardés (64 Mo chiffrés), puis 313 tables ont été
retrouvées à l'identique dans la base de test. La 314ᵉ, une table technique de Supabase, n'a pas pu
être rejouée, et le bilan l'a nommée.

### Comment s'en servir

**David** :

- range une fois le mot de passe du chiffrement dans le trousseau du Mac mini (§ Installation) ;
  sans lui, aucune sauvegarde n'est faite et la nuit le signale ;
- est prévenu sur son téléphone quand une sauvegarde échoue, paraît vide ou amputée, ou quand la
  répétition ne retrouve pas les mêmes nombres ; un rappel suit tous les 7 jours tant que ça dure ;
- lit l'état par `pnpm sauvegarde`, ou la ligne « Sauvegarde de la base » de `pnpm nuit` ;
- lance lui-même toute restauration sur le site en ligne. Claude ne le fait jamais.

**Claude** :

- ne lit jamais le contenu d'une sauvegarde et ne recopie aucun fichier hors de son dossier : ce
  sont les données d'élèves mineurs ;
- essaie un changement par `pnpm sauvegarde --lancer --essai`, qui sauvegarde la base locale de
  dev ; `--essai --prod` lit les vraies données et ne se lance que pour une raison dite à David ;
- ne touche pas au dossier `~/Sauvegardes/chiphre/`.

### Les décisions et pourquoi

- **Une sauvegarde par nuit** (David, 2026-12-08) : la perte acceptable est d'une journée.
- **Sur le Mac mini seulement** (2026-12-08), mot de passe **dans son trousseau seul** et **pas de
  Time Machine** (2026-12-31) : plus simple pour commencer. La copie hors de la machine est un
  chantier à part, noté dans [futurs-chantiers.md](../wip/futurs-chantiers.md).
- **30 jours de conservation** (2026-12-31) : assez pour remarquer un piratage discret, assez court
  pour qu'un compte supprimé ne traîne pas. C'est un engagement publié dans la
  [politique de confidentialité](<../../src/routes/(public)/legal/confidentialite/+page.svelte>) (§ 7).
- **La sauvegarde en premier dans la nuit** : les tests à l'écran durent des heures et ont déjà tué
  des nuits ; une nuit qui meurt ensuite a quand même sa sauvegarde.
- **Ménage strict à 30 jours** (décision de David, 2026-12-31) : chaque nuit, avant la sauvegarde,
  tout dossier de 30 jours et plus est supprimé, même si la sauvegarde du jour échoue ensuite, même
  si elle est coupée (`NUIT_SAUVEGARDE=non`). La politique de confidentialité promet 30 jours sans
  condition. Le prix : après 30 nuits d'échecs sans réaction, il ne reste aucune sauvegarde ; la
  panne est notifiée dès la première nuit.
- **Une sauvegarde suspecte est gardée, pas jetée** : après un effacement voulu (purge de fin
  d'année), c'est elle qui devient la référence de la nuit suivante, sans geste de plus.
- **La répétition dans la base de test existante** (David, 2026-12-31) : aucun service de plus sur
  une machine déjà chargée la nuit. Les données réelles y passent quelques minutes, puis la base est
  reconstruite de zéro.
- **La base de test est fermée au réseau avant de recevoir les données** (audit de sécurité du
  2026-12-31) : comme toute pile Supabase locale, elle publie son port sur toutes les interfaces de
  la machine, avec les identifiants par défaut de Supabase. La répétition arrête ses services, change tous ses mots de passe pour un mot de
  passe tiré au hasard, puis vérifie que l'ancien est refusé ; sinon elle ne restaure rien.

### Ce qu'on pourrait améliorer

- **Une seule copie, sur une seule machine** : Mac mini volé ou en panne, les sauvegardes et leur mot
  de passe sont perdus ensemble.
- **Le chiffrement protège une copie qui sortirait de la machine, pas un compte piraté** : tout
  programme lancé par David sur le Mac mini peut lire le mot de passe dans le trousseau sans
  qu'aucune fenêtre ne le demande.
- **Pendant la lecture, la base passe en clair par le journal de Docker** : la commande de Supabase
  lit la base depuis un conteneur, retiré à la fin avec son journal. Ce n'est pas un fichier gardé,
  mais ce n'est pas « jamais sur le disque ».
- **La restauration sur le site en ligne n'a pas encore sa commande** ni sa fiche pas à pas
  (maintenance, changement de toutes les clés, restauration, vérification, déclaration à la CNIL) :
  suite du chantier. La répétition prouve que la sauvegarde se restaure dans une base locale, pas
  encore dans un projet Supabase.
- **Les fichiers déposés ne sont pas remis** pendant la répétition : elle vérifie que l'archive se
  déchiffre et contient le bon nombre de fichiers par compartiment.
- **Une table technique de Supabase n'est pas rejouée** (`auth.one_time_tokens`) : la prod a une
  version de Supabase plus récente que la base de test. La liste peut s'allonger d'ici une montée de
  version de la CLI.
- **Hors de la base, donc hors sauvegarde** : les réglages du projet Supabase (connexion, e-mails,
  secrets) et les notes de cours, qui vivent dans le Drive du prof.

## Installation

À faire une fois par David, sur le Mac mini. La commande demande le mot de passe sans l'afficher,
puis sa confirmation ; il doit faire **16 caractères au moins** :

```bash
security add-generic-password -a chiphre -s chiphre-sauvegarde -w
```

Ensuite `pnpm sauvegarde` ne dit plus « Mot de passe absent du trousseau ». Rien d'autre à
installer : la tâche de nuit (`pnpm surveillance:installer`) lance la sauvegarde d'elle-même.

⚠️ **Changer ce mot de passe ne rechiffre pas les sauvegardes déjà faites** : elles restent lisibles
avec l'ancien seulement. Le noter avant de le changer.

Besoins de la machine : `gpg` (Homebrew), Docker démarré, la CLI Supabase connectée et le dépôt
principal lié au projet (`pnpm exec supabase login`, `pnpm db:link`), le `.env` du dépôt principal,
et `SUPABASE_ACCESS_TOKEN` exporté par `~/.zshrc`.

⚠️ **Le jeton Supabase ne se lit jamais dans le trousseau la nuit** : launchd ne lit pas `~/.zshrc`,
la CLI le cherche alors dans le trousseau, macOS demande une autorisation à l'écran et la lecture
attend jusqu'à son délai (nuits des 2027-01-01 et 02, « arrêtée au bout de 20 minutes », aucune
sauvegarde). La commande le demande donc à un zsh interactif (`envDeLaCli`, `jetonLu`) et ne le donne
qu'à la CLI Supabase ; sans jeton, elle échoue aussitôt en le disant.

## Ce que contient une sauvegarde

`~/Sauvegardes/chiphre/AAAA-MM-JJ/` (dossier et fichiers lisibles par David seul) :

| Fichier               | Contenu                                                                                                                                                                   | D'où                                               |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| `structure.sql.gpg`   | tables, fonctions, règles et droits de `public`                                                                                                                           | `supabase db dump --linked --keep-comments`        |
| `donnees.sql.gpg`     | les lignes de `public`, `auth`, `storage`, au format `COPY`, et les séquences                                                                                             | `supabase db dump --linked --data-only --use-copy` |
| `hors-public.sql.gpg` | déclencheurs du projet sur `auth` et `storage`, règles d'accès de `storage`                                                                                               | `SQL_HORS_PUBLIC`                                  |
| `taches.sql.gpg`      | une ligne `select cron.schedule(…)` par tâche `pg_cron`                                                                                                                   | `SQL_TACHES`                                       |
| `migrations.txt.gpg`  | l'historique des migrations jouées                                                                                                                                        | `SQL_MIGRATIONS`                                   |
| `fichiers.zip.gpg`    | tous les fichiers déposés, `<compartiment>/<chemin>`                                                                                                                      | API de stockage, clé de service du `.env`          |
| `manifeste.json`      | en clair : des **nombres** seulement (lignes par table, fichiers par compartiment, taille et empreinte de chaque fichier chiffré), et les noms des tables et des colonnes | calculé pendant la lecture                         |

À la racine, `repetitions.json` garde les 30 dernières répétitions.

- **Chiffrement** : `gpg --symmetric`, AES-256. Le mot de passe est lu dans le trousseau
  (`security find-generic-password -s chiphre-sauvegarde -w`) et passé à `gpg` par un descripteur à
  part, jamais dans les arguments ni dans l'environnement. Un fichier se relit à la main par
  `gpg --decrypt <fichier>`.
- **Au fil de l'eau** : la sortie de `supabase db dump` va droit dans `gpg`. Les lignes de chaque
  table sont comptées au passage (`CompteurDeLignes`) : les nombres du manifeste sont ceux de
  l'instant du dump, pas ceux de la prod un peu plus tard.
- **Un dump coupé n'est jamais une sauvegarde** : sans la ligne de fin de `pg_dump`, ou avec un code
  de sortie non nul, tout le dossier en cours est effacé et la nuit est en panne.
- **Dossier en cours** : `AAAA-MM-JJ.en-cours`, renommé à la fin. Un reste d'une sauvegarde tuée en
  route est effacé au lancement suivant.
- **Projet lu** : la base est celle du projet lié au dépôt principal ; les fichiers viennent de
  l'adresse du `.env`, qui doit être celle de ce même projet, sinon la sauvegarde s'arrête.

## Le contrôle

`controler` (`scripts/sauvegarde/regles.ts`) compare la sauvegarde à celle d'avant :

| Constat                                                       | Suite                   |
| ------------------------------------------------------------- | ----------------------- |
| aucun compte, ou aucun profil                                 | suspecte                |
| moins de 80 % des comptes, des lignes ou des fichiers d'avant | suspecte                |
| une table de 100 lignes au moins retrouvée vide               | suspecte                |
| une table disparue (retirée par une migration)                | rien                    |
| première sauvegarde                                           | seuls les deux premiers |

Une sauvegarde **suspecte** est gardée telle quelle, son manifeste dit pourquoi (`suspect`), le
ménage n'est pas fait, la répétition non plus, et la nuit est en panne.

## Le ménage

Au début de chaque lancement, avant la sauvegarde, les dossiers datés de **30 jours et plus** sont
supprimés (`dossiersPerimes`, `faireLeMenage`). Rien d'autre n'est touché dans le dossier. Le ménage
ne dépend ni de la sauvegarde du jour ni de la répétition ; `pnpm sauvegarde --menage` le fait seul
(la nuit le lance quand la sauvegarde est coupée). Limite : Mac mini éteint, rien ne tourne, donc
rien n'est supprimé avant son rallumage. Une répétition qui échoue est rejouée dès la nuit suivante
(`derniereJoueeReussie`).

## La répétition de restauration

Due quand la dernière réussie a 7 jours (`repetitionDue`), jouée juste après la sauvegarde :

1. Un marqueur `repetition-en-cours` est posé dans le dossier des sauvegardes. Il n'est retiré
   qu'une fois la pile reconstruite : s'il est encore là au lancement suivant (nuit tuée au délai,
   redémarrage), la pile est reconstruite avant tout, et le bilan le dit.
2. `scripts/pile-de-test.sh lancer …` prend le verrou `supabase-test` et prépare la pile de test.
   Verrou pris par une autre session : la répétition est **reportée** à la nuit suivante ; au bout
   de 14 jours sans répétition, c'est une panne.
3. Les empreintes des fichiers chiffrés sont comparées au manifeste.
4. **La pile est fermée** (`fermerLaPile`) : son empreinte est effacée (elle sera reconstruite de
   zéro à son prochain usage, même si la commande est tuée ensuite), tous ses conteneurs sauf la
   base sont arrêtés, chaque rôle qui peut se connecter reçoit un mot de passe aléatoire jamais
   écrit, les connexions ouvertes sont coupées, et une connexion avec le mot de passe connu doit
   être **refusée**. Tout le reste passe par `docker exec`, sans port ni mot de passe.
5. Dans un seul `psql` (`ON_ERROR_STOP`, rôle `postgres`, comme en prod) : `public` remis à nu, la
   structure, les objets hors `public`, les tables hors `public` vidées, puis les données.
6. Les lignes de chaque table sont comptées et comparées (`ecarts`), ainsi que le nombre de
   déclencheurs et de règles d'accès, de fichiers par compartiment, de tâches et de migrations.
7. La pile de test est **reconstruite de zéro** (`pile-de-test.sh reset`, six essais). Si elle ne
   l'est pas, le bilan le dit : elle contient encore les données restaurées, `pnpm db:test:reset`.

Preuve du 2026-12-31 : une sonde a interrogé la base de test par l'adresse Wi-Fi du Mac mini,
chaque seconde, pendant une répétition sur la prod. Elle a vu les 3 comptes de test avant, un mot
de passe refusé pendant la restauration, puis de nouveau les 3 comptes de test : jamais les 99
comptes restaurés.

Le mot de passe du chiffrement est relu par la restauration elle-même (trousseau ; fichier du
dossier d'essai pour un essai) : il ne traverse pas les autres commandes de la pile.

Deux adaptations, trouvées à l'essai sur la base d'aujourd'hui :

- **Les tables vides ne sont pas rejouées** (`FiltreDeTables`) : un `COPY` sans ligne demande quand
  même le droit d'écrire, que `postgres` n'a pas sur certaines tables de Supabase.
- **Une table de Supabase que la base de test ne peut pas recevoir n'est pas rejouée**
  (`tablesIncompatibles` : table absente, ou colonne de la prod inconnue ici) ; le bilan la nomme.
  Sauf `auth.users` et `auth.identities` : sans les comptes, la répétition est un échec.

Les messages d'erreur de `psql` ne gardent que leur ligne `ERROR`, sans la valeur qu'elle cite
(`masquerLaValeur`) : les lignes `DETAIL` et `CONTEXT`, et la fin de certaines lignes `ERROR`,
portent les données de la ligne fautive.

## Dans la tâche de nuit

La nuit lance `pnpm sauvegarde --lancer --json=…` depuis le dépôt principal, avant de préparer son
worktree, avec un délai de 150 minutes (plus long que la somme des délais internes de la commande), et relit le résultat (`readSauvegarde`,
`scripts/nuit/logique.ts`). Le bilan :

```
Sauvegarde de la base : 2026-12-31 : 99 comptes, 314 tables, 104104 lignes, 409 fichiers déposés, 64,2 Mo chiffrés
  répétition de restauration : sauvegarde du 2026-12-31 restaurée, 313 tables identiques ; pas rejouées (…) : auth.one_time_tokens
```

Un échec est une **panne** de la nuit (clé `sauvegarde`) : notifiée la première fois, rappelée tous
les 7 jours. Le message dit combien de rouges, jamais quoi. La sauvegarde n'est jouée ni en
`--essai`, ni quand `NUIT_ETAT` est posé (tests du script), ni avec `NUIT_SAUVEGARDE=non` (la nuit lance alors le ménage seul, `pnpm sauvegarde --menage`).

## Essayer

```bash
SAUVEGARDE_DOSSIER=/chemin/d/essai pnpm sauvegarde --lancer --essai
```

`--essai` : la **base locale de dev** et son stockage (`.env.local`), un mot de passe tiré au hasard
(gardé dans le dossier d'essai, effacé avec lui), un dossier `essai-…` effacé à la fin, la
répétition toujours jouée, ni ménage ni trace dans `repetitions.json`. `--essai --prod` : le même
parcours sur les vraies données, comme l'essai du 2026-12-31. `SAUVEGARDE_DOSSIER` : un autre dossier
que `~/Sauvegardes/chiphre`. Une seule sauvegarde à la fois (fichier `verrou`) : un essai lancé
pendant la nuit est refusé.

Code : `scripts/sauvegarde/` (`regles.ts` décide, `index.ts` lit, chiffre et écrit ; lus par le
typecheck), tests `scripts/__tests__/sauvegarde.test.ts` (règles) et `scripts/__tests__/nuit.test.ts`
(étape de la nuit).

_Vérifié le 2026-12-31 contre `scripts/sauvegarde/` et `scripts/nuit/`, par un essai complet sur la
base locale puis sur la prod en lecture seule. Le 2027-01-02, sous launchd : lecture du jeton, puis
de la structure de la base. Non vérifié : une nuit entière réussie sous launchd._
