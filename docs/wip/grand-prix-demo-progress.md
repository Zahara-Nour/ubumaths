# Chantier `grand-prix-demo` — démonstration du Grand Prix sans élèves

## Reprendre ici

- **État** : phase 0 **validée par David le 2026-12-19** (recommandations : erreur = ralentit
  seulement ; arrêt sans confirmation, pas d'« Abandonner », chrono ×4 ; durées 1 min 30 /
  2 min 30 / 4 min ; individuelle 8 élèves par défaut). Simulateur, module partagé et page codés.
- **Prochaine action** : PR ouverte (vérifs à l'écran vertes : démo + 3 specs du vrai tableau ;
  revue `code-reviewer` sans bug) ; merger dès la CI verte, puis verser la doc et archiver ce
  journal.
- **En attente de David** : rien.
- **Pièges** : modèle = chantier `czar-demo` ([journal](../archive/czar-demo-progress.md), doc
  `docs/systeme/bataille-czar.md` § Démonstration sans élèves) : simulateur pur, son du tableau
  dans un module partagé, le vrai tableau ne change pas de comportement (rejouer
  `e2e/verifs/grand-prix*.spec.ts` par leur chemin, `--project=ordi-chrome`). Clic Playwright
  avant l'hydratation perdu : recliquer jusqu'à `aria-pressed`. Code affiché impossible pour une
  vraie partie (`DEMO` : « O » hors alphabet).
- **Worktree** : `../ubumaths-wt-grand-prix-demo`, branche `feat/grand-prix-demo`.

## Phase 0 (proposée le 2026-12-19, à valider)

David a demandé « le même style de démo avec le Grand Prix », après `czar-demo`, et a dit « oui »
à l'ouverture du chantier sur cette base (ce n'est pas une validation des points) :

1. **Format** : « Équipes » (2 à 6 écuries) ou « Solo » (jusqu'à 8 cavaliers), au choix, comme la
   vraie fenêtre de lancement ; élèves imaginaires 1 à 35, 25 par défaut.
2. **Longueur** : courte / normale / longue, comme la vraie course.
3. **Issue** : « Au hasard » (chaque cheval au rythme de ses élèves), « Arrivée serrée » (deux
   chevaux au coude à coude jusqu'à la photo-finish), « Une écurie écrase la course ».
4. **Erreurs** : les élèves imaginaires se trompent de temps en temps → trébuchement de 3 s
   (`STUMBLE_SECONDS`), visible à l'écran.
5. **Pendant** : « Accélérer ×4 », « Arrêter la course » ; fin : photo-finish, podium, « Rejouer »
   à la place du retour sur les questions.
6. **Noms** : noms de course fictifs du jeu (`RACE_NAMES`), jamais un prénom.

Où : `/dev/grand-prix-demo` (mise au point), rien en base, aucun compte d'élève.

## Phase 0 corrigée (après relecture du tableau, 2026-12-19)

Écarts trouvés entre la première proposition et le code :

- Les formats s'appellent « Par écuries » / « Individuelle » ; l'individuelle refuse plus de
  8 élèves (`MAX_SOLO_RIDERS`) et le départ en demande au moins 2 (`MIN_RIDERS`) : élèves
  imaginaires 2 à 35 (écuries, 25 par défaut, 4 écuries par défaut) ou 2 à 8 (individuelle).
- **Le tableau ne montre jamais un trébuchement** : le serveur n'annonce que les foulées (une
  erreur n'est pas annoncée), `RaceTrack` n'a que `idle` / `run` ; `trip` n'existe que sur
  l'écran de l'élève. Question posée : erreur = cheval qui ralentit seulement (fidèle), ou
  trébuchement visible propre à la démo ?
- Fin réelle : 4 s de fête, photo-finish (si gagnant et 2 couloirs au moins), podium avec
  « Questions difficiles » / « Toutes les questions » / nouvelle course → la démo remplace ces
  boutons par « Rejouer » (prop à ajouter à `RacePodium`, comme `CzarEnd`).
- Pendant : le vrai « Arrêter la course » demande confirmation ; « Abandonner » existe aussi.

## Fait

- `src/lib/grand-prix/demo.ts` (pur, 13 tests) : arrivées (écurie la moins remplie / couloir
  libre, comme `grand_prix_join`), foulées selon l'issue, gagnant au temps de la longueur.
- `src/lib/grand-prix/race-board-show.svelte.ts` (8 tests) : commentaire, compte à rebours,
  galop, foule, son, fête — sortis du vrai tableau, communs avec la démo.
- `RacePodium` : prop `actions` (« Rejouer » de la démo). Page `/dev/grand-prix-demo`, lien
  dans `/dev`.
- Écart V335 inscrit (photo-finish individuelle toujours « de plusieurs longueurs »).
