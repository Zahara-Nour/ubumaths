---
rubrique: jeux
couvre:
  - 'src/lib/mathoux/**'
  - 'src/lib/server/mathoux/**'
  - 'src/lib/components/mathoux/**'
  - 'src/routes/(protected)/dashboard/student/chatterie/**'
  - 'src/routes/api/student/mathoux/**'
  - 'src/routes/(protected)/dashboard/teacher/gamification/mathoux/**'
  - 'src/routes/(protected)/dashboard/teacher/students/*/chatterie/**'
verifie: 2026-12-08
---

# Les Mathoux

> Revérifiée en entier le 2026-12-08 (`verifie:`). Spécification validée par David :
> [mathoux-conception.md § 9](../wip/mathoux-conception.md).

## En clair

### Ce que ça fait

Les **Mathoux** sont les chats du Docteur Faustroll. Chaque élève a sa **Chatterie**, une collection
de chats qui **dessine ce qu'il sait faire** : un Mathou par **notion** du programme (« Dérivation »,
« Fractions : calculs »…), de la **race** de la grande partie du programme dont elle fait partie
(19 races, de « le Noir de Nombrilie » à « le Tigré de Glitchistan »). Chaque Mathou a un nom propre
(« Tangentin » pour la dérivation). Ils sont muets : c'est le Palotin qui parle d'eux.

Un Mathou **naît et grandit avec le travail**, jamais au hasard ni par achat :

- **à découvrir** : une silhouette sans couleur, tant que l'élève n'a rien réussi sur la notion
  (pour lui donner un but) ;
- **chaton** : dès la première bonne réponse sur la notion ;
- **matou** : la moitié des points de la notion acquis (arrondie au-dessus : 3 sur 5) ;
- **grand matou** : tous acquis, avec couronne, fraise et bâton.

Le compte se fait **classe par classe**, et le Mathou prend le meilleur : une notion entièrement
acquise en 5e donne un grand matou, même si ses points de 4e ne le sont pas encore.

Ne comptent que les points du programme sur lesquels il existe au moins une question publiée :
sinon le Mathou ne pourrait jamais naître.

**Un Mathou ne rapetisse jamais.** Quand l'élève oublie (une question de la notion revient en
révision, ou un point acquis est perdu après des erreurs récentes), le Mathou **fait la sieste** :
yeux fermés, bonnet de nuit, « Zzz ». Une révision le réveille. La Chatterie couvre **tout le
parcours** de l'élève : à la rentrée, les Mathoux des années passées restent, et peuvent eux aussi
s'endormir. Chaque classe où une notion a été entièrement acquise lui vaut une **étoile**
(« ★ 2nde ★ 1ère Spé »).

**Ce qui rapporte des gidouilles** : la naissance (3), le passage à matou (5), à grand matou (10),
chaque étoile (5), une seule fois chacun, et **20 gidouilles au plus par 24 heures** pour la
Chatterie. Ce qui dépasse n'est pas perdu : il est versé les jours suivants.

**Ce qui coûte des gidouilles** : les **accessoires**, sur quatre emplacements. Sur la panse
(cœur, étoile, cocarde, blason…), au cou (ruban à grelot, nœud papillon…), sur les yeux (lunettes
rondes, monocle…), sur la tête (melon, béret, haut-de-forme…), de 10 à 40 gidouilles. Un accessoire
s'achète une fois et se porte par un seul Mathou à la fois ; le passer à un autre ou l'enlever est
gratuit. Pas de pelage à vendre : le pelage, c'est la race.

**Les nouvelles** sont annoncées une seule fois : en fin de série (Contrôle blanc, Course aux
nombres, Saisie, révisions), une carte sous celle du Palotin, avec l'animation du chat (« Un chaton est né à
la Chatterie : Pile-Poil ! », « Pile-Poil est devenu un grand matou ! », « Pile-Poil s'est
réveillé ! », « +8 gidouilles pour tes Mathoux. »). Sinon, c'est le Palotin qui les dit à la page
suivante, ou qui rappelle « 2 Mathoux font la sieste. », avec le lien « Aller à la Chatterie ».

Les chats sont **dessinés par l'appli** (pas des images) : un chat en forme de poire sur une
affiche jaune, qui respire, cligne des yeux et remue la queue, chaque race à son rythme. Rien ne
bouge si l'appareil demande de réduire les animations (les « Zzz » restent, immobiles).

**Le prof** voit la Chatterie de chacun de ses élèves, sans rien pouvoir y changer. **Ni le parent
ni l'admin** n'ont de page sur les Mathoux.

### Comment s'en servir

**L'élève** — entrée **« La Chatterie »** du menu :

1. En haut, les compteurs (« 7 Mathoux, 2 en sieste, 12 à découvrir »), puis une section par grande
   partie du programme, avec le nom de sa race en gris. Chaque Mathou montre son dessin, son stade,
   son nom, sa notion, ses étoiles, et « Fait la sieste » s'il dort.

<!-- capture: /dashboard/student/chatterie compte=eleve zone="li:has([aria-label='Décorer Scalairon'])" -->

![Un Mathou de la Chatterie sur téléphone : Scalairon, chaton du Produit scalaire, avec un cœur sur la panse et un nœud papillon, et le bouton « Décorer »](images/mathou-carte.webp)

2. **« Faire grandir »** lance un Contrôle blanc de 10 questions au plus sur la notion, une par
   modèle : d'abord les points perdus, puis ceux qui ne sont pas encore acquis, puis les autres.
3. **« Réveiller »** (Mathou endormi) mène aux révisions du programme si une question y est due,
   sinon à ce même Contrôle blanc ; dans ce cas « Faire grandir » disparaît, pour ne pas montrer
   deux boutons qui vont au même endroit.
4. **« Décorer »** ouvre une fenêtre à quatre rangées (Panse, Cou, Yeux, Tête) : chaque accessoire
   est dessiné sur ce Mathou, avec son prix et « Acheter », « Poser » ou « Retirer ». S'il manque des
   gidouilles, la fenêtre le dit (« Il te manque 12 gidouilles »). **Acheter demande le consentement
   parental**, comme la boutique ; poser et retirer, non.
5. Au Marché, l'onglet Boutique montre les accessoires sur un matou noir et mène à la Chatterie : on
   n'y achète pas.

Rien d'autre à faire : les Mathoux naissent et grandissent quand l'élève travaille.

**Le prof** — menu « Récompenses », onglet **« Mathoux »** : une carte par classe active, dépliée à
la demande ; par élève, « 7 Mathoux, dont 2 grands matous ». Un clic sur un élève ouvre **sa
Chatterie**, identique à la sienne, accessoires compris, sans les boutons. Les compteurs de la liste
peuvent avoir une séance de retard et ne montrent pas les siestes ; la Chatterie de l'élève, elle,
est à jour.

<!-- capture: /dashboard/teacher/students/5eed0000-0000-4000-8000-000000000001/chatterie compte=prof zone="section:has(li:not(.opacity-75))" -->

