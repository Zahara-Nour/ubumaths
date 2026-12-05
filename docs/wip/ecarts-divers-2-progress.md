# Chantier `ecarts-divers-2`

## Reprendre ici

_Mis à jour le 2026-12-05, après #3677._

- **État** : #3677 mergée (L147, L148) ; `db:migrate` fait (L147 en prod). Suite demandée par
  David : `strict-origin` sur `/cours`, `/cahier`, `/consent` (branche
  `fix/ecarts-divers-2-jetons`, worktree `../ubumaths-wt-ecarts-divers-2-jetons`).
- **Prochaine action** : PR de la suite → CI → merge ; puis clore le lot (L147 barré, L148
  « en attente de David (deploy:prod) », `fait (#3677, …)`, journal archivé).
- **En attente de David** : `deploy:prod` pour que L148 (et la suite) atteigne les utilisateurs.
- **Pièges en cours** : MCP Supabase de prod non autorisé dans cette session.

## Historique

### 2026-12-05

- Session ouverte par `pnpm ecarts lancer` (lot réservé, worktree créé).
- **L148 vérifié** : `hooks.server.ts` posait `strict-origin-when-cross-origin` pour tout le site,
  sans exception ; les pages à jeton ne comptaient que sur leur balise `<meta name="referrer">`,
  placée après les `modulepreload`. Correctif : `referrerPolicyFor(event.route.id)`, liste
  explicite des trois routes du registre. Les autres pages à jeton (`/cours/[token]`,
  `/cahier/[token]`, `/consent/[token]`) ne sont pas dans l'écart : pas touchées (pas de chasse
  aux cas voisins).
- **L147 vérifié** : la fonction (dernière définition :
  `20261003120000_rpc_urgent_classes_eleves.sql`) joint `class_members` sans filtre sur `status`.
  Lecteurs : `getTeacherClassesWithStudents` → affectation des decks
  (`srs/decks/[id]/assign`), affectation des exercices (`contenu/exercices/[id]/assign`),
  dialogue de restriction de la modération (`moderation/gestion`).
- **Question d'accès L147 tranchée par David** (« je valide ») : seuls les élèves encore dans la
  classe, y compris dans le dialogue de restriction de la modération.
- L147 : tests d'intégration rouges sans la migration (ancien élève listé, classe sans actif non
  vide ; témoin vert), verts avec `20261205144858_classes_du_prof_membres_actifs.sql` (filtre dans
  la jointure). Garde SECURITY DEFINER et ancien test Q139 verts.
- L148 : en-tête vérifié sur le serveur de dev (`curl -D -`) : `strict-origin` sur les trois
  pages, lien invalide (404) compris ; `strict-origin-when-cross-origin` ailleurs.
- `code-reviewer` : rien de bloquant ; corrigés : rollback (search_path), JSDoc, test qui vérifie
  que les dossiers des routes existent.
- `security-auditor` : aucun finding bloquant. Cause corrigée dans le commentaire : en dev, ce
  qui précède la balise referrer, ce sont les icônes d'`app.html` et des scripts en ligne
  (`resolve` ne précharge que le CSS), pas des `modulepreload`. Le correctif (en-tête) vaut quelle
  que soit la cause.
- #3677 mergée ; `db:migrate` : une seule migration en attente (la nôtre), appliquée.
- David (« oui ajoute les ») : `strict-origin` aussi sur `/cours/[token]` (+ `fiche`, `document`),
  `/cahier/[token]` (+ `fiche`), `/consent/[token]`. Pas `/l/[code]` (lien court de QR vers une
  page publique, code non secret). Vérifié en dev (`curl -D -`), 404 compris.
