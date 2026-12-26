# Lots de revérification des docs (chantier `page-documentation`)

Décidé avec David le 2026-12-08 : une doc ne paraît sur la page Documentation de l'admin qu'une fois
**revérifiée** contre le code, avec `verifie: AAAA-MM-JJ` dans son en-tête (convention :
[docs/README.md § Doc revérifiée](../../README.md#doc-revérifiée--verifie)). Ordre : les systèmes les plus touchés d'abord.
Les lots ne touchent que la doc : commits directs sur `main`, en parallèle de la PR 1 (lecture).
⚠️ Les agents travaillent dans le worktree détaché `ubumaths-wt-page-documentation-lots`, JAMAIS dans
le dépôt principal (fichiers non commités = `pull` des autres sessions bloqué, 2026-12-08) ; la session
copie leurs docs dans `main` (fusion à trois si `main` a bougé) et commite aussitôt.

## Méthode (consigne de chaque lot)

1. Lire la doc entière, puis le code de son `couvre:` et les fichiers qu'elle cite, **sur `main` à jour**.
2. Chaque affirmation se vérifie dans le code ou un test : chemin, symbole, route, table, commande,
   comportement, nombre. `git grep -w`, `git ls-files` ; jamais un ancien journal.
3. **Faux → corrigé. Mort (code disparu) → retiré.** Récit daté devenu inutile (« le 2026-10-12 on a… »)
   → raccourci à ce qui sert encore (le pourquoi d'un invariant reste). Pas de réécriture de style, rien
   d'inventé, pas de nouvelle section sans besoin.
4. Ce qui ne se vérifie pas (comportement en prod, chiffre mesuré ailleurs) → le dire dans le rapport ;
   le laisser, ou le marquer « non vérifié le AAAA-MM-JJ ».
5. **`verifie:` seulement si CHAQUE section a été confrontée au code**, phrase par phrase pour les
   comportements (pas seulement les chemins et les symboles). Doc trop grosse pour ça en un lot →
   pas de `verifie:`, corrections faites quand même, et la liste des sections non confrontées dans le
   rapport (on la découpe en lots plus petits).
   En-tête YAML : `verifie: AAAA-MM-JJ` (date du jour) sous `couvre:` ; la ligne d'en-tête « Vérifié
   contre le code le … » devient « Revérifiée en entier le AAAA-MM-JJ (`verifie:`) » ; les dates de
   section restent.
6. `pnpm docs:check-links` et `pnpm docs:check-refs --strict` : 0.
7. Données fictives seulement. Ne toucher qu'aux docs de son lot.

## Lots

Modèle : celui de l'agent qui revérifie (opus pour mathAST, géométrie, pédagogie, auth, RLS, données
d'élèves ; sonnet sinon).

### Vague 1 (lancée le 2026-12-08)

- **L01** (opus) — `systeme/questions.md`
- **L02** (sonnet) — `systeme/exercices.md`, `evaluations.md`, `srs.md`, `descente.md`, `conduite.md`,
  `contexte-de-calcul.md`
- **L03** (opus) — `systeme/comptes-classes-ecoles.md`, `auth.md`

### Vague 2

- **L04** (opus) — `systeme/base-de-donnees.md`, `base-de-donnees-tables.md`
- **L05** (opus) — `systeme/messagerie-et-moderation.md`, `realtime.md`, `carnet-de-liaison.md`,
  `organisation-et-documents.md`, `tuteur-ia.md`
- **L06** (sonnet) — `systeme/cours-et-chapitres.md`, `fiches-et-pdf.md`, `export-competences.md`
- **L07** (sonnet) — `systeme/tableaux-de-bord-et-navigation.md`, `coquille-et-caches.md`,
  `architecture-generale.md`, `page-erreur.md`, `serveur.md`, `seo.md`, `qr-codes.md`,
  `carte-des-fonctionnalites.md`
- **L08** (sonnet) — `systeme/outils-prof.md`, `analytique-prof.md`, `statistiques.md`,
  `dictionnaire.md`, `grandeurs.md`
- **L09** (sonnet) — `systeme/jeux-et-economie.md`, `mathoux.md`, `buddy-palotins.md`,
  `univers-chiphre.md`
- **L10** (sonnet) — `systeme/surveillance-des-erreurs.md`, `editeur-riche.md`,
  `utilitaires-et-demos.md`, `pnpm-math.md`
- **L11** (sonnet) — `systeme/calculatrice.md`, `guides-calculatrices.md`, `grapheur.md`, `blockly.md`,
  `atelier-syntaxe.md`

### Vague 2 bis — deuxième passe par sections (découpée le 2026-12-08)

Pour les docs corrigées sans `verifie:` (L01, L04, L06, L07) : chaque lot confronte au code,
phrase par phrase, **seulement les sections nommées** (bornes = titres ou paragraphes en gras, pas des
numéros de ligne). Le lot n'ajoute **pas** `verifie:` ; il signe chaque section confrontée
« _Vérifié le AAAA-MM-JJ._ » en fin de section. La session ajoute `verifie:` quand le dernier lot
de la doc est fait. Une phrase non confrontable → la marquer « non vérifié le … », pas de `verifie:`
retenu pour autant si tout le reste l'est.

`systeme/questions.md` (opus) :

- **L22** — « À quoi ça sert », « Carte du code »
- **L23** — cycle de vie § 1 Le modèle, § 2 Fusion, § 3 Génération
- **L24** — § 4 Affichage et saisie
- **L25** — § 5 Validation, du début jusqu'avant « **Arcs de cercle** »
- **L26** — § 5, de « **Arcs de cercle** » jusqu'avant « **Rayon donné en cm** »
- **L27** — § 5, de « **Rayon donné en cm** » jusqu'avant « 1. **Bouton « impossible »** »
- **L28** — § 5, de « 1. **Bouton « impossible »** » à la fin du § 5
- **L29** — § 6 Résultat attendu, § 7 Correction, § 8 Publication
- **L30** — « Invariants pédagogiques non évidents » jusqu'à la fin

`systeme/cours-et-chapitres.md` (sonnet) :

- **L31** — « À quoi ça sert », « Carte du code »
- **L32** — « Le modèle » : Chapitre, sections, contenus ; Publier une fiche ; Modèles de chapitre
- **L33** — « Séance et travaux à faire » jusqu'à la fin

`systeme/fiches-et-pdf.md` (sonnet) :

- **L34** — « À quoi ça sert », « Carte du code », « Le modèle d'une fiche »
- **L35** — « La copie d'un élève » (copies par élève comprises)
- **L36** — « La production PDF », du début jusqu'avant « **Un document, un rendu d'exercice** »
- **L37** — « La production PDF » depuis « **Un document, un rendu d'exercice** », puis jusqu'à la fin

`systeme/base-de-donnees.md` (opus, contre les migrations) :

- **L38** — § 1 Le modèle d'accès ; § 2 : Établissement et personnes, Programme et suivi par compétences
- **L39** — § 2 : Questions et exercices, Chapitres et cahier de texte
- **L40** — § 2 : Fiches
- **L41** — § 2 : d'« Évaluations » à « Jeux, défis et récompenses » compris
- **L42** — § 2 : de « Google Classroom » à la fin du § 2 ; § 3, § 4, § 5

Une doc chacune (sonnet) : **L43** `systeme/coquille-et-caches.md` · **L44** `systeme/serveur.md` ·
**L45** `systeme/carte-des-fonctionnalites.md`.

`systeme/atelier.md` (sonnet ; L12 a signé « À quoi ça sert », « Comment étendre », « Tests »,
« Décisions ») :

- **L46** — « Carte du code » (trois sous-sections)
- **L47** — « Le modèle » : « Objets », première moitié (jusqu'au milieu, borne à un titre en gras)
- **L48** — « Objets », seconde moitié
- **L49** — « La grille (vue Données) », « Ce qui se recalcule, et ce qui est gardé »
- **L50** — « Commandes »
- **L51** — de « La console déroulante » à « Le panneau Propriétés »
- **L52** — « Vues », « Réglages et écriture mathématique »
- **L53** — de « Session, persistance, URL » à la fin du « Modèle »
- **L54** — « Liens avec `mathAST` et `statistics` », première moitié
- **L55** — « Liens avec `mathAST` et `statistics` », seconde moitié
- **L56** — « Invariants », « État »

`systeme/ubumark.md` (opus ; L13 a signé tout sauf les blocs spéciaux de « **Courbe** » à
« **Monnaie à construire** ») — bornes = paragraphes en gras de « Blocs spéciaux » :

- **L57** — de « **Courbe** » jusqu'avant « **Figure** »
- **L58** — de « **Figure** » jusqu'avant « **Statistiques** »
- **L59** — de « **Statistiques** » jusqu'avant « **QR code** » (lire `main` à jour : scènes de statistiques récentes)
- **L60** — de « **QR code** » jusqu'avant « **Robot sur un quadrillage** »
- **L61** — de « **Robot sur un quadrillage** » jusqu'avant « **Formule de tableur** »
- **L62** — de « **Formule de tableur** » jusqu'avant « **Programme Python exécuté** »
- **L63** — de « **Programme Python exécuté** » jusqu'avant « **Assemblage de cubes** »
- **L64** — de « **Assemblage de cubes** » jusqu'avant « **Repère du solide et points par coordonnées** »
- **L65** — de « **Repère du solide et points par coordonnées** » jusqu'avant « **Patron d'un solide** »
- **L66** — de « **Patron d'un solide** » jusqu'à « ### Cases à compléter » (exclu) ; puis `verifie:` si tout est signé

### Vague 3 (dossiers, découpés par fichier le 2026-12-08)

- **L12** (sonnet) — `systeme/atelier.md` (suite : L46–L56) · **L13** (opus) — `systeme/ubumark.md` (suite : L57–L66)
- **L14** (opus) — `mathast/reciproque.md`, `structure-expression.md`, `panel-simplifications.md`, `pattern-matching.md`
- **L69** (opus) — `mathast/tidy-spec.md` · **L70** (opus) — `mathast/convention-equivalence.md`
- **L71** (opus) — `mathast/README.md`, découpée : L71 « À quoi ça sert », « Carte du code », « Le pipeline » ;
  L72 « factor/ », 1re moitié ; L73 « factor/ », 2de moitié ; L80 « Les nœuds », « Invariants structurels » ;
  L81 « Le moteur de réécriture et les étapes » ; L82 « Comment étendre », « Tests » ; L83 de « Points
  ouverts connus » à la fin (puis `verifie:` si tout est signé)
- **L15** (opus) — `geometrie/README.md` · **L67** (opus) — `geometrie/dsl-builtins.md` · **L68** (opus) — `geometrie/constructions.md`
- **L16** (sonnet) — `python/store.md`, `worker.md` · **L74** (sonnet) — `python/executor-pattern.md`, `components.md`
- **L75** (sonnet) — `python/architecture.md` · **L76** (sonnet) — `python/README.md`
- **L17** (opus) — `conformite/violation-de-donnees.md`, `aipd-dpia.md`, `README.md`, `registre-traitements.md`
- **L77** (opus) — `conformite/registre-sous-traitants.md`, `consentement-parental.md`
- **L78** (opus) — `conformite/audit-trail.md` · **L79** (opus) — `conformite/rgpd.md`
  (conformité : contre le code ET les pratiques réelles)

### Vague 3 ter (docs de L08–L11 sans `verifie:`, une par agent, 2026-12-08)

- **L89** — `analytique-prof.md` + `dictionnaire.md` · **L90** (opus) — `atelier-syntaxe.md` + `grandeurs.md`
- **L91** (opus) — `statistiques.md` · **L92** (opus) — `grapheur.md` · **L93** — `calculatrice.md`
- **L94** — `surveillance-des-erreurs.md` · **L95** — `blockly.md` · **L96** — `buddy-palotins.md`
- **L97** — `jeux-et-economie.md` · **L98** — `mathoux.md` · **L99** — `utilitaires-et-demos.md`
- ~~**L100–L102**~~ — `base-de-donnees-tables.md` est **générée** (`scripts/generate-db-doc.ts`, depuis `database.ts` ; la CI vérifie qu'elle suit les migrations, `pnpm db:types:verifier`) : pas de revérification à la main. Question pour la PR 2 : la montrer en prod comme vérifiée d'office ?

### Vague 4

- **Pratiques** (sonnet ; 33 docs, ~7 800 lignes ; découpées le 2026-12-08) : une règle de travail
  n'est jamais changée, seuls les faits (commandes, chemins, scripts, chiffres) se confrontent.
  - **L18** — claude-md-pourquoi, shtam-articles, prevenir-david, failles-de-dependances, voir-une-page,
    qualite, alertes-machine, core-web-vitals, signaler-depuis-la-page, safari-webkit-tdz,
    corrections-redaction
  - **L19** — evaluations, commandes, observabilite-erreurs-prod, mesures-mac-mini, warning-svelte,
    git-workflow
  - **L20** — registre-des-ecarts, base-de-donnees, rls-echecs-silencieux, notation-unites
  - **L104** — skills-claude, worktrees, tester-sur-un-autre-appareil, tache-de-nuit
  - **L105** — css-color-tokens, procedure-restauration, composants-ui
  - **L106** — svelte-typescript, tests · **L107** — environnement-de-dev · **L108** — couvrir-un-niveau
  - **L109** — fiches-exercices
- **L21** — `systeme/programmes/*` (~13 000 lignes, contenu officiel, pas de `couvre:`) : méthode à
  préciser avec David (contre les transcriptions du BO ? utiles en prod ?).

## Suivi

| Lot     | État                                                                                                                                                                                                                                                                       | Commit     |
| ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| L01     | fait ; ⚠️ chemins, symboles et ~30 nombres vérifiés, mais ~2 500 lignes de comportements relues sans confrontation phrase par phrase → `verifie:` retiré le 2026-12-08 ; 2e passe : L22–L30                                                                                | d533692825 |
| L02     | fait (6 docs)                                                                                                                                                                                                                                                              | 5053aa120b |
| L03     | fait ; aucune faille ; à noter : le prof peut écrire `status` et `school_id` de tout profil sauf le sien, admin compris (policy « Teachers and admins can update user status »)                                                                                            | c803e52be5 |
| L04     | `base-de-donnees.md` corrigée (~30 erreurs d'accès), sans `verifie:` (9 points non confrontés) ; `base-de-donnees-tables.md` générée (`pnpm db:doc`) et à jour → affichage sans date à prévoir                                                                             | 62f961cdaf |
| L05     | 5 docs avec `verifie:` ; ⚠️ faille : `get_message_context_for_moderation` (prof/admin, tout message, sans plafond) ; bugs : `rag_hybrid_search` lit `content_tsv` absent, temps réel des succès mort, canal `chat-<id>` jamais quitté, présence sans suivi à la 1re visite | d33613553e |
| L06     | `export-competences` avec `verifie:` ; `cours-et-chapitres`, `fiches-et-pdf` corrigées sans `verifie:` (à découper)                                                                                                                                                        | 31f952bb34 |
| L07     | 5/8 avec `verifie:` ; `coquille-et-caches`, `serveur`, `carte-des-fonctionnalites` corrigées sans                                                                                                                                                                          | 3d19fb1da4 |
| L08     | `outils-prof` avec `verifie:` ; `analytique-prof`, `statistiques`, `dictionnaire`, `grandeurs` corrigées sans                                                                                                                                                              | 82c0aae7c4 |
| L09     | `univers-chiphre` avec `verifie:` ; `jeux-et-economie`, `buddy-palotins` (spec jamais construite résumée, 1 140 → 770 lignes) corrigées sans ; `mathoux` intacte, sans ; M63                                                                                               | 20ce2c3e9c |
| L10     | `pnpm-math`, `editeur-riche` avec `verifie:` ; `surveillance-des-erreurs`, `utilitaires-et-demos` corrigées sans ; M62                                                                                                                                                     | 504642520c |
| L11     | `guides-calculatrices` avec `verifie:` ; `atelier-syntaxe`, `blockly`, `calculatrice` (à découper), `grapheur` corrigées sans ; V253, C45                                                                                                                                  | a0f3828c72 |
| L22     | `questions` : « À quoi ça sert », « Carte du code » signées (17 corrections) ; V254                                                                                                                                                                                        | ccc9b8d78b |
| L23     | `questions` : cycle de vie § 1–3 signés (15 corrections) ; L159                                                                                                                                                                                                            | ccc9b8d78b |
| L31     | `cours-et-chapitres` : « À quoi ça sert », « Carte du code » signées                                                                                                                                                                                                       | fb47ed6323 |
| L34     | `fiches-et-pdf` : trois premières sections signées (14 corrections) ; C46, L157, L158                                                                                                                                                                                      | 5339ce8e08 |
| L38     | `base-de-donnees` : § 1 et deux domaines signés (9 corrections)                                                                                                                                                                                                            | 243852bf7f |
| L43     | `coquille-et-caches` avec `verifie:` ; L156                                                                                                                                                                                                                                | fdee37d745 |
| L24     | `questions` § 4 signé (10 corrections) ; M65                                                                                                                                                                                                                               | a42cd2b273 |
| L32     | `cours-et-chapitres` : Le modèle (3 sous-sections) signé                                                                                                                                                                                                                   | 235c63aa6f |
| L33     | `cours-et-chapitres` fin signée → doc avec `verifie:` ; L161, M66, L162                                                                                                                                                                                                    | 0c850d1aec |
| L35     | `fiches-et-pdf` : La copie d'un élève signée ; V255, L160                                                                                                                                                                                                                  | fca8ee56c0 |
| L39     | `base-de-donnees` : Questions et exercices, Chapitres signés ; M67, L163                                                                                                                                                                                                   | 53dbf68405 |
| L44     | `serveur` avec `verifie:` ; C47, D47                                                                                                                                                                                                                                       | 5b6f0d529b |
| L45     | `carte-des-fonctionnalites` avec `verifie:` ; M64                                                                                                                                                                                                                          | 5b6f0d529b |
| L12     | `atelier` : 4 sections signées, ~50 lignes corrigées (renvois à `calcul.ts`) ; reste L46–L56                                                                                                                                                                               | 819ed23979 |
| L13     | `ubumark` : 20 sections signées, ~30 corrections ; reste L57–L66                                                                                                                                                                                                           | c7a36e7649 |
| L25     | `questions` § 5 début (figures) signé ; C49                                                                                                                                                                                                                                | 150f2f71d7 |
| L36     | `fiches-et-pdf` : production PDF, début signé ; C48                                                                                                                                                                                                                        | 23734d8e4f |
| L40     | `base-de-donnees` : Fiches signée ; V256, M68                                                                                                                                                                                                                              | c3cfc6e742 |
| L26     | `questions` § 5 : arcs → cercle de centre donné signés (6 corrections)                                                                                                                                                                                                     | 9d654f7989 |
| L37     | `fiches-et-pdf` fin signée → doc avec `verifie:`                                                                                                                                                                                                                           | fbb5ff4345 |
| L46     | `atelier` : Carte du code signée ; C50                                                                                                                                                                                                                                     | 0d3def4185 |
| L14     | `mathast/reciproque` avec `verifie:` ; les trois autres à recopier (écrasées par erreur, refaites par l'agent)                                                                                                                                                             | 4918d26c32 |
| L15     | `geometrie/README` avec `verifie:` ; V259, M70                                                                                                                                                                                                                             | 498b7946ed |
| L27     | `questions` § 5 : règle graduée signée (14 corrections)                                                                                                                                                                                                                    | 53501efca2 |
| L41     | `base-de-donnees` : Évaluations → Jeux signés                                                                                                                                                                                                                              | f5c4f072f6 |
| L42     | `base-de-donnees` fin signée → doc avec `verifie:` ; C52                                                                                                                                                                                                                   | cf28d5cda0 |
| L47     | `atelier` : Objets, 1re moitié signée (borne « **Noms indicés** ») ; V257, V258, M69                                                                                                                                                                                       | c8974f4711 |
| L57     | `ubumark` : Courbe → cercle trigonométrique signés ; C51                                                                                                                                                                                                                   | b3c8c8e0a7 |
| L58     | `ubumark` : blocs Figure signés                                                                                                                                                                                                                                            | 05fffbf226 |
| L14 bis | `mathast/structure-expression`, `panel-simplifications`, `pattern-matching` refaites et avec `verifie:`                                                                                                                                                                    | accfca4f87 |
| L28     | `questions` § 5 fin signée (le § 5 est entier)                                                                                                                                                                                                                             | 726353a8c6 |
| L48     | `atelier` : Objets, 2de moitié signée                                                                                                                                                                                                                                      | d328b63cc4 |
| L49     | `atelier` : grille et recalcul signés ; L166                                                                                                                                                                                                                               | a44e2698f8 |
| L59     | `ubumark` : Statistiques signées                                                                                                                                                                                                                                           | 9067f3900b |
| L60     | `ubumark` : QR code → programme de calcul signés                                                                                                                                                                                                                           | c8600bac93 |
| L67     | `geometrie/dsl-builtins` avec `verifie:` ; V260, L164, C53                                                                                                                                                                                                                 | 8ea86751a7 |
| L68     | `geometrie/constructions` avec `verifie:` ; L165                                                                                                                                                                                                                           | ee9bf096e7 |

**Suite du 2026-12-08 (soir), L16 à L113** : chaque lot est commité sur `main` sous son numéro
(`git log --oneline --grep "lot L<n>"`). Bilan : toutes les docs de `systeme/` et `pratiques/` ont
`verifie: 2026-12-08`, sauf `systeme/programmes/*` (L21, méthode à voir avec David) et
`systeme/base-de-donnees-tables.md` (générée). Écarts relevés par ces lots : V253–V276, L156–L182,
M62–M80, C45–C68, D47–D51.
