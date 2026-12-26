# 0058 — Classement des exercices : thèmes, catégorie, format, sujet d'examen, niveau calculé

- **Statut** : acceptée (David, 2026-12-21, stockage compris) — phase 0 du chantier `annales-bac` (livré le 2026-12-24, journal `docs/archive/wip/annales-bac-progress.md`).
  Rouvre et amende [0019](0019-classement-branche-notion-sous-notion.md) (case « principale », liste
  des catégories, source) et [0020](0020-arbre-central-programmes-pointeurs.md) point 1 (taxonomie
  « unique »).
- **Date** : 2026-12-21 · **Décidée par** : David (décisions du 2026-12-20 et du 2026-12-21)

## Contexte

Le chantier importe 445 exercices des annales du bac (spécialité Terminale, 2021–2026) ; David trouve
le classement des exercices bancal. Relevé de la prod du 2026-12-20 (487 exercices) :

- **On ne retrouve pas un exercice.** Ni la bibliothèque ni le sélecteur d'exercices d'une fiche ne
  filtrent par notion ni par source : l'arbre est saisi mais ne sert pas à chercher. Or c'est le
  premier usage du classement : **retrouver vite un exercice en composant une fiche**.
- **La catégorie a deux sens.** Le code propose 9 valeurs, 4 servent (automatisme 304, application
  168, synthèse 10, recherche 5). « Automatisme » veut dire tantôt exercice technique, tantôt
  automatisme au sens des fiches d'automatismes.
- **L'arbre est trop fin pour dire de quoi parle un exercice.** Il est un catalogue détaillé (638
  nœuds, avec des doublons : le second degré vit à trois endroits). Ranger un exercice du bac sur
  ses nœuds donne une dizaine de sous-notions, sans dire son cœur. La case « principale » (ADR 0019)
  force un choix arbitraire entre deux cœurs (Logarithme et Convexité dans le même exercice).
- **`topic`** (texte libre) est encore rempli sur les 487 exercices, dont 124 sans aucun nœud.
- **Le niveau est coché à la main** (`exercises.grades`). La règle « niveau calculé » donne le même
  niveau pour 89 % des 360 exercices de voie générale rangés ; les écarts viennent surtout de points
  du programme mal placés, pas d'exercices mal rangés.
- **La source** est un texte libre (11 exercices sur 487) plus un type (Bac, Concours…). 445 annales
  arrivent : il faut filtrer par année et par centre.

## Décision

Un champ par question posée (principe de l'ADR 0019, gardé) :

| Question                      | Champ                                       |
| ----------------------------- | ------------------------------------------- |
| De quoi parle l'exercice      | **Thèmes** (liste fermée, plusieurs)        |
| Quel contenu précis il touche | **Nœuds de l'arbre** (plusieurs, sans rôle) |
| Ce qu'il fait travailler      | **Points du programme** (plusieurs)         |
| Pour quel niveau              | **Niveau calculé** depuis ses points        |
| Quel genre de tâche           | **Catégorie** (une)                         |
| Sous quelle forme d'énoncé    | **Format** (un)                             |
| D'où il vient                 | **Source** : sujet d'examen, ou texte libre |
| Ce qu'il fait faire en plus   | **Tags** (inchangés, chantier à part)       |

1. **Thèmes.** Un thème dit de quoi parle un exercice, comme le dirait un prof qui le feuillette
   (« Logarithme », « Convexité »). Valeur d'une **liste fermée à part de l'arbre**, au grain d'un
   titre de chapitre, sans niveau (« Suites » sert en 1re et en Terminale). **Plusieurs par
   exercice** ; on coche tous ceux qui disent l'esprit de l'exercice : un thème quand une partie ou
   plusieurs questions en relèvent, jamais pour un outil utilisé une fois.
   - Liste : **59 thèmes en 10 groupes** (`docs/archive/wip/annales-bac-table-themes.md`, validée le
     2026-12-21) : Analyse · Calcul et algèbre · Arithmétique · Nombres complexes · Matrices · Graphes ·
     Probabilités et statistiques · géométrie en trois groupes (_Où_ : plane, espace ; _Avec quoi_ :
     avec ou sans coordonnées ; _Pour faire quoi_ : configurations, transformations, mesures).
     Collège et primaire plus tard.
   - **Un nom de thème se comprend sans son groupe** (« Complexes : forme algébrique »), car il paraît
     seul sur la carte d'un exercice ou dans une fiche.
   - **Les groupes servent au filtre** : OU à l'intérieur d'un groupe, ET entre les groupes.
   - **Table de correspondance thèmes ↔ nœuds**, qui sert seulement à **proposer** : les nœuds d'un
     exercice proposent ses thèmes, on coche. Le filtre ne lit que les thèmes **choisis**, jamais
     ceux qu'on déduirait des nœuds. Les doublons de l'arbre s'y résorbent (« Second degré » renvoie
     à ses trois endroits) ; **l'arbre n'est pas modifié** par ce chantier.
   - **Amende l'ADR 0020 point 1** : l'arbre reste la taxonomie **unique du contenu mathématique**
     (catalogue détaillé, points du programme, niveau, recherche fine) ; les thèmes n'en sont pas
     une copie, ils disent l'esprit d'un exercice, et seulement d'un exercice (ni modèle de questions,
     ni fiche).
