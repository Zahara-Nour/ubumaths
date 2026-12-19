---
couvre:
  - 'src/lib/descente/**'
  - 'src/lib/server/descente/**'
  - 'src/lib/components/descente/**'
  - src/lib/server/validation/descente.ts
  - 'src/routes/(protected)/dashboard/student/descente/**'
  - 'src/routes/api/descente/**'
verifie: 2026-12-08
---

# La Descente de la Vistule — le jeu de combats

> Revérifiée en entier le 2026-12-08 (`verifie:`). Conception et
> décisions de David : [navadra-progress.md](../wip/navadra-progress.md) (§ « Tranché », phases 0
> de la v1 et de l'étape 2). Vocabulaire : [CONTEXT.md](../../CONTEXT.md) (Bête imprévue,
> coup / sort, carnet de voyage).

## En clair

### Ce que ça fait

La Descente de la Vistule est un **jeu de combats** pour l'élève, présenté comme un voyage
initiatique à travers les six Provinces du Royaume. Il combat des **Bêtes imprévues**, et chaque
coup qu'il porte est une question de maths. **Le jeu n'est pas fini** : trois étapes sur huit sont
faites, et **aucune page n'y mène encore**. Aucun élève ne le voit en prod.

**Les Bêtes naissent des besoins de l'élève.** Chaque Bête est liée à un point du programme, choisi
dans cet ordre : d'abord un point à remédier, puis un point non acquis de son niveau, puis un point
à revoir. Elle est **sensible** à la Province de ce point (Nombrilie pour les nombres, Bedonstan
pour la géométrie, Yoyolande pour les fonctions, Pifométrie pour les probabilités et les
statistiques, Glitchistan pour l'algorithmique, Patatovie pour la logique). Ce qui est déjà en
place :

- une Bête apparaît toutes les 8 heures (3 à la première visite), **5 au plus** à la fois ; elle
  repart au bout de 3 jours, sauf celle d'un point à remédier, qui reste jusqu'à sa défaite ;
- une **grosse Bête** par semaine, trois fois plus résistante, qui reste 7 jours ;
- rien ne tourne la nuit : c'est la visite de l'élève qui rattrape le temps passé.

**Le combat.** L'élève voit la Bête, ses points de vie et ses trois cœurs. Il choisit un coup parmi
six, un par Province. Le coup de la Province sensible porte la mention « Double dégâts sur cette
Bête ». Un coup sans question disponible à son niveau est fermé (« Pas encore de question de … à ton
niveau »). Chaque coup pose une question courte (une seule case ou un QCM), sans chrono : juste, le
coup part (20 points de dégâts sur la Province sensible, 8 ailleurs) ; raté, « Tu as dévié : le
coup est raté ». Après trois coups, « La Bête riposte » : une question d'esquive, et si elle est
ratée, un cœur de moins.

<!-- capture: /dashboard/student/descente/combat/be570000-0000-4000-8000-000000000001 compte=eleve -->

![Un combat sur téléphone : la Bête et ses points de vie, les trois cœurs, puis le choix du coup, celui de la Province sensible en orange](images/descente-combat.webp)

**La fin du combat.** Si les points de vie de la Bête tombent à zéro, c'est la « Victoire ! » : la
Bête entre dans le carnet de voyage de l'élève, qui reçoit des gidouilles (1 par Bête ordinaire,
3 par grosse Bête, 4 au plus sur 24 heures). Sans cœur, « La Bête l'emporte cette fois » :
**perdre ne coûte rien**, et la Bête attend en pleine forme. La grosse Bête se replie après quatre
tours et garde ses blessures pour le combat suivant.

**Chaque réponse compte comme du travail**, comme une réponse faite ailleurs dans Chiphre : elle
fait avancer la maîtrise du point et ses révisions espacées. Le prof la retrouve dans son suivi
habituel, avec les autres réponses de l'élève.

### Comment s'en servir

- **Élève** : rien pour l'instant. La carte des Bêtes et l'entrée du menu arrivent à l'étape 4 ;
  d'ici là, la page du combat existe mais aucun lien n'y mène, et aucune Bête n'existe en prod.
- **Prof** : rien de nouveau. Les réponses données en combat apparaîtront dans son suivi, avec
  les autres, et les gidouilles dans le journal de l'élève.
- **Admin** : rien. Ni le prof ni l'admin ne voient les Bêtes ou le carnet d'un élève.

### Les décisions et pourquoi

Toutes ces décisions sont de David, entre le 2026-11-09 et le 2026-11-18.

- **L'élève combat avec son avatar**, pas avec ses Mathoux (2026-11-09). Un Mathou correspond à une
  notion : s'il fallait combattre avec, on ne pourrait pas travailler tout le programme. Un Mathou
  viendra en familier, pour un petit coup de main (étape 6).
- **Les Bêtes portent le besoin de l'élève** (2026-11-09). Si l'élève choisissait librement le
  domaine de chaque coup, il ne travaillerait que ses domaines préférés. La Bête l'oriente vers le
  domaine à travailler sans l'y obliger : avec un autre coup, elle reste battable, mais le combat
  est plus long.
