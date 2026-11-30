# Chantier `travail-libre` — page de travail libre pour l'élève (Automaths)

## Reprendre ici

_Mis à jour le 2026-11-30, après #3489._

- **État** : PR 1 (#3471), PR 2 (#3484), PR 3 (#3489, « Vu en classe ») mergées ; migration `20261130202122` jouée en prod (`db:migrate`, 2026-11-30). Code pas en prod tant que David ne déploie pas.
- **Prochaine action** : PR 4, listes préparées : questions 1, 2, 4 tranchées (Décisions § 5) ; question 3 (a ou b) à faire trancher, puis comportements à valider, avant tout code ; nouveau worktree `../ubumaths-wt-travail-libre-listes`.
- **En attente de David** : question 3 de la PR 4 (listes de modèles précis ou par sous-notions).
- **Pièges en cours** : `journal_entry_points` vide en prod : « Vu en classe » invisible tant que les séances ne sont pas cochées. `pnpm voir` : `--chrome` (WebKit cassé sur macOS 27.2.1). Couleurs CSS en entier (garde `block-css-vars`). CI : « address already in use » sur 54322 = panne du runner, relancer le job.
- **Worktree / branche** : aucun (celui de la PR 3 retiré par `pr:merger`).

## Demande de David (2026-11-30)

`/automaths` sert le prof (tester, composer une série), pas l'élève en travail libre. Proposer des
pages selon le profil (visiteur, élève connecté, prof). Travail libre : interface simple et moderne
(roues / couronnes, nuages de notions) pour choisir le thème, en suivant ou simplifiant l'arbre des
notions, adaptée au niveau. Séries d'environ 10 questions sur le thème : tirées au hasard dans le
thème, ou prises d'une liste préparée qui suit l'évolution des modèles publiés.

## Mesures (prod, 2026-11-30)

Modèles publiés par niveau : 4 à 13 branches, 12 à 42 notions, 3,8 à 12,8 modèles par notion
(CP 4/12/9,8 · 6e 8/25/11,2 · 3e 10/33/3,8 · 2de 13/42/9,2 · 1re spé 12/31/12,8 · T spé 9/35/10,6).
Chaîne existante : séance du cahier de texte → `journal_entry_points` (coché à la main `manual`,
ou `auto` par les activités et ressources citées) → `curriculum_points.node_id` → notion de l'arbre.
`profiles.grade` porte le niveau de l'élève.

## Décisions

1. **Élève connecté : son année d'abord, ce qui a été vu en classe en tête** (David, 2026-11-30).
   Ordre : « Vu en classe » (notions des séances passées du cahier de texte, les plus récentes en
   tête) → reste du programme de l'année → années d'avant, discrètes. Sans cahier rempli (élève
   hors classe, début d'année, cahier vide) ou visiteur : le programme de l'année entier.
   David cochera les points du programme dans le cahier de texte.
2. **Notions pas encore vues en classe : accessibles, en retrait** (bulles plus pâles), jamais
   cachées (David : « je te suis », 2026-11-30).
3. **Recos suivies** (David : « je suis tes recos », 2026-11-30) :
   - `/automaths` devient la page de travail libre ; le catalogue du prof passe à
     `/automaths/catalogue`.
   - Tirage au hasard seul en v1 ; listes préparées dans une PR à part.
   - Progression de l'élève colorée sur la roue : plus tard.
   - Forme par défaut : Saisie, avec Flash-cards et Contrôle blanc à côté.
4. **Phase 0 validée** (David : « excellente la maquette ! je suis tes recos », 2026-11-30) :
   - **Maquette A** : roue des branches → nuage de bulles des notions → feuille de lancement
     (sous-notions en pastilles, forme). https://claude.ai/artifact/5p4UevNLBJ9UHnt8JDFyNL
   - **Question d'accès : oui.** Un élève pourra lire les points du programme cochés sur les
     séances **publiées et passées** de ses classes **actives** (comme `journal_entry_homework`) ;
     rien d'une séance non publiée ou future, rien d'une autre classe.
   - **Notions hors programme : pas montrées en v1.**
   - Comportements validés :
     - élève : roue de son niveau (`profiles.grade`) ; branche avec une notion vue en classe =
       pastille orange ; bulle vue en classe vive, bordure orange d'autant plus épaisse que la
       séance est récente ; notions pas vues pâles mais touchables ;
     - visiteur : choisit son niveau une fois (`localStorage`), programme entier, sans « vu » ;
     - prof : `/automaths` = même page + lien vers le catalogue ; son menu → `/automaths/catalogue` ;
     - lancement : affiner par sous-notion, forme (Saisie par défaut) ; 10 questions des modèles
       publiés, faciles → difficiles, un modèle répété seulement s'il en manque ; tirage neuf à
       chaque lancement ;
     - notion de moins de 4 modèles : série plus courte (3 fois chaque modèle au plus) + message ;
     - élève sans classe / cahier vide / début d'année : même page sans « vu » ; élève sans
       niveau : le choisit comme un visiteur ; années d'avant : lien discret sous la roue ;
     - anciens liens `/automaths?niveau=…` → `/automaths/catalogue` avec les mêmes réglages ;
     - modèles non chargés : « Impossible de charger les questions » + « Réessayer » ; cahier
       illisible : page sans « vu », jamais bloquant.

5. **PR 4, listes préparées : questions 1, 2 et 4 tranchées** (David, 2026-11-30, « je te suis pour 1, 2 et 4 ») :
   - plusieurs listes par notion, chacune avec un titre ; « Au hasard » reste ; notion sans liste inchangée ;
   - écrites par le prof (et l'admin) seulement ; élèves et visiteurs les lancent ;
   - **question d'accès : oui.** Tout le monde, visiteur compris, lit les listes de travail libre (titre,
     notion, contenu, nombres) ; aucune donnée d'élève ; les autres séries restent invisibles.
   - **Question 3 NON tranchée** : (a) liste de modèles précis (« Ma série » du catalogue, `series`
     réutilisée, un modèle neuf n'entre pas seul) ou (b) liste par sous-notions + nombres (tirage au
     lancement, un modèle neuf entre seul ; éditeur = mode « Préparer une liste » sur la feuille de
     lancement). David a demandé pourquoi (b) exige un éditeur, sans choisir.

## Découpage

- **PR 1** : catalogue déplacé à `/automaths/catalogue` ; `/automaths` y renvoie (307, réglages
  gardés) en attendant la PR 2. Sans base de données.
- **PR 2** : page de travail libre à `/automaths` (roue, nuage, lancement, tirage) pour visiteur,
  élève et prof, sans « Vu en classe ». Redirection gardée seulement pour les anciens liens à
  réglages.
- **PR 3** : « Vu en classe » : migration (lecture élève de `journal_entry_points`), tests
  d'intégration, revue sécurité.
- **PR 4** : listes préparées (série rattachée à une notion).

## Historique

### 2026-11-30 — PR 1, réalisation

- `catalogue/+page.svelte` et ses tests déplacés (`git mv`) ; adresse réécrite sur
  `/automaths/catalogue` ; `/automaths/+page.ts` redirige (307, `url.search` gardé).
- Liens : panier (« Retour au catalogue »), « Composer une série » (prof), démo des questions,
  visite du Royaume (3 liens + vue prof), plan du site ; vérifications `e2e/` repointées.
- Tests : `page-redirection.test.ts` (2, rouge avant le code) ; chemin `/automaths/catalogue`
  ajouté à `catalogue-adresse-notion` (rouge avant). Doc : `questions.md`, carte des
  fonctionnalités, `CONTEXT.md`.
- Pre-push : `utilitaires-et-demos.md` ne décrit pas la cible du lien « Composer sa propre série » de la démo → `Doc-inchangée`.

### 2026-11-30 — PR 2, réalisation

- `src/lib/questions/free-practice.ts` : `drawFreePracticeItems` (10 questions, 3 au plus par modèle, facile → difficile), `freePracticeHref`, `isCatalogueLink`, `practiceBranches`, `previousGrades`.
- `src/lib/components/free-practice/` : `BranchWheel`, `NotionCloud`, `LaunchSheet`, `GradePicker`, `layout.ts` (parts de la roue, nuage de bulles, coupure des intitulés). Couleurs des branches : `--color-fig-*`.
- `/automaths/+page.ts` : redirection gardée pour les liens à réglages du catalogue seulement.
- `practiceReturn` (`return-links.ts`) : Saisie, Flash-cards et Contrôle blanc lancés du travail libre reviennent à `/automaths` ; `navItemsForRole` + `hrefByRole` (menu du prof → catalogue).
- Mesures prod (2026-11-30) pour le dessin : 13 branches au plus (2de), 8 notions au plus par branche, noms de notion jusqu'à 34 caractères → étiquettes le long du rayon au-delà de 8 branches.
- Tests rouges avant le code : redirection, `practiceReturn`, `navItemsForRole`. Écrits avec le code : tirage, placement, `LaunchSheet`, retour de la Saisie.
- Vu à l'écran (WebKit iPhone, serveur du worktree) : visiteur (choix du niveau, gardé au rechargement), roue de 6e et de 2de, nuage, feuille (série normale et courte), série lancée puis « Quitter » → `/automaths`, ancien lien → catalogue, élève (roue de son niveau, années d'avant), prof (lien catalogue), mode sombre. 0 erreur de console.
- Mergée le 2026-11-30 (#3484) ; CI rouge une fois (garde `block-css-vars` sur `var(--color-fig-${name})`), corrigée.

### 2026-11-30 — PR 3, réalisation

- Migration `20261130202122_vu_en_classe_lecture_eleve.sql` : policy « Students read points of visible entries » sur `journal_entry_points`, calquée sur celle de `journal_entry_homework` (publiée, passée, adhésion active). Tests `tests/integration/vu-en-classe-eleve.test.ts` : 3 rouges sans la migration (les lectures), 7 verts avec.
- Lecture : `getSeenInClassNodes` (`#lib/server/seen-in-class.ts`) depuis `+page.server.ts`, élève seulement, liste vide en cas d'erreur ; `+page.ts` la transmet.
- Rendu : `seenNotionDays` (sous-notion → notion, séance la plus récente), `seenStrokeWidth` (maquette : 7 px − jours/8, 2 px au moins), `localIsoDate` (jour du navigateur, pas UTC) ; roue : branche vive + pastille orange (écartée de l'axe quand l'étiquette suit le rayon) ; nuage : bulles vues au centre (`packBubbles`, paramètre `rank`) ; feuille : « vu en classe il y a N jours » / « pas encore vu en classe » ; légende.
- Vu à l'écran (Chromium iPhone, base locale, `eleve01`, 1re spé) : roue, nuage Fonctions, feuille d'une notion vue et d'une notion pas vue, mode sombre ; visiteur et prof inchangés. 0 erreur de console. WebKit ne démarre plus sur macOS 27.2.1 (cf. `voir-une-page.md`).
- Revues : plafond `max_rows` de PostgREST (1000) → lecture depuis `class_journal_entries` (une ligne par séance, triées de la plus récente, points imbriqués) ; audit sans bloquant, test « l'élève n'ajoute ni ne modifie » ajouté (8/8).
- Mergée le 2026-11-30 (#3489) ; CI rouge une fois (port 54322 occupé sur le runner, job relancé) ; migration jouée en prod le même jour.
