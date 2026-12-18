# Chantier `badges-legers` — le retour à l'accueil ne fait plus tomber la base (V317)

## Reprendre ici

_Mis à jour le 2026-12-18, Q2 en PR (branche `perf/badges-legers-q2`)._

- **État** : Q1 mergée (#4253). Q2 faite : fonction `my_point_badges` (migration
  `20261218162629`, additive), `computePointBadges` en une demande, vue du prof sur l'ancien
  calcul (`computeStudentPointBadges`). Tests d'intégration rouges puis verts, revues
  `code-reviewer` + `security-auditor` sans finding bloquant. Mesure : page 33 → 26, Palotin
  81 → 48 (section « Mesure après Q2 »).
- **Prochaine action** : PR mergée → `db:migrate` depuis `main` (additive, conditions de
  `CLAUDE.md` remplies) ; puis Q3 selon la réponse de David.
- **En attente de David** : Q3 (accueil sans attendre la tuile) : à faire ou non ? La tuile ne
  coûte plus qu'un appel ; Q3 ne baisserait pas la charge. Gain de Q1 + Q2 aux élèves au prochain
  `deploy:prod` seulement.
- **Pièges** : journaux de Supabase = données réelles d'élèves, chiffres agrégés seulement ici.
  La règle des badges vit en DEUX endroits : `templateToBadge` (TS) et `my_point_badges` (SQL),
  liées par `tests/integration/badges-en-une-demande.test.ts`. `computePointBadges` lit l'élève
  CONNECTÉ (`auth.uid()`) : un prof passe par `computeStudentPointBadges`. `db:migrate` pousse
  toutes les migrations en attente. Mesure : le serveur écrit dans SON journal (`MESURE_LOG` du
  serveur), le script de jeu aussi ; module hors dépôt (`NODE_OPTIONS=--import`).
- **Worktree** : `../ubumaths-wt-badges-legers-q2`.

## Pourquoi

Le 2026-12-18, trois fois de suite (16 h 09, 16 h 24, et 15 h 46 après un Czar), la base a ralenti
2 à 3 minutes pour tout le monde (médiane 17 ms → 1,2 s, 5 % au-dessus de 10 s ; élèves lents à
rejoindre le Grand Prix suivant). Cause : la classe revient à l'accueil entre deux activités, et
**chaque retour d'un élève calcule deux fois les badges de tous les points de son parcours**, en
dizaines de requêtes découpées par lots de 100 ids. Machine Nano déjà dans le swap (swap ~500 Mo
pour ~400 Mo de RAM) : la vague la fait basculer. Détail et chiffres : journal
[`grand-prix-requetes`](grand-prix-requetes-progress.md), section « Course en classe du
2026-12-18 ». Écart **V317** au registre.

## Ce que fait un retour à l'accueil aujourd'hui (lecture du code)

1. **Chargement de `/dashboard`** (`dashboard/+page.server.ts:187`) : tuile « Ma progression »,
   `getNotionsProgression` → arbre du niveau, `loadPointStates` et `computePointBadges` sur
   tous les points du niveau (2de : 300 points, ~600 tags). Le chargement de la page **attend**
   ce calcul.
2. **Après l'affichage, le Palotin** (`BuddyWidget.svelte:135` → `fetchChatterieAnnouncement`
   → `GET /api/student/mathoux` → `loadMathouCollectionWithNews`) : toute la collection des
   Mathoux, sur **tout le parcours** (niveau et niveaux antérieurs), soit ~40 requêtes
   (`docs/systeme/mathoux.md` : 39 pour une Tle spé, 1 624 points), dont un second
   `computePointBadges`. À chaque visite de l'accueil, pour une seule phrase du Palotin.
3. `computePointBadges` lui-même : tags des points (`question_template_points`, lots de 100), puis
   cartes de révision de l'élève (`srs_card_stats`, lots de 100), puis la règle en TypeScript.

Ordre de grandeur : **~50 à 60 requêtes par élève et par retour** ; 11 élèves ≈ 600 requêtes en
une minute, dont les plus lourdes de l'appli. La Descente (`descente/spawn.ts:216`) fait aussi
`computePointBadges`.

## Phase 0 (à valider par David)

