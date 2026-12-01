# Chantier « automatismes-lycee-proportions » — automatismes officiels du lycée, bloc « proportions et pourcentages »

> Deuxième bloc de la couverture des automatismes officiels de 2de, 1re et Tle, sur le modèle du bloc du calcul
> ([journal archivé](../automatismes-lycee-calcul/automatismes-lycee-calcul-progress.md)). Skill
> `automatismes` ; idées reprises d'ailleurs : rubrique « Proportions et pourcentages » des automatismes de 1re
> (codes `1A-R`, 19 exercices), réservée le 2026-11-30 dans [idees-ailleurs-repartition.md](../../../wip/idees-ailleurs-repartition.md).

## Reprendre ici

_Mis à jour le 2026-12-01, chantier clos._

- **État** : bloc « proportions et pourcentages » **publié** : 3 modèles neufs (N1, N2, N3) et 9 variations sur
  4 publiés en prod (#3482, #3487, #3492, #3508), rappel du % oublié (#3515) ; versé dans
  `docs/pratiques/couvrir-un-niveau.md` § 3 et `docs/systeme/mathast/convention-equivalence.md` ; journal archivé ·
  **Prochaine action** : aucune · **En attente de David** : rien (pas de fiche d'automatismes pour ce bloc) ·
  **Worktree / branche** : aucun.

## 1. Cadrage

Celui des automatismes du lycée, déjà tranché : [couvrir-un-niveau.md § 3, « Automatismes du
lycée »](../../../pratiques/couvrir-un-niveau.md) (2de, 1re et Tle d'un coup ; ligne du BO par ligne ; verdicts ✅
renvoi / ⚙ point neuf / hors programme / rien ; un seul niveau par modèle ; un seul gros lot ; fiche
d'automatismes hors chantier). Rien n'est recopié ici.

## 2. Relevé

Fait le 2026-11-30 : [automatismes-lycee-proportions-releve.md](automatismes-lycee-proportions-releve.md) (2 lignes
de 2de, reprises par toutes les listes ; 19 exercices de l'autre plateforme lus par 2 agents, verdicts décisifs
relus dans le code). Un seul point d'automatisme dans le bloc (2-490) ; 2-375 (2de, `5b3bef9f`) porte le bloc
mais n'est dans aucune liste.

Questions de structure posées à David (S1 renvoi 2-375, S2 aucun point ⚙, S3 taille du lot).

## 3. Structure tranchée (David, 2026-11-30)

- **S1 — renvoi** : 2-375 ajouté aux sept listes (2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP, T_TECHNO).
  Question d'accès : personne ne lit rien de neuf.
- **S2 — aucun point ⚙**. Conséquence de la règle du tag, dite à David dans la page de phase 0 : 2-375 est sous
  « Statistiques > effectifs et fréquences », donc seuls les modèles rangés là le portent ; les deux modèles
  neufs de calcul de pourcentages vont sur 4-056 (4e, déjà dans les sept listes).
- **S3 — lot plus large** : les idées de collège écartées sont reprises. Relevé fait : R02-6 (croissants) est
  déjà `3cfccd63` v0, R02-5 (tableau) n'apporte que le coefficient décimal → une variation de `44a3062b` (4e).

## 4. Phase 0 (2026-11-30)

Page à cocher : <https://claude.ai/artifact/QnEJGyAfcVMVUvnHWcRfQB> (base `verdicts`, une entrée par fiche) ;
copie : [automatismes-lycee-proportions-fiches.md](automatismes-lycee-proportions-fiches.md). N1 comparer des
proportions (2-375, niveau 2) · N2 reconnaître les calculs de p % de N et N3 comparer des p % de N (4-056,
niveau 4) · P1 `39b4823d` (3 var.) · P2 `5b3bef9f` (3) · P3 `11f91d46` (2) · P4 `44a3062b` (1) · R rien.
**Verdict (David, 2026-11-30, « je valide »)** : les 8 fiches telles qu'écrites.

## 5. PR de référentiel (2026-11-30)

- Migration `20261130192051_automatismes_lycee_proportions_renvoi` : 2-375 dans les sept listes (2, 1_SPE,
  1_GEN, 1_TECHNO, T_SPE, T_COMP, T_TECHNO) ; gardes (2-375 présent, sans référence avant) ; rollback écrit.
- Test `automatismes-lycee-proportions-renvoi.test.ts` (6 cas) ; vu rouge en retirant T_TECHNO de la migration.
  Migration inscrite dans `later-migrations.ts` ; fixtures des sept seeds de lycée complétées (une référence
  chacune), comptes de 1gen (152) et ttechno (127). Aucun point neuf : bornes inchangées.
- Revues : `security-auditor` sans bloquant ni moyen (policies de la table inchangées, lecture publique voulue :
  contenu du BO) ; mineur repris : le commentaire du rollback dit qu'il efface aussi une référence ajoutée à la
  main plus tard. `code-reviewer` sans défaut (LATER, fixtures, anciens tests grepés : aucun ne compte 2-375).

- #3482 mergée le 2026-11-30 (CI verte, après un `deploy:prod`) ; `db:migrate` le même jour (seule migration en
  attente), vérifié par MCP : 2-375 dans les sept listes.

## 6. Gros lot (2026-11-30)

- Exports de prod : `scripts/questions/automatismes-lycee-proportions-publies/` (39b4823d, 5b3bef9f, 11f91d46,
  44a3062b), réservés dans `idees-ailleurs-repartition.md`.
- Deux agents `pedagogy-expert` (Sonnet) : `-neufs.py` (N1 à N3) et `-publies.py` (P1 à P4). Rejoué par moi :
  7 fichiers « importables ».
- Écarts des agents : N1 sans « un tiers » (reste non entier en %) ; N1 v3 à trois classes ; N2 v2 et N3 aux taux
  50, 25, 10, 1 % (bornes de 4-056) ; P3 v1 refuse le % (`11f91d46` : fraction irréductible stricte, % refusé),
  consigne « fraction irréductible ou nombre décimal ».
- Revue `code-reviewer` (Opus) : **bloquant** N1 v3, un tirage sur 80 ne se génère pas (k et a, b tirés sans lien
  avec n, b) ; **à corriger** 11f91d46 v6, « 25 % − 20 % » vaut la bonne part quand {p1, p2} = {20, 25} ; mineurs
  N1 v1 (Hugo presque jamais gagnant), 39b4823d v5 (branche « le double » morte). `;d` (« 19.5 ») : pas un défaut,
  virgule posée au rendu. Le relecteur rappelle que 20 % est dans les bornes de 4-056.
- Questions posées à David (2026-11-30) : P3 v1 et %, taux de N2/N3, N1 v3 à trois classes.
- Corrections de la revue (2026-11-30, après le `/reprendre`) : N1 v3, k et a tirés entre le quart et les trois
  quarts de n et b ; N1 v1, Hugo de 10 à 45 % (chaque candidat gagne environ une fois sur quatre, simulé) ;
  39b4823d v5, la branche morte testait `k2==2` alors que le rapport vaut k2/2 : « le double » est k2 = 4 ;
  11f91d46 v6, condition `p1*p2 != 100*abs(p1-p2)`. 7 fichiers rejoués : importables.
- Formules des aperçus (40 tirages par fichier) : 2 663 formules, accolades équilibrées, `validateLatex` sans
  problème hors `\unit` (macro du projet).
- Essai en base locale : N1, N2, N3 créés en brouillon ; les 4 publiés vus par des copies « (essai) »,
  retirées ensuite. Aperçus admin des 7 : 0 erreur de console, 0 requête en échec, rendu lu.
- #3487 mergée le 2026-11-30 (CI verte).

## 7. Questions tranchées et `acceptPercent` (2026-11-30)

- David (« les pourcentages sont nativement des proportions. pourquoi ne pas l'ajouter ? », puis « je suis tes
  recos ») : option de case `acceptPercent` créée (juge : `12,5 %` juste pour 1/8 ou 0,125 ; calcul non
  effectué, fraction suivie de %, valeur différente inchangés), appliquée à 11f91d46 v4 (P3 v1, consigne
  « fraction irréductible, nombre décimal ou pourcentage », correction qui donne aussi le %) ; 20 % ajouté à N2
  v2 (raccourci « le cinquième ») et à N3 (4e ligne : 1 % de 50t ou 20 % de 5t/2), ni 5 % ni 75 % (hors bornes
  de 4-056) ; N1 v3 garde trois classes.
- Relevé de la reco (b) « variations publiées qui attendent une proportion » : aucune autre ne s'y prête.
  11f91d46 v0, v1 et 5b3bef9f v0, v3, v4, v5 ont déjà le `%` après la case ; 11f91d46 v2, v3 et 5b3bef9f v7
  demandent « une fraction irréductible » (l'écriture en fraction EST l'exercice) ; 5b3bef9f v2 demande
  « l'écriture décimale ». (b) se réduit donc à P3 v1.
- Tests rouges vus (11 sur 23) avant le juge ; suites `src/lib/utils` et `src/lib/questions` vertes (10 663) ;
  doc : `convention-equivalence.md`, `questions.md`.
- Revue `code-reviewer` (Opus) : aucun bloquant, la valeur est jugée avant le pourcentage dans tous les
  chemins. Corrigés : précision et `rulesSuffice` excluent l'option aussi en ordre libre (verdicts qui
  différaient selon le chemin) ; `%` non échappé et espace LaTeX après le `%` acceptés ; libellé « Accepter le
  pourcentage d'une proportion (12,5 % pour 1/8) ». Non repris, à voir avec David : message « oubli du % »
  (`12,5` pour 1/8 reste « faux » sans message).
- Éditeur vu à l'écran (Playwright, compte admin local) : la case se coche dans « Paramètres des trous ».
- #3492 mergée le 2026-11-30 (CI verte).
- `deploy:prod` v0.122.0 le 2026-11-30 (demandé par David) : 55 chemins répondent. Worktree de rangement ouvert.

## 8. Prod et migrations (2026-12-01)

- David a lancé `create-questions --publier` : brouillons 7650255d (N1), 723c3b0b (N2), 5c9f9111 (N3), ids commités.
- Scripts de migration lancés par moi (lecture seule de la prod, acceptée) : rangement
  `20261130232656_…_neufs_rangement_tags` (N1 sur « Statistiques > Représenter des données > effectifs et
  fréquences », 2-375 ; N2, N3 sur « Proportionnalité > Pourcentages > calculs de pourcentages », 4-056) ; contenu
  `20261130232705_…_publies_contenu` (+2 variations sur 11f91d46, +3 sur 39b4823d, +1 sur 44a3062b, +3 sur 5b3bef9f).
- Niveaux à la main, `20261130232728_…_niveaux` : premier niveau libre du nœud (relevé MCP, aucun brouillon sur
  ces nœuds) : N1 8, N2 10, N3 11 ; fichiers alignés. Test `questions-automatismes-lycee-proportions-niveaux`
  (6 cas) vert ; sans l'update, rouge (« rollback refusé : … 0 sur 3 »). Tests des migrations générées verts.
- `security-auditor` (2026-12-01) : 0 bloquant, 0 moyen ; empreintes des publiés recalculées = prod, ajout pur
  (préfixe exact), contenu sans lien ni donnée personnelle. Mineur repris : la garde des niveaux exige un nœud
  (rangement passé), nouveau cas de test (7 verts). Mineurs non repris, des générateurs communs : contenu sans
  garde « tout ou rien » (absent = sauté) ; rollback du contenu sans garde d'usage (à ne jouer qu'avant tout
  essai d'élève sur les variations ajoutées) ; rollback du rangement filtré sans `raise`.
- #3508 mergée le 2026-12-01 (CI verte) ; `migration list --linked` : seules ces trois en attente ; `db:migrate`
  joué, état vérifié par MCP.
- Relecture (adresses données à David) : brouillons `/dev/modeles?point=2-375` (N1, avec 5b3bef9f) et
  `?point=4-056` (N2, N3) ; publiés `?titre=Pourcentage d'un pourcentage`, `?titre=Calculer le tout connaissant
une partie`, `?titre=Calculer une quatrième proportionnelle`. Variations ajoutées en fin de chaque modèle.

## 9. Publication (2026-12-01)

- David : « je valide la relecture » ; aucun verdict en base (ni « À revoir » ni « Validé ») pour les 7 modèles.
- David a lancé `garde-niveaux-tags.ts`, puis `publier-lot.ts` (simulation, puis `--publier`) : N1, N2, N3
  relus `published` par MCP, niveaux 8, 10, 11.
- Répartition : les 4 modèles publiés réservés sont retirés ; rubrique 1A-R « publiée (2026-12-01) ».

## 10. Symbole % oublié et fiche (2026-12-01)

- David : **pas de fiche d'automatismes pour ce bloc**.
- Message « N'oublie pas le symbole % » (accord de David) : case `acceptPercent`, réponse = nombre simple dont
  le pourcentage vaut l'attendu (`12,5` pour 1/8, `20` pour 0,2) → reste fausse, avec le rappel ; en case seule
  et en ordre libre (réponse non appariée). Une fraction (`\frac{25}{2}`) n'y a pas droit : suivie de %, elle
  reste refusée ; une case à précision, unité ou forme imposée non plus. Juge : `percentSignForgotten` (`answer-validator.ts`) ; `forgotPercentSignOfProportion`
  (`cosmetic-transforms.ts`). Tests : 15 cas neufs dans `answer-validator-accept-percent.test.ts` (7 vus
  rouges avant le juge, 2 sans la garde précision / forme) ; suites `utils`, `questions`, `mathAST` vertes (13 168). Doc :
  `convention-equivalence.md`.
- Revue `code-reviewer` (Opus) : aucun bloquant, aucun verdict changé. Repris : pas de rappel avec `precision`,
  `unit` ou `requiredForm` (`12,34` puis `12,34 %` restait faux), test « ordre imposé » qui ne prouvait rien
  remplacé (ordre libre sans aucun %, attendu négatif). Non repris : rappel absent en ordre imposé à plusieurs
  cases et rappel sur une réponse fausse en ordre libre, comportements d'avant pour un attendu en pourcentage.
- #3515 mergée le 2026-12-01 (CI verte).

## 11. Clôture (2026-12-01)

- Go de David. Versé dans `couvrir-un-niveau.md` § 3 : renvoi d'un point qui porte le bloc hors des listes, règle
  du tag, fiche refusée ; `acceptPercent` et le rappel du % sont déjà dans `convention-equivalence.md`. Journal,
  relevé et fiches archivés ici ; scripts de lot restés dans `docs/wip/questions/`, comme ceux du calcul.
