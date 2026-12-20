---
rubrique: claude
couvre:
  - .github/workflows/production-health.yml
  - .github/workflows/nightly-integration.yml
  - src/lib/server/errorMonitoring.ts
verifie: 2026-12-08
---

# Savoir ce qui casse sur le site en ligne

> Écrit le 2026-09-15, après une journée où **trois pannes de production ont été
> trouvées par accident** — un décor de test qui butait dessus, pas un test, pas
> une alerte. Le premier passage sur les journaux Vercel en a révélé trois
> autres en quatre minutes. Revérifiée en entier le 2026-12-08 (`verifie:`).

## En clair

### Ce que ça fait

Cette doc dit comment savoir ce qui casse sur le site en ligne, alors que rien ne prévient tout
seul. Beaucoup de pannes ne font aucun bruit : une page refuse une donnée sans afficher
d'erreur, ou l'erreur est notée dans un journal que personne ne lit. Le 2026-09-15, trois pannes
ont été découvertes par hasard ; un premier coup d'œil aux erreurs relevées par l'hébergeur du
site (Vercel) en a trouvé trois autres en quatre minutes.

Trois filets existent aujourd'hui :

- **chaque matin** (6 h UTC), une vérification automatique ouvre les pages publiques comme le
  ferait un visiteur ; si l'une ne répond pas, elle ouvre un ticket sur GitHub, et le referme
  d'elle-même quand tout revient ;
- **les erreurs non rattrapées** du site sont rangées dans une table, lisible sur la page
  d'administration des erreurs ;
- **le relevé des erreurs de Vercel**, qui regroupe les erreurs des 7 derniers jours, avec le
  nombre d'utilisateurs touchés : celui-là, il faut aller le lire.

Exemple : le classement des jeux renvoyait une erreur depuis le 6 septembre ; personne ne
l'avait vu avant le relevé du 15. La page lançait sa demande avant d'avoir vérifié que la
personne était connectée.

### Comment s'en servir

**David** :

- peut lire lui-même le relevé dans le tableau de bord de Vercel (Observability → Errors) ;
- tranche les questions d'accès qu'une erreur soulève (faut-il qu'une page publique lise telle
  donnée ?) : ce sont des choix de produit, pas de code.

**Claude** :

- lit le relevé de Vercel en session, après chaque mise à jour de la base de production et au
  début d'une session de travail sur la prod : c'est là qu'on casse le plus ;
- trie ce qui remonte : une donnée simplement absente n'est pas une panne ; les adresses
  bizarres (`/.netrc`, `/config.json`) sont des robots qui balaient le site, à ignorer ;
- ne conclut jamais d'un journal vide que tout va bien.

### Les décisions et pourquoi

- **Un journal vide ne prouve rien** : le 2026-09-15, le marché était cassé pour toute carte
  réelle, et le journal était vide, simplement parce qu'aucun élève ne l'avait ouvert depuis le
  changement.
- **Ne jamais rendre un accès aux visiteurs non connectés pour faire taire une erreur** : c'est
  ce qu'avait corrigé l'audit de sécurité d'août. La page publique qui butait sur les profils a
  perdu ce besoin plutôt que d'obtenir l'accès.
- **Un rituel plutôt qu'une automatisation** : les tâches automatiques de claude.ai n'ont pas
  accès au relevé de Vercel (vérifié quatre fois le 2026-06-14), et l'outil en ligne de
  commande de Vercel ne voit pas les mêmes erreurs (« rien trouvé » là où le relevé en montrait
  14 groupes). Un script bâti dessus annoncerait « aucune erreur » à tort : pire que rien.

### Ce qu'on pourrait améliorer

- **Le relevé ne garde que 7 jours** et rien n'est archivé : une panne corrigée il y a huit
  jours est invisible, une panne vieille de trois semaines ne montre que sa dernière semaine.
- **Le rituel ne tient qu'à la mémoire de la session** : aucun rappel ne le déclenche.
- **Les douze autres pages protégées qui interrogent la base** ont été vérifiées une à une le
  2026-09-15, plus depuis : une page neuve pourrait refaire l'erreur du classement des jeux.
- **Les limites des outils de Vercel** (CLI, relevé) n'ont pas été remesurées depuis
  septembre ; elles dépendent de leurs versions.

## Le problème, en une phrase

**Rien ne prévient.** Les tests d'intégration ne tournent en CI que la nuit et
sur les PR qui touchent leur périmètre (`nightly-integration.yml`, depuis le
2026-09-29), les échecs de RLS ne rendent aucune erreur, et les erreurs qui
sont journalisées le sont dans un endroit que personne ne regarde.

