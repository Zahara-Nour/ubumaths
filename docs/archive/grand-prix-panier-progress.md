## Reprendre ici

_Mis à jour le 2026-12-11, après #3863._

- **État**- **État** : chantier CLOS, #3863 mergée le 2026-12-11 ; journal versé dans `docs/archive/` (la doc système `grand-prix.md` et l'ADR 0051 étaient déjà à jour dans la PR) · **Prochaine action** : aucune ; mise en prod à la demande de David · **En attente de David** : `pnpm deploy:prod` quand il le voudra · **Pièges en cours** : aucun · **Worktree / branche** : retirés par `pr:merger`hantier `grand-prix-panier` — lancer un Grand Prix depuis le panier

Demande de David (2026-12-11) : lancer un Grand Prix depuis « Ma série » (`/automaths/panier`)
sans enregistrer la série. Revient sur la phase 0 de la PR 3 du Grand Prix (2026-12-10 : « Mes
séries » seulement, « ni panier public »). Option **B** choisie par David le 2026-12-11 (contre A :
enregistrer d'abord, puis lancer).

Raison : le test lancé du panier et le lien de série font déjà voyager une série non enregistrée,
contrôlée par `seriesItemsSchema` (`src/lib/validation/series.ts`). Le serveur du Grand Prix
réutilise ce contrôle ; les modèles restent lus avec les droits du prof (`loadTemplates`, client de
la session). `grand_prix_races.series_id` accepte déjà le vide : aucune migration.

## Phase 0 — comportements (validée par David le 2026-12-11, sans nom de course à taper)

### Nominal

1. **Panier, prof connecté** : « Lancer » propose la carte « Grand Prix », comme dans « Mes séries ».
   La fenêtre est la même (classe, forme, écuries, longueur) ; elle nomme la série « Ma série » et
   son nombre de questions.
2. Au lancement, le panier est envoyé tel quel (modèles, répétitions, variations choisies) ; le
   tableau projeté s'ouvre comme d'habitude.
3. La course s'appelle « Ma série » sur le tableau ; elle n'a pas de série liée. Rien n'apparaît
   dans « Mes séries ».
4. Le reste ne change pas : traces au lieu `grand_prix`, révisions, effacement de nuit, questions
   les moins réussies en fin de course.

### Limites

5. Panier vide ou sans question jouable (cartes de cours seulement) → carte « Grand Prix »
   désactivée, avec sa raison, comme pour les autres formes.
6. Cartes de cours dans le panier : retirées de la course et signalées, comme depuis une série.
7. La classe a déjà une course non finie → le prof y est ramené (inchangé).
8. Visiteur, élève, admin : pas de carte « Grand Prix » dans le panier (admin : comme dans « Mes
   séries »).

### Erreurs

9. La requête contient à la fois une série enregistrée et un panier, ou aucun des deux → 400.
10. Panier hors bornes (plus de 50 modèles, répétitions hors 1-99, plus de 500 questions,
    variations hors bornes, identifiant non UUID) → 400, rien n'est créé.
11. Modèle que le prof ne peut pas lire (supprimé, brouillon d'un autre) → ignoré comme
    aujourd'hui ; plus aucune question jouable → 409 « aucune question », rien n'est créé.

### Revue prévue

`code-reviewer` + `security-auditor` (route API qui écrit dans les données d'élèves).
ADR 0051 complétée : le Grand Prix part d'une série enregistrée **ou** du panier.

## Journal

- 2026-12-11 — Tests rouges vérifiés (validation : 1 rouge ; intégration : 2 rouges, 500 au lieu de
  409), puis verts : schéma `seriesId` XOR `items`, `launchComposition` dans `race.ts`, classes
  du prof partagées (`launch-classes.ts`), carte et fenêtre dans le panier
  (`panier-grand-prix.svelte.test.ts`, 4 tests). Point 5 : panier vide ou tout à 0 → « Commencer »
  déjà indisponible ; que des cartes de cours → carte « Grand Prix » indisponible avec sa raison.
- 2026-12-11 — Revues : `code-reviewer` et `security-auditor`, aucun bloquant. Suites : test d'intégration
  avec un vrai brouillon (rouge prouvé sans le filtre `status = 'published'`), carte « Grand Prix »
  indisponible au-delà de 500 questions, message du refus « ni l'un ni l'autre » clarifié. Note
  laissée pour plus tard (audit, N1) : budget de générations par lancement, cas déjà possible avec
  une série enregistrée. Vérification à l'écran : `e2e/verifs/grand-prix.spec.ts` « depuis le
  panier » (ordi-chrome, 3/3 verts), captures `.captures/verifs/grand-prix/30-32`.
