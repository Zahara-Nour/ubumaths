# web-vitals-nav — temps des changements de page (`NAV`)

## Reprendre ici

_Mis à jour le 2026-12-31, après le relevé #4947 — chantier clos, journal archivé._

- **État** : `NAV` en prod depuis la 0.175.0 (2026-12-24) ; relevé à la demande #4947 (2026-12-31, ~7 jours de `NAV`) : **p75 922 ms, vert** ; doc durable dans `docs/pratiques/core-web-vitals.md` et `docs/systeme/surveillance-des-erreurs.md`
- **Prochaine action** : aucune. Les pages au rouge du relevé (LCP/FCP, pas `NAV`) relèvent du chantier `amelioration`
- **En attente de David** : rien
- **Pièges** : une seule mesure `NAV` par visite (client) et par envoi (serveur) ; seuils à nous (1 s / 3 s) ; `NAV` un peu optimiste (changement lent interrompu par un changement d'onglet : perdu) ; peu de `NAV` par page (une par visite) : lire le p75 global d'abord
- **Worktree** : aucun

## Décisions (David, 2026-12-20)

- Une mesure `NAV` par visite, tirée au hasard parmi les changements de page mesurés de la visite.
- Fin de la mesure : la nouvelle page montée avec ses données du serveur (`afterNavigate`, puis le rendu suivant).
- Seuils : bon ≤ 1 s, mauvais > 3 s.

## Journal

### 2026-12-20 — implémentation

- **Tests d'abord** : 12 rouges (collecteur, chronomètre), 5 (réception, relevé serveur, script), 2 en intégration (**rouges sans la migration** : la contrainte refuse `NAV`), 6 dans le navigateur (branchement).
- **Écart à la phase 0, assumé** : la phase 0 écrivait « fin = page visée » ; comparer la page visée à la page affichée aurait écarté toutes les **redirections**, alors que l'élève attend pendant ce temps. Le chronomètre ne compare plus les chemins : un nouveau départ remplace le précédent, une fin sans départ ne rend rien. La comparaison du chemin ne sert plus qu'à écarter un changement de la seule adresse (`?onglet=…`, `#ancre`).
- **Migration** `20261220161251_web_vitals_nav.sql` : élargit `web_vital_samples_metric_check` ; `database.ts` inchangé (`metric` est du texte).
- **Docs** : `core-web-vitals.md` (limite « page d'arrivée seule », décisions NAV), `surveillance-des-erreurs.md`, registre des traitements (« une seule mesure par visite »).
- Piège de test : en mode navigateur, `vi.advanceTimersToNextFrameAsync` n'existe pas ; `requestAnimationFrame` simulé par `setTimeout` et `performance.now` par `Date.now`.

### 2026-12-20 — revue et vérification

- **`code-reviewer` (Sonnet)** : rien de bloquant. Retenus : chronomètre effacé quand un départ est ignoré (`clear`, + 2 tests) ; doc : `NAV` un peu optimiste (changement lent pendant lequel l'élève change d'onglet : perdu), redirection vers la page de départ non comptée.
- **`security-auditor` (Opus)** : rien de bloquant ; accès inchangé, vérifié en prod en lecture seule (une policy admin, `anon` sans droit). Retenus : registre RGPD trop affirmatif → nuancé (lignes d'un même envoi reliables par qui lit la base : au plus quatre pages génériques par visite) ; serveur : **une mesure par indicateur et par envoi** (`keepValidSamples`, + 2 tests) ; commentaire `MAX_SAMPLES_PER_BATCH`. Noté, non bloquant : l'admin, qui lit déjà l'activité identifiée des élèves, pourrait rapprocher une visite d'un élève à l'heure près ; gain marginal (un temps de chargement).
- **À l'écran** (build de prod servi sur 5176, `sendBeacon` intercepté) : accueil → `/glossaire` → `/glossaire/abscisse`, onglet masqué → un envoi, une seule `NAV` (191 ms) sur `/(public)/glossaire/[slug]`, aucun chemin réel.

### 2026-12-31 — premier relevé avec `NAV`, versement

- `gh workflow run web-vitals.yml` → issue #4947 (« relevé 2026-12 », remplace #4362) : 4 034 mesures sur 28 jours, dont `NAV` depuis le 2026-12-24 seulement.
- **`NAV` p75 = 922 ms, vert** (seuil 1 s). Par page, une seule des 20 plus mesurées a assez de `NAV` pour une case : `/(protected)/dashboard`, 756 ms (une mesure par visite, tirée au hasard, se répartit sur toutes les pages d'arrivée de navigation).
- Pages au rouge : les mêmes qu'au relevé #4362, en moins nombreuses (`/automaths/test`, `/dashboard`, `worksheets/[id]`, `/automaths/catalogue`), toutes sur LCP/FCP/INP/CLS ; suivies par le chantier `amelioration`.
- Versement : doc durable déjà en place (#4366) ; journal archivé dans `docs/archive/wip/`.
