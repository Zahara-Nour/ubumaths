# Chantier `series-tspe-logarithme` — séries « Je vérifie que j'ai compris », Logarithme (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-13, chantier clos (#4035)._

- **État** : **clos**. 33 séries rattachées au modèle de chapitre en prod (0 chapitre de classe lié : publiées à la
  première liaison), fichier `scripts/series/chapitres/T_SPE-logarithme.json` (#4035) ; 3 modèles neufs publiés
  (#4023, rangement #4027) ; erreurs prévues de 6 publiés écrites · **Prochaine action** : aucune · **En attente de
  David** : rien · **Pièges en cours** : aucun (piège de l'exponentielle seule versé au skill) · **Worktree /
  branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Ramener l'immense à l'échelle humaine : la fonction logarithme »**,
  `2012a7dd-eb5e-4dde-a42c-d2b23acc8e59`, grades `T_SPE`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « Term Spé ».
- 21 points reliés : TSPE-303 (raisonner par équivalence) ; connaissances 438 (réciproque de exp), 439 (propriétés),
  440 et 593 (dérivée, variations), 441, 594, 442 (limites, courbe, lien avec exp), 443 (croissances comparées) ;
  capacités 444, 626 (transformer, ln et exp), 445, 595, 446, 596 (équations, inéquations), 447 (problèmes) ;
  démonstrations 448 (dérivée de ln), 449 (limite de x ln x en 0) ; algorithme 450 (Briggs) ;
  approfondissements 451 (x ↦ xᵃ), 452 ((1 + x/n)ⁿ).
- Arbre : Fonctions > Logarithmes (réciproque de l'exponentielle, courbe, propriétés algébriques, équations et
  inéquations, dérivée) ; Fonctions > Limites de fonctions (limites usuelles, croissances comparées) ;
  Fonctions > Dérivation > fonctions composées ; Logique > Raisonnements > par équivalence.
- Base : le chapitre Logarithme de Tle comp., fait le même jour (journal archivé
  `docs/archive/wip/series-tcomp-logarithme-progress.md`), dont les 15 modèles neufs `T_COMP` servent ici.

## Inventaire (prod, publiés, 2026-12-13)

Près de 70 publiés lus (nœuds du logarithme, points du chapitre, titres en ln, tous niveaux). **47 retenus** dans le bloc
(+ 8 de 1re spé en Préparation) ; écartés dans `ECARTES` du fichier de composition (logarithme décimal de Tle techno,
démonstrations de Tle comp. hors BO de spé, croissances comparées de exp du ch. 3, Brouncker du ch. 13, seuil
binomial du ch. 9…). Exporté dans le scratchpad (`export-question-templates.ts`).

Manquent, en croissances comparées seulement : une carte, une question de cours, une méthode.

**Sans erreur prévue** (`question:specs --template`, 55 modèles lus) — à compléter dans le lot : `2cef3442` (v1, v2),
`560effd0` (v1–v4), `8a28feb1` (v1, v3), `97309b20` (v1, v2), `f68e6a98` (v1), `043436d5` (v2), `2491dd75`
(v1–v3). Les autres retenus en ont déjà (complétés par les chantiers Tle comp. Logarithme et Tle spé Convexité).

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-tspe-logarithme-composition.py`](../../wip/questions/series-tspe-logarithme-composition.py)
(séries, modèles × quantité, variations retenues, neufs N1–N3, notes, écartés). Page à cocher, une fiche par série :
https://claude.ai/artifact/TsUSqPNimGofoN8SZ5g32F (capacité `db`).

| Partie              | Groupes (rangement) · types                                                                                                                                                                                                            | Séries | À écrire |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. La fonction ln   | Définition de ln (réciproque de l'exponentielle) C A · Courbe de ln (courbe) C A · Limites de ln (limites usuelles) C A · Croissances comparées (croissances comparées) C M A Démo · Bilan (15, notion Fonctions)                      | 11     | 3        |
| 2. Calculer avec ln | Propriétés algébriques (propriétés algébriques) C M A · Équations et inéquations (équations et inéquations) M A P · Seuils (Logarithmes) M A P · Calculer un logarithme (propriétés algébriques) Algo · Bilan (15, notion Logarithmes) | 11     | 0        |
| 3. Dériver, étudier | Dérivée de ln (dérivée) C A Démo · Dérivée de ln u (fonctions composées) M A · Étudier une fonction avec ln (Logarithmes) M A P · Bilan (9, notion Fonctions) · Pour aller plus loin (Logarithmes) P, hors bilan                       | 10     | 0        |
| Préparation         | Calculer et résoudre avec l'exponentielle : `c24d21e1`, `e6b429b4`, `6137a555`, `49e4a5eb`, `d4c6df76`, `6fe11613`, `7179a3b5`, `6a5e58da` (1re spé)                                                                                   | 1      | 0        |

33 séries, 198 questions. **3 modèles à écrire** (`T_SPE`, TSPE-443) : N1 carte des croissances comparées de ln ;
N2 Cours, limite par croissances comparées (choix, 4 var.) ; N3 Méthode, « limite avec ln : quel outil ? »
(opérations, factoriser puis croissance comparée, croissance comparée, composition ; choix, 4 var.).

Séries au-delà de la dizaine : Définition de ln · Applications (11 : l'ensemble de définition, propre à la spé, a un
piège par variation) ; Équations et inéquations · Applications (11 : deux points du BO) ; bilans 1 et 2 (15).

Différences avec la Tle comp. : pas de démonstration de ln(ab), ln(1/a), (ln u)′ (hors BO de spé) ; ajout des
croissances comparées et de la limite de x ln x, de l'ensemble de définition, des limites par composition, du
raisonnement par équivalence, des transformations d'écritures exponentielles, des approfondissements xᵃ et
(1 + x/n)ⁿ ; Brouncker renvoyé au ch. 13 et le seuil binomial au ch. 9.

### Questions posées à David (recommandation : oui à chacune)

1. `niveauxAcceptes: ["T_COMP"]` pour 19 modèles de Tle comp. seule (dont les 15 neufs du jour), comme aux ch. 1, 3,
   5, 6 ?
2. Préparation « Calculer et résoudre avec l'exponentielle », `niveauxPreparation: ["1_SPE"]` ?
3. Groupe « Seuils » rangé sous « Logarithmes » (pas sous « seuil », branche Suites) : bilan de la partie 2 de notion
   « Logarithmes » ?
4. Écartés : Brouncker (ch. 13) et le seuil par la loi binomiale (ch. 9) ?
5. Groupe « Limites de ln » de notion « limites usuelles » (ses cartes, la Tle comp.), pas « courbe » où est rangé
   TSPE-441 ?

### Réponse de David (2026-12-13)

« je valide » : composition validée ; **1. oui** (`niveauxAcceptes: ["T_COMP"]`) ; **2. oui** (Préparation,
`niveauxPreparation: ["1_SPE"]`) ; **3. oui** (Seuils sous « Logarithmes », bilan 2 de notion « Logarithmes ») ;
**4. oui** (Brouncker et seuil binomial écartés) ; **5. oui** (Limites de ln : « limites usuelles »).

## Lot des modèles : phase 0 (proposée le 2026-12-13)

**3 modèles neufs**, brouillons, `grades: ['T_SPE']`, point **TSPE-443**, nœud « croissances comparées »
(Limites de fonctions). Chaque variation a un coup de pouce ; aucune variable `e` ; titres absents de la prod.
Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

1. **N1** « Cours : croissances comparées du logarithme et des puissances (carte) », `courseCard`, non évaluable :
   pour n entier ⩾ 1, lim ln x / xⁿ = 0 en +∞ et lim xⁿ ln x = 0 en 0 (x > 0) ; « en +∞ comme en 0, la puissance
   l'emporte sur le logarithme » ; exemple : ln x − x = x(ln x / x − 1) → −∞ en +∞.
2. **N2** « Cours : limite par croissances comparées avec ln », choix simple, 4 var. (n tiré de 1 à 3) : ln x / xⁿ en
   +∞ (0) ; xⁿ ln x en 0 (0) ; xⁿ / ln x en +∞ (+∞) ; ln x / x en 0 (−∞, **sans** croissance comparée : ln x → −∞,
   1/x → +∞). Pièges : « forme indéterminée : pas de limite », +∞ ou −∞ (le logarithme l'emporte), 1.
3. **N3** « Méthode : limite avec ln, quel outil ? », choix simple, 4 var., sans calcul : ln x + x² en +∞ →
   opérations (somme de deux limites +∞) ; ln x − x en +∞ → factoriser par x, puis croissance comparée ; x ln x en 0 →
   croissance comparée directe ; ln(x² + 1) en +∞ → composition. Les quatre réponses figurent dans chaque variation.

Bilan de la partie 1 : N2 et N3, une question chacun.

**Erreurs prévues de 6 publiés** (export de la prod → `update-published-questions.ts`, lancé par David), rien
d'autre ne change ; une erreur n'est gardée que si elle ne peut égaler la bonne réponse sur aucun tirage :

- `2cef3442` v1 (k ln x / xⁿ en +∞ → 0) : +∞ (le logarithme l'emporte), k, 1 · v2 (k xⁿ ln x en 0 → 0) : −∞ (ln
  l'emporte), +∞, 1.
- `560effd0` v1 (exposant p − q) : p (exposant recopié), p + q, q − p · v2 (deux cases, −x) : x (signe oublié), 1,
  0 · v3 (double produit ±2) : 0 (double produit oublié), ±1 (le 2 oublié), ∓2 (signe) · v4 (dénominateur eˣ) :
  e²ˣ, e⁻ˣ, e⁻²ˣ.
- `8a28feb1` v1 (facteur a) : −a (signe de h), n (n gardé), a/n (h lui-même) · v3 (exposant ab) : a (b oublié), b
  (a oublié), −ab (signe).
- `97309b20` v1 ((m^q)^(p/q) = mᵖ) : m^q (exposant ignoré), m^(pq) — **deux** : « m » ou « p·m^q/q » égalent la
  réponse pour p = 1 · v2, case 1 (p/q) : p, q/p, (p − q)/q (exposant mis devant) ; case 2 ((p − q)/q) : p/q
  (exposant non baissé), (p + q)/q (+ 1 au lieu de − 1), (p − 1)/q.
- `f68e6a98` v1 (eˣ) : X, e⁻ˣ, ln X.
- `043436d5` v2 (solution perdue : 0 pour x² = ax, −a pour x² = a²) : a (la solution trouvée), l'autre cas (−a
  pour x² = ax, 0 pour x² = a²) — **deux**, pas de troisième erreur réelle.

**`2491dd75` v1–v3 non complétées** (nombre de solutions de f(x) = k lu sur un tableau, ch. 6) : la série ne prend
que v4, qui en a déjà ; et la réponse varie de 0 à 4 selon le tirage, donc tout nombre faux égale la bonne réponse
sur un autre tirage. L'avertissement de `question:specs` reste pour ce modèle, avec cette raison.

## Lot écrit (2026-12-13)

- Phase 0 validée par David (« oui »).
- Générateur `docs/wip/questions/series-tspe-logarithme.py` → `scripts/questions/tspe-series-logarithme/` (N1 carte,
  N2 Cours, N3 Méthode ; `T_SPE`, TSPE-443, nœud croissances comparées). `question:specs` 3/3 importables, sans
  avertissement. Titres absents de la prod ; `create-questions` en simulation : 3 à créer.
- Essai local : 3 brouillons créés en base locale (copie dans le scratchpad) ; aperçus admin (`pnpm voir --compte admin
--chrome`, port 5178) : 0 erreur de console.
- Erreurs prévues de 6 publiés : instantané de prod `scripts/questions/tspe-series-logarithme-publies/`, générateur
  `docs/wip/questions/series-tspe-logarithme-erreurs.py` → `scripts/questions/tspe-series-logarithme-erreurs/`, lot
  `logarithme-erreurs-tspe` ajouté à `update-published-questions.ts`. **42 erreurs**, une spec chacune ;
  `question:specs` 6/6 sans avertissement ; contrôle par script : seuls `expectedErrors` et les specs ajoutées
  changent ; simulation contre la prod : 6 cibles, preuves rouges sur le contenu actuel, aucun arrêt.
- Piège : le juge réécrit une exponentielle seule d'un message (`$e^{x}$`, `$x=e^{X}$`) en `\exponentialE` ; ces
  messages sont reformulés en mots (« l'exponentielle de $x$ »), comme le lot de Tle comp. Les autres messages sont
  écrits sous la forme rendue (`$a - 1$`, `$b n$`).

Écritures en prod, par David, **après le merge de la PR du lot** (#4023, mergée ; worktree `-rangement`) (chemins absolus du worktree) :

```bash
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-tspe-logarithme-rangement/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-tspe-logarithme-rangement/scripts/questions/tspe-series-logarithme --publier
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-tspe-logarithme-rangement/scripts/update-published-questions.ts --lot logarithme-erreurs-tspe --publier
```

## Journal

- 2026-12-13 : chapitre pris (premier non coché du journal d'année), inventaire, composition et page à cocher.
- 2026-12-13 : composition et questions 1 à 5 validées (« je valide ») ; phase 0 du lot proposée.
- 2026-12-13 : phase 0 validée (« oui ») ; 3 neufs et erreurs prévues de 6 publiés écrits et vérifiés ; PR du lot.
- 2026-12-13 : #4023 mergée (une fusion de `main` : conflit sur `update-published-questions.ts`, lots gardés) ; écritures en prod demandées à David.
- 2026-12-13 : David a lancé les deux écritures (3 créés, 6 modifiés, vérifiés en prod) ; ids commités ; migration de
  rangement générée, test vert avec, rouge sans.
- 2026-12-13 : #4027 mergée (migration de rangement) ; `db:migrate` demandé à David.
- 2026-12-13 : `db:migrate` lancé par David (avec la migration de `series-6e-division`, mergée entre-temps) ;
  3 brouillons rangés, vérifié en prod.
- 2026-12-13 : relecture validée (« je valide la relecture ») ; simulation de publication : 3 passent. David lance
  `pnpm tsx scripts/questions/publier-lot.ts --dir /Users/david/Coding/js/ubumaths/scripts/questions/tspe-series-logarithme --publier`.
- 2026-12-13 : 3 neufs publiés par David. Fichier des séries généré : 33 séries, **199** questions (le total de 198
  écrit plus haut était une erreur d'addition ; chaque série a le nombre de sa note validée). Titres du groupe
  « Croissances comparées » : `Term Spé · La fonction logarithme · Croissances comparées · <type>` (« Term Spé ·
  Croissances comparées · Cours / Applications » existent, chapitre de l'exponentielle). Simulation prod : 33 prêtes,
  0 refus, 0 chapitre lié. Essai local (modèle « Logarithme Tle spé (essai) » `10c00000-…-0001`, 3 neufs publiés en
  local, `a6e58402`, `99326dee`, `a1d2cb60` absents en local ôtés de la copie) : 33 enregistrées, rattachées,
  publiées ; relance = 0 écriture ; page du chapitre côté prof : Préparation, 3 parties, bilans, 0 erreur de console.
  David lance :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-tspe-logarithme-fichier/scripts/series/creer-series-chapitre.ts --fichier /Users/david/Coding/js/ubumaths-wt-series-tspe-logarithme-fichier/scripts/series/chapitres/T_SPE-logarithme.json --publier`
- 2026-12-13 : écriture en prod par David (33 enregistrées, 33 rattachées, 0 chapitre lié) ; vérifiée en prod (33
  séries, 0 série typée sans notion ni partie, 1 Préparation) ; ids commités, #4035 mergée. Fin : journal d'année
  (chapitre 7 coché, ligne « Préparations à revoir »), piège versé au skill, rien à verser dans `docs/systeme/`.
  Préparations des niveaux suivants : aucun (la Tle spé est la dernière année).
