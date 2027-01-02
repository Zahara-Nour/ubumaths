---
name: objectifs-chapitre
description: Donner à un chapitre ses objectifs (« je sais faire… »), chacun avec ses modèles de questions « M'entraîner » et « Me tester », de la liste validée par David à l'écriture dans le modèle de chapitre et au retrait des séries en double, comme pour le second degré de 1re spé. Prend un niveau (le prochain chapitre libre de l'année, réservé pour que plusieurs sessions travaillent en parallèle) ou un chapitre nommé. Utiliser quand David tape /objectifs-chapitre, dit « fais les objectifs du chapitre X », « chapitre suivant de 1re spé », « quels chapitres n'ont pas leurs objectifs », ou quand `pnpm objectifs lancer` ouvre la session.
---

# Les objectifs d'un chapitre

Modèle suivi : le second degré de 1re spé, 32 objectifs et 103 modèles neufs
([journal](../../../docs/wip/objectifs-chapitre-progress.md) : la liste, les paquets et les décisions y servent de
gabarit). Ce que fait le site : [cours-et-chapitres.md](../../../docs/systeme/cours-et-chapitres.md).
Pour écrire des modèles de questions, la démarche est celle de
[couvrir-un-niveau.md](../../../docs/pratiques/couvrir-un-niveau.md) ; ce skill ne la répète pas.

Je fais tout, sauf les **validations** (liste, paquets, relecture, retrait des séries) et les **écritures de
contenu en prod**, que David lance (`!`) après ma simulation verte.

## Règles fixées par David (2026-12-27), à ne pas rediscuter

**Les objectifs**

- Un **savoir-faire**, jamais une question de cours ; un énoncé clair pour un élève. Pas de nombre limité ; ne pas
  calquer les points du programme.
- **Un objectif ne promet que ce que la réponse de l'élève peut montrer** : le résultat, par n'importe quelle
  méthode. Choisir la méthode est un objectif à part. Donc jamais « sans le discriminant ».
- Un **approfondissement** du programme n'est jamais un objectif (`exigence = approfondissement`).

**Les deux paquets**

- « M'entraîner » (avec coup de pouce) et « Me tester » (sans). Un modèle peut être dans les deux. Pas de
  « sur-modèle » : l'objectif rassemble des modèles ordinaires.
- **« Me tester » : un modèle par type de question**, tous à réussir pour valider. Les types suivent les **erreurs
  possibles**, pas les méthodes (factoriser : a = 1, a ≠ 1, racine double, pas de racine). Souvent un seul.
- Même énoncé pour tous les cas d'un objectif (« Factorise, si c'est possible »), mêmes choix partout pour « choisir
  la méthode ». Usage du pilote : le titre non plus ne dit pas le cas (« Factoriser si possible : cas 2 »).
- Une **carte de cours** ne compte jamais dans « Me tester » : seules comptent les réponses que le site corrige.
- **Un modèle partagé** (autre chapitre, autre niveau, autre série) **ne se découpe ni ne se supprime sur place** :
  créer les nouveaux à côté.

**Les séries** : les objectifs remplacent celles qui font double emploi (second degré : les 6 Applications et
« Choisir une forme pour résoudre »). Restent Préparation, Cours, Méthodes, Démonstrations, « Pour aller plus loin » et
Bilans. Le retrait vient **après** les objectifs écrits, avec l'accord de David ; les séries ne sont pas supprimées.

## 0. Prendre le chapitre

Un lot = un chapitre = une session. [`objectifs-lots.md`](../../../docs/wip/objectifs-lots.md) fait foi, **tel que
`pnpm objectifs` le lit sur `origin/main`** : le fichier du dépôt principal est souvent en retard d'une réservation. Argument :

- **un niveau** (`1spe`, `tspe`, `tcomp`, `1gen`, `2de`, `3e`… `6e`) → `pnpm objectifs reserver <niveau>` : il prend le
  prochain chapitre libre de l'année et le dit (« Réservé, poussé sur main : … ») ;