2. **Nœuds de l'arbre.** Un exercice garde **plusieurs nœuds, sans rôle**, chacun sur le nœud le plus
   précis. **La case « principale » disparaît** (amende l'ADR 0019) : le cœur de l'exercice passe par
   les thèmes.
3. **Points du programme.** Un exercice porte ses points (`exercise_curriculum_points`) : un point par
   savoir-faire vraiment travaillé, choisi parmi ceux de ses nœuds ou de leur notion (règle en base,
   ADR 0020 point 7, inchangée). Ils servent au **suivi du programme** (une séance du cahier de textes
   qui cite l'exercice compte ses points comme vus) **et au niveau**. Claude pose les points des 445
   annales et des 487 exercices existants (validation automatique, décision de David du 2026-12-21).
4. **Niveau calculé.** `exercises.grades` (niveau coché à la main) disparaît.
   - Le niveau d'un exercice est **« possible à partir de »** : le premier niveau de la filière où
     **tous ses points du programme** ont été vus.
   - **Programmes parallèles** (précisé par David le 2026-12-22) : un exercice porte les points de
     **chaque programme qui le couvre en entier** (la convexité a un point en Tle spé et un autre en Tle
     complémentaires). Un niveau est donc possible si l'exercice a un point de ce niveau et aucun d'un
     niveau qui vient après lui : les deux Terminales, ici. Un programme qui ne couvre qu'une partie de
     l'exercice ne lui donne aucun point. Écartés : les points d'un seul programme, complétés par
     « possible aussi en… » (l'exception deviendrait la règle, et la séance d'une classe de
     complémentaires ne compterait rien).
   - **Repli** : un exercice sans point se lit sur **ses nœuds** : le premier niveau où tous ont été vus (niveaux des points qui
     pointent chaque nœud ; un nœud large prend le niveau le plus bas de ce qu'il contient).
   - Un exercice rangé sur un nœud qu'aucun point ne pointe, sans point du programme qui lui
     corresponde, est **hors programme ou pas encore relié** : il est signalé.
   - **Exception à la main, rare** : « possible aussi en… », pour un approfondissement voulu ou un
     exercice hors programme.
   - Une annale garde son niveau d'épreuve dans sa **source** : rien à saisir de plus.
5. **Catégorie** : le genre de tâche, une par exercice, quatre valeurs (définitions dans `CONTEXT.md`) :
   - **Technique** (l'actuel « automatisme », renommé) : savoir-faire isolé, sans contexte ;
   - **Application** : une notion en situation guidée, un seul domaine ;
   - **Synthèse** : plusieurs chapitres, guidé ;
   - **Recherche** : chemin à trouver.

   Les cinq valeurs jamais employées disparaissent (adaptation, tâche complexe, situation-problème,
   challenge, mission). Une annale d'un seul domaine (probabilités conditionnelles et loi binomiale)
   est une Application. Pas de difficulté d'exercice : elle est subjective.

6. **Format** : la forme de l'énoncé qui demande un entraînement à part, posée exprès, jamais déduite
   d'un bloc `choix` : **Classique** (défaut) · **QCM** · **Vrai ou faux**.
7. **Sujet d'examen.** Une fiche structurée (examen, année, mois, centre, jour) qui regroupe ses
   exercices numérotés. Le texte de la source s'en déduit (« Bac 2025 Métropole J1 · exercice 2 »).
   Le texte libre reste pour les sources sans sujet (manuel, concours sans sujet saisi…). Le **titre**
   d'un exercice évoque son sujet, jamais sa source (« Connexions stables à un réseau ») ; pas de
   résumé.
8. **`topic` disparaît**, après conversion : une table « topic → thème » donne le thème des
   exercices au topic net ; les topics trop larges (Calcul, Fonctions, BAC…) laissent la place aux
   thèmes proposés par les nœuds ; « BAC » et « Concours général » donnent aussi une source.
9. **Filtres** de la bibliothèque **et** du sélecteur d'exercices d'une fiche, **les mêmes**, **gardés
   dans l'adresse** :
   - **Notion** : choix par un champ de recherche par mot qui propose les nœuds avec leur chemin
     (arbre dépliable en plus) ; un nœud inclut tout ce qui est rangé dessous ; plusieurs nœuds = ET ;
   - **Thèmes** : OU dans un groupe, ET entre groupes ;
   - **Niveau** (calculé) : les exercices possibles au niveau choisi, ceux de ce niveau exactement en
     tête ; case « seulement ce qui est nouveau à ce niveau » ;
   - **Catégorie** · **Format** ;
   - **Source** : type (Bac, Brevet, Concours, Épreuve anticipée, « Sans source »), puis année et
     centre pour un sujet d'examen ;
   - **Correction** : avec, sans, toutes (liste des exercices à corriger) ;
   - **Recherche par mots** étendue à l'énoncé (aujourd'hui : titre et source) ;
   - **Pas encore donné à [classe]** (fiche affectée à la classe, ou exercice affecté seul), dans une
     PR à part, après les autres ;
   - **Tags** : inchangés.
10. **Import des annales.** 2025 d'abord (76 exercices) pour roder, puis le reste par gros lots. Texte
    officiel repris (mots et formules, vérifiés contre le PDF officiel), mise en forme recréée, figures
    refaites avec nos outils. **Correction rédigée par Claude** à l'import (jamais reprise d'un corrigé
    existant, calculs vérifiés). Claude pose tout le classement (thèmes, nœuds, points, catégorie,
    format, tags `python` / `tableur`, source) ; David voit les deux premières annales, puis
    validation automatique.

## Stockage

- `exercise_themes` (la liste : nom, groupe, ordre, archivage) et `exercise_theme_groups` ;
  `exercise_theme_links` (exercice ↔ thème) ; `exercise_theme_nodes` (la table de correspondance).
  Noms à trancher : le mot `theme` a déjà servi (table supprimée en C5).
- `exercises.format` : texte à valeurs fermées (`classic`, `mcq`, `true_false`), défaut `classic`.
- `exercises.category` : `automatisme` renommé `technique` par une migration de données ; contrainte
  sur les quatre valeurs.
- `exam_papers` (type de source, année, mois, centre, jour ; unique sur ces cinq) ;
  `exercises.exam_paper_id` et `exercises.exam_exercise_number` (unique par sujet). `exercises.source`
  reste le texte libre des sources sans sujet.
- Niveau calculé **à la lecture**, jamais stocké (une vue en base, que lisent les filtres) ;
  `exercises.extra_grades` pour l'exception « possible aussi en… ».
- Thèmes, groupes, correspondance et sujets d'examen : écrits par l'admin seulement.

## Question d'accès

**Qui pourra lire quoi, qu'il ne pouvait pas lire avant ?** Personne ne lit de donnée d'élève de plus.
La liste des thèmes, la correspondance et les sujets d'examen sont des listes de référence, sans
donnée personnelle, lisibles par tous, même sans compte (comme `source_types` aujourd'hui). Les thèmes d'un
exercice, son format et son sujet d'examen se lisent quand on peut lire l'exercice, comme ses nœuds
aujourd'hui. Le filtre « Pas encore donné à [classe] » lit les affectations des classes **du prof
seulement**.

**Qui ne pourra plus lire ce qu'il lisait ?** Personne : `topic`, `grades` et la case « principale »
disparaissent pour tous, après remplacement.

## Écarté

- **Ranger le cœur de l'exercice dans l'arbre** : une seule principale (choix arbitraire entre deux
  cœurs) ; principales = notions parentes déduites (redit l'arbre) ; principale = branche
  (« Fonctions » = la moitié des exercices). Les notions de l'arbre comme thèmes (copie ses doublons) ;
  les chapitres par niveau (doublés, liés au programme).
- **Thèmes calculés depuis les nœuds** : un catalogue au lieu de l'esprit. **Aucun lien thèmes ↔
  arbre** : double saisie, aucun contrôle.
- **Filtre des thèmes toujours en ET** (« Exponentielle ou Logarithme » impossible) ou **toujours en
  OU** (la grille de géométrie ne trie plus).
- **Garder `topic`** (deux champs pour une même chose) ; **l'ignorer** (97 exercices sans nœud
  perdraient leur seule information).
- **Niveau coché à la main** (silence quand on oublie, figé aux réformes, un geste par exercice) ;
  **tous les niveaux des notions** (« Probabilités conditionnelles » → 7 niveaux) ; **main + garde-fou**.
- **Marquer un QCM par la présence d'un bloc `choix`** : le besoin est l'entraînement aux QCM du bac,
  pas la forme d'une question.
- **Un thème « Algorithmique et programmation »** : Python tient souvent 1 ou 2 questions sur 10 à 17 ;
  le tag `python` fait ce travail.
- **Une difficulté d'exercice** : subjective.
- **Modifier l'arbre pour ses doublons** : la table de correspondance les absorbe ; la revue des
  doublons reste un constat (`docs/wip/futurs-chantiers.md`).

## Conséquences

- **Additif d'abord** : thèmes, format, sujet d'examen, catégorie renommée, niveau calculé, filtres ;
  la page d'édition d'un exercice propose ses points du programme d'après ses nœuds (aujourd'hui
  d'après `grades`).
- **Destructif en dernier**, dans une PR à part, après le `deploy:prod` du code qui ne les lit plus :
  retrait de `exercises.topic`, `exercises.grades`, `exercise_classifications.is_primary` et de l'index
  `exercise_classifications_one_primary`. Arrêt, explication de ce qui est perdu, grep des usages
  collé dans le message.
- Tous les exercices doivent avoir leurs points du programme (ou leurs nœuds) avant le retrait de
  `grades`, sinon ils n'ont plus de niveau.
- `CONTEXT.md` : Thème (d'exercice), Format, Catégorie, Sujet d'examen.

## Amendement du 2026-12-24 : hors programme et grand classique

Décidé avec David (chantier `aller-plus-loin`) :

- **« Hors programme »** est une case (`exercises.off_programme`), pas un niveau ni un tag : le niveau
  se choisit alors à la main par « possible aussi en… », un au moins. L'exercice ne porte aucun point
  du programme, la base le refuse dans les deux sens. Un exercice de l'année suivante n'est pas hors
  programme : il garde son niveau calculé.
- **Une fiche ne contient que des exercices qu'un élève de son niveau peut faire seul.** Un exercice
  d'une fiche de 1re qui fait découvrir une notion de Terminale l'explique entièrement dans son énoncé ;
  il porte ses points de Terminale **et** « possible aussi en 1re spé ». C'est l'« approfondissement
  voulu » du point 4. Si l'énoncé suppose la notion connue, l'exercice ne va pas dans la fiche.
- La **note du prof** a sa propre table, lue par l'auteur et l'admin seulement : l'élève lit toute la
  ligne d'`exercises`.
- **« Grand classique »** est un tag, montré à l'élève, indépendant de la case et du format
  « Classique ».
- Dans une évaluation écrite, un exercice hors programme est signalé au prof, jamais bloqué.
