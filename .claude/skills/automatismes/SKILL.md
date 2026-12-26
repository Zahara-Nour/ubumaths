---
name: automatismes
description: Couvrir un bloc des automatismes officiels du lycée (2de, 1re, Tle d'un coup) en modèles de questions, du relevé à la publication, comme le bloc « calcul numérique et algébrique ». Tapée seule, liste les blocs restants et demande lequel prendre. Utiliser quand David tape /automatismes, « bloc suivant des automatismes », « prends le bloc proportions », « quels blocs d'automatismes restent ».
---

# Un bloc des automatismes du lycée

David tape `/automatismes` : je liste les blocs, il en choisit un, **je fais tout le reste**. Modèle suivi :
le chantier `automatismes-lycee-calcul`
([journal](../../../docs/archive/wip/automatismes-lycee-calcul/automatismes-lycee-calcul-progress.md), § 1 à 9).
Règles du cadrage : [couvrir-un-niveau.md § 3, « Automatismes du lycée »](../../../docs/pratiques/couvrir-un-niveau.md).
Pour chaque étape détaillée (copie locale des exercices, fiches, gros lot, prod, relecture), je suis la skill
[`idees-rubrique`](../idees-rubrique/SKILL.md), dont ⛔ **la règle du nom de la plateforme**.

## 0. Lister les blocs (sans argument)

Lire la table « Automatismes de l'épreuve anticipée » de
[idees-ailleurs-repartition.md](../../../docs/wip/idees-ailleurs-repartition.md) (dépôt principal, après
`git pull --rebase`) et montrer à David, en quelques lignes : bloc · nombre d'exercices · état (libre, pris par
`<sujet>`, publié). Ordre du BO, sans exception :

| Bloc                           | Codes | Sujet                               |
| ------------------------------ | ----- | ----------------------------------- |
| Calcul numérique et algébrique | 1A-C  | `automatismes-lycee-calcul` (publié) |
| Proportions et pourcentages    | 1A-R  | `automatismes-lycee-proportions` (publié) |
| Évolutions et variations       | 1A-E  | `automatismes-lycee-evolutions` (publié) |
| Fonctions et représentations   | 1A-F  | `automatismes-lycee-fonctions` (publié) |
| Géométrie                      | 1A-G  | `automatismes-lycee-geometrie` (publié) |
| Statistiques                   | 1A-S  | `automatismes-lycee-statistiques` (publié) |
| Probabilités                   | 1A-P  | `automatismes-lycee-probabilites` (publié) |
| Annales (mélange), en dernier  | 1A-A  | `automatismes-lycee-annales`        |
| Techno, sur ses différences    | —     | `automatismes-lycee-techno`         |

Puis `AskUserQuestion` : les blocs **libres** (4 au plus), le premier libre dans l'ordre du BO marqué
« (Recommandé) ». Annales et techno ne sont proposés qu'une fois les sept autres blocs publiés. Avec un argument
(`/automatismes proportions`), prendre ce bloc directement s'il est libre.

## 1. Prendre le bloc

1. Réserver (dépôt principal) : ligne du bloc → « prise (AAAA-MM-JJ), 2de, 1re et Tle d'un coup » + le sujet ;
   commit direct sur `main`, push aussitôt (refus → `pull --rebase`, relire la ligne).
2. Worktree `../ubumaths-wt-<sujet>` sur `origin/main` (`.env`, `.env.local`, `pnpm install --prefer-offline`).
3. Journal `docs/wip/<sujet>-progress.md` : bloc « Reprendre ici », puis un § 1 « Cadrage » qui **renvoie** au
   cadrage (lien ci-dessus) sans le recopier. Commité au premier commit.
4. Dire à David : `/rename <sujet>`.

## 2. Ce qui est déjà tranché (ne pas le redemander)

- 2de, 1re (spé, générale) et Tle (spé, complémentaires) **d'un coup** ; la 1re reprend la liste de 2de, T_SPE et
  T_COMP celle de 1re spé. Techno à part, en dernier.
- On travaille **ligne du BO par ligne** (toutes les références ont déjà un modèle) ; verdicts ✅ renvoi /
  ⚙ point neuf / hors programme (sans point, pour les meilleurs, à proposer sans hésiter) / rien.
- Un seul niveau par modèle ; les classes suivantes l'atteignent par les renvois des listes.
- **Énoncés et consignes** : [enonces-redaction.md](../../../docs/pratiques/enonces-redaction.md) (consignes
  communes en `exerciseInstruction`, impératif avec un point, équations `Résous.` et `S = ?` au lycée).
