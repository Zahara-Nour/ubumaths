---
status: tri du matin en service à partir de la nuit du 2026-12-07
---

# Tri du matin : les nuits triées

## Reprendre ici

_Mis à jour le 2027-01-02, tri de la nuit du 2027-01-02, journal seul (pas de PR)._

- **État** : nuit du 2027-01-02 triée : 1 rouge nouveau, `cahier-pastilles-auto` sous Chrome = E107, déjà inscrit. Aucun test changé.
- **Prochaine action** : reprendre E107 (lot `cahier-2`, en veille jusqu'à un rouge de nuit avec « Entrée : … » dans le message : il est là, nuits du 29, du 30 et du 2). E107, E127 et E128 se prennent par `/prendre-lot` ; E128 rougit à chaque nuit tant que la base locale garde autant de brouillons.
- **En attente de David** : rien.
- **Rouges à ne pas retrier** : E107 (`cahier-pastilles`, `cahier-pastilles-auto`), E127 (`pages-prof-admin` #1764/#1767), E128 (`pages-paquet7` #2575 « Supprimer » un brouillon), `chapitres` #1394 sur iPhone, `cahier-encadres` menu `/` sur iPhone.
- **Pièges en cours** : une nuit arrêtée (« délai dépassé ») saute les `afterAll` : la base locale garde le décor du test interrompu ; regarder les dates en base (`purchased_at`, `age_declared_at`) avant de classer ; un test écrit entre-temps peut dépendre de ce décor sali (#1747). Le décor bouge aussi par les captures de la doc : compter en base, jamais en dur. WebKit interdit de jour : rejouer un rouge iPhone sous Chrome avec `test.use({ viewport: { width: 393, height: 659 }, isMobile: true, hasTouch: true })`. `fiches.spec` se rejoue un navigateur à la fois (L273). Un décor de test nommé « Verifs … » (avec l'espace) est effacé par `wipeFiches` (`fiches.spec`) : préfixe collé et propre au navigateur.
- **Worktree / branche** : `../ubumaths-wt-trier-nuit-2027-01-02`, `../ubumaths-wt-trier-nuit-2026-12-31` et `../ubumaths-wt-trier-nuit-2026-12-24`, sans commit, ne servent plus : à retirer par David.
- **La nuit n'ouvre pas le tri si la session du tri précédent est encore ouverte** (nuit du 26 : « trier-nuit-2026-12-25 encore ouvert ») : la fermer une fois le tri mergé.

Une section par nuit triée, la plus récente en tête. Écrite par la session `trier-nuit-<date>`
que la tâche de nuit ouvre quand il y a des rouges nouveaux (skill `/trier-nuit`, décision de
David du 2026-12-06), ou par une session lancée à la main. Les nuits du 2026-11-26 au 2026-12-06
sont triées dans le journal du chantier `verifs-auto` (`docs/archive/wip/verifs-auto/verifs-auto-progress.md`, archivé
le 2026-12-08).

**Seuil retiré le 2026-12-10 (David)** : la nuit n'ouvrait pas le tri au-delà de 15 rouges nouveaux
(« la machine ou la base a lâché »). Les nuits du 9 (27 rouges, 7 tests) et du 10 (113 rouges,
~27 tests) n'étaient pas des pannes : un test cassé par un changement voulu rougit sur les cinq
navigateurs. Le tri s'ouvre désormais quel que soit le nombre (#3833).

Rouges connus, à ne pas retrier (au 2026-12-06) : #2866 #2536 #2492 sous Firefox (plantage du
Firefox de Playwright 1.65, corrigé par Playwright 1.66) ; #2978 sous Firefox (E88) ; #2634
Tortue Chrome + Android (charge) ; #1816 #1822 Chrome + Firefox (E101, lot `editeur-apercu`).

## Nuit du 2027-01-02

_Main joué : 61fa5caf98. 1 rouge nouveau, 0 preuve cassée ; 6552 verts, 12 rouges, 9 instables,
655 sautés. La nuit a ouvert le tri. Rejoué sur 61fa5caf98 (Chrome seul ; WebKit jamais de jour).
Aucun test changé, pas de PR._

- **cahier-pastilles-auto › une série citée** (Chrome, deux essais ; Android au premier) : **vrai
  défaut connu, E107** (`Entrée` en fin de texte sans ligne dix secondes durant, éditeur modifiable,
  focus dedans, curseur à la fin). Même relevé que les nuits du 29 et du 30 : sous Chrome, chaque
  `Entrée` est « empêchée » en fin de course ; sur Android, elle ne l'est pas ; dans les deux cas,
  ni `beforeinput` ni `input`. `cahier-pastilles` `[[point:` a échoué de la même façon sous Chrome au
  premier essai. Vert seul 6 fois. Rien ajouté au registre ; test laissé rouge.
- **Suivi de la nuit du 31** : l'Atelier s'ouvre de nouveau à temps, aucun essai rouge dans ses tests.
- **Hors tri** : sauvegarde de la base en échec deux nuits de suite (1er et 2 janvier), « lecture de la
  base arrêtée au bout de 20 minutes ». Cause trouvée le
  jour même : jeton Supabase absent sous launchd, la CLI attendait une autorisation du trousseau (PR #5012,
  à merger). Sauvegarde du 2 janvier faite à la main, répétition réussie.

## Nuit du 2026-12-31

_Main joué : 136caf91bf. 6 rouges nouveaux (trois tests), 0 preuve cassée ; 6474 verts, 13 rouges,
43 instables, 685 sautés. La nuit a ouvert le tri. Rejoué sur 9e9e9397db (Chrome seul ; WebKit jamais
de jour). Aucun test changé, pas de PR._

- **pages-paquet7 › #2575 « Supprimer » un brouillon** (les cinq navigateurs, deux essais ; « nouveau »
  sur Chrome, Android, Safari et iPhone) : **vrai défaut connu, E128**. Rejoué sous Chrome : rouge.
  Après la suppression, la page se recharge sans filtre, affiche « 2331 brouillons » et se bloque :
  « L'application n'a pas répondu pendant 15,3 secondes », pour un test qui attend 15 s. La base locale
  avait 1828 brouillons la veille, d'où les navigateurs de plus. Rien ajouté au registre ; test laissé
  rouge.
- **atelier-paquet9 › #3007**, produit collé et `(n+2)4^n` refusé (Chrome, deux essais ; verts toutes
  les nuits jouées depuis le 22) : **rouge de charge**. Le test n'arrive pas à la console : la page dit
  encore « Chargement de l'atelier… » au bout de 15 s, sans erreur, des modules du serveur de dev encore
  en vol. Au second essai, toutes les requêtes ralentissent ensemble (jusqu'à 3,7 s pour une), alors que
  les autres tests de l'Atelier passent en 2 à 6 s juste avant et juste après. Verts seuls 5 fois
  chacun, et 3 fois chacun sous processeur ralenti 4 fois, puis 8 fois (2 à 6 s). Cause du
  ralentissement non trouvée.
- **À surveiller : l'ouverture de l'Atelier.** 18 essais de la nuit ont échoué sur cette même attente
  (14 sous Chrome, 4 sur Android), plus 2 sous Safari : c'est une bonne part des 43 instables
  (`atelier-annuler`, `atelier-console`, `atelier-proprietes`…). Cinq sont les tout premiers tests de la
  nuit, serveur froid.
- **Suivi de la nuit du 30** : `python` #1697 vert, iPhone compris : le correctif tient.

## Nuit du 2026-12-30

_Main joué : 34b0173611. 4 rouges nouveaux (quatre tests), 0 preuve cassée ; 6553 verts, 14 rouges,
14 instables, 634 sautés. La nuit a ouvert le tri. Rejoué sur 34b0173611 (Chrome, Firefox, Android ;
WebKit jamais de jour), PR #4861._

- **python › #1697 « Ouvrir dans Python »** (iPhone, deux essais ; vert toutes les nuits jouées
  d'avant) : **défaut du test, course**. L'éditeur range le code une demi-seconde après la frappe
  (`STORAGE_SAVE_DEBOUNCE_MS`) ; le test ferme l'onglet dès que « 12 » s'affiche, 425 et 249 ms après
  la frappe dans les deux traces. Le code n'est pas rangé, donc le second onglet ne demande pas
  « Remplacer ton code ? ». Prouvé de jour : onglet fermé aussitôt, pas de question non plus sous
  Chrome, Firefox et Android. Le test attend maintenant que le code soit rangé ; attendus inchangés.
  Même attente dans le test voisin (#1697 Q1), qui a rougi une fois sur Android en rejouant, second
  onglet ouvert trop tôt. Les deux verts trois fois sur chacun des trois navigateurs. Côté élève,
  fermer l'onglet dans la demi-seconde perd les dernières touches : délai voulu du rangement, rien
  inscrit au registre.
- **pages-paquet7 › #2575 « Supprimer » un brouillon** (Firefox, deux essais ; iPhone au premier) :
  **vrai défaut, E128**. Après la suppression, la page repart sans filtre : le champ de recherche garde
  son terme, la liste montre tous les brouillons et la ligne supprimée reste le temps du rendu. Mesuré
  seul : 12,3 s sous Chrome, 17,4 s sous Firefox (le test attend 15 s), 1878 lignes dessinées. Rouge
  depuis cette nuit parce que la base locale a grossi : 1828 brouillons, dont 1611 datés des 28 et 29
  décembre ; la prod en a 198. Test laissé rouge ; il peut passer au vert ou au rouge selon ce nombre.
- **cahier-pastilles › `[[point:`** (Android, deux essais ; Chrome au premier) : **vrai défaut connu,
  E107** (`Entrée` en fin de texte sans ligne dix secondes durant, même diagnostic). À noter pour
  E107 : sur Android, `Entrée` n'est pas « empêchée » en fin de course ; sous Chrome, elle l'est. Vert
  seul 6 fois sur Android. Rien ajouté ; test laissé rouge.
- **chapitres › #1394 chapitre lié** (iPhone, deux essais) : **connu, non classé**, pas rejoué. Mêmes
  butées que les nuits d'avant (les annonces couvrent l'interrupteur « Afficher ce qui est masqué »,
  puis « Publier » introuvable au second essai).
- **Suivis de la nuit du 29** : #2574 vert sur les cinq navigateurs, #1599/#1600/#1588 vert sous Chrome.
  `atelier-cartes` lot 4a de nouveau instable sur Android (vert au second essai).

## Nuit du 2026-12-29

_Main joué : f21a270d23. 7 rouges nouveaux (trois tests), 0 preuve cassée ; 6528 verts, 17 rouges,
6 instables, 664 sautés. La nuit a ouvert le tri. Rejoué sur f21a270d23 (Chrome, Firefox, Android ;
WebKit jamais de jour), PR #4799._

- **palotin-paquet7 › #2574 catalogue rempli** (cinq navigateurs, deux essais) : **défaut du test,
  changement voulu** 4dab1e3ddb (décision de David du 2026-12-28 : plus aucune photo Google
  affichée). Le test attendait la photo Google dans l'en-tête, avant « Porter » et après « Retirer
  mon avatar » ; il attend maintenant l'avatar de l'élève (Galopin), le profil gardant une photo
  Google en base. Titre changé en conséquence. Rouge reproduit seul sous Chrome, puis vert sur les
  trois.
- **gamification › #1599 #1600 #1588 retour noté dès la première page vue** (Chrome, deux essais ;
  vert toutes les nuits jouées depuis le 16) : **défaut du test, course**. Le test coupe `/dashboard`
  pendant la connexion et levait la coupure dès le cookie de session. Or SvelteKit, ses données
  coupées, les redemande puis charge vraiment `/dashboard` : au premier essai, cette page est partie
  coupure levée (réponse 200 dans la trace) et a noté la visite avant l'heure. Le second essai est un
  ricochet : le serveur, le même, avait déjà noté eleve15 et n'écrit qu'une fois par jour. Le rouge
  lui-même n'est pas revenu de jour, mais une sonde montre la requête suivante arriver au serveur une
  fois la coupure levée. Le test attend désormais que le chargement de `/dashboard` soit coupé ;
  attendus inchangés. Vert trois fois sous Chrome, chaque fois sur un serveur neuf.