- **un lot** (`1spe-derivation`) → lire son état par `pnpm objectifs <niveau>` :
  - libre → `pnpm objectifs reserver <lot>` ;
  - pris, et son worktree `../ubumaths-wt-objectifs-<lot>` absent ou sans aucun commit ni fichier modifié → réservé pour cette
    session (par `lancer`, ou à la main ensuite) : continuer ;
  - pris, et du travail existe → demander à David si c'est bien ici qu'on le continue (ou `/reprendre objectifs-<lot>`) ;
  - fait → le dire, s'arrêter ;
- **rien** → `pnpm objectifs`, puis demander le niveau.

⛔ Jamais de travail sans réservation poussée, ni un autre chapitre à la place de celui qu'on a refusé.

1. Worktree `../ubumaths-wt-objectifs-<lot>`, branche `feat/objectifs-<lot>` (déjà là si la session vient de `lancer`),
   journal `docs/wip/objectifs-<lot>-progress.md` avec « Reprendre ici », au premier commit. Tout y va, liste et paquets
   compris : le dépôt principal sert à toutes les sessions.
2. En prod (MCP, lecture seule), **tous** les modèles de chapitre du sujet, avec leurs classes liées
   (`chapter_template_instantiations`, `is_detached = false`), documents, séries, objectifs. ⚠️ **Il peut y en avoir
   deux** : au second degré, les PDF et les classes de David étaient sur l'ancien, les séries sur le nouveau. Plus
   d'un → le montrer à David **avant tout** et demander lequel reçoit les objectifs.
3. Modèle lié à des classes (« Notes » le dit) : les objectifs y arriveront **non publiés**. Le dire ; David les publie.

### Plusieurs sessions à la fois

- Six au plus, tous niveaux confondus. Questions à David : **une par message**, en commençant par le nom du chapitre ; `pnpm prevenir question`.
- **Un modèle de questions sert à plusieurs chapitres** : ne jamais modifier un modèle publié sans regarder si le
  chapitre d'une autre session s'en sert (lots « pris » du tableau).
- `db:migrate` pousse **toutes** les migrations en attente : celle d'une autre session attend → s'arrêter et le dire.
- Verrous partagés (types, Supabase local) : exit 2 = attendre.

## 1. La liste des objectifs (validation 1)

- Lire les points reliés au modèle de chapitre (`chapter_template_points`), le BO
  (`src/lib/server/programmes/transcriptions/`) et les séries du chapitre.
- Proposer la liste **numérotée, en groupes** (4 à 7 objectifs chacun : ce sont les titres repliables de l'élève).
- Vérifier que chaque point **exigible** est couvert, et dire lesquels ne le sont pas et pourquoi.
- Attendre la validation : une question sans réponse n'est pas tranchée.

## 2. Les paquets, groupe par groupe (validation 2)

- Inventaire en prod : modèles **publiés** du chapitre et des mêmes notions, **variations lues** (pas seulement les
  titres), et où chacun sert déjà (séries, autres chapitres, `grades`).
- Pour chaque objectif : « M'entraîner » et « Me tester », id court, ce qui est **à créer** ou à découper.
- Un modèle dont les `grades` n'ont pas le niveau du chapitre ne se prend pas sans le dire.
- Une validation par groupe ; l'écrire dans le journal avec sa date.

## 3. Les modèles à créer (validation 3 : relecture)

- Un dossier par groupe : `scripts/questions/<niveau>-objectifs-<chapitre>-<groupe>/`. Fichiers nommés par
  objectif, `O<n><lettre>-<sujet>.json` : l'étape 4 en dépend.
- Démarche, erreurs prévues, coups de pouce, sondes, essai local : couvrir-un-niveau.md § 5 à 8 et
  [enonces-redaction.md](../../../docs/pratiques/enonces-redaction.md). `pool` n'est jamais montré à l'élève : un
  choix de mots s'écrit en bloc `choix`.
- Pas de tableau dans une proposition de choix : il est coupé à droite sur téléphone. Le remplacer par une phrase.
- Graphique dans une proposition de choix : coupé à droite sur téléphone. Le mettre dans l'énoncé (« Graphique 1, 2, 3 »),
  l'élève choisit le numéro. Ligne Python d'une quarantaine de caractères : coupée aussi, la couper en deux instructions.
- Sonde de largeur : une formule hors de l'écran (ou d'une tuile basse) n'est pas dessinée, la mesure rend 0 à tort. Écran
  haut, tuile agrandie, et l'éprouver d'abord sur un défaut connu (`docs/wip/questions/objectifs-2de-statistiques/largeur.ts`).
