# Chantier `series-tcomp-logarithme` — séries « Je vérifie que j'ai compris », Logarithme (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-13, après #4021 — chantier clos._

- **État** : clos. 30 séries écrites en prod et rattachées au modèle de chapitre (#4021) ; 15 modèles neufs publiés
  (#4006, rangés par #4016) ; erreurs prévues sur 19 publiés (146) · **Prochaine action** : aucune (chapitre suivant :
  `/series-chapitre T_COMP`) · **En attente de David** : rien · **Pièges en cours** : aucun ; rien de neuf à verser au
  skill `series-chapitre` · **Worktree / branche** : aucun.

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Résoudre quand l'inconnue est en exposant : le logarithme »**,
  `4d366932-a465-4c44-b969-b1fa00e60012`, grades `T_COMP`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « Term Comp ».
- 15 points reliés : connaissances TCOMP-338 (limites), 224 (réciproque de exp), 225 (courbe), 226 (équation
  fonctionnelle), 227 (dérivée), 342 (ln u) ; capacités 236 (transformer), 238 (équation), 345 (inéquation), 239
  (seuil) ; démonstrations 240, 346, 241, 242 ; algorithme 244 (Briggs).
- Arbre : Fonctions > Logarithmes (réciproque de l'exponentielle, courbe, propriétés algébriques, équations et
  inéquations, dérivée) ; Fonctions > Limites de fonctions > limites usuelles ; Fonctions > Dérivation > fonctions
  composées ; Suites > Modèles d'évolution > seuil.
- BO : thème d'étude « Approche historique de la fonction logarithme », exemples d'algorithme Briggs et Brouncker
  (ln 2).

## Inventaire (prod, publiés, 2026-12-13)

47 candidats exportés (`export-question-templates.ts`, scratchpad) et lus variation par variation : les 33 modèles
publiés des nœuds du logarithme et des points du chapitre (tous niveaux), plus ceux que les chapitres 1 à 3 ont
renvoyés au ch. 4 (e49adb14, 723779c8, 7f13ca89, 50feeefd, ae42147e, 9b1aab7c, 66f033c1, f0a6ec4e, f8d3aff1,
4ee9a359) et les modèles à ln d'autres nœuds. **41 retenus** (dont 10 de 1re spé pour la Préparation), écartés
listés dans `ECARTES` (logarithme décimal de Tle techno, croissances comparées et xᵃ de Tle spé, ajustement : ch. 5…).

Manquent : toutes les cartes (définition, courbe, limites, propriétés, dérivées), toutes les Méthodes, un problème
de durée avant un seuil, un problème de seuil d'évolution à taux fixe, un problème d'optimisation avec ln.

**Erreurs prévues** (lecture des `expectedErrors` de l'export, variations retenues seulement) : **36 des 41 retenus**
n'en ont pas sur au moins une case — à compléter dans le lot : 14036c68 1a57c0a4 28ede1b8 2d8d1efd 2fdb4844 3eb2a96c
49e4a5eb 4ee9a359 50feeefd 6137a555 66f033c1 6a5e58da 6fe11613 7179a3b5 723779c8 74b103a8 7c8b341b 7f13ca89 86c59a05
8d478fb8 9ad36217 9b1aab7c 9de80159 a6b6db45 ae42147e b52763c5 baf6dc34 c24d21e1 d3301f2d d4c6df76 e36e6b45 e49adb14
e6b429b4 f1963ef2 f455700a ffd5c051. À confirmer par `question:specs` au lot.

Rangés sous un chapitre antérieur : 723779c8 (opérations sur les dérivées) et 7f13ca89 (variations et extremums),
de Tle spé et Tle comp. Recommandation : ne pas les déplacer (question 5).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-tcomp-logarithme-composition.py`](../../wip/questions/series-tcomp-logarithme-composition.py)
(29 séries + 1 de Préparation, modèles × quantité, variations retenues, à écrire N1…N15, notes, écartés). Page à
cocher, une fiche par modèle rangée par série : https://claude.ai/artifact/LcMCQ8LMB4MUBoyU6vvASE (capacité `db`).

| Partie              | Groupes (rangement) · types                                                                                                                                                                                  | Séries | À écrire |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ | -------- |
| 1. La fonction ln   | Définition de ln (réciproque de l'exponentielle) C A · Courbe de ln (courbe) C A · Limites de ln (limites usuelles) C A · Bilan (11, notion Fonctions)                                                       | 7      | 4        |
| 2. Calculer avec ln | Propriétés de ln (propriétés algébriques) C M A Démo · Équations et inéquations avec ln M A P · Seuils (seuil) M A P · Calculer un logarithme (propriétés algébriques) Algo · Bilan (14, notion Logarithmes) | 13     | 7        |
| 3. Dériver, étudier | Dérivée de ln (dérivée) C A Démo · Dérivée de ln u (fonctions composées) M A Démo · Étudier une fonction avec ln (Logarithmes) M A P · Bilan (9, notion Fonctions)                                           | 10     | 4        |
| Préparation         | La fonction exponentielle (rappels de 1re) : `c24d21e1`, `e36e6b45`, `e6b429b4`, `6137a555`, `49e4a5eb`, `d4c6df76`, `3eb2a96c`, `6fe11613`, `7179a3b5`, `6a5e58da`                                          | 1      | 0        |

30 séries, 180 questions, **15 modèles à écrire** : cartes N1 (définition), N3 (courbe), N4 (limites), N5
(propriétés), N12 (dérivées) ; cours N2 (définition, choix) ; méthodes N6 (quelle propriété), N7 (résoudre, étapes),
N8 (inéquation : ln ou exp, sens), N10 (seuil qⁿ, étapes), N13 (quelle formule de dérivée), N14 (variations, étapes) ;
problèmes N9 (durée avant un seuil), N11 (seuil d'une évolution à taux fixe), N15 (optimiser avec ln).

Une série dépasse la dizaine : Équations et inéquations avec ln · Applications (11), qui porte deux points du BO.

### Questions posées à David

1. Série Algorithmes « Calculer un logarithme » : Briggs (TCOMP-244) et Brouncker (exemple du thème historique).
   Recommandation : oui.
2. `niveauxAcceptes: ["T_SPE"]` (86c59a05, 99326dee, 28ede1b8, 4ee9a359, f455700a, baf6dc34, 4f95bcc7).
   Recommandation : oui.
3. Préparation « La fonction exponentielle (rappels de 1re) », `niveauxPreparation: ["1_SPE"]`. Recommandation : oui.
4. Notion des bilans : parties 1 et 3 → « Fonctions » ; partie 2 → « Logarithmes » (les seuils sont rangés sous
   Suites). Recommandation : oui.
5. 723779c8 et 7f13ca89 restent rangés sous Dérivation. Recommandation : oui.

### Réponse de David (2026-12-13)

« je valide » : composition validée ; **1. oui** (série Algorithmes Briggs et Brouncker) ; **2. oui**
(`niveauxAcceptes: ["T_SPE"]`) ; **3. oui** (Préparation, `niveauxPreparation: ["1_SPE"]`) ; **4. oui** (bilans :
Fonctions, Logarithmes, Fonctions) ; **5. oui** (723779c8 et 7f13ca89 non déplacés).

## Lot des modèles : phase 0 (proposée le 2026-12-13)

**15 modèles neufs**, brouillons, `grades: ['T_COMP']`, **un point par modèle** (tous de Tle comp.). Cartes =
`courseCard`, chacune un modèle à part, non évaluable ; Méthodes = choix simple ou étapes à ranger, sans calcul ;
chaque variation a un coup de pouce ; chaque case d'écriture mathématique, trois erreurs prévues (de vraies erreurs
d'élèves). Paramètres tirés pour éviter ±1 dans les écritures, aucune variable `e`. Aucune croissance comparée,
aucune forme indéterminée (hors BO de Tle comp.). Titres distincts de la prod. Question d'accès : personne ne lit
rien de neuf (brouillons, visibles des seuls admin et prof).

**Partie 1 · La fonction logarithme**

1. **N1** Carte « ln, réciproque de exp : pour x > 0, ln x = y ⟺ x = eʸ ; e^(ln x) = x (x > 0), ln(eʸ) = y ;
   ln 1 = 0, ln e = 1 ; ln n'est définie que sur ]0 ; +∞[ » — TCOMP-224
2. **N2** Cours, choix simple, 4 var. : ln x = a équivaut à… (x = eᵃ ; a = eˣ ; x = a·e ; x = 10ᵃ) ; ln 1 = ? (0 ;
   1 ; e ; non défini) ; ln e = ? (1 ; 0 ; e ; eᵉ) ; ln est définie sur… (]0 ; +∞[ ; [0 ; +∞[ ; ℝ ; ]1 ; +∞[) ×3 —
   TCOMP-224
3. **N3** Carte « courbe de ln : strictement croissante sur ]0 ; +∞[ ; passe par (1 ; 0) et (e ; 1) ; ln x < 0 sur
   ]0 ; 1[, > 0 sur ]1 ; +∞[ ; symétrique de la courbe de exp par rapport à y = x », courbes de ln et exp tracées —
   TCOMP-225
4. **N4** Carte « limites de ln : +∞ en +∞ ; −∞ en 0 (x > 0), donc asymptote verticale x = 0 ; pas de limite en
   −∞ (ln n'y est pas définie) » — TCOMP-338

**Partie 2 · Calculer avec ln**

5. **N5** Carte « ln(ab) = ln a + ln b ; ln(1/a) = −ln a ; ln(a/b) = ln a − ln b ; ln(aⁿ) = n ln a ; ln √a = ½ ln a
   (a, b > 0) ; attention : ln(a + b) ≠ ln a + ln b » — TCOMP-226
6. **N6** Méthode, choix simple, 4 var. : quelle(s) propriété(s) pour transformer cette écriture ? ln 12 en fonction
   de ln 2 et ln 3 (produit, puis puissance) ; ln a + ln b − ln c en un seul ln (produit, puis quotient) ; ln(1/a²)
   (inverse, puis puissance) ; ln √a (racine) ×3 — TCOMP-236
7. **N7** Méthode, étapes à ranger, 2 var. : ln(ax + b) = ln(cx + d) (conditions ax + b > 0 et cx + d > 0 ; ln
   injective donc ax + b = cx + d ; résoudre ; garder la solution si elle vérifie les conditions) ; e^(ax + b) = k
   (k > 0 ; appliquer ln : ax + b = ln k ; isoler x) ×2 — TCOMP-238
8. **N8** Méthode, choix simple, 4 var. : inéquation — appliquer ln ou exp, et le sens change-t-il ? ln x < a
   (exp, sens gardé, x > 0) ; e^(−x) ⩾ k (ln, sens gardé, puis × (−1) le change) ; ln(ax + b) ⩽ 0 (exp, sens gardé,
   avec ax + b > 0) ; n ln q < ln s avec 0 < q < 1 (diviser par ln q < 0 : le sens change) ×3 — TCOMP-345
9. **N9** Problème, deux cases (valeur exacte, puis arrondie au dixième), 3 var. : concentration C(t) = C₀e^(−kt),
   instant où elle passe sous s ; refroidissement T(t) = 20 + a·e^(−kt), instant où elle passe sous s ;
   population N₀e^(kt), instant où elle dépasse s. Erreurs : seuil non divisé par C₀ (ou 20 non retiré) ; division
   par −k oubliée (signe) ; multiplier par k au lieu de diviser ; arrondi par troncature — TCOMP-345
10. **N10** Méthode, étapes à ranger, 2 var. (0 < q < 1 ; q > 1) : plus petit n tel que qⁿ < s (qⁿ > s) — appliquer
    ln, qui est croissante ; n ln q < ln s ; diviser par ln q (négatif : le sens change ; positif : il reste) ;
    prendre le plus petit entier au-dessus ×2 — TCOMP-239
11. **N11** Problème, case n entier, 3 var. : voiture qui perd t % de sa valeur par an, année où elle passe sous un
    montant ; population qui baisse de t % par an, année où elle passe sous la moitié ; médicament éliminé à t % par
    jour, jour où il en reste moins de s %. Erreurs : partie entière sans + 1 ; t/100 au lieu de 1 − t/100 ;
    évolution traitée comme additive (1 − n·t/100) — TCOMP-239

**Partie 3 · Dériver et étudier**

12. **N12** Carte « ln′(x) = 1/x sur ]0 ; +∞[, donc ln strictement croissante ; (ln u)′ = u′/u pour u dérivable et
    strictement positive ; exemple ln(x² + 1) » — TCOMP-227
13. **N13** Méthode, choix simple, 4 var. : quelle formule pour dériver cette fonction ? ln(x² + c) → (ln u)′ = u′/u ;
    x ln x → produit ; ln x / x → quotient ; (ln x)² → (u²)′ = 2u′u ×3 — TCOMP-342
14. **N14** Méthode, étapes à ranger, 2 var. (x − a ln x ; a ln x − bx) : variations sur ]0 ; +∞[ — dériver ;
    réduire au même dénominateur x ; signe du numérateur, puisque x > 0 ; tableau de variations ×2 — TCOMP-227
15. **N15** Problème, deux cases (abscisse de l'optimum, valeur de l'optimum, exacte), 3 var. : bénéfice
    B(x) = c ln x − ax + b (maximum en c/a) ; coût moyen C(x) = x − a ln x + b (minimum en a) ; rendement
    R(t) = c ln(t + 1) − at (maximum en c/a − 1). Erreurs : a/c au lieu de c/a ; valeur de B′ ou de x₀ donnée pour
    l'optimum ; constante b oubliée — TCOMP-227

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → N2 ; partie 2 → N6, N7, N8, N9, N10,
N11 ; partie 3 → N13, N14, N15.

**Erreurs prévues des publiés.** `question:specs --file` (250 tirages, export de la prod du 2026-12-13) en signale
sur **19 modèles**, pas 36 : l'inventaire comptait aussi les cases à choix et les étapes à ranger, que l'avertissement
ne demande pas (`blanksWithoutExpectedError`, cases d'écriture mathématique seules). Les 17 autres (3eb2a96c,
49e4a5eb, 74b103a8, 7c8b341b, 86c59a05, 9ad36217, 9b1aab7c, 9de80159, c24d21e1, d4c6df76, e36e6b45, 2fdb4844,
50feeefd, 8d478fb8, ae42147e, b52763c5, e49adb14) n'ont rien à compléter. Export → `update-published-questions.ts`,
lancé par David ; trois erreurs par case sans erreur, rien d'autre ne change :

- Partie 1 : `1a57c0a4` v1–v5 (ln(eᵏ) → eᵏ, 1/k ; e^(ln k) → ln k, eᵏ ; e^(n ln b) → nb, n ln b ; ln(1/eᵏ) → k,
  1/k ; e^(−ln k) → −k, k) · `66f033c1` v1–v2 (eᵇ, b/e ; (ln k)/a − b, (ln k + b)/a, ln(k − b)/a) · `a6b6db45`
  (signe inversé, b, 0).
- Partie 2 : `14036c68` v1–v3 (x > 0 oublié, intervalle contraire, a au lieu de eᵃ ; pour ln(ax + b) ⩽ 0 :
  condition ax + b > 0 oubliée, crochet, ax + b ⩽ 0) · `d3301f2d` v1–v3 (ln a, a·e, 10ᵃ ; (eᶜ + b)/a, (c − b)/a,
  e^(c − b)/a ; a/2, a², ½ ln a) · `28ede1b8` v1–v3 (diviser au lieu de multiplier, signe, ln(m₀/2)) · `4ee9a359`
  v1–v2 (partie entière sans + 1, pⁿ au lieu de (1 − p)ⁿ, sens non changé) · `f1963ef2` v1–v3 (partie entière sans
  - 1, quotient inversé, sens non changé) · `ffd5c051` v1–v5 (p et q échangés, a + b − c, n, 2, aⁿ⁻¹…) ·
    `baf6dc34` v1 et `f455700a` v1 (faire tourner : un tour de moins, un tour de plus, facteur 2ⁿ oublié).
- Partie 3 : `2d8d1efd` v1 et v3 (e^(ln x) = ? → 1, ln x, eˣ ; ln′(x) = ? → x, −1/x, ln x) · `723779c8` v1–v4 (constante gardée, terme oublié, 1/x pour x ln x, ordre du numérateur du quotient,
  2 ln x pour (ln x)²) · `7f13ca89` v1–v4 et v5 cases 4, 8 (intervalle contraire, a/b et b/a confondus, e^(a − 1)
  écrit a − 1).
- Préparation (1re spé) : `6137a555`, `e6b429b4` (e^(p/q) ou e^(pq), signe d'un exposant, q − p) · `6a5e58da`
  v1–v4 (intervalle contraire, crochet, sens non inversé quand a < 0) · `6fe11613`, `7179a3b5` ((c + b)/a, c/a − b,
  (b − c)/a ; signe de l'exposant de 1/e^(cx + d) oublié).

## Lot écrit (2026-12-13)

- Phase 0 validée par David (« je valide »).
- Générateur `docs/wip/questions/series-tcomp-logarithme.py` → `scripts/questions/tcomp-series-logarithme/` (15
  modèles). Ordre affiché des étapes à ranger (N7, N10, N14) relu par `ranger-attendus.ts` : `3, 0, 1, 2`.
- `question:specs` 15/15 importables, sans avertissement ; chaque erreur prévue des problèmes (N9, N11, N15)
  sondée : elle se déclenche avec son message. Retouche : `{{eval:…;d}}` ôté des messages de N9 (« 0.2 » au lieu
  de « 0,2 »). Titres absents de la prod (MCP, lecture seule) ; `create-questions` en simulation : 15 à créer.
- Essai local : 15 brouillons créés en base locale (copie dans le scratchpad) ; aperçus admin (`pnpm voir --chrome`,
  port 5177) de N3, N9, N15, verso de la carte N3 retourné par un script Playwright (courbes de exp et ln, droite
  y = x) : 0 erreur de console.
- Erreurs prévues des 19 publiés : instantané de prod `scripts/questions/tcomp-series-logarithme-publies/`,
  générateur `docs/wip/questions/series-tcomp-logarithme-erreurs.py` → `scripts/questions/tcomp-series-logarithme-erreurs/`,
  lot `logarithme-erreurs-tcomp` ajouté à `update-published-questions.ts`. 146 erreurs, une spec chacune ;
  `question:specs` 19/19 sans avertissement ; contrôle par script : seuls `expectedErrors` et les specs ajoutées
  changent ; simulation `update-published-questions` contre la prod : 19 cibles, 146 specs neuves rouges sur le
  contenu actuel (preuves), aucun arrêt.
- Cases à moins de trois erreurs : une erreur prévue n'est gardée que si elle ne peut égaler la bonne réponse sur
  aucun tirage (ex. eᵖ × e^q → e^(pq) égale e^(p + q) pour p = q = 2). `1a57c0a4` v3, `6137a555` v1,
  `e6b429b4` v1 (1 erreur), `7179a3b5` v2, `723779c8` v1, `7f13ca89` v5 cases 4 et 8, `a6b6db45`, `f455700a`,
  `d3301f2d` v1, `f1963ef2` v1 et v3, `ffd5c051` v1 (une par case), v4 et v5 ; N15 v2 case 1.

Écritures en prod, par David, **après le merge de la PR du lot** (#4006, mergée) (chemins absolus du worktree) :

```bash
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-tcomp-logarithme-rangement/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-tcomp-logarithme-rangement/scripts/questions/tcomp-series-logarithme --publier
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-tcomp-logarithme-rangement/scripts/update-published-questions.ts --lot logarithme-erreurs-tcomp --publier
```

## Brouillons en prod et migration de rangement (2026-12-13)

- David a lancé les deux écritures : 15 brouillons créés (vérifiés en prod : 15 `draft`), 19 publiés relus
  conformes et modifiés ; ids commités sur la branche.
- `migration-rangement.ts` : 15 « rangé », aucun refus → `20261213163652_questions_tcomp_logarithme_rangement_tags.sql`.
  `migrations-rangement-tags.test.ts` : vert avec (585 réussis), rouge sans (`select 1` : 4 échecs). Question d'accès :
  personne ne lit rien de neuf (brouillons rangés et tagués, visibles des seuls admin et prof).
- `security-auditor` : aucun finding ; structure identique à la migration sœur de la Binomiale hors données ; en
  prod, 15 brouillons sans nœud ni tag, 10 codes de points présents. Avant `db:migrate` : `migration list --linked`,
  seule 20261213163652 en attente.

## Fichier des séries (2026-12-13)

- David a publié les 15 modèles neufs (`publier-lot --publier` : 15/15, statut relu en base).
- Générateur `docs/wip/questions/series-tcomp-logarithme-fichier.py` (ids, titres, nombres de variations et nœuds lus
  en prod, MCP lecture seule) → `scripts/series/chapitres/T_COMP-logarithme.json` : 30 séries, 180 questions, comme la
  composition (bilans 11, 14, 9 ; aucun écart).
- Simulation contre la prod : 30 séries prêtes, 0 refus ; 0 chapitre de classe lié (aucune publication à faire).
- Essai local (copie dans le scratchpad, `--modeles-par-titre`) : 20 modèles en brouillon publiés en local par SQL,
  3 modèles absents ôtés de la copie (`99326dee`, `a1d2cb60`, `4f95bcc7` : 171 questions) ; modèle de chapitre
  « (essai) » `c0c0…c0f1` lié au chapitre `c0c0…c0f2` (classe locale de Tle). 30 enregistrées, rattachées, publiées ;
  relance : 0 écriture. `pnpm voir` côté prof : Préparation dans sa section, trois parties, groupes, bilan en fin de
  partie, 0 erreur de console.
- Écriture en prod par David (`--publier`, sur le fichier du worktree) : 30 enregistrées, 30 rattachées, 0 publication
  (aucun chapitre lié). Vérifié en prod : 30 séries, 30 rattachements, 1 en Préparation, aucune sans notion ni partie,
  93 lignes et 180 questions (comme le fichier), variations retenues sur 14 séries. Commande lancée :

```bash
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-tcomp-logarithme-series/scripts/series/creer-series-chapitre.ts --fichier /Users/david/Coding/js/ubumaths-wt-series-tcomp-logarithme-series/scripts/series/chapitres/T_COMP-logarithme.json --publier
```

## Journal

- 2026-12-13 : chapitre pris (premier non coché du journal d'année), inventaire, composition et page à cocher.
- 2026-12-13 : composition et questions 1 à 5 validées (« je valide ») ; phase 0 du lot à écrire.
- 2026-12-13 : phase 0 du lot proposée (15 neufs, erreurs prévues de 19 publiés, pas 36).
- 2026-12-13 : phase 0 validée (« je valide ») ; 15 neufs et erreurs prévues de 19 publiés écrits et vérifiés ; PR du lot.
- 2026-12-13 : #4006 mergée (trois fusions de `main` ; un test de calculatrice rouge sans lien, refait par la CI suivante) ; écritures en prod demandées à David.
- 2026-12-13 : #4016 mergée (migration de rangement) ; `db:migrate` demandé à David, avec la migration du cercle de 6e en attente aussi.
- 2026-12-13 : `db:migrate` par David (avec la migration du cercle de 6e) ; 15 modèles rangés et tagués vérifiés en prod ; relecture demandée.
- 2026-12-13 : relecture validée par David (validation 4) ; `publier-lot` simulé : 15 brouillons passent le contrôle ; publication demandée.
- 2026-12-13 : 15 modèles publiés par David ; fichier des 30 séries écrit, simulé, essayé en local ; écriture en prod demandée.
- 2026-12-13 : 30 séries écrites en prod par David et vérifiées ; ids commités.
- 2026-12-13 : #4021 mergée (ids des séries) ; chantier clos, journal archivé.