### Q1 — Le Palotin ne recalcule plus la Chatterie à chaque visite de l'accueil

**Proposé** : le navigateur garde la réponse du Palotin 10 minutes (par onglet). Pendant ce
temps, revenir à l'accueil ne redemande rien au serveur.

Exemple : Léa revient à l'accueil à 16 h 05 (fin de course), 16 h 09 (pour rejoindre la suivante)
et 16 h 20. Aujourd'hui : 3 calculs de la Chatterie. Avec Q1 : 2 (16 h 05 et 16 h 20).

- Nominal : la 1ʳᵉ visite annonce comme aujourd'hui (nouveautés ou Mathoux en sieste).
- Limite : un Mathou né pendant la course est annoncé jusqu'à 10 minutes plus tard (ou tout de
  suite à la Chatterie elle-même, et en fin de séance de révision, inchangés).
- Erreur : une réponse en échec n'est pas gardée (on redemandera à la visite suivante).
- **Question** : 10 minutes te va ? (5 min = moins de retard d'annonce, moins de gain)

### Q2 — Les badges calculés en une seule demande à la base

**Proposé** : une fonction en base rend, pour une liste de points, le badge de **l'élève
connecté** (mêmes 5 badges, même règle). Un appel au lieu de 10 à 30 ; sert la tuile, la
Chatterie et la Descente.

- **Qui pourra lire quoi, qu'il ne pouvait pas lire avant ? Personne.** La fonction s'exécute
  avec les droits de l'élève (`security invoker`) : elle ne lit que ses propres cartes de
  révision et les liens point → modèle, déjà lisibles par lui aujourd'hui.
- Nominal : mêmes badges qu'aujourd'hui, point par point (test qui compare l'ancien calcul et le
  nouveau sur les mêmes cartes, cas par cas : `new`, due, `relearning`, sans carte…).
- Limite : un point sans modèle ou sans carte → « non commencée », comme aujourd'hui.
- Erreur : même comportement qu'aujourd'hui (tuile : « non commencée » partout et la page
  s'affiche ; Chatterie : erreur, jamais de siestes effacées en silence).
- Vue du prof (collection d'un élève, grille de classe) : inchangée dans ce chantier (elle lit
  pour un autre que soi ; à traiter à part si besoin).

### Q3 — L'accueil s'affiche sans attendre la tuile « Ma progression »

**Proposé** : la page d'accueil s'affiche tout de suite ; la tuile arrive une fraction de seconde
après (même contenu, place réservée pour éviter le saut). Ne baisse pas la charge, mais un
élève n'attend plus la tuile pour voir ses devoirs et le bouton de la course.

- Erreur : tuile absente, comme aujourd'hui.
- **Question** : on le fait dans ce chantier, ou seulement si la mesure après Q1 + Q2 le
  justifie ?

### Q4 — Ordre et mesure

**Proposé** : mesure locale de départ (appels par retour à l'accueil, même méthode que
`grand-prix-requetes`, instrumentation hors dépôt) → Q1 (petite PR, sans migration) → Q2
(migration additive, tests d'intégration, `security-auditor`) → nouvelle mesure → Q3 si
utile. La Chatterie entière en base (ses ~40 requêtes) n'est **pas** dans ce chantier : à
décider après la mesure.

### Décisions de David (2026-12-18)

David suit les recommandations (« je te suis ») :

- **Q1** : réponse du Palotin gardée **10 minutes** par onglet.
- **Q2** : fonction en base, `security invoker`, élève connecté seulement. Question d'accès
  tranchée : **personne ne lit rien de plus qu'avant**. Vue du prof inchangée.
- **Q3** : **seulement si la mesure après Q1 + Q2 le justifie**.
- **Q4** : ordre validé (mesure → Q1 → Q2 → mesure → Q3 si utile) ; Chatterie entière en base
  hors chantier.

## Mesure de départ (2026-12-18)

**Décor** : base locale, serveur de dev du worktree (`b8d70f60b0`), élève fictif
`student@local.test` (2de, aucune carte de révision), 3 retours à `/dashboard` joués par
Playwright, serveur déjà chaud. Appels sortants vers la pile locale journalisés et rattachés à
leur requête entrante (`globalThis.fetch` et `http.Server.prototype.emit` enveloppés par un
module `NODE_OPTIONS=--import`, `AsyncLocalStorage`, hors dépôt). Durées = HTTP vu du serveur,
base au repos : ordre de grandeur seulement. Identique aux 3 retours.

| Requête du navigateur, par retour à l'accueil                | Appels à la base | Temps base cumulé |
| ------------------------------------------------------------ | ---------------- | ----------------- |
| `GET /dashboard` (page, tuile comprise)                      | 33               | ~0,7 s            |
| `GET /api/student/mathoux` (**Palotin**)                     | **81**           | **~3,1 s**        |
| 6 petits appels (cloche, messages, récompenses, présence, …) | 23               | —                 |
| **Total**                                                    | **~137**         |                   |

Détail du Palotin : 27 `question_template_points`, 22 `srs_card_stats`, 13
`student_point_state`, 10 `curriculum_points`, 4 `classification_nodes`, 2 `auth/v1/user`, 3
autres. Le Palotin pèse **à lui seul ~60 % des appels et ~80 % du temps base** d'un retour :
Q1 est le plus gros levier. Dans `/dashboard`, la tuile ne compte que ~8 appels (5
`srs_card_stats`, 3 `question_template_points`) ; le reste est la page elle-même (devoirs,
profil, classe…). Un élève qui a des cartes ne change pas le nombre de paquets (découpés par
ids de points), seulement leur poids.

À noter, hors lot : chaque `POST /api/errors/log` (signalements Web Vitals « lent ») coûte 5
appels à la base ; pendant un ralentissement, chaque élève en envoie plusieurs : la charge
s'auto-entretient.

## Mesure après Q1 (2026-12-18)

**Décor** : comme la mesure de départ, mais retour à l'accueil **par un lien** (navigation
SvelteKit, comme « Quitter la course » et « Retour au tableau de bord » du Grand Prix) : 3 allers
`/grand-prix` → `/dashboard`. Avant = même code avec `CHATTERIE_MEMORY_MS` à 0 (copie restaurée).

| Par retour à l'accueil (navigation par lien) | Avant Q1 | Après Q1 |
| -------------------------------------------- | -------- | -------- |
| `__data.json` de `/dashboard`                | 32       | 32       |
| Palotin (`/api/student/mathoux`)             | 81       | **0**    |
| 4 petits appels (cloche, messages, …)        | 14       | 14       |
| **Total**                                    | **127**  | **46**   |

Le premier affichage après une connexion ou un rechargement calcule toujours (81). Un
rechargement complet (`page.goto`) vide la mémoire : 127 comme avant. Rendu vérifié
(`pnpm voir /dashboard --compte eleve`, 0 erreur de console).

Hors chantier, rappel : la machine Nano reste en manque de mémoire en permanence (forfait Pro +
Micro : décision de David).

## Mesure après Q2 (2026-12-18)

**Décor** : base locale, élève fictif `student@local.test` (2de), 3 chargements complets de
`/dashboard` (`page.goto` : mémoire de l'onglet vidée, le Palotin recalcule à chaque fois), même
serveur ; « avant » = les 4 fichiers serveur de `origin/main` remis le temps de la mesure
(restaurés depuis le commit). Identique aux 3 retours.

| Par chargement complet de l'accueil | Avant Q2 | Après Q2 |
| ----------------------------------- | -------- | -------- |
| `GET /dashboard` (tuile comprise)   | 33       | **26**   |
| Palotin (`/api/student/mathoux`)    | 81       | **48**   |
| petits appels (cloche, messages, …) | ~23      | ~23      |
| **Total**                           | **137**  | **~97**  |

Tuile : 8 appels (5 `srs_card_stats` + 3 `question_template_points`) → 1 `my_point_badges`.
Palotin : 49 (22 + 27) → 16 (14 tags de la Chatterie elle-même + 2 `my_point_badges`, l'élève
local a plus de 1 000 points travaillables). Avec Q1, un retour par lien ne coûte plus que la
page et les petits appels : ~40 au lieu de 127. Rendu vérifié (`pnpm voir /dashboard --compte
eleve`, tuile affichée, 0 erreur de console).