Un bug qui crie se corrige le jour même ; un bug qui chuchote survit des mois.
Le classement des jeux rendait `permission denied` depuis le **6 septembre**.

Depuis, deux filets existent : `production-health.yml` (chaque matin, vérifie que les pages publiques
répondent et ouvre une issue sinon) et la table `error_logs` (erreurs non rattrapées, `errorMonitoring.ts`,
page admin `/dashboard/admin/errors` : [surveillance-des-erreurs.md](../systeme/surveillance-des-erreurs.md)).
Ils ne remplacent pas la lecture des erreurs d'exécution de Vercel décrite ci-dessous.

_Vérifié le 2026-12-08._

## Comment regarder (4 minutes)

Les identifiants sont dans `.vercel/project.json` :

```json
{ "projectId": "prj_…", "orgId": "team_…" }
```

**Les erreurs groupées** — c'est par là qu'on commence. Table pré-agrégée, pas
de risque de délai d'attente, fenêtre de 7 jours maximum :

```
mcp__plugin_vercel_vercel__get_runtime_errors
    projectId = <projectId>   teamId = <orgId>   since = "7d"
```

Rend : nom de l'erreur, nombre d'occurrences, **nombre d'utilisateurs touchés**,
routes concernées, première et dernière apparition, et un échantillon de pile.

**Les journaux**, pour compter ou chercher :

```
mcp__plugin_vercel_vercel__get_runtime_logs
    projectId = …   teamId = …   since = "24h"
    environment = "production"   group_by = "statusCode"
```

⚠️ `group_by` répond vite même sur une fenêtre large ; sans lui, sur 7 jours, la
requête peut expirer. Et `query = "marketplace"` filtre en plein texte.

⚠️ **Zéro ligne ne veut pas dire « aucune erreur »** : ça peut vouloir dire que
personne n'a ouvert la page. Le 2026-09-15, la RPC du marché était cassée pour
toute carte réelle, et les journaux étaient vides — simplement parce qu'aucun
élève n'avait ouvert le marché depuis la migration. Une panne réelle, jamais
servie. Ne pas conclure d'un journal vide que le code est sain.

_Vérifié le 2026-12-08 (outils MCP : noms non revérifiés, hors du dépôt)._

## Trier ce qui remonte

| Ce qu'on voit                                                    | Ce que ça veut dire                                                                       |
| ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `PGRST116` / « 0 rows »                                          | **Absence, pas panne.** Un `.single()` sur une ligne facultative. → `.maybeSingle()`      |
| `42501 permission denied`                                        | Une route appelle quelque chose que son rôle n'a plus le droit d'appeler — souvent `anon` |
| `22P02 invalid input syntax`                                     | Un `::type` en SQL qui ment sur la forme réelle de la donnée                              |
| « Enrichissement illisible : … »                                 | Nos propres journaux de dégradation : l'écran s'affiche, amputé                           |
| `[404] GET /.netrc`, `/.pypirc`, `/config.json`, `/sitemap*.xml` | **Bruit.** Balayage de robots, à ignorer                                                  |

_Vérifié le 2026-12-08 (`/sitemap.xml` existe : seuls les autres noms de plan de site, balayés par les robots, sont du bruit)._

## Ce que le premier passage a trouvé (2026-09-15)

| Erreur                                                                | Portée                                         | Suite donnée                                                      |
| --------------------------------------------------------------------- | ---------------------------------------------- | ----------------------------------------------------------------- |
| `checkForTemplateUpdates` → `PGRST116`                                | 14 occurrences, 2 profs, depuis le 13/09       | **Corrigé** (`.maybeSingle()`) + test                             |
| `game_leaderboard` → `42501 permission denied`                        | 3 occurrences, 3 utilisateurs, depuis le 06/09 | **Corrigé** — ce n'était pas une question d'accès (voir plus bas) |
| `presques-evaluations` → `42501 permission denied for table profiles` | 2 utilisateurs, page **publique**              | **Corrigé** — besoin retiré (voir plus bas)                       |

### Les deux questions d'accès (tranchées)

