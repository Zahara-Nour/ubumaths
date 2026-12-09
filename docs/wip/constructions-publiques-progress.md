# Chantier « constructions-publiques » — constructions publiées lisibles sans compte

## Reprendre ici

_Mis à jour le 2026-12-09, revues faites, PR en cours._

- **État** : migration (`20261209141211`, 2 fonctions `SECURITY DEFINER`), pages `/constructions` et `[id]` sous `(public)`, plan du site, entrée de menu, doc : commités sur la branche, à jour avec `origin/main` ; tests intégration et unitaires verts, `check:incremental` 0, cliquet tenu, `lint:fast` propre, rendu vu (§ 6). Migration jouée sur la base LOCALE seulement. Revues faites (§ 7).
- **Prochaine action** : PR ouverte → `pnpm pr:merger <n>` ; après le merge, `db:migrate` (4 conditions de `CLAUDE.md` réunies : accès tranché, tests rouges sans la migration, audit sans bloquant, additive + rollback). Suivi hors PR : vérifier que `convertLatexToMarkup` (MathLive) neutralise `\href`/`\htmlStyle` dans les étiquettes de `GeometryCanvas` (`{@html}`, l. 2458), désormais vues sans compte (§ 7).
- **En attente de David** : rien (libellé « Constructions » qui touche les bords de la barre, § 6, à lui montrer).
- **Pièges en cours** : `pnpm dev` ne joue pas les migrations de la branche → `pnpm db:a-jour` ; serveur de dev du worktree sur le port 5176 (l'arrêter par `lsof -ti tcp:5176`).
- **Worktree / branche** : `../ubumaths-wt-constructions-publiques` · `feat/constructions-publiques`

---

## 1. Origine

Le 2026-12-09, en triant la barre latérale (journal `accueil-infos-flottant-progress.md`), David
veut une entrée « Constructions » dans le groupe des outils, **ouverte à tous**.

Aujourd'hui (doc [constructions.md](../systeme/geometrie/constructions.md)) :

- `/constructions`, `/constructions/[id]` sont sous `(protected)` : il faut un compte. Les
  publiées (`is_public = true`) sont visibles de tout compte, les brouillons du prof seul.
- RLS : la policy `Authenticated users can read public constructions` (`TO authenticated`) a
  remplacé l'ancienne `Users can read public constructions` ; un visiteur ne lit rien.
- `GET /api/constructions` : `requireAuth`.
- Un visiteur ne voit que les 3 exemples de `/demo/constructions` (scripts en dur).

## 2. Question d'accès (tranchée)

« Qui pourra lire quoi, qu'il ne pouvait pas lire avant ? » → **tout le monde, même sans compte,
pourra lire les constructions que le prof a publiées** (titre, description, script, lecture animée).
Réponse de David, 2026-12-09 : oui (« ouvert à tous »). Rien d'autre ne s'ouvre : ni brouillons, ni
auteur, ni écriture.

## 3. Phase 0 — questions à David (2026-12-09)

- **Q1 — Ce que voit un visiteur** : la liste des constructions publiées (titre, description) et
  le lecteur pas à pas, sans les boutons du prof. Rien d'autre ?
- **Q2 — Adresse** : garder `/constructions` (la même page sert visiteur, élève et prof, boutons
  du prof selon le rôle) — recommandé — ou une page publique à part ?
- **Q3 — Google** : les constructions publiées vont-elles dans le plan du site (indexées), ou
  `noindex` comme les figures partagées (ADR 0027) ?
- **Q4 — Lecture sans compte** (architecture) : (a) lecture côté serveur par une fonction
  `SECURITY DEFINER` qui ne rend que les colonnes sûres des publiées (pas `author_id`) —
  recommandé ; (b) policy `anon` `using (is_public)` sur la table, qui exposerait toutes les
  colonnes des lignes publiées, `author_id` compris.

## 4. Revue prévue

Auth, RLS, données → `code-reviewer` + `security-auditor` (Opus), tests d'intégration locaux
(visiteur : publiées seulement ; brouillon → rien ; aucune écriture).

## 5. Décisions (David, « je valide », 2026-12-09)

- **Q1** : un visiteur voit la liste des publiées (titre, description) et le lecteur pas à pas, avec
  « Voir le script » replié ; ni brouillon, ni bouton du prof, ni auteur.
- **Q2** : une seule page `/constructions` pour tous ; le prof y voit en plus ses brouillons et ses
  boutons.
- **Q3** : les constructions publiées vont dans le plan du site (indexées).
- **Q4** : lecture sans compte par une fonction `SECURITY DEFINER` qui ne rend que les publiées et
  les colonnes sûres (titre, description, script ; pas `author_id`) ; policies de la table
  inchangées. Écarté : policy `anon using (is_public)` (toutes les colonnes exposées, y compris
  celles ajoutées plus tard).

## 6. Réalisation (2026-12-09, branche `feat/constructions-publiques`)

- **Tests rouges d'abord** : `tests/integration/constructions-lecture-publique.test.ts` rouge sans
  la migration (6 échecs : fonctions absentes ; les 3 tests « table fermée, aucune écriture »
  passaient déjà), vert avec.
- **Migration** `20261209141211_constructions_lecture_publique.sql` (additive, rollback en
  commentaire) : `get_public_constructions()` (id, titre, description, dates) et
  `get_public_construction(p_id)` (+ `dsl_script`), `SECURITY DEFINER`, `is_public is true`,
  `search_path` avec `pg_temp`, `execute` à `anon` et `authenticated` ; liste blanche de la garde
  DEFINER complétée. `author_id` n'existe plus depuis `20261024183700` : la projection protège des
  colonnes futures.
- **Pages** `/constructions` et `/constructions/[id]` passées sous `(public)` (sous-pages du prof
  restées sous `(protected)`). Le prof (rôle `teacher` ET compte `approved`,
  `canAuthorConstructionsFrom` : la page ne passe plus par la garde du layout) lit la table ; tous
  les autres passent par les fonctions. Même 404 pour brouillon, inconnue, identifiant mal formé.
  Badges « Publiée / Brouillon » et format réservés au prof ; « Voir le script » replié ;
  `SeoHead` (brouillon en `noindex`) ; accents rétablis.
- **Plan du site** : `/constructions` + une entrée par publiée (`sitemap-constructions.ts`, client
  anonyme, panne → sans elles).
- **Menu** : « Constructions » dans les outils, **après Chiffrement** (décision du 2026-10-06 :
  Chiffrement juste après l'Atelier, testée dans `Sidebar.svelte.test.ts`).
- **Vu à l'écran** (`pnpm voir --chrome --ordi`, port 5176) : liste visiteur (8 publiées, aucun
  badge ni bouton), lecteur visiteur (« Voir le script » replié), liste prof (brouillon, boutons) ;
  brouillon local → 404 pour un visiteur ; `anon` sur la table → `[]`.
- **À signaler à David** : le libellé « Constructions » touche les bords de la barre latérale
  (80 px) ; il tient sur une ligne.

## 7. Revues (2026-12-09)

- `code-reviewer` (opus) : aucun bloquant. Mineurs corrigés : le faux `rpc` du test unitaire rend la
  ligne pour SON `p_id` seulement. Mineur laissé : une publiée sans `dsl_script` (ancien JSON)
  afficherait « ancien format » ; la prod n'en a pas (8 publiées, toutes DSL selon la doc).
- `security-auditor` : aucun bloquant ni à corriger. Mineurs : cas `is_public` NULL ajouté au test
  d'intégration ; **suivi** : `GeometryCanvas.svelte:2458` rend `convertLatexToMarkup(svg.text)` en
  `{@html}` — seul le prof écrit un script, mais l'audience s'élargit aux visiteurs : vérifier que
  MathLive neutralise `\href`, `\htmlStyle`, `\class` (ou filtrer). Mesure prod (lecture) : 9
  constructions, 8 publiées, 0 à NULL ; policies inchangées.
