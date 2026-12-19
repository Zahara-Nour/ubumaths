---
couvre:
  - pnpm-workspace.yaml
verifie: 2026-12-08
---

# Faille dans une dépendance : que faire quand le correctif est trop récent

> Un avis de sécurité rend rouge la CI « Security Audit » (`pnpm audit --audit-level critical --prod`,
> `.github/workflows/quality.yml`), et la version corrigée a moins de 3 jours : `minimumReleaseAge`
> (`pnpm-workspace.yaml`, [environnement-de-dev.md](environnement-de-dev.md)) refuse de l'installer.
> Les deux gardes ne se contournent pas l'une par l'autre : on **trie**, puis on suit le cas.

Pourquoi les 3 jours tiennent même devant un avis critique : une version piégée est presque toujours
retirée en quelques heures, et une publication « de sécurité, urgente » est justement ce qu'un
attaquant imite. L'urgence ne fait pas sauter la lecture.

## 1. Trier (5 minutes, avant tout changement)

La faille est-elle **exploitable chez nous** ? Trois questions, réponses écrites dans la PR :

1. **Plateforme** : l'avis vise-t-il un système où le code tourne ? (Vercel et la CI : Linux.)
2. **Prod ou outillage** : le paquet tourne-t-il face aux utilisateurs, ou seulement au build, en test,
   sur le Mac ? `pnpm why <paquet> --prod` montre la chaîne.
3. **Entrée atteinte** : le code vulnérable reçoit-il une donnée qu'un élève ou un visiteur contrôle ?

Une seule réponse « non » suffit d'ordinaire pour classer « pas exploitable ». Au moindre doute :
« exploitable ».

## 2. Pas exploitable : ignorer l'avis, daté, sans bloquer la CI

On attend le correctif normal, mais **sans laisser toutes les PR rouges** pendant ce temps :

- `pnpm-workspace.yaml`, section `auditConfig.ignoreGhsas` : **l'identifiant de l'avis** (`GHSA-…`),
  jamais le paquet, avec en commentaire **pourquoi** (la réponse du tri) et **jusqu'à quand** (date où
  le correctif aura 3 jours).
- Vérifier : `pnpm audit --audit-level critical --prod` rend 0, et le fichier de verrou ne change pas.
- PR à part, petite, mergée dès le vert : elle débloque les autres sessions.
- À la date dite : PR du correctif (override ou montée, `pnpm install`, `pnpm-lock.yaml`), qui **retire
  la ligne** de `ignoreGhsas` dans le même commit. Une ligne restée au-delà de sa date est un oubli.

`minimumReleaseAge` reste entier : aucune version jeune n'entre.

## 3. Exploitable : se protéger sans faire confiance à une version neuve

Du plus sûr au moins sûr, prendre le premier qui marche :

1. **Neutraliser** : couper la fonction touchée, ou refuser l'entrée dangereuse (config, validation Zod).
2. **Version plus ancienne non touchée**, si l'avis en laisse une : elle a déjà passé le délai.
3. **Patcher notre copie** (`pnpm patch <paquet>`) avec le correctif, souvent quelques lignes, lu
   avant : on n'installe que du code qu'on a vu.
4. **En dernier recours, exempter** dans `minimumReleaseAgeExclude` : **la version exacte**
   (`paquet@x.y.z`), jamais le paquet entier, après avoir lu son diff (`npm diff --diff=paquet@ancienne
--diff=paquet@x.y.z`) et vérifié le mainteneur et la provenance de la publication. Exception datée,
   retirée quand la version a 3 jours.

Un cas exploitable touche la prod : **prévenir David** (`pnpm prevenir question "…"`) avant d'agir,
avec la réponse du tri.

## Automatique : la PR des failles du lundi

Chaque lundi, la [tâche de nuit](tache-de-nuit.md) lance `pnpm audit --fix` (planchers `overrides`)
et ouvre la PR `chore(deps): failles du <date>`, avec auto-merge sauf montée de version majeure
(« à relire : tar 7 → 8 »). `audit --fix` écrit un plancher par avis : la nuit fusionne ceux d'un
même paquet (anciens compris) quand le lockfile le permet, pour que la liste ne grandisse pas. Elle ne remplace pas le tri ci-dessus : une faille exploitable chez nous
ou dont le correctif a moins de 3 jours (`minimumReleaseAge`) se traite à la main. Le bilan de nuit
dit combien d'alertes sont ouvertes et l'état de cette PR. Détail : [tache-de-nuit.md](tache-de-nuit.md).

## Historique

| Date       | Avis                                                                 | Tri                                                                                              | Suite                                                                                                                                                                                                                                                                                              |
| ---------- | -------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2026-12-01 | `cross-spawn` 7.0.x, GHSA-ghv9-86vm-4v8m (critique)                  | Windows seulement ; par `@vercel/functions` → `execa` 5, arguments hors élèves : pas exploitable | toutes les PR rouges ; David choisit d'attendre 7.1.2 (publiée le 2026-11-29 03:57) sans exemption ; avis ignoré jusqu'au 2026-12-02 (cette page en est née) ; 7.1.2 installée par Dependabot (#3668, 2026-12-05), puis ligne `ignoreGhsas` et exemption 7.1.0 retirées, plancher porté à `^7.1.2` |
| 2026-12-07 | `tar` 7.5.22 (21 avis), `fast-xml-parser` 5.12.0, `minimatch` 11.0.5 | PR du lundi (#3739), `tar` 7 → 8 relu par David : sert seulement au build Vercel (`@vercel/nft`) | #3764 : `tar` 8.1.3, planchers fusionnés (11 → 3) ; `pnpm audit` sans faille ; build Vercel vérifié : v0.133.1 en ligne le 2026-12-08 (la v0.133.0, refusée, l'était pour la taille de la fonction, pas pour `tar`)                                                                                |

Revérifiée en entier le 2026-12-08 (`verifie:`) ; le détail chiffré du tableau d'historique (planchers 11 → 3, dates de publication) est un récit, non revérifié.
