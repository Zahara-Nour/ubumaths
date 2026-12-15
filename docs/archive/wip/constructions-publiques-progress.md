# Chantier « constructions-publiques » — constructions publiées lisibles sans compte

## Reprendre ici

_Mis à jour le 2026-12-09 : chantier CLOS._

- **État** : clos. #3809 en prod, vue sans compte (§ 8), suivi de sécurité fait. Le durable est dans `docs/systeme/geometrie/constructions.md`.
- **Suite** : le contenu de `/constructions` devient une bibliothèque de constructions classiques, chantier `constructions-bibliotheque` (`docs/archive/wip/constructions-bibliotheque-progress.md`, clos le 2026-12-10), qui reprend les 3 constructions en erreur (§ 9) et le libellé du menu (§ 6).

---

## 1. Origine

Le 2026-12-09, en triant la barre latérale (journal `accueil-infos-flottant-progress.md`), David
veut une entrée « Constructions » dans le groupe des outils, **ouverte à tous**.

Aujourd'hui (doc [constructions.md](../../systeme/geometrie/constructions.md)) :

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

## 8. Après le déploiement (2026-12-09)

- **Vu en prod sans compte** (curl + Chromium de Playwright, contexte neuf) : `/constructions` 200, 8 publiées,
  aucun brouillon ni badge ; lecteur 200, « Voir le script » replié ; identifiant inconnu et mal
  formé → 404 ; plan du site avec `/constructions` et les publiées ; aucune erreur de console.
- **3 publiées en erreur** (« ⚠ Exécution interrompue »). Défaut des scripts, antérieur à #3809 :
  - `11c51859…` (Calcul mental : Soustraire 99) et `e07ebed9…` (Calcul mental : Ajouter 19) :
    `addNode "seg_2": duplicate parent IDs are not allowed` (règle du graphe depuis 456eb10af4,
    2026-04-23). Cause : 4 segments de longueur nulle par script, `segment(_p0, _p0)`,
    `segment(_p11, _p11)`, `segment(_p13, _p13)`, `segment(_p25, _p25)`. Sans ces 4 lignes,
    l'exécuteur charge les deux scripts sans erreur (rejoué en local).
  - `d25a9985…` (Exemple MathJax/LaTeX) : `Ligne 2, colonne 14 : Chaine non fermee` (chaînes sur
    plusieurs lignes) ; ce sont 2 consignes sans figure, et une consigne s'affiche en texte brut
    (LaTeX non rendu) : une démo, à dépublier plutôt qu'à corriger.
- **Suivi de sécurité du § 7** (sonde `convertLatexToMarkup` de MathLive dans Chromium) : guillemets
  des attributs échappés, `<script>` échappé, `\href{javascript:…}` et `data:` refusés (exception :
  l'étiquette casse le rendu de l'auteur, pas d'exécution), `\href` http rendu en `<span href>`
  inerte, `\htmlStyle` ignoré. Restent permis : `\style{…}` (CSS libre), `\class{…}`, `\htmlId`,
  `\htmlData`. Seul le prof écrit un script : pas d'exécution de code par un visiteur, le reste est
  de la mise en forme de l'auteur. Aucun filtre ajouté.

## 9. Clôture (2026-12-09)

David valide (« je valide ») : la page `/constructions` devient une bibliothèque de constructions
classiques, réécrites de zéro dans notre langage (pas de conversion des scripts d'instrumenpoche).
Les 3 constructions en erreur du § 8 sont **dépubliées par David** (pas corrigées) ; la suite est le
chantier `constructions-bibliotheque`. Journal archivé.
