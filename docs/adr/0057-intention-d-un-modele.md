# 0057 — L'intention d'un modèle : un seul champ, à valeurs fermées

- **Statut** : acceptée, transition finie le 2026-12-17 (`courseQuestion` ni lu, ni en base) —
  remplace le marqueur `options.courseQuestion` ; chantier `intention-modele` clos
  (journal : `docs/archive/wip/intention-modele-progress.md`)
- **Date** : 2026-12-16 · **Décidée par** : David

## Contexte

David veut filtrer le catalogue des questions (`/automaths/catalogue`) par type de modèle : Cours,
Méthode, Algorithme. Un modèle n'a pas de type ; on le devine par des signes épars (relevé de la
prod du 2026-12-16, 4 280 modèles publiés) :

- **Cours** : le marqueur `options.courseQuestion` (811 modèles), posé exprès ;
- **Méthode** : rien, sauf le titre « Méthode : » (417) ou la présence dans une série Méthodes (444) ;
- **Algorithme** : un point du programme de type `algorithme` (197, dont 146 avec un programme) ;
- **Démonstration** : un point du programme de type `demonstration` (61).

Ces signes se contredisent : 156 modèles « Méthode : » portent aussi le marqueur de cours, les 261
autres non ; 16 modèles « Cours : » n'ont pas le marqueur ; 4 sont à la fois cours et algorithme.

## Décision

1. **Un seul champ `options.intent`**, valeur parmi `course`, `method`, `proof`, `algorithm` (les
   mots des types de série). **Absent = application** (automatisme). Une seule valeur par modèle :
   aucune contradiction possible.
2. **Il remplace `options.courseQuestion`.** `isCourseQuestion()` lit l'intention. Le temps de la
   migration, il lit encore l'ancien marqueur en repli ; une PR finale le retire (PR 3 : le
   repli n'est plus lu ; la clé est ensuite retirée de la base par une migration à part, et refusée
   par le schéma strict).
3. **Une méthode est une question de cours** (définition du glossaire : « définition, fait,
   propriété, méthode ») : `isCourseQuestion()` est vrai pour `course` **et** `method`. Ce qui
   dépend des questions de cours (regroupement dans le chapitre, paquet de révision) les inclut.
4. **La carte de cours reste à part** (`courseCard`) : c'est une forme, pas une intention. Une carte
   de cours a toujours l'intention `course` (ou `method`).
5. **Remplissage par une migration de données**, du signe le plus précis au plus vague :
   - titre « Méthode : » (avec ou sans marqueur de cours) → `method` ;
   - point `demonstration` → `proof` ;
   - point `algorithme` → `algorithm`, même sans programme (« exemples d'algorithme ») ; cours +
     point `algorithme` → `algorithm` s'il contient un programme, sinon `course` ;
   - marqueur de cours, ou titre « Cours : » sans marqueur → `course`.
     Les cas en conflit sont listés à David avant la migration.
6. **Dans l'éditeur**, un menu « Intention » remplace la case « Question de cours ». Les scripts de
   création des modèles écrivent le champ.
7. **Le catalogue** (`/automaths/catalogue`) a un filtre « Intention » (Toutes · Cours · Méthode ·
   Démonstration · Algorithme · Application), gardé dans l'adresse comme le niveau. La page de
   l'élève (`/automaths`) n'en a pas.

## Question d'accès

Personne ne gagne ni ne perd d'accès : l'intention vit dans `options`, déjà lisible avec le modèle.
Aucune policy ne change.

## Écarté

- **Un marqueur `methodQuestion` à côté de `courseQuestion`** : des cases à cocher qui peuvent toutes
  être vraies à la fois, ce qu'on a déjà aujourd'hui.
- **Une colonne** `question_templates.intent` : le filtre se fait dans le navigateur, et le champ
  voyage avec le contenu du modèle (éditeur, scripts, export), comme `courseQuestion`.
- **Déduire l'intention des séries** : un modèle hors série n'aurait pas d'intention, un modèle de
  deux séries en aurait deux.
- **Se fier au titre** « Méthode : » : un modèle mal titré échappe au filtre.

## Conséquences

- Une méthode qui n'était pas marquée « cours » (261 modèles) entre dans le paquet de révision et
  le regroupement des questions de cours du chapitre.
- Quatre temps : lecture du champ avec repli (PR 1) ; migration de remplissage ; filtre du
  catalogue (PR 2) ; retrait de `courseQuestion` (PR 3, après la migration en prod), puis de la clé en base
  (migration `20261217094931`).