![La Chatterie d'un élève vue par le prof sur ordinateur : une grande partie du programme, ses Mathoux nés et ses silhouettes à découvrir, sans boutons](images/mathoux-vue-prof.webp)

### Les décisions et pourquoi

- **Une collection qui est la carte de ce que l'élève maîtrise** (David, 2026-10-18) : un Mathou
  ne s'obtient qu'en travaillant sa notion. **Aucun tirage, aucun achat de Mathou** : un tirage
  payable en monnaie serait une « loot box », interdite ou encadrée pour les mineurs dans plusieurs
  pays, et contraire à la règle d'or du Compendium (pas d'avantage mathématique qui s'achète). Le
  hasard reste aux cartes VIP, l'achat aux accessoires.
- **Le Palotin parle, les Mathoux se taisent** (2026-10-18) : une seule voix, pas de concurrence
  entre deux compagnons.
- **Seuils** chaton / moitié / tous, et **silhouettes visibles** (David, 2026-10-18).
- **Un Mathou ne rapetisse jamais ; oublier l'endort** (David, 2026-10-18) : perdre son chat serait
  une punition ; la sieste donne une raison de revenir réviser. Un point jamais tenté n'endort pas :
  il empêche seulement l'étoile.
- **Tout le parcours, une étoile par classe** (David, 2026-10-18) : le changement d'année ne vide
  pas la Chatterie.
- **La collection se recalcule** à chaque affichage depuis le travail déjà enregistré ; l'appli ne
  retient que ce que le calcul ne peut pas retrouver (meilleur stade, étoiles, sieste, gidouilles
  versées, accessoires).
- **Pas de nom donné par l'élève** : un texte libre écrit par un mineur demanderait de la
  modération. Les 135 noms propres ont été relus en partie par David le 2026-10-19, le reste accepté
  par défaut.
- **Plafond de 20 gidouilles par jour** (David, 2026-10-24) : les réussites sont corrigées dans le
  navigateur de l'élève, donc un élève habile pourrait en fabriquer.
- **Une nouvelle n'est annoncée qu'une fois** (2026-10-21), et **jamais après une évaluation** ni
  après des flash-cards : elle attend la page suivante.
- **Le prof regarde sans rien écrire** (2026-10-21) : sa visite « consommerait » les nouvelles que
  l'élève doit découvrir lui-même. Ses compteurs viennent de ce qui est retenu, pour rester rapides.
- **La gidouille retirée de la panse** (David, 2026-10-24) : la panse est devenue l'emplacement
  d'une décoration achetée.
- **Le dessin** : le « chat-poire bonhomme-digne » sur affiche jaune, choisi par David le
  2026-10-18 ; les accessoires, sur des planches de versions, en octobre.

### Ce qu'on pourrait améliorer

- **Seuls des niveaux du lycée avaient des questions rattachées au programme en octobre 2026** :
  ailleurs, la Chatterie dit « Aucune notion travaillable pour ta classe pour l'instant ». Elle se
  remplira avec le rattachement des questions, sans changer le code.
- **Renommer une notion fait perdre son nom propre au Mathou** (« le Mathou « Dérivation » ») tant
  que la liste des noms n'est pas mise à jour ; une partie des noms reste à relire.
- **Une nouvelle peut passer inaperçue** : si la Chatterie ou un autre onglet calcule entre la fin de
  la séance et sa carte, c'est lui qui la dit ; si la connexion coupe au mauvais moment, elle n'est
  jamais annoncée (le Mathou est bien sur la page).
- **Les compteurs du prof** ont une séance de retard et ne montrent pas les siestes.
- **Un Mathou endormi sans aucune question disponible sur sa notion** n'a pas de bouton
  « Réveiller » : il dort jusqu'à la prochaine révision due.
- **Hors programme pour l'instant** : les combats (réécriture de Navadra : chaque attaque serait une
  question de la notion du Mathou), quelques Mathoux rares gagnés par des efforts non notés
  (énigmes, Dépêches du Czar), des images dessinées à la place des dessins calculés.

## À quoi ça sert

Les **Mathoux** sont les chats du Docteur Faustroll : une collection que l'élève fait grandir **en
travaillant**. Un Mathou par **notion** de l'arbre des notions, de la **race** de sa **branche**
(19 races). Ils sont muets ; le Palotin les commente (voir [buddy-palotins.md](buddy-palotins.md)).

La collection se **calcule** à chaque affichage depuis l'acquisition des points et les badges de
révision espacée ; une **mémoire** (`student_mathoux`) retient ce que le calcul ne peut pas
retrouver : le meilleur stade atteint et les étoiles. **Un Mathou ne rapetisse jamais.**

_Vérifié le 2026-12-08._

## Règles

Comptent les points du programme de **tout le parcours** de l'élève : son niveau
(`profiles.grade`) **et ses niveaux antérieurs** (`grade_ancestors`, clôture transitive de
`grade_predecessors` ; complément de David, 2026-10-18). Seuls ceux qui sont non archivés,
rattachés à un nœud **et tagués par au moins un modèle de question publié**
(`question_template_points` → `question_templates.status = 'published'`) comptent : ce sont les
points **travaillables**. Un point tagué seulement par des brouillons ne compte pas : il donnerait
une silhouette impossible à faire naître (mesuré le 2026-10-18 : 269 points dans ce cas ; non vérifié le 2026-12-08).

Points travaillables par niveau en prod (2026-10-18, modèles publiés / tous les modèles) :
2de 13 / 27, 1re spé 16 / 78, Tle spé 2 / 90, Tle comp 1 / 57, Tle exp 0 / 49 ; aucun ailleurs (chiffres de prod, non vérifiés le 2026-12-08).

- **Notion d'un point** : son nœud s'il est une notion, le parent s'il est une sous-notion. Un nœud,
  une notion ou une branche archivés font ignorer le point.
- **Race** : rang de la branche dans l'ordre `position` des branches non archivées (0 à 18) ; le
  dessin (`MathouAvatar`, `mathou-races.ts`) en tire la couleur et le motif, modulo 19.
- **Stade** (`mathouGrowth`), calculé **niveau par niveau** sur les seuls points de ce niveau ; le
  stade calculé est **le meilleur** d'entre eux (`bestGrowth`) : un grand matou de 5e reste grand
  matou en 4e même si les points de 4e ne sont pas acquis. Le détail est dans `Mathou.byGrade`
  (points, acquis, stade par niveau, du plus ancien au plus récent). Le stade **affiché** est le
  meilleur du stade calculé et du stade mémorisé (voir « Mémoire ») :
  - aucune réussite → **à découvrir** (silhouette, pour donner un but) ;
  - au moins une réussite (`total_successes > 0` ou `last_success_at` non nul) → **chaton** ;
  - acquis ≥ la moitié des points travaillables, **arrondie au supérieur** (3 sur 5) → **matou** ;
  - tous acquis → **grand matou**. Une notion d'un seul point passe de chaton à grand matou.
- **Étoiles** : une par niveau du parcours où la notion est **entièrement acquise** (stade du
  niveau = grand matou), unies aux étoiles mémorisées, du plus ancien au plus récent
  (`Mathou.stars`). La page les montre avec le nom court de la classe (`starGradeLabel`,
  `GRADES[…].shortName`) : « ★ 2nde ★ 1ère Spé ».
