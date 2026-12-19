# Chantier `grand-prix-demo` — démonstration du Grand Prix sans élèves

## Reprendre ici

- **État** : chantier ouvert le 2026-12-19 ; phase 0 **proposée, pas validée** ; rien codé.
- **Prochaine action** : relire le tableau du Grand Prix
  (`src/routes/(protected)/dashboard/teacher/grand-prix/[id]/+page.svelte`, `src/lib/grand-prix/`,
  `src/lib/components/grand-prix/`) pour vérifier les 6 points ci-dessous, puis reposer la phase 0
  au propre à David (mots simples, un exemple par point).
- **En attente de David** : validation de la phase 0 (les 6 points).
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

## Fait

(rien encore)
