# Chantier `page-documentation` — audit complet de la page « Documentation » de l'admin

## Reprendre ici

_Mis à jour le 2026-12-08 au soir, lots de revérification finis (L01–L113)._

- **État** : PR 1 (#3770) mergée, pas en prod. Lots finis : toutes les docs de `systeme/` et
  `pratiques/` ont `verifie: 2026-12-08`, sauf `systeme/programmes/*` (L21) et
  `base-de-donnees-tables.md` (générée par `scripts/generate-db-doc.ts`). Bilan dans
  [le fichier des lots](page-documentation-lots.md#suivi).
  · **Prochaine action** : PR 2 (tri en prod), dans un worktree NEUF et une session neuve : seuls
  `systeme/`, `pratiques/`, `adr/` et la carte embarqués ; une doc sans `verifie:` n'est pas listée ;
  date sous le titre ; titres lus au build ; revoir les exceptions des gardes « bouton signaler » et
  « comptes fictifs » (#3766). Spec : § « Découpage » et « Décisions du 2026-12-08 (suite) ».
  · **En attente de David** : programmes (L21) : méthode, ou hors prod ? `base-de-donnees-tables`
  affichée d'office ? `couvre:` pour les pratiques qui n'ont que `verifie:` ? Spec des Palotins (L09) ?
  `db:neuf` ? D47 ? D49 (services qui reçoivent l'IP des élèves, absents du registre) ? V264 (page
  publique de confidentialité : cookies dits httpOnly, âge 11-18 ans) ? V265 (carnet assigné en lecture
  seule) ? L174 (tout prof lit tout `audit_logs`) ? Retrait des worktrees `…-lots` à `…-lots4` (liste `ask`).
  · **Pièges** : `stash@{0}` « lint-staged automatic backup » laissé tel quel (pas à moi) ; écarts
  relevés : V252–V276, L153–L182, M61–M80, C45–C68, D47–D51, T39–T40.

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

## Correctif d'urgence (#3766, 2026-12-08, hors audit)

- Cause : `join(process.cwd(), 'docs')` faisait embarquer tout `docs/` (~160 Mo, dont ~135 Mo d'images, JSON,
  scripts) dans la fonction Vercel ; v0.133.0 refusée à 250,13 Mo. Les `.md` passent par `import.meta.glob`
  (chargés à la demande) : 253 → 99 Mo en local, 128,9 → 32,6 Mo affichés par Vercel. v0.133.1 en ligne.
- Les gardes de CI « Bouton signaler absent du build » et « Comptes fictifs absents du build » ignorent
  désormais les `.md` embarqués (1re ligne `// docs/….md?raw`) : 6 pages de doc parlent de ces outils
  (décision de David, option 1). Si l'audit retire des pages de la prod, revoir ces exceptions.

## Audit du 2026-12-08 (lecture seule)

Mesures faites dans le dépôt principal (code lu, script qui simule la réécriture des liens puis leur
résolution par le navigateur, rendu `marked` en Node).

### Défauts qui cassent la lecture

1. **Liens internes : 1 365 sur 1 538 cassés (89 %)** dans `systeme/`, `pratiques/`, `adr/` et `README.md`,
   dont **1 275 vers une doc qui existe**. Cause : `renderer.link` (`markdown-parser.ts`) colle le lien
   relatif tel quel derrière `/dashboard/admin/docs/`, sans tenir compte du dossier de la doc lue
   (`atelier.md` lu depuis `systeme/` → `/dashboard/admin/docs/atelier` ; `../pratiques/x.md` →
   `/dashboard/admin/pratiques/x`). Les liens avec ancre (`x.md#y`) et vers un dossier (`systeme/`) ne
   sont pas réécrits. 57 liens visent hors de `docs/` (`../src/…`, `CLAUDE.md`, `CONTEXT.md`).
2. **En-tête YAML (`couvre:`) rendu comme un gros titre** : `marked` en fait un `<hr>` puis un `<h2>`
   illisible (46 docs sur 47 de `systeme/`, 21/33 de `pratiques/`, 20/124 de `wip/`).
3. **`breaks: true`** : chaque retour à la ligne du fichier devient un `<br>` ; les docs sont coupées à
   ~110 colonnes par prettier → paragraphes hachés (3 107 `<br>` pour `systeme/atelier.md`).
4. **CSP** : la feuille highlight.js de cdnjs est refusée (`style-src` sans cdnjs, `hooks.server.ts:316`)
   → erreur de console sur chaque page ; le code n'est coloré que par un CSS maison partiel.

### Organisation

5. **Rubriques = dossiers bruts de `docs/`** : outre les 5 connues, `Chiphres` (lore, 16), `Ecarts`
   (registre, 208 Ko), `Ref` (2), `Session-transcripts` (3) apparaissent sous leur nom de dossier.
6. **Archives : 1 119 `.md` sur 1 467, 16,8 Mo sur ~26 Mo embarqués** ; `README.md` les dit
   « historique : ne décrit pas le code actuel ». `wip/` : 142 journaux de chantier.
7. **Navigation** : toutes les docs d'une rubrique ouverte en une liste ; au téléphone, elle passe AVANT
   le texte (grille à une colonne) → ~12 000 px à faire défiler. Titres tronqués (`truncate`).
8. **Recherche** sur le titre et le chemin seulement, pas dans le texte ; la page d'une doc a sa propre
   recherche, sans borne de longueur ni bouton « Effacer ».

### Code

9. **Deux pages copiées** (`+page.svelte` de l'index et de `[...path]`) : barre latérale, recherche et
   ~90 lignes de styles en double.
10. **Métadonnées mortes** : `**Status**` / `Last Updated` lus partout, présents dans 1 doc ;
    `extractCategory` cherche des dossiers qui n'existent plus (`features`, `architecture`, `guides`…).
11. **Retour** : bouton « Retour à l'index » (`Button`) en bas et fil d'Ariane non cliquable, pas de
    `BackLink` (règle 7 de `CLAUDE.md`).
12. **Poids** : chaque visite (index ET chaque doc) charge les 1 467 `.md` pour lire leurs titres.
13. Textes : « Documentation complète d'Chiphre », « Status : », titre `Untitled`.

Tests : `src/lib/server/__tests__/docs-scanner.test.ts` (ordre, noms, recherche, chemins) ; rien sur le
rendu (`markdown-parser.ts`) ni sur les liens.

## Questions de phase 0 (posées le 2026-12-08)

- **Q1 — Que garder en prod ?** Proposition : `systeme/`, `pratiques/`, `adr/`, la carte ; `wip/` ?
  Archives, lore, transcriptions et registre des écarts restent dans le dépôt seulement.
- **Q2 — L'en-tête `couvre:`** : le cacher, ou l'afficher en petit (« Code décrit : … ») ?
- **Q3 — Recherche dans le texte des docs** : utile, ou titre et chemin suffisent ?
- **Q4 — Au téléphone** : navigation repliée derrière un bouton « Sommaire », texte d'abord ?

## Q1 approfondie (2026-12-08) — à qui sert quelle doc

Constat : tout `docs/` est de la doc **de développement** (écrite pour David et Claude). Aucune ne sert à un
prof, un élève, un parent ou un visiteur ; ceux-là ont déjà leurs pages dans l'appli (`/eleves`,
`/parents`, `/professeurs`, `/a-propos`, `/legal/*`, `/aide-ecriture`, `/calculatrices`, `/glossaire`).

Fraîcheur mesurée : `systeme/` = 83 docs, dont 40 « vérifiées contre le code » en octobre, 4 en
novembre, **39 sans date** ; 36 docs de `systeme/` + `pratiques/` sans `couvre:` (programmes,
conformité, pratiques). La garde `docs:check-a-jour` oblige à TOUCHER la doc quand le code change,
pas à la revérifier : « modifiée » ≠ « juste ».

Proposition faite à David : page admin = doc technique seulement ; aide des utilisateurs = autre chantier,
dans l'appli ; une doc ne paraît en prod qu'une fois revérifiée (date affichée) ; tri par lots.
Questions : QA (séparer), QB (`pratiques/` en prod ?), QC (tri : méthode et ordre), QD (`wip/` en prod ?).

## Réponses de David (2026-12-08)

- **QA** : oui. Page admin = doc technique seulement ; aide des utilisateurs = chantier à part, dans l'appli.
- **QB** : oui, `pratiques/` reste en prod (David la lit au téléphone).
- **QC** : « je te suis » à la recommandation : une doc ne paraît en prod qu'une fois revérifiée contre
  le code, date affichée ; ordre du tri : systèmes les plus touchés d'abord (exercices, questions,
  évaluations, comptes et classes), les plus calmes ensuite.
- **QD** : « je te suis » : `wip/` hors de la prod. Archives, lore (`Chiphres/`), `ecarts/`, `ref/`,
  `session-transcripts/` hors de la prod (proposition de Q1, non contestée).

## Découpage proposé (2026-12-08, à valider)

1. **PR 1 — lecture** : liens réécrits depuis le dossier de la doc, en-tête YAML retiré du rendu,
   `breaks` coupé, coloration sans cdnjs, `BackLink`, textes en français, métadonnées mortes retirées,
   une seule mise en page partagée par les deux pages ; tests du rendu et des liens.
2. **Lots de revérification** (doc seule, commits sur `main`) : `systeme/` puis `pratiques/`, 5 à 8 docs
   par lot, agents en parallèle ; chaque doc revérifiée reçoit `verifie: AAAA-MM-JJ` dans son en-tête.
3. **PR 2 — tri en prod** : seuls `systeme/`, `pratiques/`, `adr/` et la carte embarqués ; une doc sans
   `verifie:` n'est pas listée ; date sous le titre ; titres lus au build, pas à chaque visite ; revoir
   les exceptions des gardes « bouton signaler » et « comptes fictifs » (#3766).
4. **PR 3 — navigation** : selon Q3 (recherche dans le texte) et Q4 (téléphone).

QE : le champ `verifie:` dans l'en-tête YAML remplace la phrase « Vérifié contre le code le … » ; les
dates d'octobre ne comptent pas (le code a bougé depuis) ; les ADR paraissent toutes, sans `verifie:`
(une décision ne se revérifie pas, elle a un statut).

## Décisions du 2026-12-08 (suite) — « je valide » sur les recommandations

- **QE** : `verifie: AAAA-MM-JJ` dans l'en-tête YAML = dernière revérification COMPLÈTE ; les dates
  d'octobre ne comptent pas ; ADR toutes affichées, sans `verifie:`. Une PR ordinaire n'y touche pas
  (dates de section, règle du 2026-12-01). Convention écrite dans `docs/README.md` et la skill `doc-a-jour`.
  Plus tard, petite PR : la garde signale le code modifié après la date `verifie:`.
- **Q2** : « Code décrit (N chemins) » replié sous le titre.
- **Q3** : recherche dans le texte, côté serveur, résultat = titre + phrase trouvée (PR 3).
- **Q4** : au téléphone, texte d'abord, bouton « Sommaire » qui ouvre la liste par-dessus.
- **Découpage** : validé, avec les lots EN PARALLÈLE de la PR 1 ; PR 2 en prod après les lots de `systeme/`.

## PR 2 — tri en prod (2026-12-08, branche `feat/page-documentation-tri`)

- Docs publiées = la carte, `systeme/`, `pratiques/` (avec `verifie:`) et `adr/` (toutes) :
  `src/lib/server/doc-index.ts` (règle, sans dépendance) ; plugin Vite `scripts/docs-index/plugin.ts`
  → `virtual:docs-index` (index chemin/titre/date + un `import()` `?raw` par doc publiée). Plus de
  `import.meta.glob` : seules les docs publiées partent dans la fonction serveur ; titres lus au build.
- Une doc non publiée répond 404 ; un lien vers elle (ou vers un dossier sans doc publiée) mène sur GitHub.
- Date sous le titre : « Revérifiée contre le code le 8 décembre 2026 » (`DocArticle.svelte`).
- Rubriques : `wip` et `archive` retirées de `CATEGORY_CONFIG`.
- Corrigé en passant : le sélecteur de variante U+FE0F d'un pictogramme (🏗️) restait devant les titres.
- Gardes « bouton signaler » / « comptes fictifs » (#3766) revues : toujours utiles (6 docs de
  `pratiques/` et `systeme/` publiées parlent de ces outils) ; seul leur commentaire change.
- Vérifié : build vert (155 docs embarquées, ni `wip/`, ni archives, ni `programmes/`), gardes
  « signaler » / « comptes fictifs » vertes sur le build ; `pnpm voir` : doc datée sous son titre,
  doc de `wip/` en 404, accueil sans erreur. Revue `code-reviewer` : tests qui dépendaient de docs
  précises réécrits, date invalide (`2026-13-45`) non affichée.