- **cahier-pastilles-auto › une série citée** (Chrome, deux essais) : **vrai défaut connu, E107**
  (`Entrée` en fin de texte sans ligne dix secondes durant). La trace des touches montre chaque
  `Entrée` « empêchée » en fin de course, sans ligne créée : quelque chose la dit traitée, ce qui va
  dans le sens de la piste de E107. Vert seul 6 fois. Rien ajouté au registre ; test laissé rouge.
- **Suivis de la nuit du 28** : V423, #1750/#1619, #1675 et #1581 verts sous WebKit au premier
  essai ; `atelier-cartes` lot 4a vert sur Android.

## Nuit du 2026-12-28

_Main joué : 7caaa28207. 21 rouges nouveaux (dix tests), 0 preuve cassée ; 6517 verts, 26 rouges,
9 instables, 648 sautés. Vérifications en panne la nuit du 27 : deux jours de changements d'un coup.
La nuit a ouvert le tri. Rejoué sur 7caaa28207 (Chrome, Firefox, Android ; WebKit jamais de jour),
PR #4748._

- **pages-prof-admin › #1764/#1767 catalogue des blocs** (cinq navigateurs, deux essais) : **vrai
  défaut, E127**. Fiche « Grille à traverser », exemple 4 (`solution: oui`) : la grille est dessinée
  à 0 px de large (mesuré), à cause de `container-type: inline-size` dans un cadre qui se règle sur
  son contenu. Reproduit seul sous Chrome. Test laissé rouge.
  Cadre élargi à l'essai (`w-full`, retiré ensuite) : cette fiche et toutes les autres passent.
- **atelier-calcul › #1673 (Q30)** (cinq navigateurs, deux essais) : **défaut du test, changement
  voulu** 9197f0ed5a (V276) : `.dériver log_2(x)` dit sa condition, « pour x > 0 » (son test unitaire
  a changé dans le même commit). Attendu recalé ; vert sur les trois.
- **defilement-pages › V423** (Safari et iPhone, quatre tests, deux essais ; première nuit de ces
  tests), **constructions › #1750/#1619**, **pages-prof-admin › #1675 prof non élevé** et
  **programme › #1581** (Safari, deux essais ; #1581 déjà instable les 25 et 26) : **défaut du test,
  course WebKit**. Une navigation lancée pendant que la page importe ses modules, ou relit ses
  données, coupe ces requêtes ; le client SvelteKit tombe en erreur (« Importing a module script
  failed », « Load failed » dans les traces) et la page se recharge : le `goto` est « interrupted by
  another navigation », l'envoi du formulaire de connexion est perdu (V423, champs vides sur la
  capture). Le test attend maintenant la page au repos (`networkidle` ; pour #1581, la relecture
  `__data.json` qui suit la case cochée). Attendus inchangés. Verts sur les trois ; la nuit dira
  pour WebKit.
- **atelier-cartes › cartes valeur, suite, liste (lot 4a)** (Android, deux essais ; instable les 21
  et 25) : **pas reproduit, cause inconnue**. Après « Simuler avec probabilités M », le champ de la
  console est rempli mais n'a pas le focus. Vert 42 fois : seul, à six en même temps, processeur
  ralenti (× 3, × 4, × 8), MathLive retardé (0,4 et 1,5 s). Rangé en charge faute de mieux, rien
  changé ; s'il revient, relever `document.activeElement` à l'échec.
- **Vu en rejouant, pas un rouge de la nuit** : V423 « un exercice » a rougi une fois sous Firefox (la
  liste revient à 16 px de sa place), puis vert 16 fois. Cause non établie, rien changé.

## Nuit du 2026-12-26

_Main joué : 6cd5e2077a. 15 rouges nouveaux (quatre tests), 0 preuve cassée ; 6320 verts, 32 rouges,
4 instables, 759 sautés. Tri pas ouvert par la nuit (session du 25 encore ouverte), lancé à la main.
Rejoué sur c956f9d46b (WebKit jamais de jour), PR #4652._

- **blocs-paquet6 › #2491 courbe de données** (cinq navigateurs, deux essais) : **défaut du test,
  changement voulu** 5b2bb4b8d4 (V379) : les nombres des axes sont dans `.courbe-nombres`, plus dans
  `.courbe-graduations`. Le test n'en trouvait aucun (taille minimale « Infinity »). Attendu inchangé ;
  le nombre de graduations (14) est maintenant vérifié, pour ne plus comparer à une liste vide.
- **blocs-paquet7 › #2637 PDF « associer »** (Chrome, deux essais ; `@bureau`) : **défaut du test,
  changement voulu** 5b2bb4b8d4 (V379) : le contour blanc du « −2 » coupe la droite 1 en deux
  morceaux, vu sur le PDF. Les morceaux à moins de 12 points se comptent comme une courbe ; attendu
  inchangé (trois courbes, chacune sur la page de son numéro).
- **fiches › #1441 #1443 dupliquer** (cinq navigateurs, deux essais) : **défaut du test, changement
  voulu** b7b945e665 (V337, 2026-12-21) : « Feuille dupliquée » a son accent. Resté caché quatre nuits :
  test sauté le 22 et le 25, vérifications en panne les 23 et 24.
- **seances-paquet6 › #2554 Flash-cards** (cinq navigateurs, deux essais) : **défaut du test,
  changement voulu** 552513bc4a (ADR 0060 : « Revoir » laisse ses traces). Cinq traces, les deux
  dernières réussies ; titre recalé. Même attendu périmé dans « côté prof, grille points × élèves »,
  sauté derrière lui : recalé aussi. Après « Revoir », la grille du prof passe de « En apprentissage »
  à « Acquise » le jour même : c'est le badge de mémoire (`srs.md`), distinct de l'acquis sur deux jours
  de l'ADR 0060 ; divergence décrite dans la doc, mot « Acquise » signalé à David.
- **Rouge ancien, constructions › #1659/#1662** (cinq navigateurs, rouge chaque nuit complète depuis le
  19 au moins) : **défaut du test, changement voulu** cea038fd21 : « Construction d'un parallélogramme »
  et « Partage d'un segment en trois parts égales » dépubliées, remplacées par « Parallélogramme par
  ses diagonales » et « Partager un segment en parts égales (Thalès) ». La liste attend les nouvelles
  et refuse les anciennes ; les deux tests d'animation, sautés depuis, les ouvrent en prof.
- **Rouge ancien, lecture-facilitee-paquet9 › #2898 #2900** (Android, iPhone) : **défaut du test,
  changement voulu** #3967 (E103) : pendant une série, le bouton est dans la série, à côté de
  « Quitter » ; au téléphone, le test cherchait encore le menu de l'en-tête, caché dessous.

## Nuit du 2026-12-25

_Main joué : 8691881954. 17 rouges nouveaux (six tests), 0 preuve cassée ; 6174 verts, 34 rouges,
14 instables, 867 sautés. La nuit a ouvert le tri. Rejoué sur 8691881954 (Chrome, Firefox, Android ;
WebKit jamais de jour), PR `test/verifs-nuit-2026-12-25`._

- **exercices-hors-programme › éditeur** et **› évaluation écrite** (cinq navigateurs, rouges ou
  instables, erreurs différentes d'un essai à l'autre) : **défaut du test, course sur le décor**.
  Test du 24, première nuit. Trois effaceurs : son `beforeAll` retire les exercices « Verifs HP % »
  des autres navigateurs ; il est rejoué par chaque worker du même navigateur ; `wipeFiches`
  (`fiches.spec`) retire toute fiche « Verifs % ». Vert seul ; le dernier effaceur vu en rejouant
  les deux fichiers ensemble. Décor « VerifsHP <navigateur> … », un worker par navigateur. Vert sur
  les trois navigateurs à la fois, `fiches` #1280 en même temps. Même faiblesse, verte cette nuit,
  dans deux autres fichiers : L263.