- **Les Bêtes ne naissent pas des erreurs** (2026-11-09) : elles viennent du Clinamen, la
  déviation qui fait exister les choses, tiré de Jarry. Lire une Bête comme une erreur ferait de
  l'erreur un mal. La remédiation se fait en coulisse. D'où le ton : jamais « faux » ni « boss »,
  mais « Tu as dévié ».
- **Une victoire rapporte des gidouilles, et rien d'autre** (2026-11-17). Le plafond du jour évite
  que la Descente rapporte plus que le reste de Chiphre. Au-delà, les combats comptent toujours
  comme du travail.
- **On gagne de nouveaux coups en maîtrisant des notions**, jamais en gagnant un combat
  (2026-11-17). Chacun part avec un coup par Province.
- **Le carnet est à l'élève seul** (2026-11-17) : aucune comparaison, aucun classement.
- **Perdre ne coûte rien, pas de chrono** (phase 0 de la v1, 2026-11-18). Le jeu va du primaire au
  lycée ; les Bêtes sont voulues drôles, pas effrayantes.
- **Seulement des questions courtes**, une case ou un QCM (2026-11-18), pour garder le rythme d'un
  combat. Les **défis** (grille à rayer, puis Épures, Péages) en sont donc écartés (2026-12-19) :
  ils prennent de 1 à 5 minutes. La liste des blocs admis les exclut d'office, sans liste à tenir.
- **Pas de tâche planifiée pour les apparitions** (étape 2) : la visite suffit à rattraper le
  temps. Deux visites exactement simultanées peuvent créer une ou deux Bêtes de trop, une seule
  fois : David l'a accepté.

### Ce qu'on pourrait améliorer

- **Finir la v1**, dans l'ordre prévu : carte, entrée du menu et carnet (étape 4) ; l'apprenti du
  collège, avec des sorts tout faits (5) ; le Mathou familier (6) ; le tutoriel de Bordure et les
  dessins des Bêtes (7) ; le retrait de l'ancien portage de Navadra (8).
- **Le bestiaire est provisoire** : trois Bêtes par Province aux noms d'attente (« Bête de
  Nombrilie n° 1 »), comme les noms des coups. Les vraies fiches attendent la relecture de David.
- **Une faute de typographie** dans l'en-tête du combat : « Tour 1· coup 1 sur 3 », sans espace
  avant le point (V308).
- **La triche reste possible**, comme partout où la correction se fait dans le navigateur : le
  serveur ne vérifie pas que la question répondue est celle qu'il a posée. Une réponse forgée ne
  rapporte pas plus qu'ailleurs, et les gidouilles restent plafonnées.
- **Après la v1** : le mage du lycée (la grille de magie), la Bataille de Bataillon (le prof impose
  les notions du moment), la grande bataille contre le Czar.

## En bref

