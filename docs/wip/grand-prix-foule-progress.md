# Chantier `grand-prix-foule` — une foule dans les tribunes du Grand Prix

## Reprendre ici

- **État** : revue `code-reviewer` (Sonnet) faite et corrigée ; PR ouverte, CI surveillée par
  `pnpm pr:merger`.
- **Prochaine action** : merger à la CI verte, archiver ce journal (durable déjà dans
  `docs/systeme/grand-prix.md` § Foule des tribunes).
- **En attente de David** : rien.
- **Pièges** : à l'arrivée, le tableau passait aussitôt à la photo-finish ; la piste reste
  désormais ~4 s quand il y a un gagnant (sinon la fête de la foule ne se voit pas).
- **Worktree** : `../ubumaths-wt-grand-prix-foule`, branche `feat/grand-prix-foule`.

## Maquettes

Canevas « Grand Prix — foule des tribunes » (artefact claude.ai privé de David) : A tribune mêlée,
B une tribune par écurie, C foule pointilliste et ola, **B + C retenue** le 2026-12-18.

## Phase 0 (validée par David le 2026-12-18)

Tableau projeté seulement (comme le son) ; aucun prénom ; la foule ne dépend pas du son.

- **Écuries** : une tribune par écurie, dans l'ordre des couloirs, à ses couleurs, avec fanion.
- **Solo** (un couloir = un élève) : **foule mêlée**, sans tribune par cavalier, pour ne pas
  montrer à toute la classe une tribune qui reste assise derrière un élève en difficulté.
- **Attente** : la foule ondule doucement. **Compte à rebours** : elle se penche, puis se relève.
- **Foulée** : la tribune de l'écurie sautille, fanion agité ; au plus une fois par ~600 ms
  **par tribune** (pas une limite globale, sinon une écurie bavarde masque les autres). Solo :
  quelques spectateurs au hasard, même limite.
- **Prise de tête** : ola de gauche à droite sur tout le stade, puis la tribune du meneur
  rebondit ; au plus une ola toutes les ~2,5 s (sinon, seule la tribune du meneur réagit).
- **Dernière ligne droite** : l'ola tourne en boucle ; la tribune concernée reste debout.
- **Arrivée avec gagnant** : la tribune gagnante saute sous les confettis, flashs dans le
  stade, bulle ; la piste reste ~4 s avant la photo-finish (réponse de David : « Garder la
  piste ~4 s »). **Course arrêtée sans gagnant** : podium tout de suite, comme avant.
- **Aucune réaction aux mauvaises réponses** (ni huée ni déception).
- **Bulles** : une seule à la fois, aux temps forts seulement (prise de tête, dernière ligne
  droite, arrivée), ignorées des lecteurs d'écran (le commentaire dit déjà la même chose).
- **Moins de mouvement** demandé : foule immobile, couleurs et état final visibles.
- **Place** : deux rangées ; les tribunes remplacent le bandeau de ciel (18 % → ~25 %), chrono
  et « Grand Prix » posés sur le toit.

## Journal

- 2026-12-18 : maquettes, phase 0, worktree.
- 2026-12-18 : `race-crowd.ts` + 20 tests ; `RaceCrowd.svelte` (SVG), bande des tribunes dans
  `RaceTrack` ; piste gardée 4 s à l'arrivée ; `grand-prix.spec.ts` étendu (tribunes, bulle, fête
  avant la photo-finish, foule mêlée en solo) : 3 verts sur `ordi-chrome`. Fanion descendu et
  liseré blanc après lecture des captures (lettre illisible sur une foule de même couleur).
- 2026-12-19 : revue : une foulée coupait l'ola (→ `OLA_BUSY_MS` / `OLA_UP_BUSY_MS`, test) ;
  foule figée entre deux évènements (→ ondulation après chaque réaction) ; bras levés à vie en
  mouvement réduit (retiré) ; applaudir en `scale` (Safari) ; `crowdNoise` partagé. Course arrêtée
  avec un meneur : fêtée comme une arrivée (réponse de David). `grand-prix.spec.ts` : 3 verts.