- **fiches › #1280→#1297 corrigé PDF** (cinq navigateurs, deux essais) : **défaut du test,
  changement voulu** b6ec37dd75 (V371 : `!=` est une factorielle suivie d'un égal, plus « ≠ »).
  L'énoncé du test écrit `\neq` ; symboles attendus inchangés. Vert sur les trois.
- **seances-paquet6 › #2565 « Revoir »** (cinq navigateurs, deux essais) : **défaut du test,
  changement voulu** 552513bc4a (ADR 0060 : « Revoir » laisse ses traces). Attendu changé : cinq
  traces, les deux dernières réussies, au lieu de trois ; titre recalé. Vert sur les trois.
- **calc-plein-ecran › E121 téléphone, interactive** (Firefox, deux essais) : **défaut du test,
  artefact du navigateur**. « C'est parti ! » demande le plein écran ; le Firefox sans fenêtre de
  Playwright passe de 390 × 844 à 1366 × 768 (mesuré), donc au panneau d'ordinateur, sans bouton
  « Question ». Plein écran refusé dans les tests au téléphone, comme sur iPhone. Vert sur les trois.
- **selecteur-exercices-filtres › « Pas encore donné à »** (iPhone, deux essais) : **vrai défaut,
  E125**, en prod. La liste de `MySelect` a une hauteur fixe : à 393 × 659, avec 15 choix, elle
  descend à 725 px et sa dernière classe reste hors de l'écran. Reproduit sous Chrome à la même
  taille. Test laissé rouge.
- **Les dix rouges non classés du 24** (`atelier-calcul`, `affectations-declinaison`,
  `automaths-series` #2376, `blockly-paquet7` PDF) : verts cette nuit sur les cinq navigateurs :
  **charge**.

## Nuit du 2026-12-24

_Main joué : 56bd211b2c. 10 rouges nouveaux, tous des preuves cassées ; vérifications à l'écran pas
jouées. La nuit a ouvert le tri. Rejoué sur 8775f0c4c3. Aucun test touché, pas de PR._

- **V34, V48, L25, V78, V79, V83, L67, V87, V97, L72** (« vitest n'a pas rendu de compte rendu ») :
  **vrai défaut, V369**, dans un autre test du même fichier. Jouées une par une, les dix sont rouges
  comme prévu : leurs écarts sont toujours vrais. Le test de V86 (clos le 2026-12-13),
  `.simplifier exp(10000000 ln 2)`, ne finit plus. V341 (416e31c632, en prod depuis 0.168.0) groupe
  les chiffres du champ texte de la réponse, un entier de 3 010 300 chiffres, par une expression
  régulière quadratique (0,2 s à 20 000 chiffres, 3,2 s à 80 000 : plus d'une heure ici). Vu par une
  sonde temporaire : `runInput` → `displayText` → `groupIntegerDigits`. Les 31 autres groupes du
  fichier sont verts. Test laissé tel quel.
- **Pourquoi dix preuves pour un test** : **défaut de l'outil, L249**. Un seul vitest joue tout ; au
  délai de 10 min, le compte rendu est perdu et le processus de test survit (celui de la nuit
  tournait encore une demi-heure après, un cœur occupé).
- **Vérifications à l'écran pas jouées** : Vite a abandonné au démarrage (« transport invoke timed
  out after 60000ms »). **Charge**, probablement : pression mémoire critique à 2 h 09, charge de 25 et
  swap plein à 97 % à 2 h 16, d'autres sessions au travail. Le même serveur démarre en 19 s sur
  8775f0c4c3, une fois la charge retombée.
- **Suite relancée à 2 h 43** avec l'accord de David (Chrome, Firefox, Android, sur 2f200c7d26),
  **arrêtée à 2 h 58, machine à court de mémoire** : 410 tests joués sur 4 193, tous sur Chrome, 400
  verts, 10 rouges **non classés** (pas de second essai, charge de 28) : `atelier-calcul` #1625,
  #1658/#1660 (deux), #1656, #1302, #1253, #1655 ; `affectations-declinaison` (menu Déclinaison) ;
  `automaths-series` #2376 ; `blockly-paquet7` PDF de la fiche (PR 4b, PR 5b). Arrêt brutal : des
  `afterAll` ont pu sauter, la base locale peut garder le décor des tests en cours.
- **Nuit du 2026-12-23, au passage** (tri pas ouvert : deux pannes, aucun rouge) : les preuves ont
  échoué sur une ligne mal formée du registre (ligne 793, cinq champs au lieu de six à
  f83cb798bd), réparée depuis ; les vérifications à l'écran ont dépassé leur délai, cause non
  cherchée.

## Nuit du 2026-12-22

_Main joué : 5ee9ff3d55. 29 rouges nouveaux (neuf tests), 0 preuve cassée. La nuit a ouvert le tri.
Rejoué sur 380f819e43 (Chrome, Firefox, Android ; WebKit jamais de jour), PR
`test/verifs-nuit-2026-12-22`._

- **affectations-declinaison › menu Déclinaison**, **figures › #1341**, **fiches › #1379 page des
  templates**, **base-locale-paquet9 › #2977 tournois et styles** (cinq navigateurs, deux essais) :
  **défaut du test, changement voulu** b7b945e665 (V337, accents des libellés du prof : « Créer
  l'assignation », « Créer le tag », « Créer le template », « Terminés », « Templates par défaut »).
  Libellés recalés, attendus inchangés ; de même « Terminés 4 » dans #2986, sauté cette nuit (non
  rejoué). Verts sur Chrome, Firefox, Android. Un accent oublié par V337 au passage : V352.
- **programme › #1581 exercice rangé** (cinq navigateurs, deux essais) : **défaut du test,
  changement voulu** f3d2e1bec0 (ADR 0058 : « Points de programme » montre un bloc par niveau qui a
  des points sur les notions de l'exercice, plus d'après les niveaux cochés). « Algèbre » y paraît
  quatre fois (5e, 4e, 3e, 2de, comme en base). Le test lit le bloc de la 5e ; « aucune autre
  branche » reste vérifié sur toute la carte. Vert sur Chrome, Firefox, Android.
- **mathoux-palotin-ecran › #1747 réveil** (Chrome, deux essais ; vert le 21) : **défaut du test,
  décor**. Il fait porter lunettes rondes et béret à eleve14, qui ne les possède pas (clé étrangère
  `student_mathoux_glasses_fkey`). Écrit le 20, il ne passait que grâce aux achats laissés par la
  nuit du 20 arrêtée, retirés au tri du 21. Le groupe pose désormais ces deux achats, retirés par
  l'`afterAll`. Groupe E114 vert sur Chrome.
- **base-locale-paquet9 › #3012 2048** (Firefox, deux essais ; rouge aussi le 14) : **défaut du
  test, artefact du navigateur**. L'erreur relevée est celle de `/python?file=…`, pas de 2048 : la
  trace montre cette page en chargement après la connexion, puis ses modules coupés par le `goto`
  vers `/games/2048`. Une erreur de module de Firefox qui nomme une autre page que celle regardée
  est écartée ; la même sur la page regardée reste une erreur. Vert sur Chrome, Firefox, Android.
- **seances-paquet6 › #2550 Flash-cards et Course aux nombres** (iPhone, deux essais ; rouge aussi
  du 16 au 18, sauté les 19 et 21) : **défaut du test**. Le centrage du champ (correctif de la nuit
  du 16) ne suffit pas : l'en-tête collant de la Course descend à 353 px sur un écran de 659, plus
  bas que le centre. Le champ est amené aux deux tiers. Sous Chrome à 393 × 659, l'ancien rougit de
  la même façon, le nouveau est vert ; vert aussi sur Chrome, Firefox, Android.
- **suivi-paquet8 › #2720 carte de cours sur les suites** (iPhone, deux essais) : **vrai défaut,
  E122**. Depuis V346 (#4410, z-50 en séance), l'écusson du Palotin couvre « Voir la correction » en
  bas de la carte : le bouton ne se touche plus. Reproduit sous Chrome à 393 × 659 ; en prod depuis
  0.167.0. Test laissé rouge. (Le verso en miroir sur la capture : artefact WebKit connu, E108.)

## Nuit du 2026-12-21

_Main joué : b96281699e. 34 rouges nouveaux (neuf tests), 0 preuve cassée. La nuit du 2026-12-20
était en panne (« arrêtées (délai dépassé) ») : deux jours de commits d'un coup. Rejoué sur
b96281699e (Chrome, Firefox, Android ; WebKit jamais de jour), PR `test/verifs-nuit-2026-12-21`._

- **atelier-proprietes › #1630 Propriétés** (cinq navigateurs, deux essais) : **défaut du test,
  changement voulu** bfe4c4509e (V295, décision de David du 2026-12-19 : « Convertir » d'une
  grandeur câblé, il prépare `.convertir ` dans la console). Le test attendait le bouton grisé
  « prochain lot » ; il vérifie désormais le bouton actif et la commande préparée. Vert sur Chrome,
  Firefox, Android.
- **seances-paquet6 › #2551 Détail par élève**, **suivi-paquet7 › #2643 grille A**,
  **base-locale-paquet9 › #2980 Analytics de la classe** (cinq navigateurs, deux essais) : **défaut
  du test, changement voulu** af6887950a (V299, libellés en mots du prof : titre « Acquisition — »
  au lieu de « Analytics — », courbe « Courbe de la mémoire » au lieu de « Courbe rétention »).
  Libellés recalés, attendus inchangés. Verts sur Chrome, Firefox, Android.
- **grand-prix-demo › démonstration du Grand Prix** (cinq navigateurs, deux essais) : **défaut du
  test, attente vide**. L'attente « d'une encolure » ajoutée par 08a3e09682 (V335) ne passait
  jamais : le paragraphe (`RacePodium.svelte`) garde un saut de ligne avant l'écart, que `.*` ne
  traverse pas ; la capture de la trace montre « … devance … d'une encolure. ». Regex en `\s` et
  drapeau `s`, attendu inchangé. Vert sur Chrome, Firefox, Android.
- **czar-demo › démonstration du Czar** et **czar › une bataille entière** (Firefox, deux essais) :
  **défaut du test, artefact du navigateur**. Reproduit seul : la fanfare et la clameur jouent,
  mais Firefox les décode en 8,45 s et 9,96 s (fichiers de 8,4 et 9,9 s) ; l'espion
  (`helpers/sons-czar.ts`) ne reconnaissait un son qu'à 0,04 s près. Il prend désormais le plus
  proche à 0,1 s près. Verts sur Chrome, Firefox, Android.
- **czar-demo › démonstration du Czar** (ordi-safari, iPhone, deux essais) : **vrai défaut, E120**.
  Au clic sur « Rejouer » après la victoire, le Czar tombé (`CzarFigure.svelte`, svg en
  `overflow-visible`) couvre le bouton et capte le clic (capture : le manteau déborde sur le
  bouton). Pas rejoué (WebKit interdit de jour) ; test laissé rouge.
- **base-locale-paquet9 › #2986 8 décorations** (cinq navigateurs, deux essais) : **décor sali par
  la nuit du 20**, arrêtée en plein `mathoux-decorations` (achats du 2026-12-20 à 02 h 21 :
  eleve14 avait les 12 décorations ; déclaration d'âge `15_plus` posée à 02 h 19 chez eleve10,
  11, 13, 14) ; son `afterAll` n'a pas tourné. Base locale remise à la main (ces 12 achats retirés,
  ces 4 déclarations d'âge remises à vide) ; test inchangé, vert sur Chrome, Firefox, Android.
  Gidouilles et consentement de ces élèves non remis (valeurs d'origine inconnues ; les tests les
  lisent en base).
- **gamification › #1579 vue du professeur** (Chrome seul, deux essais ; sauté toutes les nuits
  d'avant, premier passage) : **défaut du test, décor changé** par la remise à neuf du 2026-12-14 :
  eleve11 est en « 1SPE-TEST » (inscrit le 14), le test dépliait « 1SPE 1 » (écrit le 24
  novembre). La classe d'eleve11 est désormais lue en base. Vert sur Chrome.

## Nuit du 2026-12-19

_Main joué : 9c53f8b678. 18 rouges nouveaux (cinq tests), 0 preuve cassée. La nuit a ouvert le
tri. Rejoué sur 45bfb01048 (Chrome, Android ; WebKit jamais de jour), PR
`test/verifs-nuit-2026-12-19`._

- **atelier-graphe › #1415 #1416 #1418 #1419 grapheur** (six navigateurs, deux essais) : **défaut
  du test, changement voulu** 7238f89a04 (lot `commentaires-2`, aria-label du grapheur accentué :
  « Fenêtre de x = … à … »). Le test lisait « Fenetre de x=… a … » ; lecture recalée, attendu
  inchangé. Vert sur Chrome.
- **atelier-paquet6 › #2553 silhouette de l'atelier** (cinq navigateurs, deux essais) : **défaut du
  test, changement voulu** 9d9ff37e32 (lot `atelier-divers`, bouton Plein écran : la silhouette
  passe à 5 + 4 blocs d'outils). Attendu 8 → 9, d'après le commit. Vert sur Chrome.
- **base-locale-paquet9 › #3011 Signalements de bug — 10** (cinq navigateurs, deux essais) :
  **défaut du test, décor changé volontairement** par a256ace3e9 (doc de la surveillance des
  erreurs : deux signalements fictifs d'`eleve01`, `b06a0000-…-0001` en attente et `…-0002`
  résolu, posés à la main dans la base locale, décrits dans `captures-de-la-doc.md`). La page
  affiche 12 rapports, 4 en attente, comme la base. Le test compte désormais en base (total et en
  attente, au moins 10), puis vérifie que la page les affiche. Vert sur Chrome.
- **cahier-pastilles-auto › une série citée** (Android, deux essais) : **vrai défaut connu, E107**
  (`Entrée` en fin de texte sans ligne, même diagnostic). Rien ajouté ; test laissé rouge.
- **chapitres › #1394 chapitre lié** (iPhone seul ; rouge aussi les 12 et 15) : **non classé, à
  surveiller**. Premier essai : le clic sur l'interrupteur « Afficher ce qui est masqué » bute
  15 s sur les annonces (svelte-sonner) et sur le bouton « Signaler » du serveur de dev. Second
  essai : « Publier » introuvable, parce que le second essai ne rejoue que #1394, sans #1390 qui
  crée le modèle (bloc série). Une attente du départ des annonces a été essayée puis retirée :
  sur Chrome, « Chapitre lié créé » et « Élément masqué » restent plus de 15 s. Fichier entier
  vert sur Android et sur Chrome (sans cette attente).

## Nuit du 2026-12-18

_Main joué : 0e80bb71f3. 2 rouges nouveaux (deux tests, Chrome seul), 0 preuve cassée. La nuit a
ouvert le tri. Rejoué sur 0e80bb71f3 (Chrome ; WebKit jamais de jour), PR
`test/verifs-nuit-2026-12-18`._

- **mathoux-decorations › #1704 un Mathou en sieste garde sa décoration** (Chrome ; vert du 11 au
  14, sauté du 15 au 17) : **défaut du test, décor**. Le test veut décorer un Lunaire de Patatovie
  d'eleve14 ; depuis le `db:neuf` du 14, eleve14 n'en a plus (races nées : Marbré, Tigré, Al Jabr,
  Noir). Comme #1681 (nuit du 16), une race voulue absente fait naître chez eleve14 un Mathou d'une
  notion de sa branche (`giveMathouOfRace`, remis par l'`afterAll`) ; attendu inchangé. Le rouge du
  second essai (`cast` indéfini) vient du second essai seul, qui ne rejoue pas le test qui distribue
  les Mathoux. Fichier entier vert sur Chrome (21 tests).
- **cahier-pastilles-auto › une série citée** (Chrome, deux essais ; instable sur Chrome les 15 et 16) : **vrai défaut connu, E107** (`Entrée` en fin de texte sans ligne dix secondes durant :
  éditeur modifiable, focus dedans, curseur à la fin, une ligne). Cinquième nuit du motif, la
  première sur Chrome aux deux essais. Vert seul 6 fois, comme E107 le dit (reproduit en suite
  seulement). Rien ajouté au registre ; test laissé rouge.

## Nuit du 2026-12-17

_Main joué : 4e2e2de809 (01:38, avant le merge de #4185 à 14:03 : les ~100 rouges connus de la
veille y sont encore, recalés depuis). 5 rouges nouveaux (un test, cinq navigateurs), 0 preuve
cassée. La nuit n'a pas ouvert le tri (« trier-nuit-2026-12-15 encore ouvert » : fenêtre tmux
`main:13` toujours là) : tri lancé à la main. Rejoué sur e7b109d90e (Chrome, Firefox, Android ;
WebKit jamais de jour), PR `test/verifs-nuit-2026-12-17`._

- **suivi-paquet8 #2705 #2708 page Programme** (cinq navigateurs) : **défaut du test, changement
  voulu** c128c35e25 (#4196, révision en flash-cards ou en mode saisie ; « en QCM » ajouté depuis par
  e020f98145) : le bouton « Lancer une session » des sections du Programme est devenu « Lancer en
  flash-cards » / « Lancer en mode saisie » / « Lancer en QCM ». Le test lance la séance en
  flash-cards (l'ancienne séance), attendu inchangé (états servis, ratée seule dans « À remédier »).
  Le rouge du second essai (« fsrs juste » absente de « À renforcer ») n'est pas un second défaut :
  le second essai ne rejoue que #2705, sans #2703 qui pose ses fiches de mémoire. Bloc entier vert
  sur Chrome (deux fois de suite), Firefox, Android.
- Vu en passant : « Paquets de chapitre illisibles : URI too long » dans le journal du serveur sur
  `/dashboard/revisions` : déjà au registre (V296), rien ajouté.

## Nuit du 2026-12-16

_Main joué : 44b2bb0391. 78 rouges nouveaux (22 tests, dont 30 rouges sous WebKit), 0 preuve
cassée. La nuit n'a pas ouvert le tri (« trier-nuit-2026-12-15 encore ouvert ») : tri lancé à la
main. Rejoués sur e9c25dc19c (Chrome, Firefox, Android ; WebKit jamais de jour), PR
`test/verifs-nuit-2026-12-16`._

- **modeles-lots #1564** (7 modèles) **et #1569** (les cinq navigateurs) : **défaut du test,
  changement voulu** 1c8ff8af49 (carte unique : le verso montre la Réponse, la correction derrière
  le bouton « Correction »). Le test clique « Correction » avant de lire le corrigé ; le tableau de
  l'énoncé (#1569) est une formule seule sur sa ligne, lue dans `math-div` aussi (avant, il se
  relisait dans l'énoncé rempli du verso, qui n'existe plus).
- **controles-paquet7 #2626 QCM** (cinq navigateurs) : **défaut du test, changement voulu**
  dfc37bb222 : la correction simple n'a plus que les lignes à case ; l'énoncé se lit dans le
  panneau, au-dessus des choix (capture : il y est).
- **modeles-corrections #1691** (cinq navigateurs) : **défaut du test, changement voulu**
  ff23901399 (R1 : les 7 feedback retirés du contenu publié, migration de contenu) : le modèle
  copié n'a plus de feedback. Le test le pose sur sa copie, et vérifie toujours que le formulaire
  le garde.
- **questions-paquet5-suite #2276** (cinq navigateurs) : **défaut du test, changement voulu**
  aabee66f48 : la réponse attendue est en `\textcolor{var(--expected-correct)}{…}` ; lue sans sa
  couleur, attendu inchangé (h et min).
- **questions-paquet5 #2287 au doigt** (cinq navigateurs) : **défaut du test, changement voulu**
  a0153c4fed / c8fc9e3ba3 : les cases du tableau de signes corrigé prennent la palette commune
  (`--color-answer-correct`, `--color-answer-incorrect`), plus `--color-success` /
  `--color-destructive`.
- **programme #1589** (cinq navigateurs) : **décor** : eleve20 (« 6e ») est en 2nde depuis le
  `db:neuf`, sous la question « As-tu 15 ans ou plus ? ». Mis en 6e le temps des deux tests de
  « Ma progression » seulement (son niveau d'origine nourrit le deck « Programme », #1577 / #1589
  deck) ; déclaration d'âge posée à qui n'en a pas (retirée par l'`afterAll`) et reposée après
  le changement de niveau, qui l'efface (trigger du consentement). Fichier entier vert sur Chrome.
- **gamification #1471 #1484** (Chrome) : **décor** : le premier modèle de « Faire grandir » est
  une carte de cours (« que des cartes de cours »), et le Palotin d'eleve12 est Cotice, plus
  Giron. Le test prend le premier modèle à question, lit le Palotin en base. Vert.
- **mathoux-decorations #1681 races à motif** (Chrome, jamais joué la nuit avant) : **décor** : ni
  le Lunaire de Patatovie ni le Chaussé Combinatoire chez eleve14/13/11, même en silhouette. Le
  test fait naître chez eleve13 un Mathou d'une notion de la branche de la race (race = index de
  la branche, comme `buildMathouCollection`). Vert.
- **pages-prof-admin #1680 /dev/diaporama** (Firefox ; flaky depuis le 2026-12-11) : **défaut du
  test** : la vidéo YouTube de la démo charge sans fin (trace : `googlevideo.com/videoplayback`
  jusqu'au bout), `networkidle` jamais atteint. Attente sur le bouton, clic recliqué jusqu'à
  l'hydratation ; vert 2 × 2 (Chrome, Firefox).
- **operations #1748** (cinq navigateurs) : **vrai défaut, E113** (question tranchée par David
  le 2026-12-17). `0,05 × 0,3` saisi « _ _ , _ 1 5 » : le verso disait « Tu n'as rien répondu. »,
  il dit maintenant « Ta réponse : …… » (rien, alors que l'élève a tapé 1 et 5), depuis
  dfc37bb222 / aabee66f48. Reproduit seul (Chrome, capture du verso le 2026-12-17).
  `operationStudentLatex` prévoit le résultat posé ou « (rien calculé) » mais n'est pas atteinte.
  Test laissé rouge jusqu'au correctif.
- **figures #1341** (Safari) : **défaut du test, course WebKit** : la page resynchronise ses
  filtres par une navigation qui interrompt le `goto` suivant (« interrupted by another
  navigation »). Chaque adresse laissée au repos (`networkidle`) avant la suivante ; la nuit dira.
  (Android a rougi une fois de jour, « Creer le tag » jamais activé, joué avec un autre fichier
  en parallèle ; vert 3/3 seul : charge.)
- **seances-paquet6 #2550 Flash-cards et Course** (iPhone) : **défaut du test** : le champ de
  `#question-2`, posé en haut par le défilement de Playwright, passe sous l'en-tête collant de la
  Course aux nombres (« sticky top-0 … intercepts pointer events »). Champ centré avant le clic ;
  la nuit dira (vert Chrome et Android).
- **cahier-pastilles `[[point:`** (Android ; flaky le 2026-12-14) et **fiches #1352** (Chrome) :
  **charge** : verts rejoués seuls (4/4 et 3/3).
- **modeles-paquet6 #2536** (Firefox) : connu (« Page crashed », Firefox de Playwright 1.65).
- WebKit (Safari, iPhone) des tests ci-dessus : mêmes causes, mêmes correctifs ; la nuit dira.
- **Vu en passant, pas un rouge de la nuit** : **gamification #1587 #1575 #1582** (sauté la nuit,
  la série d'avant ayant rougi) rougit seul : eleve12 n'a plus deux Mathoux éveillés (décor
  vieilli, dernière activité le 2026-12-12). La garde `decorHolds` le sautera d'elle-même quand
  le remplissage aura 3 jours (comptes créés le 2026-12-14). Rien changé.

## Nuit du 2026-12-15

_Main joué : 3c7b58ae07. 123 rouges nouveaux (~30 tests, dont la moitié sous WebKit), 0 preuve
cassée. Première nuit sur la base remise à neuf par David le 2026-12-14. Rejoués sur 3c7b58ae07
(Chrome, Firefox, Android ; WebKit jamais de jour), PR `test/verifs-nuit-2026-12-15`. Tri en
trois parts : `base-locale-paquet9` par la session, deux lots d'agents (Sonnet) pour le reste._

- **base-locale-paquet9** (16 tests sur 43, les cinq navigateurs) : **défaut du test, décor**.
  Cause commune : le remplissage choisit l'élève « étoile » (20/20, trois paquets, demande de
  carte VIP, échanges, notifications, 1re au démineur, exercice illustré « Pour aller plus loin. »)
  comme premier élève de la classe la plus remplie, à égalité départagée par l'id de la classe
  (`scripts/db-seed-riche/index.ts`). Avec 4 élèves partout, c'est Élève 06 de JADE019, plus
  Élève 02 de 1SPE 2 (d'où aussi le 403 de #3012 : l'exercice est assigné à l'élève 06, la règle
  d'E78 tient). Le test lit maintenant l'étoile en base (repère : l'assignation « Pour aller plus
  loin. », `5eed5c01-`), s'y connecte, et lit avec elle sa classe (carnet), son nom à l'écran
  (prénom + nom : « Anouk Fictivea » vient de `helpers/carnet.ts`, qui renomme les trois premiers
  élèves de la première classe), le signalant du message en attente, l'élève muet du seed
  (`5eed5c03-`), le tour de l'échange en cours, les élèves par classe des Palotins. Le parent
  « refus » du décor est effacé par la vérification du carnet (même classe désormais) : garde de
  décor comme celle du parent en attente. Le programme de « Ma progression » suit la classe de
  l'étoile (3e). Vert sur Chrome (40/43 au dernier passage complet, puis les deux restants seuls),
  Firefox et Android, sauf le tournoi (E109).
- **base-locale-paquet9 › #2986 Démineur › tournois** : **vrai défaut, E109**. « 21 participants »
  pour 21 parties de 7 élèves : `/api/games/minesweeper/tournaments` compte les lignes de
  `minesweeper_tournament_games` sans `distinct`. Le test attend le nombre d'élèves lu en base ;
  laissé rouge.
- **blocs-paquet6 #2420, modeles-paquet6 #2509** : **décor**. La fiche « Évaluation de rattrapage :
  second degré » a été recréée en prod (nouvel id, même contenu) : lue par son titre.
- **blocs-paquet7 #2644** : **décor** (prod) : le brouillon 2de `5eec6d7d` est publié en prod
  (`updated_at` 2026-11-29), attendu `published`. **#2646** : **défaut du test** : le modèle a gagné
  les courbes « U retourné » (−x²) et « V retourné » (−|x|) ; l'aide `etiquetteDeReference`
  prenait « en U retourné » pour « en U ». Reproduit (graine 102), deux cas ajoutés ; l'appli
  était juste.
- **programme #1577** : **décor** : le modèle sans nœud `ca7436ae` n'existe plus ; un modèle sans
  nœud est lu en base.
- **fiches-paquet9 #2938 #2939** (56 au lieu de 50) : **décor** : la borne « avant la création
  d'eleve02 » ne coupe plus rien depuis la remise à neuf ; borne fixe au 2026-12-02 (première
  fiche écrite après la reprise, déduite des dates en base).
- **pages-paquet9 #2914** : **décor** : la conversation « 1SPE ZZ » a disparu ; le test prend la
  conversation de classe vide « Czar verifs » (posée par `czar.spec`, fragile si ce test la
  retire un jour).
- **palotin-paquet7 #2574** : **décor** : eleve19 est en 1re spé, la question d'âge ne se pose
  qu'en 2nde ; le test prend eleve20 (2nde). Le test « Mon profil » voisin lit son solde de
  départ en base (des succès versés à la connexion le faisaient passer de 100 à 118).
- **seances-paquet6 #2550 (et #2544)** : **décor** : eleve17 a Giron, plus Pile ; Palotin lu en
  base. Le titre de #2544 nomme désormais l'élève, pas le Palotin (clé du bilan changée).
- **gamification #1599 #1588** (et deux tests de la même série) : **décor** : eleve15 (6e) n'a
  pas de Palotin, eleve10 et eleve14 ont changé de Palotin ; le test pose Pile (table remise par
  `afterAll`) ou lit la base.
- **mathoux-decorations › trois Mathoux éveillés** : **décor** : 18 cartes de révision sur 25
  d'eleve14 sont dues dès le remplissage ; les cartes dues sont repoussées sauf une. Vert sur
  Chrome, **mais** le test suivant de la série, #1681 (races à motif), rougit à son tour sur le
  décor, et les 18 derniers n'ont pas tourné : laissé à la nuit du 16.
- **fiches #1352** (Firefox seul) : **défaut du test, course** : le clic « PDF » produit d'abord
  la fiche, que `collectOpenedPdf` prenait pour le corrigé sous Firefox ; capture remise à vide
  avant « Produire le corrigé ». Attendu inchangé ; 3/3 verts sur Firefox et Chrome.
- **cahier-encadres › `/` au milieu d'une phrase** (Android) : **vrai défaut déjà inscrit, E107**
  (« Entrée sans ligne »). Rien changé.
- Rouges WebKit (Safari, iPhone) des mêmes tests : mêmes causes, la nuit suivante dira.

Hors nuit, vu en rejouant : `base-locale-paquet9 › 2048` sous Firefox, 1 rouge sur 8 (module
Python de Vite qui échoue à se charger, capté par la page) : serveur de dev, rien changé.

**Question pour David, tranchée le 2026-12-15 (« oui »)** : le remplissage laissait exprès trois
joueurs sans Palotin (`jeux.ts`, « tous les joueurs sauf trois » ; NOELIE à 0/3), plus l'absent et
l'élève hors classe, alors que depuis le 2026-12-08 tout compte élève reçoit un Palotin à sa
création. Désormais chaque élève fictif en a un : les joueurs le leur, avec de l'expérience ;
l'absent et l'élève hors classe celui tiré à la création (xp 0, `chosen_at` vide, comme le
déclencheur, le bandeau « Choisis ton Palotin » les attend). Les joueurs l'ont choisi
(`chosen_at` = création, comme la migration du 2026-12-08 ; pas de bandeau : seconde décision du
2026-12-15, « je te suis »). Tests du remplissage mis à jour (`scripts/__tests__/db-seed-jeux.test.ts`). Effet
visible au prochain `pnpm db:neuf` seulement : la base locale actuelle n'est pas refaite.

## Nuit du 2026-12-14

_Main joué : 7eda8229b2. 18 rouges nouveaux (4 tests), 0 preuve cassée. Rejoués sur 82d1c62fc3
(Chrome, Firefox, Android ; WebKit jamais de jour), PR `test/verifs-nuit-2026-12-14`. La session
n'a pas été ouverte par la nuit (`trier-nuit-2026-12-11` encore ouverte) : tri lancé à la main._

- **base-locale-paquet9, onze pages de l'élève** (Firefox seul, deux essais) : **défaut du test,
  périmé par un changement voulu**. 8d5ab71962 (2026-12-13, écart M61) monte
  `AchievementNotifications` pour les élèves : un canal `achievements-realtime` de plus. Sous
  Firefox, la navigation suivante du test le coupe (`CHANNEL_ERROR` de la page quittée, puis
  `SUBSCRIBED` sur la nouvelle), exactement comme `user-notifications`, déjà écarté par
  `isNavigationAbortNoise`. Le filtre couvre les deux canaux ; attendus inchangés. Écarté
  d'abord : 7dd7f1b934 (ordre de fermeture des canaux), rouge aussi une fois annulé. Rejoué vert
  (élève + prof, Chrome et Firefox : 34 verts).
- **base-locale-paquet9 › #2986 Mathoux — compteurs par classe** (les cinq) : **défaut du test,
  décor**. La page affiche 53 Mathoux en 1SPE 2 au lieu de 51, et c'est ce que compte la base :
  la mesure du chantier `grand-prix-requetes` (2026-12-13, 10 h 27 à 13 h 09, courses solo « Ma
  série » jouées par script dans la 1SPE 2 locale) a laissé 41 réponses de Grand Prix sur
  « Entiers : multiplication » ; les Mathoux des élèves 02 et 12 en sont nés à leur visite
  suivante de la Chatterie. Garde de décor (`MATHOUX_DE_LA_CLASSE`, règle de la page : notion et
  branche non archivées) : la base compte-t-elle encore 51 et 71 ? Sinon le test se dit sauté,
  « relancer `pnpm db:neuf` ». Attendus inchangés ; garde essayée dans les deux sens (53 → vrai,
  51 → sauté).
- **cahier-pastilles-auto › une série citée** (Android, deux essais) : **vrai défaut probable,
  E107**. Quatrième nuit du motif « `Entrée` sans ligne » (12 : `cahier-encadres` Android ; 13 :
  `cahier-pastilles` Chrome, `cahier-pastilles-auto` Android). Vert seul 6 fois, vert 5 fois sous
  processeur ralenti 8 fois, puis **reproduit** une fois sur Android dans une suite des tests du
  cahier : éditeur modifiable, focus dedans, curseur à la fin du texte (position 42), une seule
  ligne, `Entrée` sans effet dix secondes durant. Piste écrite dans E107 (prosemirror-view rejoue
  `Entrée` par les extensions, sur Android comme sur ordinateur). `newLineAtEnd`, en trois copies,
  devient une aide commune (`helpers/editeur-seance.ts`) dont le message d'échec donne l'état de
  l'éditeur ; attendu inchangé, test laissé rouge quand il l'est.
- **changement-de-compte › compte A puis compte B** (iPhone, deux essais ; vert toutes les nuits
  d'avant) : **défaut du test, course**, lu dans la trace (WebKit interdit de jour). La
  déconnexion est un POST `/auth/logout` suivi d'un 303 vers « / » ; `logout()` repartait dès que
  l'adresse quittait `/dashboard`, et la redirection a coupé le `goto('/auth/login')` suivant.
  Il attend maintenant « / » et le réseau calme ; attendus inchangés. Vert sur Chrome et Android ;
  WebKit : la nuit suivante dira.

Suivi du 13 : `cahier-pastilles-auto` sur iPhone vert cette nuit (le pointeur écarté tient).

**Après le tri, même jour** : David remet la base à neuf (`pnpm db:neuf`). Le remplissage calcule
les Mathoux sur l'arbre et les modèles du jour : 38 en 1SPE 2 et 32 en 2DE 3 (51 et 71 le
2026-11-23), et 4 élèves par classe au lieu de 6 (30 élèves dans 8 classes). La garde de #4050
aurait sauté le test pour toujours : les compteurs (Mathoux et élèves) sont maintenant lus en base
avec la règle de la page, sans garde (choix de David, « je suis tes recos »). Vert sur Chrome,
Firefox et Android. Le reste de `base-locale-paquet9` sur Chrome : 16 rouges sur 43, tous sur des
attendus du décor de novembre ; laissés à la nuit du 2026-12-15.

## Nuit du 2026-12-13

_Main joué : 494ed2311a. 12 rouges nouveaux (4 tests), 0 preuve cassée. Rejoués sur ad21658f8f
(Chrome, Firefox, Android ; WebKit jamais de jour), PR `test/verifs-nuit-2026-12-13`._

- **grand-prix › une course entière** (Chrome, Firefox, Android, Safari, iPhone) : **vrai défaut,
  E106**. « Mes séries » du prof répond 500 (« Impossible de charger les séries ») : le journal du
  serveur de la nuit dit `[getTeacherSeries] Évaluations illisibles : URI too long`. Les
  évaluations sont lues par `.in('series_id', <tous les ids>)`, et le prof local a 464 séries
  (335 créées les 12 et 13 par les chantiers de séries). Même risque probable en prod, non vérifié
  (MCP prod non autorisé). Reproduit seul sur Chrome ; test laissé rouge.
- **base-locale-paquet9 › #3011 Signalements de bug — 10** (les cinq) : **défaut du test, décor**
  laissé par `grand-prix.spec`. Un 11e rapport « Grand Prix : question signalée », écrit le 12 à
  08 h 26 (UTC) par une course essayée de jour, que plus aucune course n'explique : le ménage de
  `grand-prix.spec` ne passait que par les courses existantes de sa classe. Il retire maintenant
  aussi les rapports de Grand Prix dont la course n'existe plus (requête essayée dans une
  transaction annulée : 1 ligne, la bonne). Le ménage joué en local, #3011 est vert sur les trois
  projets.
- **cahier-pastilles › `[[point:`** (Chrome seul ; vert les 9, 10, 12, rouge le 11 par E105) :
  **rouge de charge, à surveiller**. La trace : `Entrée` en fin de texte ne crée aucune ligne,
  dix secondes durant. Rejoué vert seul 6 fois, puis 4 fois sous processeur ralenti 8 fois.
  Même motif que `cahier-encadres` sur Android la nuit du 12 (et premier essai Android de
  `cahier-pastilles-auto` cette nuit) : à la troisième nuit, chercher du côté de l'éditeur plutôt
  que de la charge. Un rejeu raté (module de Vite introuvable sur un serveur de dev froid) a
  laissé une pastille dans la séance du 17 novembre : séance remise à la main dans la base locale.
- **cahier-pastilles-auto › une série citée** (iPhone deux essais ; Android instable) : **défaut
  du test, position du pointeur**. La capture : les pastilles pointillées s'affichent là où le
  tap a choisi l'option de la série ; la souris de Playwright, restée sur place, survole le groupe
  et `:hover` déplie le « +N ». Le pointeur est écarté avant de vérifier le repli ; attendu
  inchangé. Vert sur Chrome et Android ; WebKit : la nuit suivante dira.

Suivis du 12 : `chapitres #1394` (iPhone) vert cette nuit ; `cahier-encadres` « Activité ▾ »
(Android) instable, `/` en début de ligne rouge sur iPhone (déjà connu).

## Nuit du 2026-12-12

_Main joué : 4abb56abe9. 14 rouges nouveaux (6 tests), 0 preuve cassée. Rejoués sur f40440091f
(Chrome, Firefox, Android ; WebKit jamais de jour), PR `test/verifs-nuit-2026-12-12`._

- **affectations-declinaison** (Chrome, Firefox, Android, Safari, iPhone) : **défaut du test,
  périmé par un changement voulu**. edd2beaceb (2026-12-11, ADR 0054) : une distribution vise une
  classe OU des élèves choisis, jamais les deux. Le test cochait la classe B puis un élève de A ; il
  passe par « À des élèves choisis » pour nommer l'élève de A. Attendus inchangés (avertissement
  Q33, badge, confirmation unique). Rejoué vert sur les trois projets.
- **palotin-paquet7 › #2574 Marché sans consentement** (Chrome, Firefox, Android, Safari, iPhone) :
  **défaut du test, décor**, d'un autre test. `programme.spec` pose E17 en 5e, E18 sans niveau et
  E19 en 1re générale, puis remet le niveau qu'il avait **lu** en entrant : un passage interrompu
  ou joué sur deux projets en même temps (piège déjà noté le 11) a laissé ces niveaux, relus
  ensuite comme « d'origine » à chaque passage. E19 n'était plus en 2nde : plus de question
  « As-tu 15 ans ou plus ? ». `programme.spec` prend désormais le niveau d'origine dans la classe
  de l'élève (décor de `db:seed-riche`) ; la base locale est remise (17 et 18 en 1_SPE, 19 en 2,
  20 en 6). Rejoué vert sur les trois projets.