- **Sieste** : au moins un point de la notion, **de n'importe quel niveau du parcours**, a le badge
  FSRS `a_renforcer` ou `a_remedier` (`computePointBadges`, une question taguée est due), **ou** un
  point de la notion est **perdu** (`isPointLost`, règle tranchée par David le 2026-10-18) : le
  seuil de réussites de son régime est atteint mais il n'est plus acquis (échecs récents) —
  régime `diversite` (`curriculum_points.regime_acquisition`) : `distinct_template_successes ≥ 2` ;
  régime `fluence` (répétition) : `total_successes ≥ 5` (seuils de `update_student_point_state`), et dans les deux cas des réussites
  sur au moins deux jours (`success_days ≥ 2`, ADR 0060) : un point réussi un seul jour n'a jamais été
  acquis, il n'endort pas. Un point
  **jamais acquis** (neuf, ou en apprentissage sous le seuil) n'endort pas : il empêche seulement
  l'étoile de sa classe. Un stade calculé sous le stade mémorisé n'endort pas à lui seul (un point
  nouvellement tagué le fait baisser sans oubli). Une silhouette ne dort jamais : elle n'est pas
  encore un Mathou. Le Mathou n'est jamais perdu ; une révision le réveille. `Mathou.dueForRevision`
  dit si une carte due est en cause (sinon, seul un point perdu l'endort).
- **Faire grandir** (v1.1, spec de David du 2026-10-18) : chaque Mathou **né** porte les lignes d'un
  **Contrôle blanc** (ex-« Entraînement ») sur sa notion (`Mathou.trainingItems`, `{ templateId, quantity: 1, delay }`) ; la page en fait le lien au rendu
  (`resolve('automaths/test')` + `?` + `trainingQuery`, encodé par `buildSeriesLink`, relu par
  `resolveTestLaunch` ; mode interactif). Il est fait des modèles **publiés**
  qui taguent les points de la notion, sur tout le parcours (`selectTrainingTemplates`) : d'abord
  ceux des points **perdus**, puis des points **non acquis** (jamais travaillés compris), puis des
  autres ; **au plus 10**, **une question par modèle** (un modèle qui tague plusieurs points vient
  une fois, au rang du plus prioritaire). À priorité égale, les points sont servis tour à tour
  (ordre du parcours, puis id), les modèles d'un point par id. `trainingTemplateFrom` écarte un
  brouillon ; durée = celle du modèle, 20 s sinon, 600 s au plus. Silhouette, ou
  notion sans modèle publié : `null`, pas de bouton. Avec 10 modèles aux noms longs et accentués, le
  lien fait environ 4 Ko (test : moins de 6 000 caractères) ; c'est pourquoi les données de la page
  portent les lignes et non le lien : pour 40 Mathoux de 10 modèles, 172 Ko de données avec les
  liens, 80 Ko avec les anciennes catégories (mesuré le 2026-10-18, avant l'ADR 0035 : une ligne
  par identifiant est plus courte encore).
- **Nom** (`mathouName`) : d'abord le **nom propre** de la notion (`mathou-noms.ts`, 135 noms,
  clé = nom de la notion comme dans la migration de seed, car les identifiants diffèrent entre la
  base locale et la prod) : « Tangentin » pour « Dérivation ». Relus en partie par David le
  2026-10-19, le reste validé par défaut (à revoir : [mathoux-noms.md](../wip/mathoux-noms.md)).
  Une notion hors table (renommée, nouvelle) garde un nom générique : premier mot terminé par -s
  ou -x → « le Mathou des Fractions : calculs » ; sinon, le genre ne se devine pas → « le Mathou
  « Dérivation » ». Renommer une notion fait donc perdre son nom propre : mettre la table à jour.
  L'élève ne nomme pas ses Mathoux en v1 (texte libre d'un mineur : modération).

Niveaux : en octobre 2026, seuls les niveaux du lycée avaient des questions taguées (donnée de prod, non vérifiée le 2026-12-08). Sans notion travaillable, la
Chatterie dit « Aucune notion travaillable pour ta classe pour l'instant » (le Compendium interdit
« niveau » à l'écran) ; elle se remplira avec
le tagage, sans changement de code.

_Vérifié le 2026-12-08._

## Mémoire (`student_mathoux`)

Spécification : [mathoux-conception.md § 9, « Changement d'année et oubli »](../wip/mathoux-conception.md).
Une ligne par élève et par notion : `best_stage` (chaton, matou, grand matou), `starred_grades`
(codes de niveau valides, 20 au plus, sans doublon : à la charge du serveur), `asleep` (la sieste
écrite par le dernier calcul, pour annoncer le réveil ; migration `20261021200000`),
`first_seen_at`, `updated_at` (trigger). Migration `20261017090200_mathoux_memoire.sql`.

- **Lecture** au client de l'élève, en parallèle du parcours (`readMathouMemory`) : l'élève lit ses
  lignes, le prof et l'admin celles de tous les élèves (policies `is_my_student` et
  `is_teacher_or_admin`). Une lecture en échec lève (la page dit « fermée »), sinon un
  Mathou rapetisserait à l'écran.
- **Mathou de la seule mémoire** : une notion mémorisée sans aucun point travaillable au parcours
  (modèles dépubliés, changement de voie) reste affichée à son stade, avec ses étoiles, sans
  sieste ; une notion ou une branche archivée la fait disparaître, comme pour les points.
- **Identité** : `loadMathouCollection` vérifie que l'élève demandé est l'utilisateur du client
  passé (`auth.getUser`) ; sinon il lève, avant toute écriture (audit de la PR 3).
