# Chantier annales-bac — importer les annales du bac et revoir le classement des exercices

## Reprendre ici

_Mis à jour le 2026-12-24, PR 9a mergée (#4549), en ligne depuis la 0.176.1 (vérifié) ; reste la 9b._

- **État** : annales 2021 à 2026 en prod (449 exercices). **PR 9a** mergée : code et fonctions SQL ne lisent plus `topic`, `grades`,
  `is_primary` ; `20261224121005` appliquée en prod. Code en ligne et vérifié (0.176.1).
- **Prochaine action** : **PR 9b**, destructive (liste en fin de journal, « À retirer en 9b ») :
  s'arrêter, expliquer ce qui sera perdu, coller le grep, attendre son accord. Puis clôture : versement, archivage.
- **En attente de David** : son accord pour la 9b, explication donnée le 2026-12-24.
- **Relevé 9b (prod, 2026-12-24)** : aucun usage dans `src` ; étoile toujours sur la première notion (946/946) ; 33 anciens niveaux
  absents du niveau calculé. `aller-plus-loin` prépare un script commun : lui dire de ne plus écrire `topic`, `grades`, `is_primary`.
  À adapter aussi : skill `fiches-exercices`, `docs/pratiques/fiches-exercices.md`, tests qui écrivent `topic` (`grep -w topic tests e2e`).
- **Pièges** : contenu dans
  `exercise_versions.variations`. Ne jamais nommer la plateforme d'origine. `data/` est ignoré : `git add -f`. Sujet de commit sans
  majuscule au début. Serveur : `env -u PUBLIC_SUPABASE_URL pnpm dev`.
- **Worktree** : aucun pour la 9b. `ubumaths-wt-annales-bac-2021` ne garde que la page de relecture `/apercu-annales/` (non suivie) :
  à retirer à la clôture, avec l'accord de David.

## But

1. Importer dans Chiphre les exercices des annales du bac (spécialité Terminale, 2021–2026, 445 exercices découpés).
2. En profiter pour revoir le classement des exercices, que David trouve bancal.

## Matière première

- Énoncés : `extern/banque-bac/<année>/tex/` (LaTeX) et `typ/` (Typst), sujets entiers dans `archives/`.
  Transcription d'origine : APMEP. Corrigés retirés (décision E).
- Index et tags par thème : `extern/banque-exercices/src/json/dictionnaireBAC.ts`.

## Décisions (David, 2026-12-20)

| Sujet                  | Décision                                                                                                                                                                                          |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| B. Source d'une annale | Une fiche **sujet d'examen** structurée (examen, année, mois, centre, jour) qui regroupe ses exercices numérotés ; le texte de source s'en déduit. Texte libre gardé pour les sources sans sujet. |
| D. Volume              | **2025 d'abord** (76 exercices) pour roder, puis le reste par gros lots.                                                                                                                          |
| E. Correction          | Import **sans correction**, en brouillon visible du prof seulement ; corrections rédigées par nous au fil de l'eau, avec une liste « annales sans correction ».                                   |
| F. Texte               | Mots et formules repris (texte officiel du sujet), vérifiés contre le PDF officiel ; mise en forme recréée dans notre format ; **figures refaites** avec nos outils.                              |
| A. Classement          | **À étudier ensemble en détail** (pas de reclassement décidé).                                                                                                                                    |
| C. Catégorie           | **À réfléchir en profondeur** pour qu'elle soit cohérente et vraiment utile.                                                                                                                      |

## Mesures (prod, lecture seule, 2026-12-20)

- 487 exercices. Catégories : automatisme 304, application 168, synthèse 10, recherche 5. Le code en
  propose 9 (`EXERCISE_CATEGORIES`, `src/lib/exercises/types.ts`) ; 5 ne servent jamais (adaptation,
  tâche complexe, situation-problème, challenge, mission).
- Rien ne dépend de la catégorie, sauf l'affichage (page élève, PDF, bibliothèque) et un filtre.
- Catégorie d'exercice et catégorie de la fiche qui l'utilise : « Entraînement technique » ← automatisme
  240, application 28, recherche 4 ; « Applications » ← application 125 ; « Automatismes » ←
  automatisme 71 ; « Révisions » ← application 24, automatisme 16. **« Automatisme » a donc deux sens**
  pour un exercice : exercice technique d'entraînement, ou automatisme au sens des fiches d'automatismes.
- `topic` (texte libre) encore rempli sur les 487 exercices ; 124 exercices sans notion de l'arbre
  (88 automatismes, 36 applications) ; « BAC » et « Concours général » employés comme `topic`.
- Tags d'exercices surtout de contenu (« polynômes du second degré » 34, « dérivée » 21, « intégration »
  13), contre l'ADR 0019 (tag = mot transversal).
- Source : 11 exercices sur 487 ; types de source : Bac, Concours, Épreuve anticipée.
- **Ni la bibliothèque** (`/dashboard/teacher/contenu/exercices`) **ni le sélecteur d'exercices d'une
  fiche** (`ExerciseSelector.svelte`) ne filtrent par notion ni par source : l'arbre est saisi mais ne
  sert pas à retrouver un exercice.

## Phase 0 — tour 1 (réponses de David, 2026-12-20)

| Question                      | Réponse                                                                                                                                                                                                                      |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Q1. À quoi sert le classement | **Retrouver vite un exercice en composant une fiche** d'abord ; bilans en bonus ; presque rien pour l'élève.                                                                                                                 |
| Q2. La catégorie répond à     | **Le genre de tâche** (pas le moment dans le chapitre, pas de suppression).                                                                                                                                                  |
| Q3. Liste des catégories      | **Technique** (l'actuel « automatisme », renommé) · **Application** · **Synthèse** · **Recherche** ; les 5 valeurs jamais employées disparaissent. David veut aussi **pouvoir filtrer les QCM** : comment le noter → tour 2. |
| Q4. Tags                      | **Hors de ce chantier** : rouvrir un chantier dédié aux tags, à revoir complètement (doublons avec le classement). Inscrit dans `futurs-chantiers.md`.                                                                       |
| Q5. Difficulté d'un exercice  | **Non** : la difficulté est subjective.                                                                                                                                                                                      |

## Phase 0 — tour 2

Posé le 2026-12-20 : marquer un QCM, filtres de recherche, niveau d'un exercice, rangement d'une annale dans l'arbre.

- **Q6 (David, 2026-12-20)** : le besoin est de repérer les exercices officiels du bac **en forme de QCM**
  (transversaux, entraînement particulier), pas « contient un bloc `choix` ». Décision : un champ
  **format** posé exprès — **Classique** (défaut) · **QCM** · **Vrai ou faux** ; filtre « Format ».
  À l'import : QCM si tag `QCM` de l'index (42 annales) ou énoncé « questionnaire à choix multiples » ;
  Vrai ou faux si « indiquer si elle est vraie ou fausse » (~46 énoncés) ; David vérifie à la relecture.
  Terme ajouté à `CONTEXT.md`.
- **Méthode (David)** : les questions suivantes **une par une**, en expliquant les tenants et aboutissants.
- **Q7 — filtres (David, 2026-12-20 : propositions validées)**. Bibliothèque **et** sélecteur de fiche,
  **mêmes filtres**, **gardés dans l'adresse** :
  1. **Notion** (arbre ; un nœud inclut tout ce qui est rangé dessous ; tous les nœuds d'un exercice
     comptent ; choix par recherche, plusieurs nœuds = ET — voir « Filtre Notion » plus bas) ;
  2. **Thèmes** (ajouté depuis : OU dans un groupe, ET entre groupes) ;
  3. **Niveau** (calculé, Q8) ; 4. **Catégorie** (nouvelle liste) ; 5. **Format** ;
  4. **Source** : type (Bac, Brevet, Concours, Épreuve anticipée, « Sans source »), puis année et centre
     pour un sujet d'examen ;
  5. **Correction** : avec / sans / toutes (suivi des annales à corriger) ;
  6. **Recherche par mots étendue à l'énoncé** (aujourd'hui `search_text` = titre + source seulement) ;
  7. **Pas encore donné à [classe]** (fiche affectée à la classe, ou exercice affecté seul) — **dans ce
     chantier, en deuxième PR** après les autres filtres ;
  8. **Tags** : inchangés en attendant leur chantier.