- **blockly-paquet8 › #2742 variable `n`** (Chrome deux essais ; Android instable les 10, 11 et 12) : **défaut du test, course**. La trace : liste des variables lue 2 ms après la fermeture de
  la boîte de Blockly, qui crée la variable au tour suivant ; l'arbre de la page montre bien `n`
  dans le volet. Lecture attendue (`expect.poll`) ici et aux trois autres lectures qui suivent une
  création ; attendus inchangés. Rejoué vert six fois, puis tout le groupe #2742 sur Chrome et
  Android.
- **base-locale-paquet9 › #3011 Notifications** (Safari deux essais, Firefox instable ; rouge ou
  instable sous WebKit les 7, 8 et 10) : **vrai défaut, E104**. La page montre la notification non
  lue mais « 0 au total » : `activityStore.fetchUnreadCounts` lit `unreadCount` dans la réponse de
  `/api/notifications/unread-count`, qui répond `{ count }`, et remet le compteur à 0 quand sa
  réponse arrive après celle de `notificationStore.fetchUnread`. Cause lue dans le code ; test
  laissé tel quel.
- **cahier-encadres › « Activité ▾ »** (Android deux essais ; « `/` au milieu » rouge aussi, déjà
  connu du 11) : **non classé, à surveiller**. La trace : la séance (NOELIE, 17 novembre, sans
  travaux) s'ouvre, l'éditeur a le focus, mais `Entrée` en fin de texte ne crée aucune ligne,
  dix fois de suite. Aucune requête réseau entre-temps. Vert seul, vert trois fois sous processeur
  ralenti 8 fois, vert à trois en parallèle : rien de changé.
