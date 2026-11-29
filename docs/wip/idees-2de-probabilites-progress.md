# Chantier `idees-2de-probabilites`

## Reprendre ici

_Mis à jour le 2026-11-29, PR de rangement et de contenu ouverte._

- **État** : N1 (`1b8ae7a8`), N2 (`6ddd7dfc`), N3 (`52796a6c`) en brouillon en prod, ids commités. PR de rangement (N1 2-499, N2 2-390, N3 2-500, 247fddd1 niveau 2 + 2-498) et de contenu (cd2ffd9b +3 variations, 247fddd1 +1) ouverte ; tests d'intégration verts, rouges sans les migrations.
- **Prochaine action** : merge → `migration list --linked` (aucune autre en attente) → `db:migrate` → garde des niveaux → relecture dans `/dev/modeles` (brouillons par `?point=2-499`, `2-390`, `2-500` ; publiés cd2ffd9b et 247fddd1 par une série de relecture) → `publier-lot.ts` en simulation, David lance `--publier`.
- **En attente de David** : rien avant la relecture.
- **Pièges en cours** : 2-392, 2-230 et 2-234 réservés par `questions-2de-programmes`. Dans `{{eval}}`, `i` est l'unité imaginaire. Pas de longue chaîne de `{{if}}` dans une réponse attendue : la calculer dans une variable.
- **Worktree / branche** : `ubumaths-wt-idees-2de-probabilites-rangement` · `feat/idees-2de-probabilites-rangement`.

## PR de rangement et de contenu (2026-11-29)

- `migration-rangement.ts --dir …-neufs --dir …-publies --nom idees-2de-probabilites` : 3 rangés, 247fddd1 niveaux {4} → {4, 2} et tag + 2-498, cd2ffd9b ignoré (déjà rangé).
- `migration-contenu.ts --dir …-publies` : 247fddd1 variation 6, cd2ffd9b variations 5 à 7, specs.
- Question d'accès : personne ne gagne ni ne perd d'accès (aucune policy) ; les brouillons rangés restent invisibles des élèves.
- Garde des niveaux (prod, avant migration) : ✅. `security-auditor` : aucun finding bloquant (aucun droit touché, anciennes variations et specs identiques et à leur place, gardes conformes à la prod).

## Gros lot (2026-11-29)

Scripts : `docs/wip/questions/idees-2de-probabilites-neufs.py` → `scripts/questions/idees-2de-probabilites-neufs/`,
`docs/wip/questions/idees-2de-probabilites-publies.py` → `scripts/questions/idees-2de-probabilites-publies/`
(exports de prod du 2026-11-29). Trois erreurs prévues par case, un coup de pouce par variation, specs vertes
partout (N1 21, N2 23, cd2ffd9b +14, e73b947f +26, 247fddd1 +15).

- **N1** (nœud « événements », niveau 1 en 2de, point 2-499) : face manquante, deux faces de même
  probabilité p, évènement « pair » / « au moins 5 » par la somme des issues. Réponse décimale, fraction égale
  acceptée ; corrigé écrit en décimal. Tableau de la loi **en colonnes** (sept colonnes débordaient à 390 px,
  vu à l'écran).
- **N2** (nœud « Probabilités conditionnelles », niveau 3 en 2de après 31096bae et 289a085b, point 2-390) :
  P_{R1}(R2), P_{R1}(B2), P(R1 ∩ R2), et P(R1 ∩ R2) en fonction de n. Fraction non réduite acceptée
  (`reducedFractions: off`). Variation en n : `requiredForm: 'fraction'`, donc forme factorisée et forme
  développée justes, produit de deux fractions refusé (la consigne demande une fraction).
- **F1** cd2ffd9b : P(A) depuis P(A ∪ B) ; A et B incompatibles (0,01 à 0,40) ; depuis P(Ā), P(B̄), P(A ∩ B).
- **F2** e73b947f : urne de 1 à N, nombre premier (7 valeurs de N) ou chiffre c contenu (7 couples (N, c)
  choisis pour que les trois erreurs prévues diffèrent : unités seules, dizaines seules, cc compté deux fois).
- **F3** e73b947f : bleues depuis P(verte) = p/q et k × p vertes ; (3, 4) remplacé par (3, 8), sinon
  k(q − p) = q pour k = 4.
- **F4** 247fddd1 : « ne pas perdre » / « perdre » (gagner 0,40 à 0,65, nul 0,10 à 0,30).
- Options des modèles publiés inchangées : une fraction non réduite y reste ambre, comme dans leurs variations
  d'origine (la fiche disait « fraction égale acceptée » ; changer l'option jugerait aussi les anciennes).
- Messages des erreurs prévues : `$P(A)$` seul est réécrit par le juge en `$P \left( A \right)$` ; les
  messages sont écrits sous cette forme.
- Essai en base locale : 5 brouillons (les publiés en copie « (essai local 2de) »), aperçus vus avec
  `pnpm voir` (N1 et N2), 0 erreur de console.

### Q4 — 2-500 sur e73b947f (tranchée le 2026-11-29 : voie d)

La phase 0 disait « F2/F3 prennent aussi 2-500 ». La base le refuse : e73b947f est rangé sous
« Expériences aléatoires > probabilité simple » et 2-500 est posé sur « Expériences aléatoires >
équiprobabilité ». Un modèle ne se tague qu'avec un point de son nœud ou de sa notion
(`question_template_points_check_rules`). F4 n'a pas ce problème (247fddd1 et 2-498 sont sur
« probabilité simple »).

Choix possibles :