- **Écriture** au client **service** seulement (`authenticated` n'a que SELECT), pour l'élève de la
  session, à la fin de chaque calcul (page et `GET /api/student/mathoux`), **seulement s'il y a du
  nouveau** (`memoryUpdates` : Mathou né sans ligne, stade ou étoile gagnés, sieste qui change
  dans un sens ou dans l'autre). La sieste n'est pas un acquis : la fusion garde celle du calcul
  qui écrit. Un Mathou **de la seule mémoire** (aucun point travaillable) garde sa sieste
  mémorisée : affiché sans sieste, il serait sinon annoncé réveillé à tort. Limites acceptées (rares, sans
  dommage) : en concurrence, la sieste est celle du **dernier** calcul qui écrit (un calcul parti
  avant un réveil peut réécrire « endormi » ; le réveil est alors annoncé une seconde fois au calcul
  suivant) ; un Mathou qui perd tous ses points travaillables puis les retrouve peut être annoncé
  réveillé. Une panne
  d'écriture est journalisée et ne change pas l'affichage.
- **Jamais en baisse, même en concurrence** (`rememberMathoux`, `src/lib/server/mathoux/memory.ts`) :
  les lignes neuves partent en **un** insert groupé `ON CONFLICT DO NOTHING` (toutes les colonnes
  dans chaque ligne) ; une ligne existante — ou perdue au conflit, relue — se met à jour
  **conditionnellement** (`WHERE updated_at = <lu>`, comparer-et-échanger). Zéro ligne rendue :
  relecture, fusion (meilleur stade, union des étoiles), nouvel essai (3 au plus). Sans fonction
  SQL, c'est l'écriture sûre par PostgREST ; un Mathou qui grandit coûte une requête.
- **Gidouilles des étapes** (lot A des accessoires, décisions de David du 2026-10-24) : naissance
  +3, matou +5, grand matou +10, étoile +5, **une fois chacune**. `rewarded_stage` et
  `rewarded_grades` retiennent ce qui a été payé ; `pay_mathou_milestones(student, names)`
  (migration `20261024210000`, `service_role` seul) verrouille les lignes de l'élève, paie l'écart
  entre la mémoire et le payé, crédite `profiles.gidouilles` et écrit une ligne
  `gidouilles_activity` par étape (« Chatterie : naissance de Tangentin », « Chatterie : Tangentin
  devient matou », « Chatterie : Tangentin gagne une étoile » ; le nom vient de `names`, sinon de
  la notion, 80 signes au plus). Une ligne encore jamais payée paie tout ce qu'elle a atteint
  (rattrapage). **Plafond** (migration `20261024230000`, choix de David du 2026-10-24 après l'audit
  de #1689 : les réussites peuvent être forgées par l'élève, correction côté client) : **20
  gidouilles d'étapes sur 24 heures glissantes**, comptées sur les lignes « Chatterie : … » ; une
  étape qui ne tient plus attend entière (jamais coupée) et la ligne reste non payée pour elle, puis
  passe aux appels suivants. La ligne `profiles` de l'élève est verrouillée avant de compter : deux
  appels simultanés se suivent et ne dépassent pas le plafond à eux deux. Appelée par
  `loadMathouCollectionWithNews` (`payMathouMilestones`, `src/lib/server/mathoux/gidouilles.ts`)
  **après** l'écriture de la mémoire (le versement change `updated_at`), seulement si ce calcul a
  écrit ou si une ligne lue n'est pas payée (`StoredMathouMemory.paid`) : aucune requête dans le
  cas courant. La vue du prof ne verse jamais. Le total versé part dans les nouveautés
  (`MathouNews.gidouilles`) : « +8 gidouilles pour tes Mathoux. » sous la carte de fin de séance,
  ou seul pour un rattrapage (« Faustroll te verse 18 gidouilles pour tes Mathoux ! »), et dans
  la bulle du Palotin. La page Chatterie (`loadMathouCollection`) verse aussi mais n'annonce
  rien, comme pour les nouveautés détaillées : les gidouilles restent au journal des récompenses.
  Une panne est journalisée ; le versement est repris au calcul suivant.
  Preuve : `tests/integration/mathoux-gidouilles-etapes.test.ts`.
- **Export RGPD** : catégorie `gaming` de `/api/account/export`
  ([rgpd.md § 7.3](conformite/rgpd.md)) : `mathoux` (la mémoire, décoration, collier, lunettes et
  chapeau portés compris) et `mathou_decorations` (toutes les pièces achetées). Effacement : cascade depuis `profiles`.

Réveil d'un Mathou endormi par un point perdu **sans carte due** : le paquet Programme ne propose
que les cartes dues, donc « Réveiller » mène alors à l'**Entraînement** de la notion (« Faire
grandir »), dont les premières questions sont celles des points perdus (v1.1 ; avant, il attendait la
prochaine révision due). Sans Entraînement possible (aucun modèle publié lisible), pas de
« Réveiller » : le Mathou dort, une révision vide n'aurait rien à proposer.

_Vérifié le 2026-12-08._

## Code

| Fichier                                                                        | Rôle                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/lib/mathoux/collection-logic.ts`                                          | logique pure : stades, noms, regroupement, Entraînement « Faire grandir », phrases (importable au client)                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `src/lib/mathoux/mathou-noms.ts`                                               | les noms propres des Mathoux, par nom de notion                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `src/lib/mathoux/summary.ts`                                                   | schéma Zod du résumé `{ born, napping, toDiscover, news }`                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `src/lib/mathoux/news.ts`                                                      | logique pure des nouveautés (naissance, croissance, réveil, étoile) et leurs phrases                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `src/lib/server/mathoux/collection.ts`                                         | `loadMathouCollection(WithNews)` : les lectures, la logique pure, la mémoire, puis les nouveautés ; `readMathouCollection` : le même calcul en lecture seule (vue du professeur)                                                                                                                                                                                                                                                                                                                                              |
| `src/lib/server/mathoux/teacher.ts`                                            | `loadMathouxCountsByStudent` : Mathoux nés et grands matous par élève, d'après la mémoire (liste du professeur)                                                                                                                                                                                                                                                                                                                                                                                                               |
| `src/lib/server/mathoux/memory.ts`                                             | lecture (élève) et écriture (service) de `student_mathoux` ; rend les notions que l'appel a écrites                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `src/lib/server/mathoux/gidouilles.ts`                                         | `payMathouMilestones` : gidouilles des étapes (`pay_mathou_milestones`, client service)                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `src/lib/mathoux/decorations.ts`                                               | catalogue des décorations de panse, colliers, lunettes et chapeaux (clés, noms, prix recopiés de la base)                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `src/lib/server/mathoux/decorations.ts`                                        | `readOwnedDecorations` (RLS), `buyMathouDecoration`, `wearMathouDecoration`, `wearMathouCollar`, `wearMathouGlasses` et `wearMathouHat` (client service) ; `decoration-errors.ts` : refus → statut et phrase                                                                                                                                                                                                                                                                                                                  |
| `api/student/mathoux/decorations/{buy,wear,wear-collar,wear-glasses,wear-hat}` | `POST` élève : acheter (consentement exigé), poser ou retirer une décoration, un collier, des lunettes, un chapeau                                                                                                                                                                                                                                                                                                                                                                                                            |
| `src/lib/components/mathoux/`                                                  | `ChatterieRaces` (les Mathoux par race, `readOnly` pour le prof), `MathouAvatar` (SVG paramétré : race, stade, sieste, silhouette, décoration, collier, lunettes, chapeau), le dessin `mathou-dessin.ts`, les races `mathou-races.ts`, les décorations `mathou-decorations.ts`, les colliers `mathou-colliers.ts`, les lunettes et chapeaux `mathou-chapeaux-lunettes.ts` ; `ChatterieDecorer` (fenêtre « Décorer »), `MathouDecorationsShowcase` (vitrine du Marché) ; `MathouNewsCard` et `fetchMathouNews` (fin de séance) |
| `dashboard/student/chatterie/+page.{server.ts,svelte}`                         | la page ; `unavailable` si une lecture échoue                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `api/student/mathoux/+server.ts`                                               | `GET` élève : les compteurs et les nouveautés, pour le Palotin et la fin de séance                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `dashboard/teacher/gamification/mathoux/`                                      | onglet « Mathoux » du prof : élèves par classe, compteurs de la mémoire                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `dashboard/teacher/students/[studentId]/chatterie/`                            | la Chatterie d'un élève vue par le prof, en lecture seule                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

_Vérifié le 2026-12-08._

### Lectures et RLS

Tout est lu avec le **client de l'élève** (la mémoire comprise ; seule son écriture passe par le
client service). `grade_ancestors` est SECURITY INVOKER et lit
`grade_predecessors`, lisible par tous ; `curriculum_points` et `classification_nodes` sont
lisibles par tout utilisateur connecté ; `question_template_points` aussi, mais l'élève n'y lit que
les liens des modèles **publiés** (`20261219060937`) ; `student_point_state` et
`srs_card_stats` par l'élève lui-même et par le professeur (`srs_card_stats` : seulement depuis la
migration `20261021173000` ; avant, le prof ne lisait que les cartes des élèves à qui il avait
assigné un paquet). ⚠️ Un refus RLS rendrait une Chatterie
vide sans erreur : le cas « des points travaillables mais aucun nœud lu » est tracé
(`logger.warn`), et `tests/integration/mathoux-collection.test.ts` prouve qu'un élève lit sa
collection (parcours compris : un élève de Tle spé lit ses points de 1re spé) et qu'un autre élève,
même en passant l'identifiant du premier, n'en lit rien.

Une lecture en échec **lève** : la page affiche « La Chatterie est fermée pour l'instant », jamais
une collection vide.

_Vérifié le 2026-12-08._

### Coût

Quatre allers-retours (cinq s'il y a du nouveau à retenir) :

1. `grade_ancestors`, la mémoire et l'identité (`auth.getUser`, non comptée dans les 39 requêtes ci-dessous), en parallèle ;
2. une requête de points **par niveau** du parcours, en parallèle (239 points au plus par niveau
   en prod, non vérifié le 2026-12-08, alors que le parcours entier d'une Terminale dépasserait le plafond de 1 000 lignes de
   PostgREST) ;
3. en parallèle : les tags par un modèle publié (lots de 100 points, chaque lot lu par pages de
   1 000 lignes avec `.range()` ; la jointure rapporte aussi le statut et la durée du modèle,
   d'où « Faire grandir » sans requête de plus), l'arbre (branches et notions, environ 160 lignes) et les
   sous-notions référencées (lots de 100 nœuds) ;
4. sur les seuls points **travaillables**, en parallèle : les états de l'élève, et ses badges en
   une demande (`computePointBadges` → fonction `my_point_badges`, aux droits de l'élève). La vue
   du prof (`readMathouCollection`) lit à la place les badges de l'élève par l'ancien calcul
   (`computeStudentPointBadges` : tags des modèles publiés, comme l'élève, puis cartes, en lots de
   100).

Pour un parcours de Tle spé, mesuré en prod le 2026-10-18 (non revérifié le 2026-12-08) : 12 niveaux, 1 624 points rattachés,
440 nœuds, 31 points travaillables. Soit 1 + 12 + (17 + 1 + 5) + (1 + 1) = **38 requêtes**, plus 1 pour la mémoire ; l'écriture
n'ajoute rien quand rien n'a changé (le cas courant), 1 requête pour les naissances et 1 par
Mathou qui grandit.

Les tags sont lus par pages : un lot de 100 points peut dépasser 1 000 tags (14 au plus par point,
1 499 en tout en prod), et PostgREST tronquerait en silence. `my_point_badges` rend au plus une
ligne par point demandé, et `computePointBadges` lui envoie au plus 1 000 points par appel : pas de
troncature. ⚠️ `computeStudentPointBadges` (vue du prof) garde ce plafond latent sur ses lots de tags.

C'est trop pour `dashboard/student/+layout.server.ts`, qui tourne à chaque page de l'espace élève :
le Palotin demande donc le résumé **après l'affichage**, une fois par montage du widget
(`GET /api/student/mathoux`), et l'onglet le garde 10 minutes (voir
[Le Palotin, gardien de la Chatterie](#le-palotin-gardien-de-la-chatterie)). Mesure du
2026-12-18 (2de, base locale) : **48 appels** à la base par calcul depuis les badges en une demande
(81 avant). Journal : [badges-legers](../archive/wip/badges-legers-progress.md).

_Vérifié le 2026-12-18._

## Les dessins

Direction **AB3**, choisie par David le 2026-10-18 dans l'exploration graphique : le **chat-poire
bonhomme-digne**, panse nue (gidouille retirée par David le 2026-10-24), trait souple et aplats, posé sur une **affiche jaune**
(pastille arrondie, viewBox 200 × 200) avec une **auréole** derrière la tête. Le dessin porte son
propre fond : il se lit pareil en clair et en sombre.

- **Visage « juste milieu »** : yeux en amande à pupille fendue, paupière posée à plat, l'œil droit
  un rien plus couvert, sourcils courts (le droit à peine levé), bouche neutre au coin à peine
  relevé.
- **Stades** (`pearGeometry`) : le **chaton** attendrit par ses proportions (grosse tête, petite
  panse, grands yeux, pieds en dedans et dépareillés) ; le **matou** ; le **grand matou**, panse
  royale, solennel (paupières mi-closes), couronne, fraise et bâton dans une **gloire** rayonnante.
- **Sieste** : yeux fermés, bonnet de nuit rayé, lune, « Zzz » en traits ; le grand matou garde sa
  fraise, le bonnet remplace la couronne.
- **Silhouette** (« à découvrir ») : forme unie sable éteint, auréole en
  tirets ; aucune couleur de race (ni pelage, ni motif, ni auréole).
- **Races** (`mathou-races.ts`, noms validés par David le 2026-10-18, de « le Noir de Nombrilie »
  à « le Tigré de Glitchistan ») : 19 couples pelage + motif distincts — uni noir,
  tigré roux, smoking, pointes siamoises, arabesques rouges sur les flancs et au front (intérieur des oreilles et bout de la queue rouges) avec yeux vairons (bleu et cuivre, seule race aux yeux dépareillés : `eyesRight`), chartreux uni, écaille, tacheté,
  tricolore, arlequin (losanges), masque de bandit, marbré, fumé, van, chaussettes, bicolore,
  croissant de lune sur la panse, étoile au front, tigré argent. L'auréole varie (rouge
  de Steinlen, bleu nuit, vert bouteille, violet) pour le contraste avec le pelage.
- `mathou-dessin.ts` est pur (chemins et couleurs) ; `MathouAvatar.svelte` assemble. Les ids
  internes (découpes, dégradé du fumé) sont préfixés par `$props.id()`. Environ 8 Ko de SVG par
  instance au plus chargé (non vérifié le 2026-12-08).

### Animations

Décidées avec David le 2026-10-21 ([journal](../wip/mathoux-anim-progress.md), démo :
https://claude.ai/artifact/2FLaS3M52bNHzZtxkoKJK1). Tout est en CSS dans `MathouAvatar.svelte`,
sauf la transformation d'un stade à l'autre (image par image, `requestAnimationFrame`).

- **Au repos** (`animated`, vrai par défaut ; jamais en silhouette) : respiration, clignement, queue,
  oreille droite qui frémit ; vif chez le chaton, lent chez le grand matou (clignement à demi, gloire
  qui tourne en une minute) ; en sieste, respiration ample et « Zzz » qui montent. Gestes communs à
  toutes les races ; chaque race a son décalage (`--mathou-phase`), pour que la Chatterie ne respire
  pas en chœur. Partout où un Mathou s'affiche : Chatterie de l'élève, vue du professeur, annonce.
- **Réactions** (`reaction`, rejouée à chaque `reactionKey`) :
  - `apparition` (naissance) : le chaton grandit en 1,5 s, l'auréole s'allume et lance deux ondes,
    16 confettis aux couleurs de l'affiche et de l'auréole, 5 étoiles qui scintillent
    (`celebration`, déterministe) ;
  - `bond` avec `growFrom` (croissance) : le dessin se transforme en 1,4 s depuis le stade d'avant
    (`blendStages` interpole les mesures, `youth` va de 1 à 0), en bondissant, avec auréole, ondes et
    confettis ; vers le grand matou, couronne, fraise, bâton et gloire arrivent en fondu à la fin ;
  - `bond` seul (étoile) : un bond ;
  - `reveil` : en 2,6 s, les « Zzz » s'envolent, la lune laisse place à l'auréole, il se redresse,
    ouvre les yeux en deux temps, son bonnet s'envole, puis il s'étire.
- **Réduire les animations** (`prefers-reduced-motion`) : rien ne bouge, le nouveau stade s'affiche
  directement ; ni confettis, ni ondes, ni restes de sieste ; étoiles et « Zzz » restent posés.

_Vérifié le 2026-12-08._

## Décorations de panse

Lot B des accessoires, décisions de David du 2026-10-24
([journal](../wip/mathoux-accessoires-progress.md)). Six décorations, du moins cher au plus cher :
cœur 10, étoile 10, petite gidouille 20, cocarde 20, médaille de la Grande Passoire 40, blason 40
(gidouilles). Pas de croissant (réservé au Lunaire), pas de pelage à vendre (identité de la race).
Les colliers, au cou, puis les lunettes et les chapeaux suivent les mêmes règles : voir « Colliers »
et « Lunettes et chapeaux » ci-dessous.

- **Règles** : une décoration s'achète **une fois** et orne **un seul Mathou à la fois** ; la poser
  sur un autre la déplace, gratuitement ; un Mathou en porte une au plus ; retrait gratuit. Ni
  échange ni revente. Seul un Mathou **né** se décore. La sieste la garde, la silhouette n'en a pas.
- **Base** (migration `20261024235000_mathoux_decorations.sql`) : `student_mathou_decorations`
  (achats : `decoration`, `price_paid`, `purchased_at`) et `student_mathoux.decoration` (la portée).
  La base tient « achetée par CET élève » (clé étrangère composée) et « un seul Mathou » (index
  unique partiel). Lecture : l'élève les siennes, le prof et l'admin celles de tous les élèves
  (policies `is_my_student` et `is_teacher_or_admin`) ; écriture par deux fonctions réservées à `service_role` : `buy_mathou_decoration` (solde vérifié,
  débit, décoration donnée et posée, ligne au journal « Chatterie : cocarde achetée », −20, sous
  verrou de la ligne `profiles` : un double clic ne débite qu'une fois) et `set_mathou_decoration`
  (pose, déplacement, retrait). Elles rendent `{ ok, reason?, missing?, balance? }`. Les achats sont
  des lignes négatives : le plafond des étapes, qui ne compte que les gains, n'en tient pas compte.
- **Prix** : `mathou_decoration_catalog` fait foi (c'est elle qui débite) ; `MATHOU_DECORATIONS`
  les recopie pour l'affichage, et un test d'intégration vérifie l'égalité.
- **Mémoire** : `readMathouMemory` lit `decoration` avec le reste, `Mathou.decoration` la porte
  jusqu'au dessin ; la mémoire ne l'écrit jamais. Poser une décoration change `updated_at` : un
  calcul qui écrivait en même temps relit et réessaie (comparer-et-échanger, voir « Mémoire »).
- **Routes** : `POST /api/student/mathoux/decorations/buy` (`{ decoration, notionId }`, élève avec
  consentement parental, comme la boutique VIP) et `…/wear` (`{ notionId, decoration | null }`,
  élève, sans consentement : rien ne s'achète). L'élève vient de la session. Refus : 404 Mathou pas
  né, 409 « Tu as déjà cette décoration », « Il te manque N gidouilles », « Tu n'as pas encore
  cette décoration » ; réponse inattendue de la base = 500, jamais un faux succès.
- **Dessins** (`mathou-decorations.ts`, versions choisies par David sur la planche
  `scripts/mathoux-planches/decorations.test.ts`) : chaque décoration est une liste de formes dans
  un repère centré, posée au milieu de la panse à la taille de la panse (`decorationPlacement`),
  juste après le contour du corps. Smoking, marbré, arlequin : par-dessus le motif ; Lunaire : dans
  le creux du croissant, un peu plus petite.
- **Où** : dans la Chatterie, « Décorer » sur chaque Mathou né ouvre `ChatterieDecorer` : les six
  dessinées sur CE Mathou, avec le prix, « Achetée » ou « Portée par … », et « Acheter »,
  « Poser » ou « Retirer » ; « Il te manque N gidouilles » à la place d'« Acheter » ; sans
  consentement, « Acheter » est grisé et une phrase le dit. Après chaque action, `refreshAll`.
  Une lecture des achats en échec n'empêche pas la Chatterie : pas de « Décorer ». Dans l'onglet
  Boutique du Marché, `MathouDecorationsShowcase` montre les six sur un matou noir avec leur prix et
  mène à la Chatterie, **sans achat** (le Marché peut être fermé).
- Preuves : `tests/integration/mathoux-decorations.test.ts` (règles, droits, catalogue) et
  `tests/integration/mathoux-vue-prof.test.ts` (la décoration vue par l'élève et le prof, pas par un
  autre élève).

_Vérifié le 2026-12-08._

## Colliers

Lot C des accessoires, décisions de David du 2026-10-25
([journal](../wip/mathoux-colliers-progress.md)). Quatre colliers, au **cou** : ruban à grelot 10,
nœud papillon 10, collier de cuir 20, collier de l'Ordre de la Grande Passoire 40. Pas de foulard ni
de perles.

- **Règles** : celles de la panse (acheté une fois, un seul Mathou à la fois, déplacement et retrait
  gratuits, consentement à l'achat). Un Mathou porte **une décoration de panse et un collier** au
  plus : les deux se cumulent. La sieste le garde, la silhouette n'en a pas, le prof le voit.
- **Base** (migration `20261025160000_mathoux_colliers.sql`) : même table d'achats et même catalogue
  que la panse ; `mathou_decoration_slot` rend l'emplacement (`belly` / `neck`) ;
  `student_mathoux.collar` porte le collier (clé étrangère vers les achats de l'élève, index unique
  partiel, contraintes CHECK : chaque colonne n'accepte que les clés de son emplacement).
  `buy_mathou_decoration` pose à l'emplacement de la clé ; `set_mathou_collar` (service seul) pose,
  déplace ou retire ; `set_mathou_decoration` refuse un collier.
- **Code** : `MATHOU_COLLARS` / `MATHOU_COLLAR_IDS` dans `#lib/mathoux/decorations.ts` (égalité avec
  la base vérifiée par `tests/integration/mathoux-colliers.test.ts`) ; `readOwnedDecorations` rend
  les deux sortes d'achats ; `readMathouMemory` lit `collar`, `Mathou.collar` le porte jusqu'au
  dessin (Chatterie, vue prof, carte de fin de séance).
- **Routes** : l'achat passe par `…/decorations/buy` (sa liste accepte les clés des colliers) ; la
  pose par `POST /api/student/mathoux/decorations/wear-collar` (`{ notionId, collar | null }`,
  élève, sans consentement), mêmes refus et même limite de débit que `…/wear`.
- **Dessins** (`mathou-colliers.ts`, versions choisies sur la planche
  `scripts/mathoux-planches/colliers.test.ts` : grelot A, nœud A, cuir A, Ordre B) : une **bande**
  qui fait le tour du cou (`collarNeck` : hauteur et largeur mesurées par stade, interpolées pendant
  la transformation) et ce qui **pend**, dans un repère au point d'accroche. Ordre de dessin : la
  bande juste après le contour du corps, puis la décoration de panse, puis ce qui pend (il passe
  devant). **Règle de la fraise** : chez le grand matou, la bande passe sous la fraise et ce qui pend
  s'accroche sous elle (`collier-pendentif`, dessiné après la fraise).
- **Où** : la fenêtre « Décorer » a deux rangées, « Panse » et « Cou » ; chaque dessin montre aussi
  ce que le Mathou porte à l'autre emplacement. La vitrine du Marché montre les colliers sous les
  décorations de panse (« Sur la panse », « Au cou »).

_Vérifié le 2026-12-08._

## Lunettes et chapeaux

Lot D des accessoires, décisions de David du 2026-10-25
([journal](../archive/wip/mathoux-chapeaux-lunettes-progress.md)). Deux emplacements neufs :

- **Yeux** : lunettes rondes (monture dorée) 10, lunettes de soleil 10, monocle d'or à chaînette 20,
  pince-nez 20, lunettes à gidouille 40 ;
- **Tête** : chapeau melon 10, béret 10, canotier 10, haut-de-forme 20, chapeau pointu (à la lune
  d'or) 20. Pas de bicorne.

- **Règles** : celles de la panse et du cou. Un Mathou porte au plus une pièce par emplacement, et
  les quatre se cumulent. Le prof les voit, la silhouette n'en a pas.
- **Grand matou** : le chapeau **remplace la couronne** (sans chapeau, la couronne revient) ; pendant
  la transformation vers le grand matou, le chapeau reste et suit la tête, la couronne ne vient pas.
- **Sieste** : ni lunettes ni chapeau, le bonnet de nuit seul ; au **réveil**, ils reviennent en
  fondu (`remis`, 0,6 s après 1,6 s : quand le bonnet s'est envolé).
- **Base** (migration `20261026000100_mathoux_lunettes_chapeaux.sql`) : même table d'achats et même
  catalogue ; `mathou_decoration_slot` rend aussi `eyes` / `head` ; `student_mathoux.glasses` et
  `.hat` (mêmes garanties que `collar`) ; `buy_mathou_decoration` pose à l'emplacement de la clé ;
  `set_mathou_glasses` et `set_mathou_hat` (service seul) posent, déplacent ou retirent.
- **Code** : `MATHOU_GLASSES` / `MATHOU_HATS` (et leurs `_IDS`) dans `#lib/mathoux/decorations.ts`
  (égalité avec la base vérifiée par `tests/integration/mathoux-lunettes-chapeaux.test.ts`) ;
  `readMathouMemory` lit `glasses` et `hat`, `Mathou.glasses` / `.hat` les portent jusqu'au dessin.
- **Routes** : l'achat par `…/decorations/buy` ; la pose par `…/decorations/wear-glasses`
  (`{ notionId, glasses | null }`) et `…/decorations/wear-hat` (`{ notionId, hat | null }`), élève,
  sans consentement, mêmes refus et même limite de débit que `…/wear`.
- **Dessins** (`mathou-chapeaux-lunettes.ts`, versions choisies sur la planche
  `scripts/mathoux-planches/chapeaux-lunettes.test.ts`) : chaque pièce est dessinée dans le repère
  de la tête du matou (demi-largeur 26) ; `glassesPlacement` la pose entre les yeux à l'échelle de
  la tête, `hatPlacement` au sommet, à une échelle **bornée** (0,92 à 1,35) : sinon énorme sur le
  chaton, minuscule sur le grand matou. Les traits sont divisés par l'échelle (même épaisseur à
  l'écran). Ordre de dessin : les lunettes après les moustaches, le chapeau à la place de la
  couronne.
- **Où** : la fenêtre « Décorer » a quatre rangées, « Panse », « Cou », « Yeux », « Tête » ; les
  rangées « Yeux » et « Tête » montrent le Mathou éveillé même s'il dort (sinon rien à voir). La
  vitrine du Marché ajoute « Sur les yeux » et « Sur la tête ».

_Vérifié le 2026-12-08._

## Le Palotin, gardien de la Chatterie

Le résumé est demandé **après l'affichage** (`fetchChatterieAnnouncement`, `chatterie-announcement.ts`),
par `BuddyWidget` (Palotin « maison » : accueil élève et Chatterie) au montage, et par
`PalotinPresence` (Palotin de passage dans le reste de l'espace élève). S'il y a une **nouveauté**
(voir plus bas), il l'annonce d'abord, avec le lien « Aller à la Chatterie » ; sinon, si au moins un
Mathou fait la sieste, il dit « 2 Mathoux font la sieste. » (« 1 Mathou fait la sieste. »), avec le
même lien. Une bulle à lien reste 20 s au lieu de 5 et vit dans une zone `aria-live="polite"`.
Les nouveautés passent une fois chacune, hors plafond ; la sieste en passage spontané : un toutes
les 10 minutes au plus (`PalotinPresence`). Sans annonce, le widget salue : la salutation **attend
la réponse**, pour qu'une réponse tardive ne la fasse pas précéder l'annonce. Après la fête d'un
retour ou d'une semaine, l'annonce vient après sa bulle, sans salutation. Sur la Chatterie
elle-même, le widget ne demande rien et n'annonce rien : la page a déjà calculé, et le lien mènerait
à elle-même. Réponse en échec ou mal formée (Zod) → pas d'annonce.

**Gardé 10 minutes dans l'onglet** (`CHATTERIE_MEMORY_MS`, chantier `badges-legers`, 2026-12-18) :
une classe qui revient à l'accueil entre deux courses faisait recalculer la Chatterie à chaque
retour, de quoi faire ralentir la base pour tout le monde. La réponse est gardée en mémoire
JavaScript (jamais stockée), pour l'élève du Palotin (`student_id`), et seulement si le serveur
confirme avoir calculé pour lui (`studentId` du résumé : un autre onglet a pu connecter un autre
élève) : un autre élève sur la même tablette redemande. Un oubli pendant une demande l'emporte sur
sa réponse (compteur de génération). Pendant 10 minutes, seules les **siestes** sont redites ; une nouveauté,
consommée par la lecture, n'est jamais rejouée. Réponse en échec ou mal formée : rien n'est gardé.
La fin de séance (`fetchMathouNews`) oublie l'annonce gardée (les siestes ont pu finir). Revers
accepté par David : un Mathou né entre-temps n'est annoncé par le Palotin qu'au bout de 10 minutes
au plus (tout de suite en fin de séance et sur la page de la Chatterie).

_Vérifié le 2026-12-18._

## Annonce des nouveautés en fin de séance (v1.2)

Spécification validée par David le 2026-10-21 ([journal](../wip/mathoux-annonce-progress.md)).

- **Nouveauté** = un Mathou dont **ce calcul** a écrit la ligne de mémoire : `rememberMathoux` rend
  les notions qu'il a réellement insérées ou mises à jour, **chacune avec la ligne qu'il a remplacée**
  (`null` : insérée) ; une ligne déjà écrite par un autre calcul (la page, le widget, un autre
  onglet) n'en est pas une. Le genre se lit contre cette ligne remplacée, pas contre la mémoire lue
  avant le calcul : si un autre calcul a inséré « chaton » entre-temps et que celui-ci écrit « matou »
  par-dessus, c'est une croissance, pas une seconde naissance. Une nouveauté n'est donc **jamais
  annoncée deux fois** (prouvé en intégration : deux calculs identiques en parallèle, deux calculs de
  stades différents). Genre, un par Mathou : **naissance** (aucune ligne avant) > **croissance**
  (stade au-dessus de la ligne remplacée, étoiles jointes) > **réveil** (la ligne remplacée dormait,
  le Mathou ne dort plus et a des points travaillables ; étoiles jointes ; s'endormir n'annonce
  rien) > **étoile** (de nouvelles étoiles seules)
  (`mathouNews`, `news.ts`). Une écriture qui tombe en panne en cours de route annonce ce qu'elle a
  déjà écrit (`MathouMemoryWriteError.written`), rien d'autre.
- **Phrases** : « Un chaton est né à la Chatterie : Pile-Poil ! » (« Un matou est arrivé… » si né
  plus grand), « Pile-Poil est devenu un grand matou ! », « Pile-Poil s'est réveillé ! »,
  « Pile-Poil gagne l'étoile ★ 2nde ! ». 3 au
  plus, naissances d'abord, puis « Et 2 autres nouveautés à la Chatterie. ». **Premier calcul** de
  l'élève (mémoire vide) avec plusieurs Mathoux : une seule phrase, « 7 Mathoux t'attendent à la
  Chatterie ! ».
- **Animation** (`MathouNewsCard`) : naissance → `apparition` ; croissance → `bond` depuis
  `previousStage` (le stade de la ligne remplacée, porté par la nouveauté ; un chaton peut sauter
  à grand matou) ; réveil → `reveil` ; étoile → `bond` seul. Le premier passage (« N Mathoux t'attendent ») ne joue rien.
- **Où** : `GET /api/student/mathoux` rend `news` avec les compteurs. La fin de séance la demande
  (`fetchMathouNews`) **après** l'enregistrement, quand l'acquisition est à jour : Entraînement,
  Course et Saisie (`automaths/test`, carte `MathouNewsCard` dans `TestResults` et `TypingSeries`
  sous celle du Palotin), révision (`ReviewSession`). Les résultats s'affichent d'abord, l'annonce suit. Jamais demandée après une
  **évaluation** (ni l'aperçu du prof) ni après des **flash-cards** (aucun écran pour la montrer) :
  la nouveauté reste en attente, et le Palotin la dit à la prochaine page de l'espace élève (s'il y
  en a un ; sinon la page de la Chatterie la montre). Sans Palotin, la carte s'affiche quand même ;
  compte non élève (403), panne ou réponse mal formée : rien.
- **Limite connue** : le widget, la page de la Chatterie ou un autre onglet qui calculent entre la
  séance et son écran de fin « consomment » la nouveauté ; elle est alors dite par eux, ou vue sur la
  page. Coût assumé du « une seule fois » : si la réponse se perd après le calcul (réseau coupé), la
  nouveauté est écrite mais jamais annoncée ; le Mathou est bien sur la page de la Chatterie.

_Vérifié le 2026-12-08._

## La page

`/dashboard/student/chatterie`, entrée « La Chatterie » de la navigation élève (pas de bouton
retour : page de la navigation). Titre « La Chatterie de Faustroll », compteurs (« 7 Mathoux, 2 en
sieste, 12 à découvrir »), une section par branche, titrée par son nom suivi de sa race en gris italique (« Nombres et
calculs _le Noir de Nombrilie_ », une fois par section, pas sur chaque carte), une liste de
Mathoux : dessin (80 px) avec le stade dessous ; à droite, centrés : le nom (« Tangentin »), la notion dessous en
majuscules grises,
étoiles (« ★ 2nde ★ 1ère Spé », le symbole masqué aux lecteurs d'écran), « Fait la sieste » et
« Réveiller » : vers la révision du programme (`/dashboard/revisions/decks/programme`, là où
tombent les cartes dues) s'il y a une carte due, sinon vers l'Entraînement de la notion (aucun bouton s'il n'y en a pas). Chaque
Mathou né porte aussi « Faire grandir » (nom accessible « Faire grandir Tangentin ») vers
cet Entraînement, s'il existe ; jamais sur une silhouette, ni sur un Mathou endormi sans carte due
(son « Réveiller » y mène déjà : un seul bouton). Chaque Mathou né porte enfin « Décorer » (voir
« Décorations de panse », « Colliers » et « Lunettes et chapeaux »). Liens passés par `resolve()`, la requête ajoutée après `?`. Les silhouettes montrent
le nom de la notion, pas celui du Mathou. Aucun mot interdit par le Compendium (XP, niveau, score).

_Vérifié le 2026-12-08._

## Vue du professeur

Phase 0 validée par David le 2026-10-21 ([journal](../wip/mathoux-prof-progress.md)).

- **Onglet « Mathoux »** de la Gamification (`/dashboard/teacher/gamification/mathoux`) : une carte
  par classe active, dépliée à la demande ; par élève, « 7 Mathoux, dont 2 grands matous »
  (`memoryCountsPhrase`). Ces compteurs viennent de la **mémoire seule**
  (`loadMathouxCountsByStudent`) : le calcul complet coûterait une quarantaine de requêtes par
  élève. Un Mathou né depuis la dernière séance de l'élève n'y paraît donc qu'à la suivante, et les
  siestes ne s'y voient pas. Une notion archivée, ou dont la branche l'est, n'est pas comptée. La
  mémoire est lue par lots de 100 élèves, par pages de 1 000 lignes.
- **Chatterie d'un élève** (`/dashboard/teacher/students/[studentId]/chatterie`) : prof seul (comme
  l'onglet, dont le layout refuse l'admin),
  élève du prof (`verifyTeacherStudentWithRole`, sinon 403) **avant toute lecture**, identifiant
  validé par Zod (sinon 400). Même rendu que chez l'élève (`ChatterieRaces`), décorations,
  colliers, lunettes et chapeaux compris, sans « Réveiller », « Faire grandir » ni « Décorer » ; « Pas encore de niveau : pas de Chatterie » sans niveau ; « fermée » si une
  lecture échoue. Retour vers l'onglet Mathoux.
- **Jamais d'écriture** : `readMathouCollection` refait le calcul au client du prof sans écrire la
  mémoire. Écrire « consommerait » les nouveautés que l'élève doit voir annoncées en fin de séance.
  `readMathouCollection` n'a pas de garde d'identité : seule la RLS borne ce qu'elle lit, d'où la
  garde de la page.
- Prouvé en intégration (`tests/integration/mathoux-vue-prof.test.ts`) : le prof lit la même
  Chatterie que l'élève, siestes et mémoire comprises ; sa visite n'écrit rien et l'élève voit
  encore ses naissances ; un élève ne lit ni la Chatterie ni les compteurs d'un autre.

_Vérifié le 2026-12-08._

## Hors v1

Combats (réécriture de Navadra). (L'annonce des nouveautés en fin de
séance est livrée en v1.2, la vue du professeur ensuite, ci-dessus.)

_Vérifié le 2026-12-08._