- **Un seul gros lot** pour tout le bloc (modèles neufs + variations de publiés), jamais un cycle par modèle.
- Fiche d'automatismes (série figée) : hors chantier ; à la fin, demander à David s'il en veut une.

## 3. Déroulé (une PR = un worktree, sous le même sujet)

| # | Étape | Qui attend | Modèle dans le chantier du calcul |
| - | ----- | ---------- | --------------------------------- |
| 1 | **Relevé** : lignes du bloc dans les BO (`src/lib/server/programmes/transcriptions/`) et dans les listes d'automatismes en prod (MCP, lecture seule) ; exercices de la rubrique dans la copie locale (agents `model: sonnet`, 10 à 15 chacun, verdicts relus dans le code) ; nos modèles de tous niveaux. → `docs/wip/<sujet>-releve.md` | — | § 2 |
| 2 | **Questions de structure** à David, mots simples + un exemple chacune : renvois à ajouter, points ⚙ proposés, ce qui reste hors programme | **David** | § 3 |
| 3 | **Phase 0** : une fiche par idée (point, nœud, variations, forme de réponse, chez eux → chez nous), page à cocher en artefact ; question d'accès | **David** | § 4 |
| 4 | **PR de référentiel** (s'il y a des points ⚙ ou des renvois) : migration additive, test d'intégration rouge sans elle, bornes dans `docs/systeme/programmes/bornes/lycee/`, fixtures des seeds, `security-auditor` + `code-reviewer` → merge → `db:migrate` (4 conditions) → vérifié en prod | — | § 5 |
| 5 | **Gros lot** : scripts `docs/wip/questions/<sujet>-*.py` (agents `pedagogy-expert`, `model: sonnet` — exception voulue : fiches déjà validées, revue Opus **obligatoire** ensuite —, un script chacun), specs + erreurs prévues + coups de pouce, rejoués par moi ; publiés exportés et réservés ; `code-reviewer` (`model: opus`) ; essai en base locale ; PR des fichiers | — | § 7 |
| 6 | **Brouillons en prod** : worktree de rangement d'abord, puis commande à David avec le **chemin absolu** (`create-questions --dir /…/ubumaths-wt-<sujet>-rangement/… --publier [--mettre-a-jour]`) ; ids commités | **David** | § 8 |
| 7 | **Migrations** : rangement et contenu **générées** ; niveaux (les scripts écrivent level 1) et retags **à la main**, gabarit `20261130180239_questions_automatismes_lycee_calcul_niveaux_et_retags.sql` (verrou des tags, garde tous ou aucun, rollback gardé) ; `security-auditor` ; PR → merge → `migration list --linked` → `db:migrate` → vérifié par MCP | — | § 8 |
| 8 | **Relecture** dans `/dev/modeles` (brouillons : `?noeud=` / `?point=` ; publiés complétés : série de relecture) ; verdicts « À revoir » lus en base et corrigés | **David** | § 9 |
| 9 | **Publication** : je lance `garde-niveaux-tags.ts` (lecture seule) puis `publier-lot.ts --dir scripts/questions/<sujet>-neufs` (simulation) ; tout vert → je donne à David la même avec `--publier`. Puis statut relu par MCP | **David** | § 9 |
| 10 | **Finir** : table de répartition (bloc « publiée », réservations levées) ; question de la fiche d'automatismes ; sur le go de David, cadrage nouveau versé dans `couvrir-un-niveau.md`, journal archivé dans `docs/archive/wip/<sujet>/` | **David** | clôture |

Entre deux étapes qui n'attendent personne, **je continue sans m'arrêter pour rendre compte**. Après chaque
merge : « Reprendre ici » à jour, puis « Bon moment pour `/clear`. Pour reprendre : `/reprendre <sujet>` ».

## Pièges vus sur le bloc du calcul

- `publier-lot.ts` lit la prod **même en simulation** : le mode auto me la refuse parfois. Je la lance une fois ;
  refusée → ne pas insister, les commandes vont à David.
- `create-questions` crée les brouillons au **niveau 1** : niveaux numérotés à la main (premier niveau libre du
  nœud, relevé MCP brouillons compris), juste avant la migration.
- Un retag (« déjà tagué autrement ») ne passe pas par `migration-rangement.ts` : migration à la main.
- Corps de commit : lignes de 100 caractères au plus (une ligne `Doc-inchangée:` longue est refusée).
- Branche en retard sur `main` avant la PR : `git merge origin/main`, jamais de stash.