- (a) e73b947f reste en 4e seulement, sans 2-500 (recommandé : rien d'autre ne bouge) ;
- (b) déplacer e73b947f sous « équiprobabilité » et changer son point de 4e (migration à la main) ;
- (c) écrire F2 et F3 dans un modèle de « équiprobabilité » (101cd4bd, 6e) au lieu de e73b947f.

**Réponse** : (d), proposée après coup et suivie par David (« je te suis ») : F2 et F3 deviennent un
modèle neuf de Seconde, N3, rangé sous « équiprobabilité » avec 2-500. Raisons : (a) laissait 2-500
sans modèle en Seconde ; (b) faisait perdre 4-048 à e73b947f ; (c) mettait des nombres premiers dans
un modèle de 6e (hors bornes). e73b947f n'est plus modifié : la migration de contenu ne touchera que
cd2ffd9b et 247fddd1.

## PR de référentiel (2026-11-29)

- Points : 2-497 « entre 0 et 1 » (connaissance, probabilité simple), 2-498 contraire (probabilité simple, comme 4-079), 2-499 somme des issues (événements), 2-500 Card(A)/Card(Ω) (équiprobabilité) ; nœuds sous « Probabilités > Expériences aléatoires ». Références d'automatismes : 2, 1_SPE, 1_GEN, 1_TECHNO (C16 : la 1re reprend la liste de 2de), T_SPE, T_COMP (A1 : elles reprennent celle de 1re spé) ; pas T_TECHNO (T4). Les seeds de 1re et de Tle le vérifient (CI rouge au premier passage : la suite complète locale datait d'avant).
- Source BO : p.6 (pas p.5 comme écrit en phase 0).
- Revues : `code-reviewer` (page du BO corrigée), `security-auditor` sans finding bloquant ; son point moyen (rollback qui effacerait en CASCADE des drapeaux anti-fraude ou détacherait une bête) → garde en tête du rollback, testée table par table.
- `passe-points-lycee.test.ts` défait les migrations postérieures par `LATER` : la nouvelle y est inscrite.

## Phase 0 (2026-11-29)

Source : [le relevé](idees-2de-probabilites-releve.md) (9 exercices : ✅ 3 · 🟡 4 · ❌ 2).

Page à cocher : https://claude.ai/artifact/3BJykquwwVysS5E3yPSbBk (Oui / Non / Autrement + note, collection
`verdicts`, un document par fiche : Q1, N1, N2, F1 à F4, R). Les numéros de la page font foi ; le tableau
ci-dessous est renuméroté de même.

### Questions à David

- **Q1. Points des automatismes de probabilités.** Le BO de Seconde met quatre attendus dans ses
  automatismes, p. 5 : « une probabilité est un nombre entre 0 et 1 », « probabilité de l'évènement
  contraire », « probabilité d'un évènement comme somme des probabilités des issues » et
  « P(A) = Card(A)/Card(Ω) dans le cas de l'équiprobabilité ». Notre référentiel de Seconde n'a aucun point
  pour eux (vérifié en prod, et aucune section dans `bornes/lycee/2de.md`). Les autres automatismes y sont
  (2-401, 2-402, 2-489 à 2-496). Exemple : la fiche N1 (loi d'un dé truqué, « somme des issues ») n'a aujourd'hui
  aucun point de Seconde où se ranger.
  Recommandation : ajouter ces quatre points à la Seconde. On les poserait sous un nœud « Automatismes > Probabilités », avec
  une section de bornes, dans une PR de référentiel à part, avant la migration de rangement. On y rangerait alors N1, et
  les variations F2 à F4 donneraient le niveau 2 à leurs modèles de 4e.
  Sinon : N1 serait rangé sans point, et F2 à F4 resteraient en 4e seulement.
- **Q2. Verdict de chaque fiche** (page à cocher). → **Tranché le 2026-11-29** : David valide toutes les recommandations, Q1 comprise.
- **Q3. Question d'accès** de la migration : personne ne lira rien de neuf. On range des modèles de
  questions, qui sont publics comme les autres modèles publiés.

### Fiches

| Fiche | Idée (exercices d'origine)                                                                         | Recommandation                                             | Point                                 |
| ----- | -------------------------------------------------------------------------------------------------- | ---------------------------------------------------------- | ------------------------------------- |
| N1    | Loi d'un dé truqué : probabilité manquante, somme des issues (2P10-7)                              | nouveau modèle 2de, 3 variations                           | Q1 (automatisme « somme des issues ») |
| N2    | Deux tirages sans remise : P_{R1}(R2), P(R1 ∩ R2), en nombres et en fonction de n (2P20-4, 2P10-5) | nouveau modèle 2de, 4 variations                           | 2-390                                 |
| F1    | P(A) depuis P(A∪B), incompatibles, depuis P(Ā) et P(B̄) (2P10-6, cas 3 à 5)                         | 3 variations de cd2ffd9b (3e, publié)                      | 3-033 (déjà sur le modèle)            |
| F2    | Urne numérotée de 1 à N : nombre premier, nombre qui contient le chiffre c (2P10-9, 2P10-3)        | 1 variation de e73b947f (4e, publié)                       | 4-048 (déjà) ; + 2de selon Q1         |
| F3    | Retrouver un effectif depuis une probabilité (2P10-3, cas 5)                                       | 1 variation de e73b947f (4e, publié)                       | 4-048 (déjà) ; + 2de selon Q1         |
| F4    | « Ne pas perdre » = gagner ou nul, puis « perdre » par le contraire (2P10-3, cas 1)                | 1 variation de 247fddd1 (4e, publié)                       | 4-079 (déjà) ; + 2de selon Q1         |
| R     | Défi de dés, « équiprobabilité ? » en Oui / Non, somme de chemins (2P10-1, 2P10-4, 2P10-5)         | rien : hors programme en 2de (l2-4) ou Oui / Non au hasard | —                                     |