- Tableau de signes : au-delà d'une valeur il défile sur téléphone, c'est voulu ; `largeur.ts` l'ignore. Dans une expression à
  coefficients tirés, « −1x » et « 1t » passent les specs : écrire le cas 1 à part (`{{if:k==1|…}}`).
- PR de plus de 20 000 lignes : `pnpm pr:merger` la refuse (HTTP 406) ; `gh pr merge <n> --merge` une fois la CI verte.
- Tableau de relevés dans un énoncé : l'écrire en hauteur ; en largeur, la 4e valeur est cachée sur téléphone.
- Tableau de valeurs d'une fonction, en largeur : quatre valeurs au plus avec des négatifs. Le mesurer :
  `docs/wip/questions/objectifs-3e-fonctions/largeur-enonce.ts <port> <dossier>`.
- Tableau d'effectifs dans un énoncé : le mettre en colonne ; en ligne, il est coupé à droite sur téléphone. Vérifier aussi
  les tableaux croisés à longs libellés.
- Nuage dans un bloc `courbe` : chaque point de `points:` doit porter un nom (`A(2 ; 5)`).
- `\substack` s'affiche en rouge, specs vertes : écrire « à gauche de a », « à droite de a ». Pas de `\frac` en exposant :
  illisible sur téléphone, écrire `/` ; `1/n` seul y redevient une fraction, écrire `1{/}n`.
- α est refusé comme borne d'une réponse `answerKind: intervalles` : poser un choix d'intervalles. Dans un tableau de
  variations, `middle` efface les flèches (specs vertes) : donner la valeur dans une phrase, « De plus, f(a) = … ».
- `\times` et toute commande collés à une lettre (`\timesm`) s'affichent en rouge, specs vertes : mettre une espace.
- Bloc `solide` : `centre` n'accepte qu'une face, pas un triangle (passer par un milieu et un rapport) ; ne pas nommer H
  un projeté dans un cube ABCDEFGH.
- Message d'erreur prévue : le juge réécrit ses formules (`$[AB]$`, `$(Oz)$`, `$n+1$`) et la spec rougit ; dire la chose en mots.
- « Résous dans ℝ » est refusé par la garde de rédaction : écrire « Les solutions de l'équation … sont les réels x = … + 2kπ et
  x = … + 2kπ » (sinus et cosinus de Tle spé).
- Point isolé d'une courbe : deux morceaux ouverts et `points: A(a ; y)` ; l'intervalle `[a ; a]` est refusé.
- Bloc `trig` : `angles` s'affiche tel quel (« 8π/12 », « π/1 ») : donner des fractions réduites. Deux égalités à
  fractions sur une même ligne se chevauchent sur téléphone : une étape par égalité.
- Réponse d'au moins 6 chiffres sans espace jugée mal écrite (`unoptimal_form`) : garder des résultats plus petits. Al-Kashi
  sur une seule ligne est coupé à droite sur téléphone : dire l'étape en phrase.
