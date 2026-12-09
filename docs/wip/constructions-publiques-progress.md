# Chantier « constructions-publiques » — constructions publiées lisibles sans compte

## Reprendre ici

_Mis à jour le 2026-12-09, phase 0 validée._

- **État** : question d'accès tranchée (§ 2), phase 0 validée par David (§ 5) ; rien de codé · **Prochaine action** : worktree `ubumaths-wt-constructions-publiques`, tests d'intégration rouges (visiteur : publiées seulement, sans `author_id` ; brouillon → rien ; aucune écriture), migration (fonction `SECURITY DEFINER`, rollback en commentaire), page `/constructions` sortie de `(protected)`, sitemap, entrée « Constructions » dans les outils du menu · **En attente de David** : rien · **Pièges en cours** : RLS qui échoue en silence ; ne jamais exposer un brouillon ni `author_id` ; `db:migrate` seulement aux 4 conditions de `CLAUDE.md` ; double revue `code-reviewer` + `security-auditor` · **Worktree / branche** : aucun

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
