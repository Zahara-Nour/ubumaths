# Chantier `page-documentation` — audit complet de la page « Documentation » de l'admin

## Reprendre ici

_Mis à jour le 2026-12-08, ouverture du chantier (demande de David)._

- **État** : rien commencé. La page (`/dashboard/admin/docs`, faite en octobre 2025) lit désormais les `.md`
  de `docs/` embarqués dans le code (`import.meta.glob`, PR `fix/fonction-docs-md`) au lieu du disque.
  · **Prochaine action** : audit complet (ci-dessous), puis phase 0 avec David avant tout code
  · **En attente de David** : rien · **Worktree / branche** : aucun.

## Demande de David (2026-12-08)

« Il faudrait rouvrir un chantier sur cette page de documentation. Elle a été faite il y a longtemps. Il y a
sûrement beaucoup de choses non à jour, inutiles et mal organisées. Il faudrait un audit complet. »

## À auditer (relevé de départ, à compléter)

- **Utilité en prod** : qui s'en sert, pour quoi ; ce qui doit être lisible en prod et ce qui n'a de sens
  qu'en local (journaux `wip/`, `archive/` : ~1 450 `.md`, 24 Mo embarqués dans la fonction serveur).
- **Organisation** : rubriques = dossiers de `docs/` (`docs-scanner.ts`) ; navigation de ~1 450 entrées sur
  une page (12 000 px au téléphone) ; titres tronqués ; tri ; recherche par titre et chemin seulement.
- **Contenu à jour** : métadonnées lues (`**Status**`, `Last Updated`) presque jamais présentes ; titres
  anglais (« Python Ecosystem — UbuMaths ») ; marque UbuMaths → Chiphre.
- **Défauts vus le 2026-12-08** (`pnpm voir`, compte admin) : la feuille de style de highlight.js
  (cdnjs) est refusée par la CSP (erreur de console sur chaque page de doc).
- **Poids** : chaque visite de l'index charge les 1 450 `.md` pour en lire le titre.
- **Code** : `src/lib/server/docs-scanner.ts`, `src/lib/server/markdown-parser.ts`,
  `src/routes/(protected)/dashboard/admin/docs/`.