- Réponse à arrondir : finir l'`eval` par `;a3` (3 décimales), sinon la bonne réponse montrée à l'élève est la fraction exacte.
- Bloc `associer` : au moins 3 étiquettes, sinon refusé (ajouter « ni l'une ni l'autre »). L'avertissement orange « termes hors de
  la fenêtre » d'une courbe échappe à la sonde (L284) : regarder chaque variation à l'écran.
- Programme `python-a-ecrire` : aucune spec possible. Jouer solution, variantes et programmes faux dans le navigateur, avant
  publication : `docs/wip/questions/essai-python-du-lot.ts`.
  Il attend `for k in range(n):` dans la solution ; sinon, écrire ses variantes à la main dans une copie. Lignes courtes
  (noms brefs) : une ligne longue est coupée sur téléphone.
- Fonction Python avec du hasard : le juge repart de la graine 0 à chaque essai. Mettre le seuil ou la probabilité en paramètre et
  prévoir des essais « toujours gagné » et « toujours perdu », sinon un programme faux passe.
- Bloc `courbe` : fixer `fenetre_y`, sinon la courbe peut être écrasée ; solutions à lire espacées d'au moins 2 ; pas
  d'asymptote en x = 0 (cachée par l'axe).
- Courbe de x³ : donner un grand pas en y (`1 ; 10`), sinon la grille serrée devient un fond gris, specs vertes.
- Objectif qui reprend des modèles d'un autre chapitre : `creer-objectifs-chapitre.ts` refuse tout le fichier tant qu'ils sont en
  brouillon ; prévoir leur publication avant l'étape 4.
