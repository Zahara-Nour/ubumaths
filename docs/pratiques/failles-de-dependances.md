---
rubrique: claude
couvre:
  - pnpm-workspace.yaml
verifie: 2026-12-08
---

# Une faille dans une bibliothèque : que faire

> Un avis de sécurité rend rouge la CI « Security Audit » (`pnpm audit --audit-level critical --prod`,
> `.github/workflows/quality.yml`), et la version corrigée a moins de 3 jours : `minimumReleaseAge`
> (`pnpm-workspace.yaml`, [environnement-de-dev.md](environnement-de-dev.md)) refuse de l'installer.
> Les deux gardes ne se contournent pas l'une par l'autre : on **trie**, puis on suit le cas.

Pourquoi les 3 jours tiennent même devant un avis critique : une version piégée est presque toujours
retirée en quelques heures, et une publication « de sécurité, urgente » est justement ce qu'un
attaquant imite. L'urgence ne fait pas sauter la lecture.

## En clair

### Ce que ça fait

Chiphre s'appuie sur des centaines de bibliothèques écrites par d'autres (les « dépendances »).
Quand une faille est découverte dans l'une d'elles, un avis de sécurité est publié, et la
vérification de sécurité de la CI devient rouge : toutes les PR sont bloquées.

Deux protections se heurtent alors. La CI exige qu'on corrige la faille ; mais Chiphre refuse
d'installer toute version publiée depuis moins de 3 jours, parce qu'une version piégée est
presque toujours repérée et retirée dans ce délai. Or le correctif est souvent tout neuf. Cette
doc dit comment s'en sortir sans affaiblir ni l'une ni l'autre.

Exemple : le 1er décembre 2026, une faille critique visait `cross-spawn`. Elle ne touchait que
Windows, alors que le site tourne sous Linux : pas exploitable chez nous. L'avis a été mis de côté
pour un jour, avec sa raison et sa date de fin, le temps que le correctif ait 3 jours ; les PR sont
redevenues vertes, et le correctif est entré à son heure.

### Comment s'en servir

**Claude** : trier d'abord, en trois questions (le système visé est-il le nôtre ? le paquet sert-il
le site ou seulement les outils ? une donnée d'élève ou de visiteur l'atteint-elle ?). Pas
exploitable : mettre l'avis de côté, avec raison et date, dans une petite PR qui débloque les
autres ; puis installer le correctif à la date dite. Exploitable : prévenir David avant d'agir.

**David** : trancher quand la faille touche la prod, et relire les montées de version majeure que
propose la PR automatique du lundi. Le reste se fait sans lui.

### Les décisions et pourquoi

- **Les 3 jours tiennent même devant un avis critique** : une publication « urgente, de
  sécurité » est justement ce qu'un attaquant imite. L'urgence ne dispense pas de lire.
- **On met de côté un avis précis, jamais tout un paquet**, et toujours avec une date de fin : une
  exception sans date devient permanente sans que personne l'ait décidé.
- **Si la faille est exploitable, se protéger d'abord sans version neuve** : couper la fonction
  touchée, revenir à une version ancienne saine, ou recopier le correctif lu ligne à ligne.
  Installer une version de moins de 3 jours reste le tout dernier recours, et seulement après en
  avoir lu les changements.
- **Une PR automatique chaque lundi** (tâche de nuit) relève les versions minimales des paquets
  touchés et se merge seule, sauf montée majeure. Elle ne remplace pas le tri.

### Ce qu'on pourrait améliorer

- **Une exception datée ne s'efface pas seule** : rien n'alerte quand sa date est passée. Seule la
  relecture du fichier la retrouve.
- **Le tri reste à la main** : aucun outil ne dit d'avance si le code touché reçoit une donnée
  d'élève.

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

Un cas exploitable touche la prod : **prévenir David** (`pnpm prevenir question`, sans texte) avant d'agir,
avec la réponse du tri.

## Automatique : la PR des failles du lundi