- **chapitres › #1394 chapitre lié** (iPhone seul) : **non rejoué (WebKit interdit de jour), à
  surveiller**. Les deux essais butent à deux endroits différents (interrupteur « Afficher ce qui
  est masqué », puis bouton « Publier ») ; vert partout ailleurs et sur iPhone les nuits d'avant.

`cahier-pastilles-auto` sur iPhone (prochaine action du 11) : vert cette nuit, le correctif tient.

## Nuit du 2026-12-11

_Main joué : ff0cbfc9ab. 20 rouges nouveaux (7 tests), 0 preuve cassée. Rejoués sur ff0cbfc9ab
(Chrome, Firefox, Android ; WebKit jamais de jour), PR `test/verifs-nuit-2026-12-11`._

- **constructions-droits › #1615 prof : créer** (Chrome, Firefox, Android, Safari, iPhone) :
  **défaut du test, périmé par un changement voulu**. 44299f8856 (2026-12-10) retire le
  convertisseur XML et le lien « Importer XML » : le test l'attend désormais absent pour le prof aussi.
- **programme › #1583 point archivé** (Chrome, Firefox, Android, Safari, iPhone ; sauté les 9 et 10
  derrière #1581) : **défaut du test, périmé par un changement voulu**. f91b38efce (2026-12-08)
  retire les cases à cocher du cahier et la liste d'exercices « du système » : le texte fait foi.
  Réécrit : pastille du point dans le texte, puis point archivé → la pastille dit « archivé », le
  bilan ne le montre pas, l'Avancement inchangé (« archivé », pas de ratio) ; à l'enregistrement,
  ni la pastille ni l'exercice cité (`[[exercise:`) du point archivé ne comptent, l'exercice du
  point actif compte (`auto`). « Pas recochable » = `[[point:` ne propose pas un point archivé,
  couvert par `point-catalog.test.ts`. Titre changé.