- Plage avec un pas (`50..150;50`) : le pas est ignoré, specs vertes ; écrire la liste `50|100|150`.
- « Donne une fraction irréductible » : interdire par une condition (`mod(…) != 0`) les tirages au résultat entier.
- Expression longue avant `=?` : coupée sur téléphone ; la nommer (`A = …`, puis `A = ?`).
- Choix mélangés : ni « la première » ni « la deuxième » dans une correction ; citer la proposition.
- Somme de chiffres calculée dans une correction : les zéros disparaissent (« 7+2 » pour 702) ; l'écrire en mots.
- Contre-exemple écrit par l'élève : accepter aussi 0 et les négatifs s'ils conviennent, avec une spec pour chacun.
- Bloc `courbe` : pas d'apostrophe dans `nom=` (`d'` refusé) : `d_1`, `d_2`. Variable `e` réservée (nombre d'Euler) : autre lettre.
- Variable calculée par `eval` : la placer après celles dont elle dépend.
- Variable `i` réservée aussi (nombre complexe) : un tableau de cas `{{if:i==0|…}}` tombe toujours sur le dernier.
- Bloc `barres` à lire à l'unité : `valeurs: oui`, sinon la hauteur est illisible ; au plus 7 bâtons, la dernière étiquette est coupée au-delà.
- Escalier à construire (`construire 3`) : u₁, u₂, u₃ doivent rester bien séparés à l'écran (pente de 2/3 et u₀ loin du point
  fixe). `docs/wip/questions/essai-du-lot.ts` joue ce geste au clavier, la boîte à moustaches à construire, les points à placer, le bloc `associer`, et les
  signes et flèches d'un tableau de variations.
- Une fois l'`id` écrit dans le JSON, ne plus relancer le script qui l'a généré (il efface l'`id`) : corriger le JSON.
- Formule suivie de « . », « , » ou « : » en bout de ligne : la ponctuation passe seule à la ligne sur téléphone (V443) ; finir la phrase
  par un mot. Deux fractions dans une même colonne de coordonnées se chevauchent : une seule par vecteur.
- « : » seul en début de ligne sur téléphone : espace insécable devant, posée par script sur les textes, jamais sur `title` ni
  `rangement` (chemin du nœud introuvable, lot refusé) : `insecable`, `docs/wip/questions/objectifs-3e-puissances/commun.py`.
- Guillemet « » » seul en début de ligne sur téléphone : lier les guillemets à leur mot par une espace insécable
  (`docs/wip/questions/objectifs-2de-tableaux-croises/commun.py`).
- Après une formule, l'espace insécable ne retient ni « € » ni « km » : écrire l'unité en lettres (« euros »).
- Photos en délai dépassé : toute écriture sous `scripts/questions/` recharge le serveur de dev. Finir d'écrire, puis photographier.
- Arrondi au dixième : interdire par une condition les tirages au résultat entier ou exact (« 15 », « ≈ 4,5 » avec cos 60°).
- Essai local refait après correction : `create-questions.ts --mettre-a-jour --publier`, sinon l'écran montre l'ancien texte.
  La consigne d'exercice (`exercise_instruction`) n'est pas mise à jour (V449) : la vérifier en base.
- Deux nombres autour de « : » dans une correction (« Exactement 4 : 3 échecs ») se lisent comme un rapport : écrire une phrase.
- Liste de valeurs `$a$ ; $b$` : le « ; » passe seul en début de ligne, même avec une espace insécable ; l'écrire dans la formule (`$a\,;$`).
- Phrase finie par `\ldots$.` : quatre points à l'écran ; ôter le point final.
- Correction qui réduit une fraction : `= …` seulement si `gcd(n,d)>1`, sinon l'élève lit « 7/11 = 7/11 ». Heure « 7 h 30 » : espaces
  insécables. Graduation `1/n` d'un graphique : éviter n = 3, 6, 7, 9 (l'axe affiche 0,111111).
- `rangement` : le point doit être sur le nœud choisi ou sur sa notion, sinon tout le lot est refusé (tangente avec exponentielle :
  « dérivée », pas « Dérivation > tangente »). Test de la migration : `-t <horodatage>` seul ; le nom entier saute tout, code 0.
- Une réponse juste écrite autrement est refusée par défaut (`bad_form`), specs vertes. Énoncé sans forme imposée → `acceptDecimal`
  sur la case (0,5 pour 1/2 ; David, 2026-12-31) ; réponse avec e, ln ou √ → `form: off` et `spaces: off`. Contrôler le lot et les
  modèles repris : `pnpm tsx scripts/questions/sonde-ecritures.ts --dir <lot>`, puis `--chapitre <fichier>` ; « 0 écritures essayées » ne prouve rien.
- Réponse en inégalité (`x < 3/2`) : « x < 1,5 » est refusé (`bad_form`). Tirer des bornes non décimales (tiers, sixièmes, septièmes, neuvièmes).
- Droite graduée à représenter : `essai-du-lot.ts` ne joue pas ce geste ; `docs/wip/questions/objectifs-3e-equations/droite.ts` le joue au clavier.
- Bloc `associer` avec des traits à relier : traits faux au verso des flash-cards (V448) ; prendre `geste: étiquettes`.
- Virgule seule en début de ligne après une formule (énumération) : passer en liste à puces. « On a … : formule. » : la formule va
  sur sa propre étape.
- Conditions sur les tirages : viser au moins 10 % de tirages valides.
- Fonction affine : « + 0 » et « 1x » disparaissent à l'affichage, la phrase qui les cite devient fausse ; écrire ce cas à part.
- Droite à tracer : `essai-du-lot.ts` ne sait pas la jouer ; `docs/wip/questions/objectifs-3e-fonctions-affines/essai-tracer.ts`.
- Preuve « rouge sans la migration » de rangement : retirer **tout** le SQL actif (garder les commentaires, donc le rollback) ;
  couper le premier bloc `do` seul laisse les tests verts.
- Solutions d'une inéquation en vert sur l'axe (`sur [… ; …]`) : faire dépasser l'intervalle de la fenêtre, sinon un point plein au bord
  laisse croire que les solutions s'y arrêtent. Nombre calculé par `eval` dans un énoncé à décimaux : `;d`, sinon il sort en fraction.
- Briques Python du lot : un nom de fichier propre au lot (pas `commun.py`), sinon l'import d'un autre lot prend le mauvais module.
- Droite graduée au pas de 0,05 ou 0,01 : sans `labels:`, ses nombres s'affichent en fractions (17/5), specs vertes ; écrire les étiquettes.
  Point à placer : `essai-du-lot.ts` ne joue pas ce geste ; `docs/wip/questions/objectifs-6e-nombres-decimaux/placer.ts` le joue.
- Problème à prénoms ou à lieux : tirer aussi les noms, sinon la bonne réponse est toujours la même personne.
- Choix de formes : un rectangle est un parallélogramme, un disque une ellipse ; écrire « un parallélogramme sans angle droit »,
  « une ellipse aplatie ».
- Variable décimale, même calculée depuis une autre : `{{eval:x;d}}` partout, sinon l'élève lit « 3/2 cm » ; nombre calculé hors d'une
  formule : il sort avec un point, le mettre entre `$`. `sonde-ecritures` n'essaie rien sur une réponse en π : la tester à la main.
- Cylindre coupé par un plan qui contient l'axe : ne pas nommer O et O' sur la figure, le bord de la section barre les lettres.
- Deux rangements mergés ensemble : chaque session attend l'autre. Demander à David l'accord pour les deux, puis `--include-all`.
- Brouillons créés par David, migration de rangement, puis relecture dans `/dev/modeles` : donner les adresses.
  Voir **moi-même** à l'écran le plus de modèles possible, et dire combien ne l'ont pas été.
- Migration de rangement : relire la dernière migration appliquée juste avant de merger. Une autre session en a appliqué une
  plus récente → horodatage neuf (fichier et fixture), pour rester dans l'ordre.
- Horodatage déjà pris par une autre session, à la seconde près : `pr:merger` refuse. `pnpm migration:horodatage`, renommer le SQL, la
  fixture et le nom écrit dedans, rejouer le test.
- `pr:merger` peut finir sans merger (coupure réseau, « Rien n'est mergé ») : lire l'état `MERGED` avant d'écrire la suite au journal
  sur `main`, sinon conflit avec la PR.
- « : » juste après une formule : même avec une espace insécable, il passe seul à la ligne sur téléphone ; finir par un point
  et commencer une phrase. Point seul après une case suivie d'une unité : écrire l'unité en lettres.
- Division posée : `essai-du-lot.ts` sait la jouer. Sur téléphone, sa grille défile à droite dès 4 chiffres ou des décimales :
  comportement du site, pas un défaut du modèle.
- Programme en blocs à assembler : `essai-du-lot.ts` ne sait pas le jouer ; le demander à David à la relecture.
- Image d'un point ou d'une figure à construire : `docs/wip/questions/objectifs-3e-vecteurs/essai-translation.ts` ; `essai-du-lot.ts` joue le point
  seul et la flèche à tracer depuis un point imposé.
- Photos et essais en parallèle : deux navigateurs au plus par serveur de dev ; à huit, les pages ne répondent plus et tout échoue à tort.
- `pr:merger` retire le worktree : en rouvrir un pour que David crée les brouillons, les `id` s'écrivent dans les JSON.
- Titre déjà pris à la même difficulté, même pour une autre année (modèle voisin de Tle spé) : `create-questions.ts` refuse tout
  le lot ; choisir un autre titre dès l'écriture.
- Sessions en parallèle : deux migrations générées à la même seconde ont le même horodatage. Avant de commiter, comparer avec
  `ls ../ubumaths*/supabase/migrations` ; collision → renommer le fichier, la fixture et l'horodatage écrit dedans.
- `db:migrate` refusé (« inserted before the last migration ») : `pnpm db:migrate --dry-run --include-all`, vérifier que seule la
  nôtre est listée, puis `pnpm db:migrate --include-all`.
- PR de migration : le pre-push réclame `base-de-donnees.md` ; mettre dans un commit `Doc-inchangée: migrations de contenu, ni schéma
  ni accès modifiés`, sur une seule ligne d'au plus 100 caractères.
- David publie, lot par lot (`publier-lot.ts --publier`), après ma simulation de chacun.
  « Modification non enregistrée » peut être faux (L287) : seule compte la ligne « n/n publiés (statut relu en base) ».

## 4. Le fichier et l'écriture des objectifs

`scripts/objectifs/chapitres/<GRADE>-<chapitre>.json`, forme dans `scripts/lib/objectifs-chapitre.ts`, exemple
[`1_SPE-second-degre.json`](../../../scripts/objectifs/chapitres/1_SPE-second-degre.json).

- Le **générer** (script jetable, dans le scratchpad) depuis les paquets validés, les ids des fichiers `O…` et ceux
  lus en prod ; jamais à la main. Contrôler que **chaque modèle neuf est utilisé** au moins une fois.
- `content` s'affiche en **texte brut** : ni `$`, ni LaTeX (« le signe de a »).
- `section` : « Les exercices » (David, second degré) ; la proposer. Tous les objectifs dans **une seule** section,
  sinon un groupe s'ouvre dans chacune et compte à part.
- `seriesRemplacees` : id et titre des séries à retirer à l'étape 5. Les ôter **aussi** de
  `scripts/series/chapitres/<…>.json`, sinon une relance de `creer-series-chapitre.ts` les rattacherait.
  Puis simuler ce script : le `titre` du modèle de chapitre y est parfois périmé.
- `pnpm tsx scripts/objectifs/creer-objectifs-chapitre.ts --fichier <f>` : 0 refus. PR (données seules : pas de
  revue), merge ; puis David lance la même commande avec `--publier`, depuis le dépôt principal à jour.
- Vérifier en base : nombre, groupes, ordre, section, 0 modèle non publié. Relancer sans `--publier` : « conformes ».
- Le modèle a **déjà** des objectifs → le script n'écrit rien et liste les écarts : ils se corrigent dans l'appli.

## 5. Le retrait des séries en double (validation 4)

- Avant : pour chaque série, rattachements ailleurs, copies dans des classes, évaluations.
- `pnpm tsx scripts/objectifs/retirer-series-remplacees.ts --fichier <f>` : lire « À retirer » **et** « Restent ».
- Bilans gardés : y chercher les modèles écartés des paquets à l'étape 2 (ln vu plus tard…) ; le Bilan les tire encore.
- Séries gardées : un modèle hors programme s'y juge sur les **variations que la série tire** (`variations`), pas sur le modèle entier.
  Corriger le fichier des séries, puis `creer-series-chapitre.ts --retoucher <id>,<id>` (simulation, puis David).
- Accord de David, puis il lance `--publier`. Une série déjà publiée dans une classe y **reste** : le script le dit.

## 6. Finir

- Donner l'aperçu : `https://www.chiph.re/dashboard/teacher/contenu/templates/<id>/apercu`, et dire franchement ce que
  je n'ai pas vu à l'écran.
- `objectifs-lots.md` : `fait (#PR, AAAA-MM-JJ)` dans « Pris par », ligne `status:` à jour. Journal du chapitre archivé.
  Commit de doc direct sur `main`.
- Un piège neuf : le fondre **ici**, à son étape, en une ligne, sans récit.
- Code touché dans `scripts/` : `check:incremental` **ne le vérifie pas** (hors de `tsconfig.json`) ; vérifier ses
  types par un `tsgo` ciblé.
- Puis écrire à David : « Bon moment pour `/clear`. Chapitre suivant : **`/objectifs-chapitre <niveau>`** ». Session ouverte par
  `lancer` : « Tu peux la fermer ; `pnpm objectifs lancer <niveau>` ouvre la suite ».
