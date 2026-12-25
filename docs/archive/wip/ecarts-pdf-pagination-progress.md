# Chantier `ecarts-pdf-pagination` — V385, dernières pages mal numérotées

## Reprendre ici

_Mis à jour le 2026-12-25, lot clos._

- **État** : clos. V385 corrigé par #4600 (mergée le 2026-12-25), barré au registre. Durable versé dans `docs/systeme/ubumark.md` (§ Collé en fin de page seulement).
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : `compile-prod.mjs` n'affiche pas l'avertissement « layout did not converge » ; le lire par `runWithWorld` + `compile` (comme `coupures-colonnes.test.ts`).
- **Worktree** : retiré.

## Journal

### 2026-12-25

- **Reproduit** : corrigé français de 5e79aafd, toutes variantes : 14 pages, « 13 / 13 » puis « 1 / 13 ».
- **Cause** : la mise en page oscille (cycle de 2 états, quel que soit le départ), elle n'est pas seulement lente. Question qui commence par une sous-question (« 1) a) … ») : `ubu-item-bloc` colle « 1) » à « a) », et le marqueur `<ubu-coupure>` de « a) » était posé entre les deux. Il partait avec la chaîne collée, donc la réponse de `ubu-colle()` s'inversait à chaque passage ; Typst s'arrête au 5e. L'anglais oscillait aussi, juste par chance (même nombre de pages dans les deux états).
- **Correctif** : `generateList` (`typst-generator.ts`) remonte ce marqueur devant l'élément ; supprimé si l'élément continue déjà une chaîne.
- **Tests** : quatre cas dans `coupures-colonnes.test.ts`, rouges avant (dont « layout did not converge within 5 attempts »).
- **Mesure** (toutes les fiches en base, fiche et corrigé en français, variantes guidée et autonome : 320 PDF) : 38 changent ; non convergents 10 → 0 ; 269 pages avant comme après.
- **Autres fiches** : les 184 autres PDF distincts qui portent le marqueur convergent tous après le correctif.
- **Relecture** (`code-reviewer`) : aucun défaut. Cas voisin vu, sans cas réel, donc non inscrit : une introduction devant une citation qui contient une liste (`> 1. PHRASE :` puis formule) peut rester seule en bas de page ; déjà vrai avant.