- **cahier-pastilles › `[[point:`** (Chrome, Firefox, Android, Safari, iPhone),
  **cahier-pastilles-auto** (iPhone ; instable ailleurs depuis le 9), **cahier-encadres › `/` au
  milieu** (Android) : **défaut du test, décor**. Les trois prenaient « la dernière séance » de la
  base locale : un essai à la main du chantier `mon-travail` (2026-12-10, 1SPE 1) a laissé un
  brouillon dont un travail à faire tombe un vendredi, jour sans cours ; le serveur refuse alors tout
  enregistrement de la séance (400, `prepareHomework`), la pastille posée disparaît au rechargement.
  Les trois prennent une séance sans travaux à faire, et chacun la sienne (pastilles et
  pastilles-auto se partageaient la même séance en parallèle : l'instabilité du 9 et du 10).
  Attendus inchangés.
- **seances-paquet6 › #2565 clavier MathLive** (Android ; sauté les 9 et 10) : **défaut du test,
  course**. Rouge quatre fois sur quatre seul. Le test tape au clavier de l'appareil aussitôt après
  avoir touché la case : sous Chromium mobile la frappe se perd. Après l'ouverture du clavier MathLive,
  elle entre dans la case. Un élève ne frappe pas avant que le clavier soit ouvert. Le test attend
  donc le clavier avant de taper ; attendu inchangé ; vert quatre fois sur quatre.
- **base-locale-paquet9 › #3011 Modération** (Firefox) : **défaut du test, artefact du navigateur**.
  « downloadable font: download failed … status=2152398850 » (NS_BINDING_ABORTED) : police coupée
  par la navigation vers la page suivante, rejoué rouge 1 fois sur 3. Ajouté au bruit de navigation
  de Firefox (`isNavigationAbortNoise`, `helpers/pages.ts`) ; vert trois fois sur trois.
- **blockly-paquet8 › #2716 créer `x` puis `résultat`** (Android) : **rouge de charge**. Vert
  quatre fois sur quatre seul, vert toutes les nuits d'avant ; rien changé.
- **Question (tranchée, E105)** : un travail à faire dont l'échéance n'est plus un jour de cours
  (emploi du temps changé après coup, ou ligne posée à la main) bloque tout enregistrement de sa
  séance, même pour corriger une faute dans le texte. Le message nomme la date. Le commentaire de
  `resolveHomeworkItems` dit pourtant « a stored date keeps its meaning when the timetable later
  changes ». Est-ce voulu, ou faut-il garder telle quelle une échéance déjà enregistrée ?
  **Tranché le 2026-12-13** : garder telle quelle une échéance déjà enregistrée et inchangée,
  avertissement non bloquant ; vrai défaut **E105**.

## Nuit du 2026-12-10

_Main joué : c43f18a793. 113 rouges nouveaux (environ 27 tests), 0 preuve cassée. Tri du matin pas
ouvert (plus de 15 : seuil retiré le jour même, #3833) ; trié à la main (session de David), rejoué
sur `main` a5a4921bbd (30 commits après la nuit), PR `test/verifs-nuit-2026-12-10`. Presque tout
venait des changements voulus du 9 (panier, plein écran, cadre mesuré, constructions, cahier)._

- **Barre d'actions de « Ma série »** — qr-codes #1539 #1534, automaths-series #2380 #2377,
  automaths-paquet9 #2875 #2955, series-paquet9 #2936, seances-paquet6 #2554 (Chrome, Firefox,
  Android, Safari, iPhone ; ~80 rouges) : **défauts des tests, périmés par un changement voulu**.
  371b77d7cb (chantier `panier-test-ux`, décision 1) : « Commencer un test » devient l'icône
  « Commencer », « Copier le lien », la forme du lien et le QR passent dans la fenêtre
  « Partager cette série » (le QR s'ouvre par-dessus). Gestes dans `e2e/verifs/helpers/panier.ts`
  (`startCart`, `openCartShare`, `qrDialog`), attendus inchangés ; #2922 (non rouge, même geste)
  suit aussi. Firefox : la lecture du presse-papiers collait hors de la fenêtre qui garde le focus
  → le champ de collage va dans la fenêtre ouverte (`readClipboard`, `helpers/atelier.ts`).
- **controles-paquet7 › #2626 Erreurs d'une question** (Chrome, Firefox, Android, Safari, iPhone) :
  **défaut du test, périmé par un changement voulu**. b6cf22a95e (décision 6) : la solution
  encadrée s'écrit `\class{cadre-mesure}{\hspace{6px}7\hspace{6px}}` ; l'attendu suit.
- **constructions › #1659/#1662** (Chrome, Firefox, Android, Safari, iPhone) : **défaut du test,
  périmé par un changement voulu**. 299c82c055 dépublie « Symétrie axiale au compas » (remplacée
  par « Symétrique d'un point au compas ») ; la liste publique l'attend absente. « Hauteur d'un
  triangle » (bibliothèque du 9) contenait « auteur » : l'absence de ligne « Auteur » se lit au
  mot. Le test « partage en trois et symétrie axiale » (non joué la nuit, après le rouge) ne lit
  plus que le partage.
- **constructions-droits › #1615 élève** (Android, iPhone) : **défaut du test, périmé par un
  changement voulu**. cf8096178d (2026-12-10) met la toile à la largeur de l'écran : 344 px sur un
  Pixel 7, le test voulait plus de 400. Seuil : 400 px ou 80 % de l'écran.
- **programme › #1581 cahier de texte** (Chrome, Firefox, Android, Safari, iPhone) : **défaut du
  test, périmé par un changement voulu**. f91b38efce (2026-12-08) retire les cases à cocher du
  « Programme travaillé » : le texte fait foi. Le test pose une pastille `[[point:` dans la séance
  et vérifie le bilan en lecture seule et la couverture `manual` ; l'Avancement (test suivant)
  retrouve son point compté. Titre changé (le geste n'est plus le même).
- **lecture-facilitee-paquet9 › #2898 #2900 allumée** (Chrome, Firefox, Android, Safari, iPhone) :
  **vrai défaut, E103** (question tranchée par David le jour même : non voulu). 633f5f0fbc
  (décision 3) pose la série en plein écran, sans en-tête ni menu : le bouton « Lecture
  facilitée » de l'en-tête est sous le calque, on ne peut plus l'allumer ni l'éteindre pendant
  une série. Correctif attendu : un bouton dans la série. Test laissé rouge.
- **Rouges iPhone seuls** — reponses-unites #1578 #1573 #1574, durees-ecritures (outil 109, case à
  unité), modeles-corrections #1628, modeles-lots #1568, questions-paquet5-suite #2276 :
  **vrai défaut, E102**. Le clavier MathLive couvre « Valider » dans le calque plein écran
  (MathLive allonge le bas du `body`, pas celui du calque, qui ne défile plus). Reproduit sous
  Chromium au format iPhone 15 (393×659, tactile) : clavier à 442 px, Valider à 453 px, calque
  `scrollHeight = clientHeight`. Tests laissés rouges.
- **questions-paquet5 › #2297 corrigé du tableau** (iPhone seul) : « ta réponse : - », jugé faux au
  lieu de « forme à améliorer ». Probablement E102 (frappe sous le clavier) ; WebKit interdit de
  jour, la nuit suivante le dira.
- **cahier-encadres › menu `/`** (iPhone seul, 2e nuit) : **à surveiller**, comme le 9 (le test
  corrigé du décor n'a pas suffi sous WebKit) ; vert ailleurs.
- **base-locale-paquet9 › #3011 Notifications** (Safari seul) : **charge**, instable depuis le 6
  (flaky les 6 et 8, rouge iPhone le 7).
- Rouges connus, non retriés : #2866 #2536 #2492 #2978 sous Firefox, #2634 Tortue (charge).
- Hors nuit, vu au rejeu : **automaths-series › #2376** (Chrome, 6,8 s pour 5) au premier
  chargement du serveur de dev (13,8 s seul, Vite compile la page), vert aux deux passages
  suivants ; vert la nuit. Rien changé.
- Rejoués verts : Chrome (162 tests des fichiers touchés), Android et Firefox (139 tests des rouges
  de la nuit). Pas de WebKit de jour.

## Nuit du 2026-12-09

_Main joué : 74cd5fda9a. 27 rouges nouveaux (7 tests), 0 preuve cassée. Tri du matin pas ouvert
(plus de 15) ; trié à la main le matin (session `verifs-auto`, à la demande de David), PR
`test/verifs-nuit-2026-12-09`. Les 27 venaient des changements voulus du 8, pas de la machine._

- **seances-paquet6 › #2544 élève sans Palotin** et **base-locale-paquet9 › #2989 Palotins du
  prof** (Chrome, Firefox, Android, Safari, iPhone) : **défauts des tests, périmés par un
  changement voulu**. f1798661fd (2026-12-08, décision de David) : Palotin tiré au hasard à la
  création du compte, bandeau « Choisis celui qui te ressemble » au lieu du quiz ; la migration en
  a donné un à eleve20 (`chosen_at` vide). #2544 vérifie maintenant le bandeau sur l'accueil
  seulement, sans le fermer ni choisir (retenu en base) ; #2989 attend 1SPE 2 à 6/6, plus aucun
  « Pas de Palotin ». Rejoués verts sur Chrome, Firefox, Android.
- **atelier-cartes › lot 4a** (Chrome, Firefox, Android, Safari, iPhone) : **défaut du test,
  périmé par un changement voulu**. 4c08b50aef (L3b, « Histogramme ») et fe299623d7 (L3c,
  « Diagramme en points ») ajoutent deux actions au menu ⋮ d'une liste : cinq flèches (et non
  trois) jusqu'à « Avec une autre liste ». Rejoué vert sur les trois. Le rouge Android
  « à surveiller » du 7 (focus de la console) n'est pas revenu.
- **cahier-encadres › « Activité ▾ » et menu `/`** (« Activité ▾ » : Chrome, Firefox, Android,
  Safari, iPhone) : **défaut du test (décor)**. La dernière séance de la base locale porte
  maintenant des encadrés « Évaluation » et « Exercices » posés à la main (sujets d'évaluation
  du cahier de texte) ; le test comptait les encadrés de toute la séance. Il compte à partir de
  ce que la séance contient et retrouve son encadré par son texte ; attendus inchangés. Rejoué
  vert sur les trois.
- **cahier-encadres › menu `/`** (iPhone seul, deux essais) : **non classé, à surveiller**.
  Menu ouvert et filtré (« Exercices »), Entrée 7 ms après : aucun encadré, « /exManuel p. 112 »
  reste en texte ; aucune erreur de console. Vert sur Safari ordinateur, Chrome, Firefox,
  Android. Première nuit du test (16893c59d8, 2026-12-08). WebKit interdit de jour : la nuit
  suivante, avec le test corrigé ci-dessus, dira si c'était le décor.
- **programme › #1577 cahier de texte** (Chrome, Firefox, Android, Safari, iPhone) : **défaut du
  test, périmé par un changement voulu**, déjà remis à jour par 1b87c29d5d (PR 6 du cahier de
  texte, menus Activités retirés, mergée après la nuit). Vert au rejeu sur `main`.
- **pages-demo › #1723 formule ajoutée par Σ** (iPhone, deux essais ; instable depuis le 7, Chrome
  compris) : **défaut du test (geste)**. `x^2` tapé hors de la formule. Le test focalisait la
  formule par `focus()` : elle perd alors le focus après la première touche (8 sur 8 à 300 ms par
  touche). Avec un vrai clic, comme l'élève : 6 sur 6. Le test clique et attend le focus ;
  attendus inchangés. Rejoué vert 36 fois sur 36 (Chrome, Firefox, Android, deux tests #1723).

## Nuit du 2026-12-08

_Main joué : c41f795ff5. 10 rouges nouveaux (4 tests), 0 preuve cassée. Session
`trier-nuit-2026-12-08`, PR `test/verifs-nuit-2026-12-08`._

- **atelier-barre › #1530 Repartir de zéro…** (Chrome, Firefox, Safari ; second essai compris) :
  **défaut du test, périmé par un changement voulu**. 102a113143 (outil 117, 2026-12-07) :
  `X suit B(10;0,5)` tapé pose désormais la loi au lieu d'être refusé avec la commande à taper.
  Le test pose la loi par cette ligne (non refusée, réponse `X suit B(10 ; 0,5)`) et ne tape
  plus `.binomiale X 10 0,5` ; la suite (Charger, Ctrl+Z, `P(X=3)`) inchangée. Rejoué vert
  sur Chrome et Firefox.
- **atelier-paquet6 › #2545 chargement allégé** (Chrome, Firefox, Android, Safari, iPhone) :
  **défaut du test, périmé par un changement voulu**. 1e6087e689 (L2b, 2026-12-07) : `.stats`
  écrit `Écart type σ ≈ 2,45 (division par n)` puis l'écart type d'échantillon `s`. Attendu
  remis sur `Écart type σ ≈ 2,45 (division par n)`. Rejoué vert sur Chrome, Firefox, Android.
- **constructions › #1649 lecture continue** (Firefox, rouge aux deux essais ; Chrome et
  Android instables) : **défaut du test, course**. Reproduit seul (1 sur 12, Chrome, machine
  au repos), message « à la fin, plus d'instrument » (`compass`) ; la capture montre la figure
  nue. Mesure (10 lectures, horodatage de chaque image et état du bouton) : le compas
  disparaît dans la même image où le bouton redevient « Lecture », jamais après. Le test
  lisait ses images dès le bouton vu, avant que sa boucle `requestAnimationFrame` ait noté
  l'image suivante. Il attend maintenant (2 s au plus) que la dernière image notée soit nue ;
  attendus inchangés. Rejoué vert 16 fois sur 16 (Chrome, Firefox) et sur Android. Ce test,
  classé « charge » le 2026-12-05, avait cette même cause.
- **fiches › #1441 #1443 dupliquer une fiche** (Safari seul, deux essais ; première nuit où
  Safari le joue) : **défaut du test, course**. Trace : `page.goto` vers la fiche part 56 ms
  après l'annonce « Feuille dupliquee », pendant le `refreshAll()` de la liste ; WebKit le
  voit interrompu par une navigation vers la liste. Le test attend la ligne de la copie
  (« … (copie) ») dans la liste rechargée avant de partir ; attendus inchangés. Rejoué vert
  sur Chrome, Firefox, Android ; WebKit non rejoué (interdit), la nuit suivante dira.

## Nuit du 2026-12-07

_Main joué : 098f910784. 11 rouges nouveaux (5 tests), 0 preuve cassée. Session
`trier-nuit-2026-12-07`, PR `test/verifs-nuit-2026-12-07`._

- **atelier-graphe › lecture graphique** (Chrome, Firefox, Firefox 390, Android, Safari,
  iPhone ; second essai compris) : **défaut du test, périmé par un changement voulu**.
  becfc8775b (2026-12-06, demande de David) met une seule étiquette collée au point,
  `f(2) = 4`, au lieu des deux étiquettes `2` et `4`. Attendus remis sur le nouveau texte
  (`f(2) = 4`, `f(-1) = 1`…, `f(3) ≈ 1,73`). Rejoué vert sur Chrome, Firefox et Android.
- **gamification › #1587 #1575 #1582 un Mathou naît** (Chrome) : **défaut du test (garde de
  décor)**. Base locale remplie le 2026-11-23, plus d'essai d'eleve12 depuis le 24 : ses 11
  Mathoux dorment, la garde devait sauter le test (« décor passé »). Elle comptait les essais
  posés plus tôt par les tests voisins du même fichier (retirés seulement à la fin) : rouge
  dans la suite, sauté seul. La garde ignore maintenant les essais d'après `startedAt`.
  Attendu inchangé. Fichier entier rejoué sur Chrome : 20 verts, celui-ci sauté (décor
  passé). Le test ne redeviendra vert qu'après un `pnpm db:neuf` (David).
