# Chantier `ordre-chapitres` — ordre des chapitres d'une classe

## Reprendre ici

_Mis à jour le 2026-12-05, après #3667._

- **État** : #3667 mergée (glisser-déposer des chapitres, chapitre depuis un modèle en dernier, départage par `id`). Pas encore en prod.
- **Prochaine action** : après le prochain `pnpm deploy:prod` (décidé par David), David remet dans l'ordre les chapitres de 1SPE 1 et 1SPE 2 en les glissant ; puis clore le chantier (verser le journal, déjà dans `docs/systeme/cours-et-chapitres.md`).
- **En attente de David** : la mise en prod et l'essai de l'appui long sur iPhone.
- **Pièges en cours** : aucun.
- **Worktree / branche** : retirés par `pr:merger`.

## Constat (2026-12-05)

David : sur le lien du cours d'une classe de 1re spé, les chapitres ne sont pas dans l'ordre voulu.

- `instantiateTemplate` créait le chapitre au rang `display_order = 0` (« Will be updated by
  trigger or manually » : aucun déclencheur ne le faisait). Les trois chapitres de la classe,
  tous ajoutés depuis un modèle, étaient ex aequo au rang 0.
- À rang égal, le lien du cours départage par `id` ; la liste du professeur et celle de l'élève
  ne départageaient pas (ordre de Postgres, non garanti).
- La poignée affichée devant chaque chapitre était décorative (« for future drag&drop ») ; la
  fonction serveur `reorderChapters`, sans appelant, avait été retirée le 2026-11-28 (M25, M26).

## Décisions (validées par David le 2026-12-05 : « oui. go »)

1. Brancher le glisser-déposer sur la liste des chapitres (souris ; au doigt, appui long puis
   glisser) et l'enregistrer.
2. Un chapitre ajouté depuis un modèle se range en dernier, comme un chapitre créé à la main.
3. À rang égal, toutes les listes départagent par `id`, comme le lien du cours : prof, élève et
   lien montrent le même ordre. Pas de migration.
4. Les chapitres existants : David les remet dans l'ordre lui-même en les glissant (pas
   d'écriture en prod à la main).

## Ce qui est fait

- `nextChapterDisplayOrder` (partagé par `createChapter` et `instantiateTemplate`),
  `reorderChapters` (vérifie que tous les chapitres sont de la classe AVANT d'écrire, relit
  chaque ligne mise à jour), `reorderChaptersSchema` (1 à 100 UUID, sans doublon).
- Action `reorder` de `/dashboard/teacher/cours/[classId]` (champ `order` = liste JSON).
- Page : `dndzone` (`svelte-dnd-action`, comme l'éditeur de sections), `delayTouchStart` 300 ms,
  ordre rétabli et message si l'enregistrement échoue.
- Départage par `id` : liste du professeur, page cours de l'élève, paquets de révision.
- Test d'intégration `tests/integration/ordre-chapitres.test.ts` (7 cas), rouge avant le code.
- Vu à l'écran (Playwright, serveur de dev du worktree, prof local) : glisser la 2e carte en tête
  change l'ordre, tient au rechargement, `display_order` écrit en base ; aucune erreur de console.

## Revues (2026-12-05)

- security-auditor : aucun finding bloquant. Retenu : exiger la liste COMPLÈTE des chapitres de
  la classe (`ChapterListMismatchError`, 409) ; test « élève → 403 » ajouté.
- code-reviewer : après chaque enregistrement (réussi ou non), la page relit la base
  (`invalidateAll`) — un échec au milieu laissait un ordre à moitié écrit que la page ne
  montrait pas. Non retenu : deux créations simultanées au même rang (prof seul, départage par
  `id`).

Écart au message d'annonce : j'avais écrit « une seule écriture pour tous les rangs ». C'est
finalement séquentiel, comme `reorderSections` : une écriture atomique demandait une fonction
SQL (migration) ; un ordre à moitié appliqué reste un ordre valide, et l'action refuse un
chapitre étranger avant toute écriture.