L'élève combat des **Bêtes imprévues** nées de ses besoins ; chaque coup ou sort se valide par une
question. Le jeu se construit par étapes (une PR par étape) : fondations en base (étape 1),
apparition des Bêtes (étape 2), combat de la recrue (étape 3). **Aucune page n'y mène encore**
(carte et entrée de menu à l'étape 4) : sans appel à l'apparition, aucune Bête n'existe en prod.

## Base (étape 1)

Migration `supabase/migrations/20261118060323_descente_fondations.sql` :

- `student_beasts` : les Bêtes de l'élève (vivantes, reparties, vaincues) ; le carnet = ses Bêtes
  vaincues. `kind` : `ordinary`, `big` (grosse Bête de la semaine), `tutorial`.
- `student_combat_moves` : coups et sorts gagnés en maîtrisant une notion.
- `record_beast_victory` : défaite marquée, gidouilles versées (1 / 3 / 0), 4 au plus sur 24 h.
- Lecture : l'élève ses lignes seulement (ni prof ni admin) ; écriture : serveur seul.
- Export RGPD : `gaming.descente` de `GET /api/account/export` (lecture par pages).

## Apparition des Bêtes (étape 2)

`spawnBeasts(client de l'élève, studentId)` (`src/lib/server/descente/spawn.ts`), à appeler à
l'ouverture de la carte. Pas de tâche planifiée : chaque visite **rattrape** le temps passé.

| Règle          | Valeur                                                                                |
| -------------- | ------------------------------------------------------------------------------------- |
| Rythme         | une Bête ordinaire toutes les 8 h (première visite : 3)                               |
| Plafond        | 5 Bêtes ordinaires vivantes ; au-delà, le dû est perdu                                |
| Reste du temps | gardé : la k-ième Bête due est datée de la dernière apparition + k × 8 h              |
| Départ         | 3 jours ; jamais pour un point à remédier (reste jusqu'à sa défaite)                  |
| Grosse Bête    | une tous les 7 jours, la première 7 jours après l'arrivée ; reste 7 jours, hors des 5 |
| Points de vie  | 120 (ordinaire) / 360 (grosse), réglés à l'étape 3 (voir combat)                      |
| Tutoriel       | ne compte pour rien dans l'apparition                                                 |

**D'où naît une Bête** (`spawn-logic.ts`) : d'un point du parcours de l'élève, par priorité :
à remédier (`needs_remediation`, tout le parcours) → non acquis de **son** niveau → à revoir
(badge FSRS `a_remedier` ou `a_renforcer`). Au hasard dans un même rang, en préférant une Province
absente de la carte ; jamais deux Bêtes vivantes sur le même point. La grosse Bête est servie en
premier (point le plus prioritaire).

**Point jouable** (`combat-templates.ts`) : au moins un modèle publié tagué dont la **première
variation** a une seule case, ou un QCM (`choix`), et aucun bloc hors de `choix`, `courbe`,
`figure`, `python`, `solide`. Filtre préalable : le combat revérifiera la question tirée.
Exclusion manuelle : `COMBAT_EXCLUDED_TEMPLATE_IDS`.

**Province** (`provinces.ts`) : celle de la **branche** du point, par son nom (19 branches → 6
Provinces) ; une branche inconnue ne fait naître aucune Bête et se trace au journal.

**Bestiaire** (`bestiary.ts`) : **provisoire**, trois Bêtes par Province ; les vraies fiches sont à
valider avant l'étape 4. La base ne garde que la clé.

## Combat de la recrue (étape 3)

Page `/dashboard/student/descente/combat/[beastId]` (`CombatArena.svelte`), élève seul. Règles
pures : `combat-rules.ts` ; coups : `moves.ts` ; serveur : `src/lib/server/descente/combat.ts` ;
appels de la page : `combat-client.ts`.

| Règle       | Valeur                                                                             |
| ----------- | ---------------------------------------------------------------------------------- |
| Tour        | 3 coups de l'élève, puis la riposte : une question d'esquive                       |
| Coups       | un par Province (`STARTING_MOVES`, **noms provisoires**) ; le même plusieurs fois  |
| Dégâts      | coup réussi : 20 sur la Province sensible, 8 ailleurs ; coup raté : rien           |
| Cœurs       | 3 ; une esquive ratée en coûte un ; plus de cœur : défaite, sans aucun coût        |
| Grosse Bête | se replie après 4 tours, garde ses blessures ; ordinaires : pas de limite de tours |
| Ouverture   | une Bête ordinaire blessée repart en pleine forme ; à 0 sans défaite, pas remise   |
| Coup fermé  | Province sans point jouable à **son** niveau (le coup sensible reste ouvert)       |

**Questions** (`drawCombatQuestion`) : esquive ou coup sensible → un modèle du point de la Bête
(à défaut, un autre point de sa Province, à son niveau) ; autre coup → un point de son niveau dans
la Province du coup, non acquis d'abord. Le serveur génère l'instance et la **revérifie**
(`isCombatInstance` : une seule case tapée ou un QCM, sans geste, ni carte de cours) ; sinon il en
tire une autre (8 essais). Les modèles déjà posés dans le combat passent en dernier.

**Réponses** (`recordCombatAnswer`) : comptées comme partout (`recordStudentAttempt` : FSRS, trace
`auto` au lieu `descente` écrite au client service, deck Programme, suivi des points) ; puis le
serveur retire les dégâts (écriture conditionnée aux PV lus, refaite si deux réponses se croisent).
À 0 : `record_beast_victory`. Une trace non écrite n'arrête pas le combat (`recorded: false`) ;
une victoire non enregistrée se renvoie (`claimBeastVictory`, route `…/victory`).

**Routes** (`src/routes/api/descente/combat/[beastId]/`, Zod `validation/descente.ts`) :
`question`, `answer`, `victory` ; refus en 404 / 409 `{ error: <code> }` (`combat-http.ts`).
La page redemande une question ou une victoire sur une panne du serveur (5xx, 429, 408) ;
elle ne renvoie **jamais** une réponse (un 500 peut suivre l'écriture : trace et dégâts en
double). Une question qui n'arrive pas ne coupe pas le combat ; une réponse qui rend la Bête à 0
donne la victoire, même pendant une esquive.

**Triche** : correction côté client (ADR 0001). Le serveur ne vérifie pas que le modèle répondu
est celui qu'il a tiré, ni la Province d'un coup : une réponse forgée ne fait rien de plus qu'une
trace forgée par `api/skill-attempts` ; les gidouilles restent plafonnées.

Preuves : `tests/integration/descente-combat.test.ts` ; `combat-rules`, `combat-client`,
`combat-templates` (unitaires) ; `CombatArena.svelte.test.ts`.

## Droits et pièges

- Lectures au client de l'élève (RLS) ; écriture au client service, après
  `assertSessionStudent` (`program.ts`, partagé par l'apparition et le combat) ; le niveau est lu dans le profil, jamais reçu de l'appelant.
- ⚠️ Un refus RLS sur les Bêtes vivantes ferait croire la carte vide (plus de 5 Bêtes) : prouvé en
  intégration (`tests/integration/descente-apparition.test.ts`, carte pleine et Bête repartie).
- Deux visites simultanées peuvent créer quelques Bêtes de trop, une fois : accepté par David.