- **fiches › #1445 #1446 #1457 Imprimer une copie par élève** (Safari, iPhone ; second essai
  compris) : **défaut du test (course)**. Le test n'avait jamais tourné sous WebKit (sauté
  jusqu'au 6, tant qu'un test plus haut dans la suite échouait). La trace montre le clic sur
  « Imprimer une copie par élève » parti pendant l'hydratation de l'aperçu : navigation
  lancée puis abandonnée (modules annulés, « Importing a module script failed »), l'aperçu
  reste, `waitForURL(/copies/)` attend 60 s. Aucune requête `/copies` au serveur. Aperçu
  ouvert par `gotoSettled` avant le clic, attendu inchangé. Rejoué vert sur Chrome et
  Firefox ; WebKit interdit la nuit : la nuit suivante dira si ça tient. (Chrome et Firefox
  joués ensemble, ils se marchent dessus sur le décor : un projet à la fois.)
- **atelier-cartes › cartes valeur, suite, liste (lot 4a)** (Android ; second essai compris)
  : **non classé, à surveiller**. Après « Simuler avec probabilités M », la commande est
  bien dans la console mais le champ n'a pas le focus (l.566). Android seul ; rouge le 28/11,
  le 4/12 et le 7/12, instable le 1/12 et le 6/12. Pas de charge visible (test au rythme
  normal, 9,5 s, dans la trace). Non reproduit : 6 rejeux seul, 6 sous ralenti ×8, 24 à
  6 workers, tous verts. Rien changé ; ni « charge » ni écart sans reproduction.
- **base-locale-paquet9 › #3011 Notifications** (iPhone ; second essai compris) : **non
  classé, à surveiller**. La notification est listée, mais le compteur dit 0 (« 0 au total »
  au lieu de « 1 / 1 affichées »). Les deux routes (`unread`, `unread-count`) rendent le
  même total (`getUnreadCount` appelle `getUnreadNotifications`) ; toutes répondent 200
  dans la trace, dont WebKit ne garde pas les corps. Vert sur Safari ordinateur cette nuit,
  instable sur iPhone le 28/11 et sur Safari le 6/12. WebKit interdit ici : pas de rejeu.
  Rien changé.