Chaque lundi, la [tâche de nuit](tache-de-nuit.md) lance `pnpm audit --fix` (planchers `overrides`)
et ouvre la PR `chore(deps): failles du <date>`, avec auto-merge sauf montée de version majeure
(« à relire : tar 7 → 8 »). Un paquet épinglé à une version exacte n'est jamais relevé : le bilan le
nomme (« épinglé, à trier »), et le tri se fait ici, à la main. `audit --fix` écrit un plancher par avis : la nuit fusionne ceux d'un
même paquet (anciens compris) quand le lockfile le permet, pour que la liste ne grandisse pas. Elle ne remplace pas le tri ci-dessus : une faille exploitable chez nous
ou dont le correctif a moins de 3 jours (`minimumReleaseAge`) se traite à la main. Le bilan de nuit
dit combien d'alertes sont ouvertes et l'état de cette PR. Détail : [tache-de-nuit.md](tache-de-nuit.md).

## Historique

| Date       | Avis                                                                                                          | Tri                                                                                                                      | Suite                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| ---------- | ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2026-12-01 | `cross-spawn` 7.0.x, GHSA-ghv9-86vm-4v8m (critique)                                                           | Windows seulement ; par `@vercel/functions` → `execa` 5, arguments hors élèves : pas exploitable                         | toutes les PR rouges ; David choisit d'attendre 7.1.2 (publiée le 2026-11-29 03:57) sans exemption ; avis ignoré jusqu'au 2026-12-02 (cette page en est née) ; 7.1.2 installée par Dependabot (#3668, 2026-12-05), puis ligne `ignoreGhsas` et exemption 7.1.0 retirées, plancher porté à `^7.1.2`                                                                                                                                                                                                         |
| 2026-12-07 | `tar` 7.5.22 (21 avis), `fast-xml-parser` 5.12.0, `minimatch` 11.0.5                                          | PR du lundi (#3739), `tar` 7 → 8 relu par David : sert seulement au build Vercel (`@vercel/nft`)                         | #3764 : `tar` 8.1.3, planchers fusionnés (11 → 3) ; `pnpm audit` sans faille ; build Vercel vérifié : v0.133.1 en ligne le 2026-12-08 (la v0.133.0, refusée, l'était pour la taille de la fonction, pas pour `tar`)                                                                                                                                                                                                                                                                                        |
| 2026-12-23 | `pnpm` 12.0 à 12.9, GHSA-jg5c-8mvg-5wph (critique), publié le 2026-12-22                                      | outil d'installation seulement ; `enableGlobalVirtualStore` absent, CI en `--frozen-lockfile` : pas exploitable          | toutes les PR rouges depuis la nuit ; correctif vieux de plus de 3 jours (12.10.1, 2026-10-06), donc montée directe de `packageManager` 12.6.0 → 12.10.1, sans ligne `ignoreGhsas` ; le verrou ne change que dans sa section `pnpm`                                                                                                                                                                                                                                                                        |
| 2026-12-23 | `parse5` 7.2.1, GHSA-wp8c-jm64-5g84 (haute)                                                                   | Prod, entrée atteinte (notifications), mais DOMPurify absorbe l'exception : texte vidé, serveur debout : pas exploitable | montée à `jsdom` 31 et `parse5` 8.1.1 essayée sur Vercel le 2026-12-24 : `ERR_REQUIRE_ESM` (`html-encoding-sniffer` 7 charge `@exodus/bytes` par `require`), même panne qu'en 2025-11 ; épinglages gardés (`parse5` 7.2.1, `jsdom` 26.1.0), alerte Dependabot n° 148 classée. À ne relever qu'après un essai sur Vercel : ni les tests ni le build ne voient cette panne. La PR du lundi l'a proposée quand même le 2026-12-28 (#4746, fermée sans merge) : depuis, la nuit respecte les épinglages exacts |
| 2026-12-31 | `glob` 14.0.6, `minimatch` 11.0.10, `@isaacs/nonrecursive-glob-match` 1.1.0 (12 alertes, modérées ou faibles) | un script lancé à la main, ESLint et le build Vercel (`@vercel/nft`) ; aucun import dans `src/` : pas exploitable        | attente des 3 jours, puis le 2027-01-02 : `glob` 15.0.20 (passé en `devDependencies`), `minimatch` 11.0.31, planchers `glob@13` et `minimatch` relevés ; remplace la PR Dependabot #4942, qui laissait l'ancien `glob` de `@vercel/nft`                                                                                                                                                                                                                                                                    |

Revérifiée en entier le 2026-12-08 (`verifie:`) ; le détail chiffré du tableau d'historique (planchers 11 → 3, dates de publication) est un récit, non revérifié.
