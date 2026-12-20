# Chantier `ecarts-liste-modeles` — la liste de tous les modèles ne tombe plus quand la base peine

## Reprendre ici

_Mis à jour le 2026-12-20, ouverture du lot._

- **État** : lot pris (V318). Phase 0 écrite ci-dessous, **rien codé**.
- **Prochaine action** : réponse de David à la phase 0, puis tests rouges
  (`src/routes/api/questions/templates/all/__tests__/server.test.ts`,
  `src/lib/server/read-all-rows.ts`), puis correctif.
- **En attente de David** : les deux questions de la phase 0 (pages plus petites ? ancienne copie
  resservie, et combien de temps ?).
- **Pièges** : `readAllRows` sert à d'autres lectures que la liste : ne changer sa taille de page
  que pour cet appel. Le cache de Vercel ne se voit pas en dev : vérifier les en-têtes, pas le
  comportement.
- **Worktree / branche** : `../ubumaths-wt-ecarts-liste-modeles`, `fix/ecarts-liste-modeles`.

## L'écart

**V318** : la liste publique de tous les modèles (`/api/questions/templates/all`, 4 388 modèles,
lue par pages de 1 000 par le compte anonyme, coupé à 3 s) dépasse le délai quand la base est
chargée. Le 2026-12-18 à 16 h 09-16 h 11, 8 pages coupées (500) ; le prof a mis longtemps à
créer une course. Un échec n'est pas gardé : chaque essai relit tout. Analyse : journal
`grand-prix-requetes`, section « Course en classe du 2026-12-18 ».

## Ce que fait le code aujourd'hui

- La route lit modèles et arbre des notions par pages de 1 000 (`readAllRows`), en parallèle ;
  une page en échec → 500 pour toute la liste.
- Réponse bonne : gardée 5 min par Vercel, puis servie périmée 5 min de plus pendant qu'il la
  relit (`PUBLIC_TEMPLATES_CACHE_HEADERS`). Un 500 n'est pas gardé.
- Le cache de Vercel accepte `stale-if-error` (changelog Vercel « stale-if-error cache control
  header is now supported ») : quand la relecture rend un 500, il resservit la dernière bonne
  réponse au lieu de l'erreur, pendant la durée donnée. Ce n'est pas utilisé.

## Phase 0 (en attente de David)

1. **Pages plus petites** : la liste serait lue par paquets de 250 modèles au lieu de 1 000.
   Chaque lecture est 4 fois plus courte et reste sous les 3 s même quand la base peine ; il y a
   4 fois plus de lectures (une vingtaine au lieu de 5), chacune légère.
2. **Ancienne copie resservie** : si la relecture échoue, Vercel resservit la dernière liste
   bonne au lieu de l'erreur.
   - Exemple : à 16 h 09, la base sature. Le prof ouvre le panier pour créer une course : il
     reçoit la liste lue à 15 h 50 (sans le modèle publié à 16 h 05, s'il y en a un), tout de
     suite, au lieu d'une erreur ou d'une longue attente.
   - Question : **combien de temps au plus cette ancienne copie peut-elle servir ?** Proposition :
     24 h (au-delà, la base est en panne, pas chargée). Prix : un modèle dépublié pendant une
     panne de la base resterait visible jusqu'à ce qu'elle revienne.

**Limite** : aucune copie chez Vercel (personne n'a ouvert la liste depuis longtemps) et base
saturée → erreur comme aujourd'hui ; les pages plus petites rendent ce cas plus rare.

**Hors lot** : la cause de fond (machine Nano en swap) reste la décision de David ; V317 (badges)
est clos par `badges-legers`.
