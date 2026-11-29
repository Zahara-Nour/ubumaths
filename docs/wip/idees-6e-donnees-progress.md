# Chantier `idees-6e-donnees` — idées reprises d'ailleurs, « Organisation et gestion de données » de 6e

## Reprendre ici

_Mis à jour le 2026-11-29, après #3413._

- **État** : migrations jouées en prod (David) ; 8 modèles relus en prod (niveaux, rangement, variations) ; David valide les modèles ; réservations levées.
- **Prochaine action** : après la publication du brouillon, relire son statut, rubrique « publiée » au tableau, journal versé dans `docs/archive/wip/idees-6e-donnees/`.
- **En attente de David** : `! pnpm tsx scripts/questions/publier-lot.ts --dir /Users/david/Coding/js/ubumaths/scripts/questions/idees-6e-donnees-neufs --publier` (simulation passée).
- **Pièges en cours** : aucun.
- **Worktree / branche** : aucun (dépôt principal).

## Phase 0 (2026-11-29)

Rubrique réservée le 2026-11-29 (`0afef01e2e`). 5 exercices et un « flash » (6P1autoA, -1 à -5), tous sur
l'automatisme de lecture ; aucun sur les objectifs 6-182 à 6-185. Page à cocher :
https://claude.ai/artifact/Hz4JmTh29cQisQ8ebGUAU1 (Oui / Non / Autrement + note, collection `verdicts`).

Constat principal : l'automatisme de 6e est rangé sur CM2-107, CM2-123, CM2-124, CM2-125, mais leurs modèles n'ont que
le niveau CM2 ; aucun modèle de 6e n'affiche un diagramme ou une courbe.

Fiches (recommandations) :

- **F0** — ajouter le niveau 6 aux quatre modèles de l'automatisme (c382e240, 9d601156, d8a1484c, 4e196673) :
  rangement `niveauxAjoutes`, aucun point ajouté.
- **F1** — 9d601156 (CM2-123), 1 variation : encadrer entre deux graduations la valeur d'une barre (6P1autoA).
- **F2** — ebd55761 (CM2-158), 1 variation : plus, moins ou exactement la moitié, en trois choix (6P1autoA-1).
- **F3** — nouveau modèle « Lire un emploi du temps », `grades` CM2 et 6, point CM2-107, 4 variations (6P1autoA-2, -4).
- **F4** — b371908d (6-185), 1 variation : équipes qui ont marqué au moins N à chaque match, choix multiple (6P1autoA-2).
- **F5** — 6cabd2db (6-184), 2 variations : compléter un tableau d'après des relations (écart, somme, total) (6P1autoA-3).
- Laissés : can6S-01 (somme de barres, déjà faite) ; graphique « cartésien » sur des catégories ; emploi du temps à
  compléter d'après des indices (énigme, et une liste dans une case de tableau).

Outils : aucun nouveau. Le demi-disque est déjà le n° 88 ; les barres horizontales ne changent rien à la lecture.

Question d'accès des migrations : personne ne gagne d'accès (rangement de modèles, variations ajoutées).

Hors rubrique : 6-182 et 6-183 n'ont aucun modèle (pour une session `couvrir-niveau`).

## Journal

- 2026-11-29 : #3413 mergée (migrations de rangement et de contenu). David joue les migrations et valide les
  modèles. Relu en prod : 04cccd58 brouillon, CM2 et 6, « tableaux », CM2-107, 4 var. ; 9d601156 5 var.,
  ebd55761 5, b371908d 4, 6cabd2db 5 ; c382e240, d8a1484c, 4e196673, 9d601156 ont le niveau 6. Aucun verdict
  « À revoir ». Simulation `publier-lot.ts` passée.
- 2026-11-29 : #3405 mergée (fichiers du lot). Worktree de rangement ouvert sur `origin/main`.
- 2026-11-29 : lot écrit (`docs/wip/questions/idees-6e-donnees-neufs.py`, `…-publies.py`). Specs : emploi du temps 21,
  9d601156 +6, ebd55761 +5, b371908d +4, 6cabd2db +9, toutes vertes ; F0 : c382e240, d8a1484c, 4e196673 inchangés,
  `rangement: { niveauxAjoutes: ['6'] }` (et 9d601156). Écarts à la phase 0 : F1, valeurs entre x30 et x70 (une
  barre à 810 se lit mal sur téléphone) ; F3, en-tête des jours abrégé (« Lun. ») et heure de début seule, pour
  que le tableau tienne au mieux sur téléphone ; F3 (c) n'a que deux erreurs prévues (matins seuls, après-midi
  seuls) : le nombre de jours égale souvent le nombre d'heures. Essai en base locale (copies « — essai », aperçu
  iPhone par `pnpm voir`), puis copies supprimées.
- 2026-11-29 : David valide toutes les fiches (« je valide »). Modèles réservés (d763d2d14a), 7 modèles exportés de prod.