Elles ne se tranchent pas en lisant du code — ce sont des questions de produit,
et la réponse facile (« rendre l'accès à `anon` ») déferait le durcissement
d'août.

~~1. Le classement des jeux doit-il être visible sans être connecté ?~~
**Ce n'en était pas une** — mal qualifié au premier passage. La page est bien
sous `(protected)`, mais son `load` n'attendait pas `parent()`. Or SvelteKit
exécute les `load` du layout et de la page **en parallèle** : la RPC partait
avant que le garde n'ait redirigé, donc en tant qu'`anon`. D'où le `42501`,
transformé en **500** au lieu d'une redirection vers `/login`. Corrigé par un
`await parent()`, le motif que documente déjà `(protected)/+layout.server.ts`.

⚠️ **À vérifier sur toute page `(protected)` qui interroge la base** : sans
`await parent()` — ou sans garde explicite (`requireAdmin`, `locals.user`…) — le
`load` s'exécute pour un visiteur non connecté. Les 12 autres pages du dépôt qui
appellent une RPC avaient été vérifiées une par une le 2026-09-15 : toutes gardées (non revérifié le 2026-12-08).

1. **La page publique « presques-évaluations » a besoin de `profiles`.** Depuis
   le durcissement, `anon` ne lit plus cette table. Même alternative : retirer le
   besoin, ou le servir par une fonction qui ne rend que le strict nécessaire.
   **Tranché** : besoin retiré — la jointure `creator:created_by(…)` a été
   supprimée (`(public)/presques-evaluations/+page.server.ts`, en-tête).

⚠️ Dans les deux cas, **ne pas re-`grant` à `anon`** sans mesurer ce que ça
rouvre : c'est la cause racine de l'audit d'août.

_Vérifié le 2026-12-08 : les correctifs sont en place (`await parent()` dans `games/leaderboards`, jointure retirée de `presques-evaluations`, `checkForTemplateUpdates` disparu du code)._

## La limite, et pourquoi ça ne s'automatise pas (encore)

**La fenêtre est de 7 jours, et rien n'est archivé.** Une panne apparue et
corrigée il y a huit jours est invisible ; une panne installée depuis trois
semaines n'affiche que ses sept derniers jours.

⚠️ **Il n'existe aucun chemin d'automatisation aujourd'hui.** Les deux idées
évidentes ont été essayées, et échouent toutes les deux :

1. **Une routine cloud claude.ai** — impossible : les routines cloud **n'ont pas
   accès aux connecteurs MCP**. Vérifié quatre fois le 2026-06-14 (« No connected
   MCP connectors found »), et c'est pour cette raison exacte que les routines
   « advisors Supabase » et « erreurs de prod » avaient déjà été abandonnées à
   l'époque. Les quatre routines qui tournaient alors (triage CI, audit des dépendances,
   scan de secrets, hygiène des PR) ne dépendaient, elles, que de `git` et `gh`
   (non vérifié le 2026-12-08 : état des routines claude.ai, hors du dépôt).
2. **Le CLI Vercel** — `vercel logs --environment production --level error
--since 7d` fonctionne, mais **ne voit pas les mêmes données** : il rend
   « No logs found » là où `get_runtime_errors` remonte 14 groupes. Le CLI lit
   les journaux bruts (rétention courte) ; l'outil MCP lit la table d'erreurs
   **agrégée** (7 jours). Mesuré le 2026-09-15 sur le message exact
   « Enrichissement illisible » : trouvé par le MCP, introuvable par le CLI (non revérifié le 2026-12-08 : dépend de la version du CLI et de l'outil MCP).

   ⚠️ Un script `errors:prod` (hypothétique) bâti sur le CLI annoncerait donc « aucune
   erreur » alors qu'il y en a. Pire que rien : ça institutionnalise le piège du
   journal vide. **Ne pas le faire.**

_Vérifié le 2026-12-08 (`vercel logs`, MCP et routines claude.ai : non revérifiés, hors du dépôt)._

### Donc : un rituel, pas une automatisation

Le seul chemin fiable est l'outil MCP — c'est-à-dire **moi, en session**, ou toi
dans le tableau de bord Vercel (Observability → Errors).

Pour que ça arrive vraiment, l'accrocher à un geste qui existe déjà :

- **après chaque `pnpm db:migrate`** — c'est là qu'on casse le plus, et c'est
  déjà le moment retenu en juin pour relancer les advisors Supabase ;
- **au début d'une session de travail sur la prod**, avant d'ouvrir un chantier.

Ça demande quatre minutes et ça a trouvé trois pannes du premier coup, dont une
vieille de neuf jours.

Lié : [rls-echecs-silencieux.md](rls-echecs-silencieux.md) — pourquoi tant de
choses échouent sans rien dire.

_Vérifié le 2026-12-08 (`pnpm db:migrate` est bien la commande de migration ; geste de rituel, rien à confronter)._