- **Q8 — niveau d'un exercice (David, 2026-12-20 : option (d) réaliste validée ; « je ne peux pas tout faire à la main »)** :
  1. Le niveau est **calculé** depuis les notions de l'exercice : **« possible à partir de »** = le premier
     niveau de la filière (générale : 2nde → 1re spé → Terminale spé) où toutes ses notions ont été vues,
     d'après les points du programme qui pointent chaque nœud (un nœud large hérite du niveau le plus bas
     de ce qu'il contient). Plus de niveau coché à la main.
  2. **Exception manuelle rare** « possible aussi en… » pour les approfondissements voulus (~5 sur 360).
  3. **Travail fait une fois** : corriger les points du programme mal placés dans l'arbre (point de 1re
     accroché à la notion parente, sous-notion ne portant que le point de Terminale), d'après une liste
     de contrôle. Cas à trancher avec David : « suite auxiliaire » en 1re (sujet 0 de l'EAM).
  4. **Filtre** : les exercices dont le niveau calculé est exactement le niveau choisi en tête ; case
     « seulement ce qui est nouveau à ce niveau » (effet d'escalier).
  5. Une annale garde son niveau d'épreuve dans la **source** (filtre Source « Bac ») : rien à saisir.
  6. `exercises.grades` disparaît au profit du calcul : **migration destructive**, s'arrêter et expliquer
     le moment venu ; tous les exercices doivent être rangés avant (les 124 sans notion n'auraient plus
     de niveau).
  - Mesure à l'appui (prod) : sur 360 exercices de voie générale rangés, la règle donne le niveau coché
    pour **322 (89 %)** ; 19 « plus tôt » (notions de 2nde revues en 1re : pas une perte, « à partir
    de ») ; 19 « plus tard » : ~13 points du programme mal placés, ~5 approfondissements voulus, aucun
    exercice mal rangé. Une erreur de rangement (oubli, nœud trop large) produit du **bruit**, pas du
    silence ; seule une notion ajoutée à tort cache un exercice.
  - Écarté : (a) à la main (silence, figé aux réformes, trop de gestes) ; (b) points du programme par
    exercice (0 sur 487 aujourd'hui, effort énorme, double classement) ; (c) tous les niveaux des
    notions (« Probabilités conditionnelles » → 7 niveaux) ; (e) main + garde-fou (encore un geste par
    exercice).
  - **ADR à écrire en fin de phase 0** (classement des exercices : catégorie, format, sujet d'examen,
    niveau calculé).
- **Q9 — notions d'un exercice (David, 2026-12-20)** : **principales + secondaires, « lecture 2 »** :
  - **principales = des notions** (jamais une branche, ni une sous-notion), **choisies** comme le cœur de
    l'exercice (titres des parties, objet étudié) ; **plusieurs** possibles ;
  - **secondaires = des sous-notions**, une par contenu précis qu'une question mobilise, quel que soit le
    nombre de questions ; **exception** : une notion sans sous-notion (15 sur 135, au lycée « Valeur
    moyenne ») peut être secondaire ;
  - rangement sur le nœud le plus précis ; un simple outil de calcul en passant ne compte pas ;
  - filtre Notion : case **« principales seulement »** ; sur une sous-notion elle veut dire « sous-notion
    présente **et** sa notion parente principale » ; tri : principales en tête ;
  - **amende l'ADR 0019** (« une principale au plus ») : retirer l'index unique
    `exercise_classifications_one_primary` (additif), adapter `ExerciseNotionsEditor` ; reprise des
    exercices rangés : 319 des 363 principales sont des sous-notions → leur notion parente devient
    principale, la sous-notion passe secondaire (migration de données, rien de perdu) ;
  - exemple de référence : Bac 2025 Métropole J1 ex. 2 → principales Logarithmes · Convexité · Calcul
    d'intégrales · Limites de fonctions ; secondaires point d'inflexion · inégalités de convexité ·
    intégration par parties · aire entre deux courbes · nombre dérivé · tangente · se ramener au second degré.
  - Écarté : une seule principale (choix arbitraire entre deux cœurs) ; principale = notions parentes
    déduites (« lecture 1 » : ne dit plus rien du rôle, redit l'arbre) ; principale = branche (« Fonctions »
    = la moitié des exercices ; contraire aux ADR 0019/0020) ; règle « une partie ou ≥ 2 questions ».
- **Doublons de l'arbre expliqués** (2026-12-20) : un doublon = un même contenu rangeable à deux endroits
  (pas un même mot). Trouvés au lycée : second degré (Fonctions › Second degré › racines / signe / parabole
  contre Algèbre › Équations : second degré › discriminant, Inéquations : second degré, Géométrie repérée ›
  parabole) ; produit cartésien (Ensembles) contre principe multiplicatif, k-uplets (Dénombrement) ;
  échantillons (Statistiques › Échantillonnage contre Probabilités › Sommes et concentration). Voisins : « degré 3
  et factorisation » (1re spé) rangé sous Nombres complexes ; primitives sous « y′ = f ».
- **Remarque de David (2026-12-20), qui rouvre Q9** : le vocabulaire est ambigu (« notions de l'exercice »
  contre notions de l'arbre). Les notions d'un exercice **ne doivent pas calquer l'arbre** : l'arbre est un
  **catalogue détaillé**, les notions d'un exercice en **saisissent l'esprit** (ce qui évite aussi les
  doublons). **Nom tranché (David, 2026-12-20) : « thème »**, valeur d'une liste fermée, plusieurs par
  exercice ; l'arbre garde le contenu détaillé (niveau calculé, recherche fine, points du programme). Les mots
  « principale / secondaire » tombent. À rouvrir explicitement dans l'ADR : ADR 0020 point 1 (taxonomie
  « unique »), ADR 0019 (qui remplaçait `topic`). **Liste (David, 2026-12-20) : option (a)**, une liste neuve tirée de l'index du bac (19 mots de contenu)
  et des bons « topic » actuels, au grain d'un titre de chapitre (ni « Fonctions », ni « discriminant »), sans
  niveau (« Suites » sert en 1re et en Tle), ~40 thèmes pour le lycée, collège plus tard. Écartés : le niveau
  notion de l'arbre (copie l'arbre et ses doublons) ; les chapitres par niveau (doublés, liés au programme).
  Brouillon à relire branche par branche : Analyse (Second degré, Fonctions affines, Dérivation, Exponentielle,
  Logarithme, Fonctions trigonométriques, Suites, Récurrence, Limites de suites, Limites de fonctions, Continuité
  et TVI, Convexité, Primitives, Calcul intégral, Équations différentielles) · Calcul et algèbre (Calcul
  littéral, Équations et inéquations, Pourcentages et évolutions) · Géométrie (Vecteurs, Géométrie repérée,
  Produit scalaire, Trigonométrie, Géométrie dans l'espace) · Probabilités et statistiques (Statistiques,
  Probabilités, Probabilités conditionnelles, Variables aléatoires, Loi binomiale, Loi géométrique, Dénombrement,
  Concentration et loi des grands nombres) · Expertes (Nombres complexes, Arithmétique, Graphes et matrices).
  **Python et Tableur (David, 2026-12-20) : des tags** (`python`, `tableur`), posés à l'import d'après l'index ;
  le chantier des tags les reprendra. Règle : le thème dit de quoi parle l'exercice, le tag ce qu'il fait faire
  en plus. Écartés : thème « Algorithmique et programmation » (Python n'y tient souvent que 1–2 questions sur
  10–17) ; case « contient du Python » (le tag fait ce travail).
  **Lien thèmes ↔ arbre (David, 2026-12-20) : table de correspondance qui sert seulement à PROPOSER.**
  Chaque thème renvoie aux nœuds qui en relèvent (« Second degré » → ses trois endroits de l'arbre : les
  doublons s'y résorbent). Les nœuds d'un exercice proposent ses thèmes (les plus fréquents précochés), David
  valide sur la page de relecture ; pour les annales, les mots de l'index donnent aussi les thèmes. Le filtre
  par thème ne lit que les thèmes CHOISIS. Contrôle possible : thème sans aucun nœud correspondant. Écartés :
  aucun lien (double saisie, pas de contrôle) ; thèmes calculés (= « lecture 1 », catalogue au lieu de l'esprit).
  **Sort de `topic` (David, 2026-12-20) : convertir puis supprimer.** Une table « topic → thème » donne le
  thème des 294 exercices au topic net (dont 97 sans nœud, pour qui c'est la seule information) ; les 193 au
  topic trop large (Calcul, Fonctions, Géométrie, Algèbre, Automatismes, Optimisation, BAC…) reçoivent des
  thèmes proposés par leurs nœuds ; 27 restent à faire à la main. La colonne est supprimée en dernier, dans
  une PR à part, après le `deploy:prod` du code qui ne la lit plus (destructif : arrêt, explication, grep).
  Écartés : l'ignorer (97 exercices sans proposition) ; la garder (deux champs pour une même chose).
- **Groupe Analyse validé (David, 2026-12-21), 18 thèmes** : Généralités sur les fonctions · Fonctions de
  référence · Fonctions affines · Second degré · Dérivation · Optimisation · Exponentielle · Logarithme ·
  Fonctions trigonométriques · Suites · Récurrence · Limites de suites · Limites de fonctions · Continuité et
  TVI · Convexité · Primitives · Calcul intégral · Équations différentielles. « Limites de suites » reste à part
  (exercices centrés sur la convergence) ; « Récurrence » est un thème, pas un tag. Optimisation n'a pas de
  nœud propre : la correspondance renverra aux extremums.
- **Groupe Calcul et algèbre validé (David, 2026-12-21), 7 thèmes** : Calcul numérique · Calcul littéral ·
  Équations et inéquations · Nombres réels et intervalles · Pourcentages et évolutions · Logique et
  raisonnement · Arithmétique (sert aussi en Tle expertes). Une équation du second degré prend le thème Second
  degré, jamais Équations et inéquations. Ensembles et produit cartésien → Dénombrement ; aires et périmètres →
  Géométrie. Constat : le topic « Calcul » désignait surtout de la technique (dérivation 19, second degré 17).
- **Géométrie : brouillon refusé par David (2026-12-21)**. Son idée : choisir d'abord Plan / Espace, puis des
  thèmes valables dans les deux (configurations, transformations, mesure) ; les vecteurs sont le cœur de la
  géométrie du lycée, donc pas un thème ; distinguer avec / sans coordonnées ; questions : produit scalaire à
  part ? représentations paramétriques et équations cartésiennes ? Grille proposée en réponse (en attente).
  David refuse un nombre imposé de thèmes par question de la grille (ex. Bac 2025 Asie sept. ex. 2 : droite
  d'Euler d'un triangle, étudiée dans un cube avec repère → plan ET espace) ; il demande pourquoi un filtre en ET.
- **Grille de géométrie validée (David, 2026-12-21), sans nombre imposé** : trois groupes de filtre, _Où_
  (Géométrie plane · Géométrie dans l'espace), _Avec quoi_ (Avec coordonnées · Sans coordonnées), _Pour faire
  quoi_ (Configurations · Transformations · Mesures). On coche tous les thèmes qui disent l'esprit. Vecteurs :
  pas un thème (langage de toute la géométrie). « Géométrie repérée » disparaît comme thème.
- **Filtre par thèmes (David, 2026-12-21) : OU à l'intérieur d'un groupe, ET entre les groupes** (règle des
  sites marchands). Les groupes ont donc un rôle de filtre, pas seulement d'affichage. Écartés : toujours ET
  (« exponentielle ou logarithme » impossible) ; toujours OU (la grille ne trie plus). Limite acceptée :
  « Suites ET Récurrence » se cherche par le filtre Notion.
- **Trois points de géométrie validés (David, 2026-12-21)** : Produit scalaire, pas un thème (outil → Mesures /
  Configurations) ; représentations paramétriques et équations cartésiennes, pas un thème (= Avec coordonnées) ;
  Cercle trigonométrique, un thème rangé en Analyse (19 thèmes en Analyse).
- **Groupe Probabilités et statistiques, en cours (2026-12-21)**. Données : 123 annales sur 429 ont un mot
  de probabilités (Probabilités conditionnelles 92, Loi binomiale 90, Variables aléatoires 43, Bienaymé-Tchebychev
  25, Dénombrement 23 ; « Probabilités conditionnelles + Loi binomiale » 44) ; aucune annale de statistiques, loi
  géométrique ou uniforme. Prod (`topic`) : Variables aléatoires 29 et Probabilités 23 (1re spé, ces dernières
  rangées en fait en probabilités conditionnelles) ; Loi binomiale 23 et Loi géométrique 16 (Tle complémentaires,
  sans nœud). Nœuds Dénombrement, Loi binomiale, Sommes et concentration, Autres lois : 0 exercice.
  **Décidé par David** : **un thème par loi** (refus d'un thème « Lois de temps d'attente » regroupant géométrique
  et exponentielle) ; **ajouter Statistiques à deux variables**.
  Liste proposée : Statistiques · Statistiques à deux variables · Probabilités simples · Probabilités
  conditionnelles · Variables aléatoires · Loi binomiale · Loi géométrique · Loi exponentielle · Loi de Poisson ·
  Dénombrement · Concentration et loi des grands nombres · Échantillonnage. Non encore validés : « Probabilités
  simples » (au lieu de « Probabilités », trop large), « Échantillonnage » (doublon de l'arbre, 2nde et Tle
  complémentaires), loi uniforme continue (thème à part ou non).
- **Groupe Probabilités et statistiques validé (David, 2026-12-21), 13 thèmes** : Statistiques ·
  Statistiques à deux variables · Probabilités simples (dont loi uniforme discrète = équiprobabilité) ·
  Probabilités conditionnelles · Variables aléatoires · Loi binomiale · Loi géométrique · Loi exponentielle ·
  Loi de Poisson · Loi uniforme continue · Dénombrement · Concentration et loi des grands nombres ·
  Échantillonnage.
- **Groupe Expertes, en discussion (David, 2026-12-21) : pas de groupe « Expertes »** (nom d'un niveau). Nombres complexes
  (un seul thème ; en géométrie, + thèmes de la grille) et Matrices → Calcul et algèbre ; Chaînes de Markov
  (thème à part) → Probabilités et statistiques ; **Graphes dans un groupe à part**. Données : 0 annale (les
  expertes ne sont pas à l'écrit), 1 exercice en prod ; décision appuyée sur le programme de Tle expertes.
- **Groupes à part validés (David, 2026-12-21)** : _Nombres complexes_ (Forme algébrique · Module, argument et
  forme exponentielle · Équations polynomiales · Complexes et géométrie) ; _Matrices_ (Calcul matriciel ·
  Systèmes linéaires · Suites et matrices) ; _Graphes_ (Vocabulaire et connexité · Matrice d'adjacence et
  chemins · Chaînes de Markov, retirées de Probabilités) ; _Arithmétique_ (Divisibilité et division
  euclidienne · Nombres premiers · Congruences · PGCD, Bézout et Gauss), retirée de Calcul et algèbre. Motif :
  grain d'un titre de chapitre (un seul « Nombres complexes » serait aussi large que « Fonctions »). Matrice
  d'une transformation : Transformations (grille) + Calcul matriciel. Total : 10 groupes, ~61 thèmes.
  **Remarque de David** : certains noms ne se comprennent pas seuls (« Forme algébrique » n'évoque pas les
  complexes) → noms à revoir.
- **Noms des thèmes (David, 2026-12-21) : règle « un nom de thème se comprend sans son groupe »** (il paraît seul
  sur la carte d'un exercice, en relecture, dans une fiche). Renommages validés : Complexes : forme algébrique ·
  Complexes : module, argument, forme exponentielle · Complexes : équations polynomiales · Graphes : vocabulaire
  et connexité · Systèmes linéaires et matrices (les systèmes 2×2 de 2nde/1re vont en Équations et inéquations)
  · Géométrie : configurations · Géométrie : transformations · Géométrie : mesures · Géométrie avec coordonnées ·
  Géométrie sans coordonnées.
- **Catégories définies (David, 2026-12-21)** : Technique = savoir-faire isolé, sans contexte ; Application = une
  notion en situation guidée, un seul domaine ; Synthèse = plusieurs chapitres, guidé ; Recherche = chemin à
  trouver. Une annale d'un seul domaine (probabilités conditionnelles + loi binomiale) est une Application, pas
  une Synthèse. Définitions reportées dans `CONTEXT.md`.
- **Filtre Notion (David, 2026-12-21)** : choix par un champ de recherche par mot qui propose les nœuds avec leur
  chemin (arbre dépliable en plus) ; plusieurs nœuds = **ET** (le OU est offert par les thèmes). Un nœud inclut
  tout ce qui est rangé dessous (Q7). La case « principales seulement » de Q9 tombe avec les mots principale /
  secondaire.
- **Doublons : revue complète (2026-12-21, prod lecture seule, 638 nœuds ; e = exercices, q = modèles de
  questions, niveaux des points du programme)**. **Décision de David : on ne modifie PAS l'arbre** ; la table
  de correspondance absorbe les doublons pour les thèmes ; la revue reste un constat, inscrite dans
  `futurs-chantiers.md` (gêne seulement le filtre Notion). Nœuds sans point du programme (ex. Géométrie
  repérée › parabole) → liste de contrôle du niveau calculé (Q8). Constat :
  - _Vrais doublons lycée → fusionner_ (on déplace points, exercices, modèles, séries, fiches, puis on archive
    le nœud vide, rien n'est supprimé) :
    1. Second degré, tout sous Fonctions › Second degré : racines (e8 q7) ← Algèbre › Équations : second degré
       (discriminant e6 q16, se ramener au second degré e1, équations incomplètes vide, notion e2) ; signe (e4
       q10) ← Algèbre › Inéquations : second degré (e5 q5) ; parabole (e5 q20) ← Géométrie repérée › parabole
       (q2, sans point) ; y loger « degré 3 et factorisation » (point de 1re spé, approfondissement du second
       degré, aujourd'hui sous Nombres complexes ; le point T_EXP reste).
    2. Fonction carré › x² = k, x² < k (e2 q8) ← Algèbre › Équations : produit et quotient › x² = a (e3 q8).
    3. Produit cartésien : le point 2nde (notation) reste sous Ensembles ; les points T_SPE/T_COMP passent sur
       Dénombrement › k-uplets.
    4. Division euclidienne : Entiers : division (q14, 6e) → Arithmétique › Divisibilité (q1, T_EXP).
    5. Logique › Implication › contraposée (vide) → archivée, Raisonnements › par contraposée garde tout.
    6. Repérage dans l'espace (1_TECHNO, vide) → Espace › coordonnées.
    7. Vecteurs › translation et vecteur (vide, sans point) → archivé au profit de Translations.
  - _Faux doublons (même mot, autre contenu) → renommer seulement_ : Statistiques › Échantillonnage ›
    fluctuation (expérimentale, simulation) / Loi binomiale › intervalle de fluctuation (calculé) ; Sommes et
    concentration › échantillons → « échantillon de variables aléatoires » ; tableaux croisés : Statistiques
    (fréquences) / Probabilités conditionnelles → « probabilités lues dans un tableau croisé » ; Expériences
    aléatoires › fréquences → « fréquence observée » ; loi uniforme discrète (loi d'une variable, T_COMP) ≠
    équiprobabilité.
  - _Parallèles voulus, on ne touche pas_ : limites de suites / de fonctions ; plan / espace (produit
    scalaire, projeté orthogonal) ; espérance et variance par loi ; écart-type d'une série / d'une variable.
  - _Voisins qui restent_ : primitives sous Équations différentielles › y′ = f (la table relie le thème
    Primitives) ; épreuves indépendantes successives / schéma de Bernoulli ; récurrence sous Suites.
  - _Primaire et collège, hors chantier_ (`futurs-chantiers.md`) : double et moitié (addition / multiplication),
    Vitesse / Unités composées (vide).
- **Liste des thèmes : celle de la table** `docs/wip/annales-bac-table-themes.md` (validée le 2026-12-21),
  **59 thèmes en 10 groupes** : Analyse 19 · Calcul et algèbre 6 · Arithmétique 4 · Nombres complexes 4 ·
  Matrices 3 · Graphes 3 · Probabilités et statistiques 13 · géométrie _Où_ 2, _Avec quoi_ 2, _Pour faire
  quoi_ 3.

## Relecture d'ensemble de la phase 0 (2026-12-21)

- **Rangement d'un exercice dans l'arbre (David, 2026-12-21)** : un exercice garde **plusieurs nœuds, sans
  rôle**, sur le nœud le plus précis. La case « principale » (`exercise_classifications.is_primary` et l'index
  `exercise_classifications_one_primary`) **disparaît** : le cœur de l'exercice passe par les thèmes. La
  migration de données prévue en Q9 (sous-notion principale → notion parente) est **abandonnée**. Retrait de la
  colonne dans la PR destructive finale (avec `topic` et `exercises.grades`), après le `deploy:prod` du code qui
  ne la lit plus : arrêt, explication, grep.
- **Points du programme d'un exercice : on les GARDE (David, 2026-12-21)**. `exercise_curriculum_points` (0 ligne
  en prod, personne n'en a encore posé) alimente le **suivi du programme** : une séance du cahier de textes qui
  cite un exercice ou une fiche compte ses points comme vus (`curriculum-coverage.ts`). Choix des points sur la
  page d'édition parmi ceux des nœuds de l'exercice ou de leur notion (règle en base). L'option (b) de Q8 n'a été
  écartée que pour **calculer le niveau**, pas pour le suivi. Exercice et modèle fonctionnent donc pareil (arbre
  - points propres), un exercice pouvant avoir plusieurs nœuds.
  * ⚠️ Lien caché : la page d'édition propose les points **par niveau coché** (`exercises.grades`) → à remplacer
    quand `grades` disparaît (Q8.6).
  * Travail à prévoir : points du programme des 445 annales et des exercices existants (proposés d'après nœuds
    et énoncé, validés par David en relecture) — avec le point 3 ci-dessous.
- Topics « BAC » et « Concours général » → donnent aussi une **source**, pas seulement des thèmes.
- Collège : 1 seul exercice en prod (3e, topic « Calcul ») → thème Calcul numérique, rien de perdu.
- **Niveau calculé, révisé (David, 2026-12-21) — amende Q8.1** : le niveau d'un exercice se lit sur **ses
  points du programme** (premier niveau de la filière où tous ses points ont été vus) ; **repli sur ses nœuds**
  (règle de Q8) seulement tant qu'il n'a pas de points. Motifs : un nœud porte souvent des points de plusieurs
  niveaux (« Second degré » : 2nde et 1re spé) ; 48 nœuds sur 638 n'ont aucun point (relevé prod 2026-12-21 :
  la plupart sont au programme avec le point sur la notion parente, ex. Limites de suites › limites usuelles ;
  une poignée hors programme, ex. Autres lois › loi de Poisson). Un exercice rangé sur un nœud sans point et sans
  point du programme correspondant = **hors programme ou pas encore relié** → signalé ; niveau donné à la main
  par l'exception « possible aussi en… » (Q8.2). La mesure des 89 % de Q8 valait pour la règle par les nœuds.
  - Conséquence à confirmer avec David : la correction des ~13 points mal placés (Q8.3) ne sert plus au niveau
    des exercices qui ont des points ; elle sert encore au repli par les nœuds et aux points proposés à la
    saisie (points du nœud ou de sa notion).
- **Point 3 — rattachement des annales (David, 2026-12-21)** : **Claude fait tout le travail** (thèmes, nœuds,
  points du programme, catégorie, format, tags, source) **méticuleusement, en prenant le temps** ; David ne valide
  rien à la main pour l'instant (**validation automatique**). Il voit seulement **les deux premières annales**
  (2025 Amérique du Nord J1 ex. 1 et 2, montrées le 2026-12-21), ensuite Claude continue seul.
- **Q8.3 retirée du chantier (David, 2026-12-21)** : Claude pose aussi les **points du programme des 487
  exercices existants** (même méthode, validation automatique) ; le niveau se lit donc partout sur les points, le
  repli par les nœuds ne sert presque plus, et la correction des ~13 points mal placés devient un constat. ✅ Ajouté le 2026-12-21 à `docs/wip/futurs-chantiers.md` (§ Doublons de l'arbre) par un commit sur `main` : le 2026-12-21 le
  dépôt principal portait un fichier indexé d'une autre session (`series-5e-calcul-litteral-progress.md`),
  `git pull --rebase` refusé, rien touché.
- **Méthode de rattachement validée (David, 2026-12-21)** sur les deux exemples : un point du programme par
  savoir-faire vraiment travaillé ; le nœud le plus précis où vit ce point ; un thème quand une partie ou plusieurs
  questions en relèvent (un outil utilisé une fois n'en donne pas) ; catégorie selon `CONTEXT.md`.
- **Correction (David, 2026-12-21) — amende la décision E** : Claude **rédige la correction de chaque annale** à
  l'import (rédigée par nous, jamais reprise d'un corrigé existant ; calculs vérifiés). La liste « annales sans
  correction » et le filtre Correction restent utiles pour les autres exercices.
- Titre : 461 exercices sur 487 ont un titre (prod, ex. « La surréservation », « Les crêpes au plafond ») ; un
  seul recopie la source (« EAM Sujet 0 (2025) Ex 2 »). Aucun champ résumé. **Décision (David, 2026-12-21)** :
  chaque annale reçoit un **titre qui évoque son sujet, jamais sa source** (ex. « Connexions stables à un
  réseau ») ; **pas de résumé** : titre + thèmes suffisent.

## ADR et comportements attendus (validés par David le 2026-12-21)

ADR écrit : `docs/adr/0058-classement-des-exercices.md` (acceptée, stockage, lecture du filtre Niveau, cas limites et découpage compris).

### Comportements attendus

- **Thèmes (édition d'un exercice)** — _nominal_ : les nœuds de l'exercice proposent leurs thèmes
  d'après la table, les plus fréquents précochés ; on coche ou décoche, plusieurs possibles. _Limite_ : un
  exercice sans nœud n'a aucune proposition, la liste entière reste choisissable ; un thème coché sans
  aucun nœud correspondant est signalé (pas refusé). _Erreur_ : un thème archivé ou inconnu est refusé
  (400).
- **Catégorie et format** — _nominal_ : Technique · Application · Synthèse · Recherche ; Classique (défaut)
  · QCM · Vrai ou faux. _Limite_ : les 304 « automatisme » deviennent « Technique » sans geste. _Erreur_ :
  toute autre valeur est refusée (Zod et contrainte en base).
- **Sujet d'examen** — _nominal_ : choisir ou créer un sujet (examen, année, mois, centre, jour) et donner
  le numéro de l'exercice ; la source affichée se déduit (« Bac 2025 Métropole J1 · exercice 2 »).
  _Limite_ : sans sujet, le texte libre reste ; le jour est facultatif (sujets en un seul jour). _Erreur_ :
  deux exercices avec le même numéro dans un même sujet sont refusés ; un sujet en double (mêmes cinq
  champs) aussi.
- **Niveau calculé** — _nominal_ : le premier niveau de la filière où tous ses points ont été vus
  (points de 2nde et de 1re spé → 1re spé). _Limite_ : sans point, règle par les nœuds ; sans point ni
  nœud pointé → « hors programme ou pas encore relié », signalé ; exception « possible aussi en… »
  ajoutée à la main. _Erreur_ : aucune (le calcul ne refuse rien, il signale).
- **Filtres** — _nominal_ : chaque filtre restreint la liste, ils se combinent en ET, l'adresse les garde
  (recharger ou partager l'adresse redonne la même liste). _Limite_ : aucun résultat → message et bouton
  « retirer les filtres » ; Thèmes : OU dans un groupe, ET entre groupes ; Notion : un nœud inclut sa
  descendance, plusieurs nœuds = ET. _Erreur_ : paramètre d'adresse invalide (valeur inconnue, UUID
  faux) → ignoré, la page s'affiche sans ce filtre.
- **Pas encore donné à [classe]** — _nominal_ : cache les exercices d'une fiche affectée à la classe ou
  affectés seuls. _Limite_ : une classe sans affectation → tout s'affiche. _Erreur_ : une classe qui
  n'est pas au prof → refus (aucune affectation d'une autre classe lue).

### Découpage en PR (proposé)

1. **Catégorie et format** : renommage `automatisme` → `technique` (migration de données), 4 valeurs,
   champ format, éditeur, affichage (page élève, PDF, bibliothèque). Petit, sans RLS neuve.
   1 bis. **Renommage des lignes `automatisme` → `technique`** (migration de données) et contrainte réduite aux
   quatre catégories, **après le `deploy:prod` de la PR 1** (sinon le code de prod, qui écrit encore
   `automatisme`, serait refusé). Retirer alors `LEGACY_TECHNIQUE_CATEGORY` et `categoryDbValues` ; la
   restauration d'une sauvegarde admin (`exercise-backup.ts`) devra convertir `automatisme` → `technique` ;
   les tests d'intégration qui insèrent encore `automatisme` exprès (`exercices-categorie-format.test.ts`)
   changent de sens.
2. **Thèmes** : tables (liste, groupes, liens, correspondance) remplies par migration depuis
   `annales-bac-table-themes.md`, RLS, éditeur avec propositions. Revue : `code-reviewer` + `security-auditor`.
3. **Sujet d'examen** : table, liens, éditeur de la source, texte déduit. Revue : idem.
4. **Niveau calculé** : vue, exception « possible aussi en… », points du programme proposés d'après les
   nœuds (plus d'après `grades`), signalement des exercices hors programme.
5. **Filtres** de la bibliothèque et du sélecteur de fiche (adresse, recherche dans l'énoncé).
6. **Filtre « Pas encore donné à [classe] »**. Revue : `security-auditor` (affectations).
7. **Données des exercices existants** : conversion `topic` → thèmes et sources, points du programme
   des 487 exercices (Claude, validation automatique), par migrations de données.
8. **Import 2025** (76 annales, script gardé, `--publier` lancé par David) : David voit les deux
   premières, puis lots suivants (2021–2024, 2026) dans d'autres PR.
9. **PR destructive finale**, après le `deploy:prod` du code qui ne lit plus `topic`, `grades`,
   `is_primary` : arrêt, explication, grep.

### Revue `code-reviewer` de la PR 1 (commit `cc051af708`, 2026-12-21) : aucun bloquant

À corriger avant d'ouvrir la PR :

1. Export/import **Markdown** perd le `format` (`src/lib/exercises/markdown-frontmatter.ts` ~100 et ~176,
   schéma de frontmatter de `validation.ts`) : l'ajouter.
2. Page publique `/exercice/[slug]/+page.server.ts:38` (`dbRowToExercise`) : catégorie brute castée, pas de
   `format` → passer par `asExerciseCategory` / `asExerciseFormat` (ou `toExercise`). Idem
   `instance-generator.ts:360`.
3. Sauvegarde/restauration (`exercise-backup.ts` 267, 421, 908, 945) : catégorie brute → `asExerciseCategory`
   à la restauration (sinon une vieille sauvegarde est refusée après la PR 1 bis).

Mineurs : `asExerciseCategory` dans `exerciseToExport(V2)` ; `?category=automatisme` dans l'adresse de la
bibliothèque est ignoré sans le convertir ; SQL de sauvegarde `ex.format ?? 'classic'` vs `asExerciseFormat`
(unifier) ; PR 1 bis : inverser le test d'intégration ligne 111 et les attentes `['technique','automatisme']`
de `src/lib/server/__tests__/exercises.test.ts`.

Revue `security-auditor` (2026-12-21) : **aucun bloquant**, `db:migrate` permis côté sécurité (migration additive
vérifiée contre la prod en lecture seule, policies inchangées, `save_exercise_with_version` en `security invoker`).
À corriger : (a) `src/lib/server/validation/backup.ts:75` borner la catégorie restaurée
(`z.enum([...EXERCISE_CATEGORY_VALUES, 'automatisme']).transform(...)`, rejoint le point 3 ci-dessus) ; (b) ajouter au
test d'intégration le cas « format changé par `save_exercise_with_version` » (auteur OK, élève refusé).

### Revues traitées (2026-12-21, commit `a71368ace2`)

- Point 1 : le Markdown porte le `format` ; un export Markdown 2.0 ne se relisait **pas du tout** (frontmatter limité à `1.0`) : corrigé, test d'aller-retour.
- Point 2 : page publique par `asExerciseCategory` / `asExerciseFormat` (test rouge sans le correctif). `instance-generator.ts` reçoit l'exercice déjà converti : rien à changer. `get_exercise_by_share_token` ne rend pas `format` (exercice par jeton lu `classic`) : sans effet tant que la page publique n'affiche pas le format ; à reprendre si un jour elle l'affiche.
- Point 3 et sécurité (a) : restauration `automatisme` → `technique`, catégorie bornée 1–50 **sans** `z.enum` : la souplesse voulue par un test existant (vieille sauvegarde restaurable, contrainte de la base ligne par ligne) est gardée. SQL de sauvegarde : `asExerciseFormat`.
- Mineurs : `?category=automatisme` → filtre Technique. `exerciseToExport(V2)` laissé tel quel (un export `automatisme` se réimporte en `technique`).
- Sécurité (b) : trois cas `save_exercise_with_version` (auteur, format inconnu 23514, élève) au test d'intégration.
- Rendu vu (`pnpm voir`, ordi, prof) : éditeur d'un exercice `automatisme` → « Technique », menu à 4 catégories, format « Classique » ; bibliothèque `?category=automatisme` → filtre Technique, 278 exercices, badge QCM ; 0 erreur de console.

## PR 2 — thèmes

### Réponses de David (2026-12-21)

- **Question d'accès** : d'accord avec la proposition. Liste des thèmes, groupes et correspondance lisibles par
  tous (même sans compte), écrits par l'admin seul ; thèmes d'un exercice lus quand on lit l'exercice, écrits par
  le prof auteur (comme ses nœuds) ; aucune donnée d'élève lue en plus.
- **Correspondance enregistrée dépliée** (David suit la recommandation) : la migration lit la table une fois
  (nœud = lui et sa descendance, exceptions « sauf » respectées) et écrit une ligne par nœud et par thème. Un
  nœud ajouté plus tard ne propose rien tant qu'il n'est pas ajouté ; contrôle des nœuds sans thème prévu.
  Écarté : héritage du parent (les « sauf » ne s'expriment pas → thèmes en trop précochés).
- **Précochés** : **tous** les thèmes proposés arrivent cochés, triés du plus fréquent au moins fréquent.

### Réalisé (2026-12-21)

- Migration `20261221130337_themes_exercices.sql` : `exercise_theme_groups`, `exercise_themes` (`key` stable,
  `archived_at`), `exercise_theme_links` (policies calquées sur `exercise_classifications`, pas d'UPDATE, trigger qui
  refuse un thème archivé en 23514), `exercise_theme_nodes` (dépliée depuis la table validée : règles `tree`/`self`
  et exceptions « sauf », arrêt si un chemin est introuvable ou ambigu). 105 nœuds sans thème : primaire et
  collège, plus la notion « Probabilités › Autres lois » seule.
- `src/lib/exercises/themes.ts` (propositions, signalement, précochage), `src/lib/server/exercise-themes.ts`,
  route `PUT /api/exercises/[id]/themes`, `ExerciseThemesEditor.svelte` sous le bloc « Notions ».
- **Règle « Géométrie sans coordonnées »** : « nœuds de géométrie » lus comme **les nœuds de la branche Géométrie**
  de l'arbre (lecture de Claude, après la revue : sinon un exercice de complexes, « Interprétation géométrique », ou
  de matrices, « Transformations du plan », recevait « sans coordonnées » coché d'office). À rouvrir si David
  l'entend autrement.
- Revues : `security-auditor` aucun bloquant, `db:migrate` permis ; tests de refus ajoutés. `code-reviewer` aucun
  bloquant : règle géométrie (ci-dessus), relecture de la page après un échec d'enregistrement, ordre stable des
  thèmes, `aria-live`, test du composant, test de `setExerciseThemes` contre la base, compte total de la
  correspondance. Laissé : panne de lecture des thèmes = page en 500 (la migration passe avant le déploiement).
- Doublon assumé de la table : « densité et aire », « fonction de répartition », « espérance et variance » de
  Autres lois proposent Loi exponentielle **et** Loi uniforme continue (précochées toutes deux).
- Vu à l'écran (Playwright, ordi et téléphone, compte prof) : proposés précochés, enregistrement, thème signalé,
  liste complète par groupe ; 0 erreur de console.

### PR 2 bis — complexes et matrices « avec coordonnées » (2026-12-21)

David, après explication de la règle « sans coordonnées » (limitée à la branche Géométrie) : « je propose que les exercices de matrice et de nombres complexes liés à la géométrie proposent le thème de géométrie avec coordonnées », puis « oui » à la liste : Nombres complexes › Interprétation géométrique (et ses 5 sous-notions, « racines de l'unité » comprise) et Matrices › Transformations du plan (et « matrice d'une transformation »). Migration `20261221162159` (8 lignes, insertions seulement), aucun changement de code ni d'accès. Test d'intégration rouge sans elle (585 ≠ 593, thèmes du nœud), vert avec.

## PR 3 — sujet d'examen

### Phase 0 (2026-12-21) : ce que les annales montrent

Relevé des 103 sujets de `extern/banque-bac/` (2021–2026) : les cinq champs de l'ADR (examen, année, mois,
centre, jour) ne suffisent pas à distinguer tous les sujets.

- **Précision** en plus du centre : `secours` (2025 Amérique du Nord J2), `groupe1`/`groupe2` (2023 Centres
  étrangers), `devoile` (2024 Métropole), `sujet0` (2021 et 2024, sans centre ni jour).
- **Sans centre** : sujets zéro, sujets de mars 2021 (J1 et J2 seulement).
- **Sans jour** : sujets de 2021 (une seule épreuve).
- **Même année, centre et jour, mois différent** : 14 cas (juin ou mai, puis septembre). Le mois doit donc
  paraître dans le texte, sinon « Bac 2025 Métropole J1 · exercice 2 » désigne deux sujets.
- `source_types` (Bac, Concours, Épreuve anticipée) sert de liste des examens : `exam_papers.source_type_id`.

### Questions à David

- **Q1 Précision.** Un sixième champ facultatif, liste fermée : secours · groupe 1 · groupe 2 · sujet
  dévoilé · sujet zéro ; compté dans « sujet en double ». Ex. « Bac 2025 Amérique du Nord mai J2 (secours) ».
  Recommandation : oui, liste fermée (le texte libre ferait « Secours » et « secours » deux sujets).
- **Q2 Mois dans le texte.** Recommandation : toujours, après le centre : « Bac 2025 Métropole juin J1 ·
  exercice 2 », « Bac 2025 Métropole septembre J1 · exercice 2 ».
- **Q3 Centre.** Facultatif (sujets zéro, mars 2021) ; texte libre avec la liste des centres déjà saisis
  proposée ; deux centres qui ne diffèrent que par la casse sont le même. Recommandation : oui.
- **Q4 Question d'accès** (reprise de l'ADR) : qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
  Les sujets d'examen (liste de référence, sans donnée personnelle) lisibles par tous, même sans compte ;
  créés, modifiés, supprimés par l'admin seul (dans l'éditeur, « créer un sujet » n'apparaît qu'à l'admin,
  un prof choisit dans la liste). Le sujet et le numéro d'un exercice se lisent quand on lit l'exercice et
  s'écrivent par qui écrit l'exercice. Un sujet qui a des exercices ne se supprime pas. Aucune donnée
  d'élève lue en plus.

### Réponses de David (2026-12-21)

- Q1 à Q4 : « je valide », telles que proposées.
- **Q4 corrigée** : l'éditeur ne s'ouvre qu'à l'auteur (compte prof, jamais admin), donc « créer un sujet » réservé
  à l'admin ne s'afficherait jamais. David : **le prof crée aussi un sujet** depuis l'éditeur ; modifier et supprimer
  restent à l'admin.
- **Texte déduit écrit en base** (David suit la recommandation) : choisir un sujet fait écrire par la base « Bac 2025
  Métropole juin J1 · exercice 2 » dans `exercises.source` ; l'admin qui corrige un sujet fait réécrire le texte de
  ses exercices. Les lectures de `source` (page élève, PDF, bibliothèque, recherche, sauvegarde) restent telles
  quelles. Écarté : texte calculé à chaque lecture (chaque lecture à changer, recherche par mots aveugle jusqu'à la
  PR 5).

### Réalisé (2026-12-21)

- Migration `20261221170522_sujets_examen.sql` : `exam_papers` (examen = `source_types`, année, mois, centre, jour,
  précision ; index unique sur les six, centre sans casse, absents égaux ; pas d'auteur, rien de personnel), champ
  calculé `exam_paper_label` (seul endroit où le nom se fabrique), `exercises.exam_paper_id` +
  `exam_exercise_number` (1 à 20, ensemble, unique par sujet, FK RESTRICT), trigger `exercises_exam_source`
  (écrit `source`) et `exam_papers_rewrite_sources` (SECURITY DEFINER, réécrit `source` quand l'admin corrige).
  Policies : lecture tous ; création prof ou admin ; modification et suppression admin.
- Tests d'intégration `tests/integration/sujets-examen.test.ts` : 18 rouges sans la migration, verts avec.
- `src/lib/exercises/exam-papers.ts` (sans import), `src/lib/server/exam-papers.ts`, `POST /api/exam-papers`
  (double → sujet existant rendu, `existed: true`), `ExamSourceField.svelte` dans « Métadonnées » (année, puis
  sujet de l'année, numéro, aperçu ; « Nouveau sujet »). PUT de l'exercice : sujet et numéro (Zod, ensemble),
  numéro déjà pris → 409. Page « Nouvelle Corvée » : texte libre seulement.
- Vu à l'écran (Playwright, compte prof, base locale) : choix d'un sujet de 2021, numéro 2, enregistrement, relu :
  la base a écrit « Bac 2021 Amérique du Nord mai · exercice 2 » ; 0 erreur de console.
- Laissé : renommer un type de source (`source_types.name`) ne réécrit pas les textes déjà écrits (rare, admin) ;
  la sauvegarde admin (`exercise-backup.ts`) garde le texte, pas le sujet.
- Revues (2026-12-21) : `code-reviewer` aucun bloquant ; corrigé : retirer le sujet met son texte dans le champ libre
  (visible), l'année ne fait que filtrer (le sujet choisi reste), sujet sans numéro refusé aussi à la création, année
  hors bornes refusée avant l'envoi, tri par mois, refus 409/400 aussi au POST. `security-auditor` : bloquant B1
  (search_path du DEFINER sans `pg_temp`, garde de la CI) corrigé, plus garde d'appelant admin et déclaration dans
  `DECLENCHEURS_DEFINER_VERIFIES` (M1), centre sans caractère de contrôle ni bidi (F1). Avis : `db:migrate` permis
  une fois B1 corrigé. Laissé (F2, F3, F4) : numéro déjà pris révélé par le 409 (seul le prof écrit), renommer un
  examen ne réécrit pas les textes, `created_at` lisible.

## PR 4 — niveau calculé

Worktree `ubumaths-wt-annales-bac-niveau`, branche `feat/annales-bac-niveau` (depuis `origin/main`, 2026-12-21).

### Phase 0 (2026-12-21) : mesure en prod (lecture seule)

Règle appliquée aux 363 exercices rangés (aucun n'a encore de point du programme : tous passent par le repli sur
les nœuds). Un niveau G est **possible** si chaque nœud de l'exercice porte, dans sa descendance, un point vu au plus
tard en G (G lui-même ou un niveau qui le précède dans la filière) ; le niveau calculé = les niveaux possibles les
plus tôt. Filière supposée : collège → 2nde → 1re spé → Tle spé → expertes ; 1re spé → Tle complémentaires ;
2nde → 1re générale → Tle générale ; 2nde → 1re techno → Tle techno.

| Niveau coché | Niveau calculé (nombre d'exercices)                                                                                   |
| ------------ | --------------------------------------------------------------------------------------------------------------------- |
| 1re spé      | 1re spé 89 · 1re spé + 1re techno 73 · 1re gén + 1re spé + 1re techno 27 · 1re gén + 1re spé 12 · 2nde 13 · sans 11 … |
| 2nde         | 2nde 26 · 3e 14 · 4e 3 · 5e 1                                                                                         |
| Tle spé      | Tle spé + Tle comp 49 · Tle spé 5 · Tle comp 2 · 1re spé 1 · expertes 1                                               |

- **Plusieurs niveaux parallèles à la fois : ~180 exercices sur 363** (un nœud comme « Dérivation » porte des points de
  1re spé et de 1re techno).
- `grades.ts` dit autre chose sur deux chemins : Tle complémentaires après 1re **générale**, expertes après 1re spé
  (sans Tle spé). Le dictionnaire s'en sert.
- 11 exercices de 1re spé sans niveau : un de leurs nœuds n'a aucun point (« hors programme ou pas encore relié »).

### Questions à David

- **Q1 — chemins entre niveaux.** Proposé : la filière ci-dessus (Tle comp après 1re spé, expertes après Tle spé),
  écrite pour le niveau calculé seulement, sans toucher `grades.ts` (le dictionnaire) ; l'écart de `grades.ts` va au
  registre. Ou corriger `grades.ts` pour tous ?
- **Q1 tranchée (David, 2026-12-21) : corriger les deux liens de `grades.ts` pour tout le site.** Tle complémentaires
  après 1re spé, expertes après Tle spé. Effets : lexique (un élève de Tle comp voit les mots de 1re spé et plus ceux
  de la seule 1re générale, 7 mots ; un élève d'expertes voit les 50 mots de Tle spé), catalogue des modèles « avec
  niveaux inférieurs », entraînement libre ; badge : « Term Spé · Term Exp » reste sans tiret (même année). La base a
  sa propre copie, `grade_predecessors` (lue par `grade_ancestors`) : Tle comp y suit déjà la 1re spé ; il lui manque
  expertes après Tle spé → ligne ajoutée par la migration de la PR (additive, la ligne expertes ← 1re spé reste).
- **Q2, Q3, Q4 tranchées (David, 2026-12-21) : recommandations validées.** Q2 : le niveau calculé est une liste
  (« 1re spé · 1re techno »), l'exercice paraît sous chacun. Q3 : la page d'édition montre le niveau calculé (et d'où il
  vient) et « Possible aussi en… », la case « Niveaux » disparaît ; les badges lisent le niveau calculé, à défaut
  `grades` ; le filtre Niveau change en PR 5. Q4 : bandeau sur la page d'édition (nœud sans point : « hors programme
  ou pas encore relié » ; « aucun niveau commun ») ; la liste des signalés vient avec la PR 5.
- **Q2 — niveaux parallèles.** Proposé : le niveau calculé est **une liste** (« 1re spé · 1re techno »), un exercice
  apparaît dans le filtre de chacun. Ou un seul niveau, voie générale d'abord ?
- **Q3 — portée de la PR.** Proposé : sur la page d'édition, la case « Niveaux » cède la place au niveau calculé (lu,
  avec d'où il vient : points ou nœuds) et à « Possible aussi en… » ; les badges de niveau (bibliothèque, sélecteur,
  aperçu, page élève, page publique, PDF) lisent le niveau calculé, **à défaut `grades`** (les 124 non rangés gardent
  leur niveau jusqu'à la PR 7) ; le filtre Niveau de la bibliothèque change avec les autres filtres (PR 5).
- **Q4 — signalement.** Proposé : un bandeau sur la page d'édition (« Hors programme ou pas encore relié : le nœud X
  n'a aucun point du programme » ; « aucun niveau commun » si les nœuds ne se rejoignent dans aucune filière). La
  liste des exercices signalés vient avec les filtres (PR 5 : Niveau « non calculé »).

### Réalisé (2026-12-21)

- Migration `20261221210556_niveau_calcule_exercices.sql` (additive) : `exercises.extra_grades` (CHECK codes
  connus), `grade_predecessors` + T_EXP ← T_SPE, policy « Read curriculum points of readable exercises » (anon +
  authenticated, calquée sur les rangements) + `grant select` à anon, vue `exercise_levels` (`security_invoker`,
  calcul par exercice en `lateral` : 0,4 ms pour un, 36 ms pour 459 en local ; une première version en CTE globales
  prenait 174 ms pour un seul). Points archivés exclus. Base locale : 11 exercices signalés « pas encore relié »,
  comme la mesure de la phase 0.
- Test `tests/integration/exercices-niveau-calcule.test.ts` (17, rouges sans la migration : vue absente).
- Code : `src/lib/exercises/level.ts` (`displayedGrades` = niveau calculé, à défaut `grades`, plus l'exception),
  `src/lib/server/exercise-levels.ts` (lecture groupée), badges (bibliothèque et son tri, sélecteur, aperçu, page
  élève, page publique, PDF d'un exercice), éditeur (`ExerciseLevelField`, `ExerciseLevelWarning` au-dessus des
  métadonnées repliées), points proposés d'après les niveaux des points des nœuds (arbres lus ensemble), relecture
  de la page après chaque coche de point. `extra_grades` dans l'export, l'import et la sauvegarde admin.
- Piège corrigé au passage : `grades` avait un `.default([])` sous `.partial()` ; une mise à jour sans `grades`
  les aurait vidés. Défaut déplacé dans la création.
- Vérifié à l'écran (`pnpm voir`, base locale) : bandeau « Hors programme ou pas encore relié » avec le nom de la
  notion ; champ « Niveau » « 1ère Spé · 1ère techno, d'après ses notions » ; bibliothèque. PUT `extra_grades`
  de bout en bout : écrit, `grades` intact, `level` rendu.
- Reste pour la PR 5 : le filtre Niveau (`overlaps('grades')`) et la page de recherche lisent encore `grades` ;
  un exercice créé depuis la PR 4 a `grades = []` et n'apparaît donc dans aucun filtre de niveau.

## PR 5 — filtres

Worktree `ubumaths-wt-annales-bac-filtres`, branche `feat/annales-bac-filtres` (depuis `origin/main`, 2026-12-21).
Comportements attendus : § « ADR et comportements attendus » (Filtres), ADR 0058 point 9.

### Phase 0 (2026-12-21) : ce que le code montre

- Bibliothèque (`/dashboard/teacher/contenu/exercices`, exercices du prof) : recherche, catégorie, niveau
  (`overlaps('grades')`), « non rangés » ; dans l'adresse. Sélecteur de fiche (`ExerciseSelector.svelte`, une
  fenêtre dans l'éditeur de fiche, exercices du prof + publics, `GET /api/exercises`) : recherche, catégorie,
  niveau, tags ; rien dans l'adresse. Les deux requêtes sont écrites deux fois (`getExercises`,
  `getTeacherExercises`).
- L'énoncé et la correction vivent dans le JSON de la dernière version (`exercise_versions.shared`,
  `variations[]` : `statement_md`, `solution_md`) ; la recherche ne lit que `search_text` (titre + source).
- `ClassificationNodePicker.svelte` est une cascade (branche, notion, sous-notion), sans recherche par mot :
  la recherche par mot est à écrire (`searchNodes`, `NodeFilterField.svelte`), la cascade sert à « Parcourir l'arbre ».

### Questions à David

- **Q1 — découpage.** Proposé : **5a** = filtres côté serveur + bibliothèque (Notion, Thèmes, Niveau, Catégorie,
  Format, Source, Correction, recherche dans l'énoncé) ; **5b** = le même panneau dans le sélecteur de fiche. Ou
  tout dans une PR.
- **Q2 — où se fait le tri.** Proposé : **une fonction en base** qui reçoit tous les filtres et rend la page
  (droits du prof qui appelle, comme aujourd'hui : il ne voit que ce que la RLS lui montre). Elle seule sait
  descendre l'arbre, lire les groupes de thèmes, mettre « le niveau exact en tête », lire l'énoncé de la dernière
  version. Écarté : empiler les filtres sur la requête actuelle (une requête de plus par filtre, tri par niveau
  impossible). Question d'accès : personne ne lit rien de plus.
- **Q3 — sélecteur et adresse.** Le sélecteur est une fenêtre dans l'éditeur de fiche. Proposé : ses filtres vont
  dans l'adresse de la page de la fiche (recharger la fiche puis rouvrir le sélecteur redonne les mêmes filtres).
  Ou bien seulement gardés tant que la page est ouverte.
- **Q4 — Niveau.** Proposé : (a) le filtre lit le niveau calculé, à défaut `grades` (comme les badges) ; (b) un
  choix « Sans niveau » dans la liste montre les exercices signalés (hors programme, pas encore reliés, ou sans
  rien) ; (c) exemple 2nde : les exercices de 2nde d'abord, puis ceux de 3e, 4e… ; la case « seulement ce qui est
  nouveau à ce niveau » ne garde que ceux de 2nde.
- **Q5 — Correction.** Proposé : « sans correction » = au moins une variante sans correction (c'est la liste des
  exercices à compléter) ; « avec » = toutes les variantes en ont une.
- **Q6 — recherche dans l'énoncé.** Proposé : titre, source et texte de l'énoncé de la dernière version (toutes les
  variantes), sans la correction ; les formules sont cherchées telles qu'écrites (« exponentielle » trouve, « e^x »
  seulement si c'est écrit ainsi).

### Réponses de David (2026-12-21)

Q1 à Q6 : « je valide », telles que proposées (5a puis 5b, une fonction en base, filtres du sélecteur dans
l'adresse de la fiche, Niveau, Correction, recherche dans l'énoncé).

### Réalisé (2026-12-21, PR 5a)

- Migration `20261221221812_recherche_exercices_filtres.sql` (additive) : `search_exercises(...)`, SECURITY
  INVOKER, `authenticated` + `service_role`, rend identifiants + total ; bornée (20 nœuds, thèmes, tags ;
  200 caractères), nœud ou thème inconnu ignoré. Mesure locale : 4 ms sans filtre, ~50 ms avec niveau ou énoncé.
- Tests d'intégration `tests/integration/exercices-filtres.test.ts` : 22 rouges sans la migration ; 27 verts avec
  (élève et admin compris).
- `src/lib/exercises/filters.ts` (adresse, invalides ignorés, ancien `grades=`), `searchExerciseIds` dans
  `src/lib/server/exercises.ts` (`getExercises`, `getTeacherExercises` relisent la page dans l'ordre),
  `exercise-filter-options.ts`, `ExerciseFiltersPanel.svelte`, `NodeFilterField.svelte`, bibliothèque et
  `/api/teacher/exercises` (lit enfin `sortBy`), `/api/exercises` (filtres de l'adresse ; son Zod reste jusqu'à 5b).
- Vu à l'écran (Playwright, compte prof, base locale) : notion par mot, adresse gardée, aucun résultat → message et
  « Retirer les filtres », 0 erreur de console. Doc : `exercices.md` (En clair + détails), `base-de-donnees.md`.
- Revues : `code-reviewer` — bloquant (page au-delà de la fin : total 0) corrigé par une relecture du total ;
  corrigés aussi : nœud inconnu ignoré, année/centre seulement sous un type, message « aucun résultat » d'après
  les filtres appliqués ; noté : le sélecteur perd le multi-niveaux jusqu'à 5b. `security-auditor` — aucun
  bloquant, `db:migrate` permis ; corrigés : test élève + admin, bornes en SQL, page ≤ 1000 ; relevé hors PR : lecture
  directe de `solution_md` par l'élève (question à David).

### Réalisé (2026-12-22, PR 5b)

Worktree `ubumaths-wt-annales-bac-selecteur`, branche `feat/annales-bac-selecteur`.

- `ExerciseSelector.svelte` : le panneau de la bibliothèque (replié derrière l'entonnoir, recherche toujours
  visible), filtres dans l'adresse de la fiche, `?version=` gardé ; une réponse en retard est ignorée ; textes accentués.
- Le champ « Tags » du sélecteur disparaît : le panneau validé n'en a pas. David (2026-12-22) : ne pas le remettre ; s'il
  manque à l'usage, une liste à choisir, ici et dans la bibliothèque.
- `GET /api/exercises` : Zod de la pagination seule, un filtre invalide est ignoré. Trouvé à l'écran : un exercice
  **sans correction** faisait échouer toute la liste (500) ; `solution_md` devient facultatif dans la réponse
  (prod, 2026-12-22 : 0 variante sur 536 dans ce cas, mais les annales importées en auront).
- Vu à l'écran : `e2e/verifs/selecteur-exercices-filtres.spec.ts` (ordinateur et Android).
- Revues : `code-reviewer`, rien de bloquant ; corrigés : « page suivante » prenait les filtres en cours de saisie,
  recherche encore lancée après la fermeture. `security-auditor`, rien de bloquant, aucun accès de plus ; corrigé
  (antérieur) : un caractère nul dans l'adresse aurait donné un 500 (`filters.ts`).

## PR 6 — Pas encore donné à [classe]

Comportements déjà validés : § « Comportements attendus ». Points restés ouverts ci-dessous.

### Phase 0 (2026-12-22) : ce que le code et la prod montrent

- Prod (lecture seule) : 12 distributions de fiches, toutes à une classe et actives, sur 4 classes (17 à 75 exercices
  par classe) ; 0 exercice donné seul ; 0 exercice publié dans un chapitre ; 14 classes sur 3 années, 8 actives.
- Une distribution pointe une **version** de la fiche (`worksheet_assignments.worksheet_version_id`) : c'est elle qui
  dit quels exercices ont été donnés, pas l'état actuel de la fiche.
- Le tri irait dans `search_exercises` (un paramètre de plus, `SECURITY INVOKER`), panneau commun aux deux pages.

### Questions à David

- **Q1 — ce qui compte comme donné.** Proposé : fiche distribuée à la classe, exercice donné seul à la classe, **et**
  exercice publié dans un chapitre de la classe (absent des comportements validés).
- **Q2 — cas de la fiche.** Proposé : un brouillon de distribution ne compte pas ; une distribution programmée plus
  tard ou terminée compte ; un exercice réservé à un groupe (déclinaison) compte.
- **Q3 — élèves choisis.** Proposé : donné à quelques élèves seulement = pas encore donné à la classe.
- **Q4 — classes proposées.** Proposé : les classes actives du prof, une seule à la fois ; une classe inconnue ou d'un
  autre dans l'adresse est ignorée, et rien n'en est lu.
- **Question d'accès** : personne ne lit rien de nouveau, si Q1 à Q4 sont validées telles quelles.

### Réponses de David (2026-12-22)

« Je valide » : Q1 à Q4 telles que proposées (publié dans un chapitre compte ; élèves choisis ne compte pas).

### Réalisé (2026-12-22, PR 6)

- Migration `20261222150345_filtre_pas_encore_donne.sql` (additive) : `search_exercise_bank(...)`, la même fonction que
  `search_exercises` avec `p_not_given_to`. Nouveau nom : une surcharge rendrait l'appel ambigu, et la prod appelle
  encore l'ancienne. **`search_exercises` est à retirer dans la PR destructive finale (9)**, après le `deploy:prod`.
- Précisé en codant : une distribution **annulée** et une affectation **désactivée** ne comptent pas ; un exercice
  publié dans un chapitre encore caché compte.
- Tests : `exercices-filtres.test.ts` (10 cas neufs, rouges sans la migration), adresse, sélecteur,
  `e2e/verifs/selecteur-exercices-filtres.spec.ts` (fiche et bibliothèque). Mesure locale : 6 à 12 ms.

- Revues : `code-reviewer`, rien de bloquant ; ajouté : test du chargement avec une classe inconnue. `security-auditor`,
  rien de bloquant, aucun accès de plus, `db:migrate` permis ; ajouté : test d'un élève sur **sa** classe (fiche
  programmée, brouillon, chapitre caché, publication programmée, témoin). Connu : une distribution créée par l'admin
  ne se voit pas du prof (policies d'avant), elle resterait « pas encore donnée ».

## PR 7 — données des exercices existants

### Phase 0 (2026-12-22) : ce que la prod montre (lecture seule)

- 487 exercices, 0 thème, 0 point du programme, 0 sujet d'examen ; 363 rangés, 124 sans nœud (18 séries d'automatismes,
  36 fonctions affines, 23 loi binomiale, 16 loi géométrique, 10 variables aléatoires, 8 suites… et « debug »).
- La règle en base refuse un point hors des nœuds de l'exercice (ou de leur notion) : les 123 se rangent d'abord.
- **Piège du niveau calculé** : tous les points doivent être vus au niveau rendu. Un point de Tle spé **et** son
  jumeau de Tle complémentaires = aucun niveau commun, liste vide. Avec les seuls points de Tle spé, l'exercice quitte
  le filtre « Tle complémentaires », où le repli par les nœuds le met aujourd'hui (49 exercices ; 73 pour 1re spé et 1re techno).
- 7 exercices « BAC » déjà en prod (2021, 2024, 2025) sont aussi dans `extern/banque-bac/`, dont un modifié
  (2024 Suède J1 ex. 2). Un numéro est unique par sujet : l'import les rencontrera. Aussi 3 « EAM », 1 « Concours général ».
- Format : 487 « Classique » ; 5 ont un bloc `choix`, 9 parlent de vrai ou faux.
- Suivi du programme : aucun point enregistré dans une séance en prod ; rien ne change rétroactivement.
- Volume : 98 exercices de Terminale, 93 de 2nde et 3e, 295 de 1re spé (dont un sans niveau coché), plus « debug ».

### Questions à David

- **Q1 — méthode.** Proposé : Claude lit chaque énoncé et pose nœuds manquants, points, thèmes ; `topic` sert de contrôle
  (écart = énoncé relu), au lieu de la table « topic → thème ». Aucun nœud existant retiré, catégorie inchangée,
  format posé si l'énoncé est un QCM ou un vrai ou faux. « debug » laissé de côté.
- **Q2 — deux filières.** Proposé : points d'une seule filière (celle du niveau coché), et « possible aussi en… » rempli
  par Claude quand l'autre programme contient tous les savoir-faire de l'exercice.
- **Q3 — annales déjà là.** Proposé : 7 Bac et 3 EAM reliés à leur sujet d'examen et à leur numéro ; l'import les saute.
  Celui de Suède, modifié, garde un texte libre, et l'original sera importé. Concours général : texte libre.
- **Q4 — titres.** Proposé : ces 11 exercices reçoivent un titre qui évoque leur sujet ; l'adresse (`slug`) ne change pas.
- **Q5 — découpage.** Proposé : 7a Terminale, 7b 2nde et 3e, 7c 1re spé (deux lots) ; une migration de données par lot.
- **Question d'accès** : aucune règle ne change ; thèmes, nœuds, points se lisent quand on lit l'exercice (validé, PR 2 et 4).

### Réponses de David (2026-12-22, questions posées une par une)

- **Q1 : validée.** Thèmes choisis à la lecture de l'énoncé (règle des annales), `topic` en contrôle.
- **Q2 : proposition remplacée.** On pose les points de **tous les programmes qui couvrent tout l'exercice**, et on corrige
  d'abord le calcul du niveau (petite PR avant les données : vue `exercise_levels`, ADR 0058 point 4). Un niveau est
  possible s'il a au moins un point à lui et si chaque point est vu à ce niveau ou vient d'un programme parallèle (ni avant
  ni après lui dans la filière). « Possible aussi en… » reste rare. À vérifier dans cette PR : le bilan d'une séance ne
  retient que les points du niveau de la classe (`exercisePointsById` ne filtre pas par niveau).

- **Q3 : validée, précisée.** 6 Bac et 3 EAM reliés à leur sujet et à leur numéro ; l'import ne crée pas de deuxième
  exemplaire. Tous leurs champs sont vérifiés : classement rempli (sujet, nœuds, points, thèmes, format, tags `python` et
  `tableur`) ; catégorie, énoncé, figures et correction comparés et recalculés, écarts **signalés à David en une liste,
  jamais modifiés**. Un énoncé qui se révèle modifié : le dire avant de le relier. Suède 2024 J1 ex. 2 (modifié) : texte
  libre, l'original importé à côté. Concours général : texte libre.

- **Q4 : validée**, `slug` inchangé ; « modifié » passe dans la source de Suède. Titres (par `slug`) :
  `bac-ry32qua5` Deux suites pour approcher √2 · `bac-kjd4ypz6` Une espèce menacée sur une île · `bac-2vufdae2` Une
  exponentielle sur x − 1 · `bac-sgwsgy5r` Services au volley-ball · `bac-4brapqpg` Une dose de médicament toutes les
  heures · `fonctions-bepaa898` Une exponentielle de racine carrée · `bac-bqsrzwav` Une courbe et ses deux tangentes ·
  `concours-general-accqmnrt` Une suite avec racine carrée · `suites-stjrxpea` Une ville qui s'agrandit ·
  `probabilites-zemf53fp` Jeunes et abonnés au cinéma · `second-degre-b3jwq5qf` Position d'une parabole et d'une droite.

- **Q5 : validée, niveau par niveau.** Calcul du niveau d'abord, puis 7a Terminale (98), 7b 2nde et 3e (93), 7c 1re spé
  (295, deux fois). Après chaque lot, dire à David les hésitations, les exercices sans niveau, les écarts des annales.

### Réalisé (2026-12-22) : le calcul du niveau

- Migration `20261222171436_niveau_calcule_programmes_paralleles.sql` : la vue `exercise_levels` seule. Un niveau est
  possible avec un point à lui et aucun d'un niveau d'après ; repli sur les nœuds inchangé. 3 tests rouges sans elle.
- Bilan d'une séance (`curriculum-coverage.ts`) : les points d'un exercice suivent la règle des modèles (niveau de la
  classe, plus sa liste d'automatismes) ; avant, tous comptaient. 4 tests rouges sans le correctif.
- « Aucun niveau commun » ne peut plus venir que des notions : bandeau de l'éditeur simplifié.
- Revues : `code-reviewer`, rien de bloquant (commentaire de `level.ts` corrigé). `security-auditor`, rien de bloquant,
  aucun accès de plus, `db:migrate` permis ; ancienne et nouvelle règles comparées en prod : 0 écart sur 487 exercices.

### Réalisé (2026-12-23) : lot 7a, les 98 exercices de Terminale

- Migration `20261223065731_exercices_classement_terminale.sql` (données seules) : points, thèmes, nœuds manquants
  (déduits des points), format « Vrai ou faux » de deux exercices, titres et sujets des annales. Test
  `exercices-classement-terminale.test.ts` : rejeu sur des copies portant les vrais `slug` et nœuds, rollback compris.
- Niveaux obtenus : **66 Tle spé et Tle complémentaires · 30 Tle spé seule · 2 en 1re spé** ; aucun sans niveau.
- Pour 7b et 7c : reprendre cette migration, changer les valeurs. Le nœud d'un point s'ajoute tout seul.

**Hésitations (dites à David le 2026-12-23, tranchées : § « Réponses de David sur le lot 7a »)**

- Deux exercices descendent en **1re spé** : `geometrie-vfujj8dm` (Viviani : produit scalaire, projeté) et
  `convexite-kfbwyxdb` (Quatre fonctions, quatre dérivées : le signe de f′ suffit).
- `concours-general-accqmnrt` passe d'expertes à **Tle spé** : tout son contenu y est vu.
- Loi géométrique (16) : aussi en Tle spé, où elle n'est qu'un **approfondissement** (`TSPE-516`).
- Diagramme en barres d'une loi (`loi-binomiale-4s79bc83`, `loi-geometrique-vj23a5cr`) : gardés en Tle spé, bien que
  ce diagramme ne soit au programme que des complémentaires.
- `loi-binomiale-2gbw7s2y` et `-tq2vwx8r` (trois épreuves) : faisables en 1re spé, laissés en Terminale (« schéma de Bernoulli »).
- Esquisser une courbe (`convexite-ebepph54`, `-hmt34es9`) et continuité par les limites : Tle spé seule, sauf
  `continuite-deedz3qt` et `-ykfbuh8p` (lecture, hypothèse du TVI), donnés aussi aux complémentaires.
- `continuite-fghns62g` contient du Python sans le tag `python` (tags hors de Q1) : non touché.

**Écarts des annales (Q3 : signalés ; David valide les correctifs des trois premières le 2026-12-23 : faits par
`20261223070807_annales_corrections_contenu.sql`)**. Énoncés comparés à la transcription de `extern/banque-bac/`,
pas au PDF officiel ; nombres recalculés.

- `bac-4brapqpg` (Asie 2025 ex. 3) : **programme faux dans l'énoncé**, `(40*0.8**n)` au lieu de `(40*0.8**n)/n` :
  `mystere(9)` renvoie 2, pas 40. Correction : hérédité, dernière ligne `10 − 8 × 0,8 × 0,8ⁿ` au lieu de `10 − 8 × 0,8ⁿ` ;
  S₂ = 2,8 et non 1,8 ; S₃₉ ≈ 8,97 et non 9,97.
- `bac-kjd4ypz6` (Amérique du Nord 2021) : « Une biologiste » puis « Le biologiste » (sujet : « Un »). Correction :
  c'est u₁₁ ≈ 0,019 et non u₁₀ ; le tableau de variations demandé manque.
- `bac-bqsrzwav` (Métropole 2025) : correction de la partie B, question 3, décousue (numéros 3, 4, 5 au lieu de a, b, c,
  calculs déplacés) ; la conclusion de 3c (courbe au-dessus de la tangente) manque.
- `fonctions-bepaa898` (Asie 2025 ex. 4) : « Dresser le tableau de variations » est après 3c, le sujet le met en 3b.
- `bac-2vufdae2` : dans la correction, l'équation de T (question 4b) est donnée en 4c.
- `bac-ry32qua5` : aucun écart.
- `bac-sgwsgy5r` (Suède, modifié) : question A.4.c ajoutée (loi binomiale ?) ; « Bernouilli », numéros de la partie B décalés.

### Réponses de David sur le lot 7a (2026-12-23)

Tout est gardé, sauf :

- **Loi géométrique : réservée aux complémentaires.** Les 16 exercices perdent leurs points de Tle spé et les nœuds qui ne
  venaient que d'eux. À suivre pour l'import : `TSPE-516` (approfondissement) ne suffit pas à classer en Tle spé.
- **Deux exercices à trois épreuves** (`loi-binomiale-2gbw7s2y`, `-tq2vwx8r`) : **1re spé**. Le programme y demande la
  répétition de n épreuves de Bernoulli pour n ⩽ 4 (`1SPE-339`, `-343`, `-426`). « Épreuve de Bernoulli » est un terme de
  1re ; « schéma de Bernoulli » est de Terminale : retiré du titre et des textes, français et anglais. À suivre pour 7c.
- **Tag `python`** ajouté à `continuite-fghns62g`.

### Réalisé (2026-12-23) : lot 7b, les 93 exercices de 2nde et de 3e

- Migration `20261223091032_exercices_classement_seconde.sql` (données seules), même méthode que 7a : points, thèmes,
  nœuds manquants, format « Vrai ou faux » de quatre exercices. Test `exercices-classement-seconde.test.ts` (8 rouges
  sur 9 sans elle), rollback compris. `security-auditor` : rien de bloquant, `db:migrate` permis ; garde ajoutée sur `format`. Aucune annale dans ce lot, aucun titre changé.
- Niveaux obtenus : **86 en 2nde · 7 en 3e** ; aucun sans niveau.
- Aucun « possible aussi en… » : le filtre Niveau montre déjà un niveau **et ceux d'avant** (le niveau exact en tête, sauf
  case « Seulement ce qui est nouveau à ce niveau »). Les 8 séries d'automatismes de 2nde se voient donc en 1re spé.

**À noter**

- **Six exercices cochés 2nde descendent en 3e**, tout leur contenu y étant au programme : `algebre-k6vxn2sn` (développer),
  `algebre-mp6edf35` (factoriser avec a² − b²), `fonctions-8dwf3bfr` (Images par trois fonctions),
  `fonctions-affines-fsmprk4p` (Affine après calcul), `-j6ytq77h` (Images par une fonction affine), `-jcsjzyrb` (Lire m
  et p sur un graphique).
  Le filtre « 2nde » les montre toujours, après ceux de 2nde. Le septième, `calcul-mdrban9w`, était coché 3e.
- `fonctions-but4b3h2` (Lire le signe d'une fonction) reste en 2nde ; le point qui le dit mot pour mot est un automatisme
  de 1re spé (`1SPE-432`), non posé.
- `algebre-dd9rkjap` : énoncé tout en image (tableau d'intervalles), donc illisible pour un lecteur d'écran.
- 24 exercices d’algèbre n’ont **pas de titre** ; 31 (algèbre, calcul) ont pour **correction un seul caractère** (« * ») : lot 7d.

### Réalisé (2026-12-23) : lot 7c, première moitié (161 exercices de 1re spé)

- Migration `20261223095425_exercices_classement_premiere_1.sql` (données seules), même méthode : points, thèmes, nœuds
  manquants, format « Vrai ou faux » de cinq exercices et « QCM » de quatre, deux annales reliées à leur sujet. Test
  `exercices-classement-premiere-1.test.ts` (8 rouges sur 10 sans elle), rollback compris.
  `security-auditor` : rien de bloquant, `db:migrate` permis.
- Niveaux obtenus : **120 en 1re spé seule · 22 en 1re spé et 1re technologique · 10 dans les trois 1re · 9 en 2nde** ;
  aucun sans niveau.

**À dire à David (hésitations et constats)**

- **Neuf exercices cochés 1re descendent en 2nde**, rien n'y étant nouveau en 1re : `calcul-9kjdde53` (Développements),
  `calcul-sd8mcbdc` (Factorisations), `calcul-f4hwecak` (Equations x² = a), `calcul-bft274su` (Simplification de
  puissances) et cinq séries d'automatismes : Évolutions 1 et 2, Probabilités 1, Statistiques 1 et 2. Le filtre « 1re spé »
  les montre toujours, après ceux de 1re.
- `derivation-w83qfyya` (dériver g(ax + b)) : ce n'est plus un point de 1re spé, mais de Terminale (`TCOMP-341`,
  `TSPE-408`). Gardé en 1re, l'énoncé rappelant la formule.
- Équations et inéquations avec exponentielle (4 exercices) : aucun point ne les nomme en 1re ; classées par le sens de
  variation et les propriétés algébriques.
- Suites arithmético-géométriques avec suite auxiliaire donnée (5 exercices, dont le sujet zéro) : 1re spé.
- **Sujet zéro de l'épreuve anticipée** : le mois est obligatoire et la source ne le dit pas ; **juin 2025** est supposé.
- `suites-b7c3hfjz` est le **même exercice** que le sujet zéro `suites-stjrxpea` : non relié (numéro unique par sujet).
  `fonctions-s3xf9u6c` est le début de `mqn7cs87` (fonctions hyperboliques).
- `calcul-2hk6cbfu`, question 2 : **énoncé faux**, la somme commence à k = 0 alors qu'on divise par k (il faut k = 1).
  Non corrigé.
- Import à venir : un même centre et un même mois ont trois sujets d'épreuve anticipée (spécialité, hors spécialité,
  technologique) que `exam_papers` ne distingue pas.

### Réalisé (2026-12-23) : lot 7c, seconde moitié (134 exercices de 1re spé)

- Migration `20261223102229_exercices_classement_premiere_2.sql` (données seules), même méthode : points, thèmes, nœuds
  manquants, format « Vrai ou faux » d'un exercice, une annale reliée à son sujet. Test
  `exercices-classement-premiere-2.test.ts` (8 rouges sur 10 sans elle), rollback compris.
  `security-auditor` : rien de bloquant, `db:migrate` permis.
- Niveaux obtenus : **101 en 1re spé seule · 23 en 1re spé et 1re technologique · 5 dans les trois 1re · 5 en 2nde** ;
  aucun sans niveau. **Le classement des exercices existants est complet** (486), « debug » à part.

**À dire à David (hésitations et constats)**

- **Cinq exercices cochés 1re descendent en 2nde**, rien n'y étant nouveau en 1re : `probabilites-edrfxvby` (Lire un
  tableau croisé), `probabilites-n97v4zqg` (Compléter un arbre pondéré), `variables-aleatoires-6zstmr2c` (Calculer avec les
  formules), `-rupju366` (Vocabulaire des probabilités), `-v3hvmb7t` (Équiprobabilité).
- **Équations, inéquations et périodicité en trigonométrie** : seule la Terminale a ces points (`TSPE-457`, `-458`, `-598`).
  Gardés en 1re spé, où le cercle trigonométrique suffit : `fonctions-trigonometriques-hgunefud`, `-jqu7j7jn`, `-pek9n8md`,
  `-v9xec3hm`, `-2vcdsmqk`, `-g3ages6n`, `-qgt8n4ua`, `-u6dzgmde`.
- Deux problèmes donnés aux trois 1re, la forme factorisée et la symétrie de la parabole y suffisant :
  `optimisation-zt9q7f2y` (L'atelier de bougies) et `optimisation-82cmvnsg` (Construction d'une arche).
- Variables aléatoires : 1re technologique quand il n'y a ni linéarité de l'espérance, ni variance, ni simulation.
- `probabilites-trnxbxuz` (Monte-Carlo) garde un nœud de Terminale, « aire algébrique » : aucun nœud n'est retiré.
- Thème Optimisation non posé sur `optimisation-gah5skzn`, `-rgv6dpsp`, `-82cmvnsg` : rien à y rendre maximal ou minimal.
- **Pour le lot 7d** : dix exercices contiennent du Python sans le tag `python` (`fonction-exponentielle-93x65ada`,
  `fonctions-trigonometriques-mnnd57gm`, `nombres-jnedqj4z`, `probabilites-trnxbxuz`, `suites-d7gcpbqh`, `suites-hjhk692s`,
  `variables-aleatoires-ahtn9c2s`, `-b8ykh8r4`, `-qjwvsfvs`, `-spt436dt`) ; `geometrie-e58m48sh` et `-zh5qgpeh` sans titre ;
  numérotation de `kqzh9gve`, `optimisation-gj85n6au` et `-p8nygyvs` (**faux constat**, voir lot 7d) ;
  `variables-aleatoires-sqxjsphx`, question 1c : « le résultat de la question 2) » est celui de la 1b.

### Lot 7d : compléter les champs des exercices existants (décidé par David, 2026-12-23)

Après 7c, avant l'import des annales. Oubli du plan : seules les annales devaient recevoir titre et correction.

- **Mesure en prod (2026-12-23)** : 26 sans titre (24 en 2nde, 2 en 1re spé) ; 42 sans vraie correction, un caractère au
  plus (31 en 2nde et 3e, 2 en 1re spé, 8 en Terminale, 1 sans niveau coché, sans doute « debug », à écarter).
- **À faire** : passer en revue **tous les champs des 487 exercices** (titre, correction, catégorie, format, tags), écrire
  les titres et corrections manquants, calculs vérifiés ; énoncés inchangés, écarts signalés à David en une liste.
- David relit les deux premières corrections, puis Claude fait le reste.

### Réalisé (2026-12-23) : lot 7d, champs des exercices

- Migration `20261223111003_exercices_champs_lot_7d.sql` (données seules) ; test `exercices-champs-7d.test.ts` (8 rouges sur
  10 sans elle), rollback compris. Textes sources : `data/annales-bac/corrections/`.
- **41 corrections** (deux premières validées par David comme modèle), résultats recalculés par programme, rendu vu à la
  largeur d'un iPhone ; **32 en anglais** : les 9 autres exercices n'ont pas d'énoncé anglais.
- **26 titres** français et anglais ; quatre fautes corrigées dans des titres (« Arie », « composé », « Equations », « Evolution »).
- **29 catégories** : 22 Application → Technique (séries de calculs ou de lectures graphiques, sans contexte), 2 Technique →
  Application (cuve, chauffe-eau), 2 → Synthèse (volley-ball : probabilités et suites ; suite définie par une intégrale),
  3 → Recherche (heure du décès, échiquier, cercle de périmètre rationnel).
- **Format** : `calcul-usmurgdr` en QCM. **Tag `python`** sur les dix exercices relevés au lot 7c.
- Revue faite sur l'énoncé condensé (début et fin) de chaque exercice, en entier pour les cas douteux.

**Question d'accès posée à David (2026-12-23)** : 32 des 41 exercices sont dans des activités ouvertes. Correction déjà
libérée pour 11 (lue aussitôt) ; non libérée pour « Ensembles de nombres » (17) et « Automatismes : dérivation (2) » (4),
où elle reste cachée, par la page **et** par l'API (policies vérifiées en prod). `security-auditor` : rien de bloquant.

**Écarts dits à David, corrigés en prod le 2026-12-23** (#4501, `20261223171824_exercices_enonces_corriges.sql`)

- `calcul-2hk6cbfu`, question 2 : somme à commencer à k = 1 ; la correction le dit.
- `algebre-munwbz9t` : espace manquante après « presque isocèle » (français et anglais).
- `fonctions-5m4hvrqh`, `fonctions-aawtnexm` : « ## » affiché en fin d'énoncé. `fonctions-tfjsnp3d` : « une primitives ».
- `geometrie-vfujj8dm` : ligne des coordonnées de A' trop large sur téléphone.
- `fonctions-76b52cqf` : « les intégrale suivantes » ; `fonctions-98hrspae` : « orthonormée ».
- Constat du lot 7c toujours vrai : renvoi faux de `variables-aleatoires-sqxjsphx`, 1) c) : « question 2) » → « 1) b) ».
- **Faux constat, retiré (2026-12-23)** : numérotation de `kqzh9gve`, `optimisation-gj85n6au`, `-p8nygyvs`. Le « 1. » repris
  dans le texte source prolonge la liste, l'élève voit une numérotation continue. Rien à corriger.
- Les 9 autres défauts sont revus à l'écran (format iPhone, 2026-12-23) : tous réels.
- Neuf exercices s'appellent « Bilan technique », cinq « Vrai ou faux » : titres laissés, à préciser si David le veut.
- Hésitations : les deux exercices « ville qui s'agrandit » (`suites-stjrxpea`, `-b7c3hfjz`) sont en Synthèse alors qu'ils ne
  portent que sur les suites ; `fonctions-affines-n24f4vh3` et `-n7ra3c2f` laissés en Technique.

## Corrections des fiches (décision de David, 2026-12-22)

**Fait** (`20261222131834_corrections_fiches_base.sql`, en prod ; chantier `corrections-fiches` archivé). Constat ci-dessous : l'état d'avant.

À faire **avant l'import des annales**, dans un chantier à part (droits d'accès : phase 0, `security-auditor`).

- **Constat** : la policy `Students can view assigned exercises` (`student_has_exercise_access`) ouvre l'exercice d'une
  fiche distribuée, et `exercise_versions` suit : `solution_md` se lit par l'API **avant** la libération de la
  correction (`correction-visibility.ts`), devoirs et évaluations compris. Prod : 483 exercices sur 487 sont dans une fiche.
- **Décidé** : cacher la correction aux élèves pour les exercices donnés **par une fiche** ; la base ne la donne plus, le
  serveur l'envoie une fois libérée. Exercice public ou donné seul : inchangé (sa page montre déjà la solution).
- **Exception connue** : 11 exercices publics sont aussi dans des fiches, leur correction reste lisible par tous.

## PR 8 — import des annales 2025

- **Sources** : `data/annales-bac/2025/<année>-<mois>-<centre>-j<jour>-ex<n>.md` (énoncé) et `.sol.md` (correction).
- **Énoncé vérifié contre le sujet officiel** : Eduscol publie les PDF, à chercher par leur code (`25-MATJ1AN1` = Amérique du
  Nord J1 ; `G11` = Centres étrangers, `JA1` = Asie, `NC1` = Calédonie, `AS1` = Amérique du Sud, `ME1` = Métropole juin,
  `ME3` = septembre). Les PDF des sites de révision sont la transcription APMEP : ils ne prouvent rien.
- **Aperçu** : page temporaire `/apercu-annales/<fichier>` (non commitée, à supprimer avant la PR ; `?fin=<texte>` montre la
  correction à partir de ce texte, car `pnpm voir` ne dessine pas les formules du bas d'une page longue).
- **Largeur iPhone** : couper une chaîne de trois fractions ; dans un `array`, deux lignes de fractions se touchent (`\\[8pt]`
  sans effet), préférer deux formules séparées.
- **Écart voulu au texte officiel** : ex. 1, B.2, « égale aux nombres de connexions » → « égale au nombre ».

| Annale          | Titre                            | Catégorie   | Thèmes                                                                               | Points                                      | Tag      |
| --------------- | -------------------------------- | ----------- | ------------------------------------------------------------------------------------ | ------------------------------------------- | -------- |
| AN mai J1 ex. 1 | Connexions stables à un réseau   | Application | Probabilités conditionnelles, Loi binomiale, Concentration et loi des grands nombres | TSPE-506, 616, 617, 618, 619, 509, 526, 530 |          |
| AN mai J1 ex. 2 | Une suite et sa suite auxiliaire | Application | Suites, Récurrence, Limites de suites                                                | TSPE-386, 392, 577, 578, 1SPE-377           | `python` |

Aucun point de Tle complémentaires : ni Bienaymé-Tchebychev ni la récurrence n'y sont au programme.

**Relus et acceptés (2026-12-23)** : les 19 sujets, 73 annales.

**Classement** : il vit désormais dans le `.json` de chaque annale (le tableau ci-dessus n'est plus tenu).

**Sujets sans PDF officiel** (énoncé recoupé avec nos sources seulement, `"official": null`) : Amérique du Nord J2 et J2 secours,
Asie J2 et septembre, Polynésie J1, J2 et septembre, Amérique du Sud J2. L'index d'Eduscol refuse les accès automatiques :
David peut les y télécharger à la main ; non bloquant.

**Outil complété au passage** : bloc `courbe`, aire entre deux courbes et hachures (`aire: f ; g ; a ; b hachures`), nom de
courbe à l'écart des axes, des autres courbes et de son propre trait.

**Inscrits au registre** : V362 (`\widehat{ABC}` au chapeau décalé), L248 (`check:ubumark` muet sur un `probtree` invalide).

**Écarts à connaître** : Centres étrangers J2 ex. 2 suit notre source (le seul PDF trouvé est la version adaptée en gros
caractères) ; Amérique du Nord J2 secours ex. 2, « orthonormé » ajouté ; Métropole septembre J2 ex. 2, affirmation 5 : hypothèse
impossible du sujet, signalée à l'élève ; Amérique du Sud J2 ex. 1, « Décrire l'évènement S » gardé tel quel. Le détail est dans
les `notes` des `.json`.

**Import** (`scripts/annales/`) : essayé sur la base locale (73 créées, relance = 0), simulé sur la prod (73 à créer). PDF :
19 fiches et 19 corrigés compilés par le compilateur de la prod. Revue `code-reviewer` : aucun bloquant ; une annale laissée
sans classement par une coupure est maintenant signalée à la relance.

## PR 9 — annales 2024

- **Périmètre** : 18 sujets, 76 exercices, moins Centres étrangers J2 ex. 2 (déjà en prod). Suède J1 ex. 2 : l'original est importé à
  côté de la version modifiée (décision de la PR 7, Q3).
- **PDF officiels trouvés** (11 sujets, codes `24-MATJ…`) : Amérique du Nord J1 `1AN1` et J2 `2AN1` ; Asie `1JA1`, `2JA1` ; Centres
  étrangers `1G11`, `2G11` (versions agrandies) ; Métropole juin `1ME1`, `2ME2` ; Polynésie `1PO1`, `2PO1` ; Métropole septembre `1ME3`.
- **Sans PDF officiel** : sujet zéro, Suède, Métropole dévoilés J1 et J2, Polynésie septembre, Amérique du Sud J1 et J2.
- **Ajouté par David (2026-12-24)** : Métropole septembre J2 (`24-MATJ2ME3`), absent de nos sources, 4 exercices transcrits du PDF
  officiel. Total : 79 exercices.
- **Sujet zéro** : `2024-01-sujet-zero-ex1` à `ex8`, un seul sujet sans centre ni jour.
- **Relecture de chaque lot** : `\dots` (code brut) et `0: ||, right, \,, top` (double barre perdue) à greper, le contrôle ne les voit pas.
  Écart V363 inscrit (`\dots`, 4 exercices en prod).
- **Relecture des 16 derniers (2026-12-24)** : calculs refaits, énoncés comparés aux sources, rendu iPhone regardé. Corrigé : diagramme
  des groupes sanguins en `figure` (8e barre invisible). « 42 » du sujet zéro ex. 8 : dans la source, gardé.
- **PDF** : 19 fiches et 19 corrigés compilés par le compilateur de la prod ; deux défauts du générateur contournés dans le contenu
  (`\times\cdots` collé ; crochets dans un `array`), inscrits au registre des écarts.
- **Revue** `code-reviewer` sur `scripts/annales/` : aucun bloquant ; clé de sujet partagée entre fichiers et base.
- **Outils de la session** : PDF officiels et référentiels de classement dans `/private/tmp/claude-501/s/442968264775/scratchpad/` (`pdf/`,
  `ref/`, `brief.md` = brief des rédacteurs, à reprendre pour 2023) ; ce dossier peut disparaître au redémarrage.
- **Rédacteurs** : `pedagogy-expert`, un par paire de sujets, environ 10 minutes chacun.

## PR 10 — annales 2023

- **Périmètre** : 21 sujets, 84 exercices, aucun en prod avant l'import. Pas d'autre sujet connu dans nos sources.
- **PDF officiels trouvés** (11 sujets, sur Eduscol, codes `23-MATJ…`) : Amérique du Nord J1 `1AN1` ; Asie J2 `2JA1` ; Centres étrangers
  groupe 1 `1G11`, `2G11` (versions agrandies) ; Métropole mars `1ME1` (agrandie), `2ME1` ; Polynésie mars J2 `2PO1` ; La Réunion `1LR1`,
  `2LR1` (agrandies) ; Nouvelle-Calédonie `1NC1`, `2NC1`.
- **Sans PDF officiel** : Amérique du Nord J2, Asie J1, Centres étrangers groupe 2 (J1, J2), Polynésie mars J1, Métropole septembre (J1, J2),
  Polynésie septembre J1, Amérique du Sud (J1, J2). Le site education.gouv.fr refuse les téléchargements automatiques. Une seule passe.
- **Import** : centre « La Réunion » et précisions « groupe 1 », « groupe 2 » lus dans le nom de fichier (`…-j1-groupe-2-ex1`).
- **Rédaction** : 9 `pedagogy-expert`, un par paire de sujets, environ 15 minutes chacun. **Relecture** : 4 relecteurs qui n'avaient rien
  écrit ont refait les 84 exercices : aucune erreur mathématique ; trois défauts de mise en forme, des classements et deux titres repris.
- **Apport des PDF officiels** : une réponse de QCM fausse dans la source (groupe 1 J2 ex. 1), un titre « Partie A » en trop (Asie J2 ex. 1),
  un segment en trop et une droite mal placée sur deux figures (groupe 1 J1 ex. 3, Métropole J2 ex. 3).
- **Écarts à connaître** : groupe 1 J1 ex. 1, question 3 : l'officiel agrandi a les réponses b et c dans l'autre ordre, source gardée ; Asie J2
  ex. 1 : la lettre L désigne deux points, remarque à l'élève ; Amérique du Sud J1 ex. 4 : b strictement positif puis nul, remarque aussi.
- **PDF** : 21 fiches et 21 corrigés compilés par le compilateur de la prod et regardés en image ; un défaut contourné (code dans un tableau),
  inscrit au registre. Étape à refaire : `scripts/fiches/rendu-fiche.ts` puis `scripts/fiches/compile-prod.mjs` (`--polices-corrige`).

## PR 11 — annales 2022

- **Périmètre** : 19 sujets, 76 exercices, aucun en prod avant l'import. Les sujets « madagascar » de nos sources sont ceux de La Réunion (`LR1`).
- **PDF officiels trouvés** (17 sujets, sur Eduscol) : tous sauf Polynésie mai J1 et J2, qui ne sont que sur education.gouv.fr (téléchargement
  automatique refusé). Versions agrandies : La Réunion J1 et J2, Métropole mai J1 et J2.
- **Rédaction** : 9 `pedagogy-expert`, environ 15 minutes chacun. **Relecture** : 5 relecteurs neufs ont refait les 76 exercices : aucun résultat
  faux. Repris : une justification fausse (continuité, Asie J1 ex. 4), un programme sans `import` (La Réunion J2 ex. 4), un titre qui donnait
  la réponse, deux codes de classement, des figures et des tableaux.
- **PDF** : 19 fiches et 19 corrigés compilés par le compilateur de la prod, regardés en image, 0 débord. Trois défauts invisibles à l'écran,
  corrigés dans le contenu : deux tableaux trop larges, des astérisques dans une cellule. Apostrophe d'un vecteur (`\vec{u}\,'`) imprimée sur
  la ligne : défaut du générateur, V370 au registre des écarts.
- **Écarts à connaître** : Polynésie mai J1 ex. 2, « On choisit 10 personnes » (la source oublie le nombre) ; Centres étrangers J2 ex. 1,
  question 3, « Si F est une primitive de f » ajouté (absent du PDF) ; Métropole mai J2 ex. 3, question 9, point P (le PDF agrandi dit L, déjà
  pris) ; Asie J2 ex. 4, « descendances » expliqué à l'élève. Le détail est dans les `notes` des `.json`.

## PR 12 — annales 2021

- **Périmètre** : 13 sujets, 65 exercices, dont 2 déjà en prod et publiés (mars J2 ex. 2, Amérique du Nord ex. 2), non repris : 63 écrits.
- **Exercices au choix** : A = ex. 4, B = ex. 5 (la base n'accepte que des nombres).
- **Noms de fichiers** : quatre sujets sans centre (mars J1, J2) ou sans jour (Amérique du Nord, Polynésie), liste fermée `SUJETS_2021` de
  `scripts/annales/lecture.ts`.
- **PDF officiels trouvés** (Eduscol) : Amérique du Nord, et les deux jours de Métropole juin, Asie, Centres étrangers. Rien pour le sujet
  zéro, mars, Polynésie, Métropole septembre (29 exercices comparés entre nos sources seulement).
- **Rédaction** : 9 `pedagogy-expert`, 7 à 9 minutes chacun. **Relecture** : 5 relecteurs neufs, 63 exercices refaits, aucun résultat faux.
  Repris : titres qui donnaient la réponse, justifications (uₙ ≠ 1, Métropole septembre J1 ex. 2), remarques à l'élève, figures.
- **Écarts à connaître** : mars J2 ex. 4, points M et N échangés sur la figure de la source, remis d'accord avec le texte ; Asie J2 ex. 1,
  question 5, boucle qui ne s'arrête jamais (défaut du sujet, remarque à l'élève) ; Centres étrangers J2 ex. 4, test supposé parfait sans que
  le sujet le dise. Polynésie ex. 2 est presque le même que Polynésie mai 2022 J1 ex. 2.

## PR 13 — annales 2026

- **Périmètre** : 17 sujets, 68 exercices, aucun en prod (les 2 « Antilles 2026 » en base sont des épreuves anticipées). Centre « Antilles » ajouté.
- **PDF officiels trouvés** (12 sujets, Eduscol et education.gouv.fr, dont les téléchargements ont marché cette fois) : `1AN1`, `2AN1`, `1AG1`,
  `2AG1` (Antilles), `1JA1`, `2JA1`, `1G11`, `2G11`, `1ME1`, `2ME1`, `1PO1`, `2PO1`. Rien pour Métropole septembre J2, Amérique du Sud et
  Nouvelle-Calédonie (20 exercices comparés entre nos sources seulement).
- **Rédaction** : 9 `pedagogy-expert`, 8 à 11 minutes chacun. **Relecture** : 5 relecteurs neufs, 68 exercices refaits, aucun résultat faux.
  Repris : une figure dont le style des traits donnait la réponse (Métropole J2 ex. 4), deux indépendances affirmées sans que le sujet les dise
  (Centres étrangers J2 ex. 2, Calédonie J1 ex. 2), classements, ponctuation et largeurs sur iPhone.
- **Erreurs des sujets officiels**, corrigées dans l'énoncé et dites à l'élève : Amérique du Nord J2 ex. 4 (bornes d'une intégrale inversées),
  Polynésie J1 ex. 4 (« k=-1/3 » et parenthèses du logiciel). Gardées et signalées : Polynésie J2 ex. 2 (parties dites indépendantes),
  Amérique du Sud J1 ex. 3 (QCM : deux réponses renvoient la même valeur), Métropole J1 ex. 4 (courbe tracée aussi à gauche de 0).
- **PDF** : 17 fiches et 17 corrigés compilés par le compilateur de la prod, toutes les pages regardées, 0 débord. `4!=24` s'imprime « 4 ≠ 24 » :
  contourné ici, V371 au registre (deux corrections de 2025 en prod sont touchées).
- **Pas de `code-reviewer`** : le seul code est une ligne dans la table des centres, avec son test.

## PR 9a — ne plus lire `topic`, `grades`, `is_primary`

### Décision de David (2026-12-24)

Sens de `AB` dans un exercice rédigé (Q-J) : **les nouveaux thèmes prennent le relais** de `topic`.

### Phase 0 (2026-12-24) : mesures en prod (lecture seule)

- 930 exercices ; un seul sans niveau calculé et sans thème (sans doute « debug »). Aucun exercice à `grades` rempli ne perd son badge.
- 235 exercices ont un niveau calculé différent des niveaux cochés : seule la recherche globale (`resources`) lit encore les cochés.
- Notion principale : toujours en première position (0 exception), l'ordre affiché ne change donc pas.
- Aucun `topic` « Matrices », « Graphes » ou physique : aucun sens de `AB` ne change aujourd'hui.
- **Accès** : inchangé. `exercise_theme_links` et `exercise_classifications` se lisent déjà par qui lit l'exercice.

### Usages relevés

- **Code** : `level.ts` (repli), `exercise-row.ts`, éditeur, `generate-slug`, `slug-generator`, import et export (JSON, Markdown), sauvegarde
  admin (`exercise-backup*.ts`, `backup.ts`), PDF d'un exercice, page publique, fiches (`preview`, `correction`, `reports`, élève, copie),
  affectations, `exercise-notions.ts`, `ExerciseNotionsEditor`, `scripts/annales/import.ts`.
- **SQL** : vue `resources` (sous-titre et niveaux), `search_exercise_bank`, `get_student_exercises`, `get_exercise_by_share_token` ;
  `search_exercises` n'est plus appelée (à retirer en 9b). `worksheet_reader_payload` lit `worksheets.grades`, pas celui des exercices.

### Comportements proposés (à valider)

1. **`AB`** — produit si l'exercice a un thème du groupe Matrices ou Graphes, sinon longueur. Dans l'éditeur, l'aperçu suit les thèmes cochés.
   La règle « physique » disparaît pour les exercices (aucun thème de physique). Limite : sans thème → longueur.
2. **Éditeur** — le champ libre « Thème » disparaît (le bloc Thèmes reste) ; l'étoile « notion principale » aussi : notions dans l'ordre d'ajout.
3. **Adresse d'un exercice neuf** — préfixe tiré du titre (`connexions-stables-…-k8m2n4p7`) au lieu du thème ; sans titre, le code seul.
   Les adresses existantes ne changent pas.
4. **PDF d'un exercice** — « Thèmes : Suites, Récurrence » (thèmes choisis) à la place de « Thème : BAC » ; rien sans thème.
5. **Recherche globale** — sous-titre = thèmes choisis ; filtre de niveau d'après le niveau calculé et « possible aussi en… ».
6. **Badges de niveau** — niveau calculé seul, sans repli sur les niveaux cochés.
7. **Import, sauvegarde** — un ancien fichier avec ces champs est accepté, les champs sont ignorés ; ils ne sont plus écrits.

Validés par David le 2026-12-24 : « oui, code la 9a avec ces sept comportements ».

### Fait (2026-12-24)

- Migration `20261224121005` : `resources`, `search_exercise_bank`, `get_student_exercises` redéfinies, `get_shared_exercise` créée.
  Rouge sans elle (6 tests d'intégration), verte avec. `security-auditor` : rien de bloquant.
- `code-reviewer` : la page élève d'un exercice donné seul ne recevait pas les thèmes (corrigé, testé) ; `pnpm evaluation:creer`
  lisait encore `topic` (corrigé, `topic` retiré des `plan.json`).
- Mesure prod : 0,2 à 0,5 s pour le niveau des 947 exercices à la fois ; une recherche ne le calcule que pour ceux qu'elle trouve.
- 17 exercices privés récents (ancien thème « Suites », chantier `aller-plus-loin`) n'ont aucun thème : sous-titre vide dans la recherche.
- À l'écran : `e2e/verifs/exercices-sans-anciens-champs.spec.ts` (éditeur, PDF, recherche, lien de partage).

### À retirer en 9b

Colonnes `exercises.topic`, `exercises.grades`, `exercise_classifications.is_primary` ; index `exercise_classifications_one_primary`,
`idx_exercises_grades`, `idx_exercises_topic`, `idx_exercises_topic_fulltext` ; fonctions `search_exercises` et
`get_exercise_by_share_token`. Tests qui écrivent encore ces colonnes : `arbre-des-notions`, `exercices-classement-*`, `exercices-reponses-7a`,
`exercices-sans-anciens-champs`, `e2e/verifs/programme.spec.ts`. Scripts ponctuels déjà joués : `create-*`, `ajout-*`,
`refonte-variables-aleatoires-1spe`, `reponses-variables-aleatoires-1spe`, `add-crepes-loi-binomiale-tcomp`, `fix-titre-forme-canonique`.
