# Chantier `series-seconde-information` — séries « Je vérifie que j'ai compris », Information chiffrée (2de)

## Reprendre ici

_Mis à jour le 2026-12-13, après #4033 : chantier clos._

- **État** : clos. 20 séries en prod (19 + 1 de Préparation), rattachées au modèle de chapitre, ids dans
  `scripts/series/chapitres/2-information-chiffree.json` ; ch. 5 coché dans `docs/wip/seconde-progress.md` · **Prochaine
  action** : aucune · **En attente de David** : rien · **Pièges en cours** : modèle de chapitre en `draft`, lié à aucune
  classe · **Worktree / branche** : aucun (retirés par `pr:merger`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Mesurer une hausse ou une baisse : l'information chiffrée »**,
  `35bbd2f5-fc0d-48f7-a1df-c6549c407873`, grades `2`, statut `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée.
- 21 points reliés (ADR 0055) : proportions 2-501 (« Décimaux : numération »), 2-490, 2-364, 2-376 (« calculs de
  pourcentages »), 2-375 (« effectifs et fréquences ») ; comparaisons 2-264, 425, 276, 427, 277, 428 (« comparaison et
  encadrement », Algèbre › Inégalités) ; évolutions 2-365, 366, 367, 377 (« variations en pourcentage »), 2-368, 478,
  378, 379 (« évolutions successives et réciproque ») ; boucle bornée 2-222, 226.
- BO : aucune démonstration ni exemple d'algorithme pour cette partie ; « les élèves doivent distinguer si un
  pourcentage exprime une proportion ou une évolution ».

## Inventaire (prod, publiés, 2026-12-13)

~45 modèles lus variation par variation (export dans le scratchpad) : 2de, 3e, 4e, Tle techno. **Chaque point a au
moins un modèle publié de 2de.** **Aucun Cours** (ni en 2de ni au collège) ; Méthodes : seulement des « quelles
écritures donnent… » à choix multiple (`723c3b0b` 4e, `8dbdf966`, `eb0a9cb2`, `2b2fe947`).
Laissés : `c7840c10` (ranger carrés et cubes → ch. 10), `51f08367` (fractions à 1), `ea999fe0` (démonstration
√(ab) ⩽ (a + b)/2 → ch. 7), indices base 100 (Tle techno), collège sauf la Préparation.

Publiés retenus **sans erreur prévue** sur une case d'écriture (`question:specs`, variations depuis 0) : `afbfa8c6`
(v0, v1), `5ffcde13`, `313ae1a2`, `52516a54` (case 2), `1d25a492` (v0 case 2, v1), `e12e58cb`, `d98aa53a`,
`2562438e`, `e05bb79b`, `de146ac1` (v0), `c4372fd8` (v0, v1), `1c443c35` (v0, v1), `2dec310f`, `36abc642` (v0 à v2),
`7a763528` (v0, v1), `bbd511cb`, `8b59ca4b` (v0, v1), `2ffa6d80` : **19 à compléter**. Écartés pour la même raison
quand d'autres variations les couvrent : v0 à v3 de `23751c95`, v0 à v2 de `5b3bef9f`, v0, v1 de `11f91d46` et de
`d8b9e814`.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-seconde-information-composition.py`](../../wip/questions/series-seconde-information-composition.py)
(19 séries + 1 de Préparation, modèles × quantité, variations, à écrire, notes, questions). Page à cocher, une fiche
par modèle dans l'ordre des séries : https://claude.ai/artifact/1roV6Cqf36BwD9RWJ1zBBb (capacité `db`, page brute de
`page-a-cocher.ts` sur 36 modèles, regroupée par un script jetable du scratchpad).

| Partie      | Groupe                                              | Notion                               | Types                                    |
| ----------- | --------------------------------------------------- | ------------------------------------ | ---------------------------------------- |
| Proportions | Proportions et pourcentages                         | Pourcentages                         | Cours · Méthodes · Applications          |
| Proportions | Pourcentage de pourcentage                          | calculs de pourcentages              | Cours · Applications                     |
| Proportions | —                                                   | Pourcentages                         | Bilan (12)                               |
| Évolutions  | Comparer par une différence ou un rapport           | comparaison et encadrement           | Cours · Méthodes · Applications · Probl. |
| Évolutions  | Variation absolue, coefficient multiplicateur, taux | variations en pourcentage            | Cours · Méthodes · Applications · Probl. |
| Évolutions  | Évolutions successives et réciproque                | évolutions successives et réciproque | Cours · Méthodes · Applications          |
| Évolutions  | Répéter une évolution avec une boucle               | boucle bornée                        | Algorithmes                              |
| Évolutions  | —                                                   | Évolutions                           | Bilan (26)                               |

**14 modèles à écrire** : 4 cartes (proportion ; comparer deux nombres ; évolution d'une grandeur ; évolutions
successives et réciproque), 5 vrai/faux (proportions ; pourcentage de pourcentage ; comparer ; évolution ; évolutions
successives), 1 « proportion ou évolution ? », 4 Méthodes (que calcule-t-on ? ; différence ou rapport ? ; quel calcul
d'évolution ? ; quelle démarche pour des évolutions successives ?). Préparation : « Pourcentages et coefficient
multiplicateur (4e, 3e) » (5 questions).

### Questions posées à David

1. Emprunter `723c3b0b` (4e, « Reconnaître les calculs qui donnent p % de N », en Méthodes), `niveauxAcceptes: ["4"]` ?
   Recommandation : oui.
2. Bilan de la partie Évolutions sous « Évolutions » (le groupe « Comparer » est rangé sous Algèbre › Inégalités, sans
   nœud commun) ? Recommandation : oui.
3. Groupe « Proportions et pourcentages » rangé sous la notion « Pourcentages » (ses points sont sous trois nœuds sans
   nœud commun) ? Recommandation : oui.
4. Série Python « Répéter une évolution avec une boucle » dans la partie Évolutions (aucun bilan ne la reprend) ?
   Recommandation : oui.
5. Préparation : une série du collège, `niveauxPreparation: ["4", "3"]` ? Recommandation : oui.

### Réponse de David (2026-12-13)

« oui », en réponse au message qui reprenait le découpage, la composition et les cinq recommandations : **1. oui**
(`niveauxAcceptes: ["4"]`) ; **2. oui** (bilan des Évolutions sous « Évolutions ») ; **3. oui** (groupe « Proportions et
pourcentages » sous « Pourcentages ») ; **4. oui** (série Python dans la partie Évolutions) ; **5. oui**
(`niveauxPreparation: ["4", "3"]`). Aucun verdict dans la page à cocher : la validation porte sur toute la composition.

## Lot des modèles : phase 0 (proposée le 2026-12-13)

**14 modèles neufs**, en brouillon, `grades: ['2']`, un point de 2de par modèle, rangement = nœud du point. Formes :
**Cours** = 4 cartes à retourner (`courseCard`, chacune un modèle à part, non évaluable), 5 vrai/faux et 1 choix simple ;
**Méthodes** = choix **simple** de la démarche, sans calcul. Aucun neuf n'a de case d'écriture : les erreurs prévues
sont les **pièges** des choix (dits ci-dessous). Chaque variation a un coup de pouce et une correction. Titres distincts
des modèles de la prod. Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Proportions et pourcentages**

1. C1 Carte « Proportion d'une partie dans un tout » : p = n/N, 0 ⩽ p ⩽ 1 ; 3/4 = 0,75 = 75 % ; partie n = p × N ;
   tout N = n ÷ p ; un pourcentage dit une proportion (« 30 % des élèves ») ou une évolution (« + 30 % »). — 2-375
2. C2 Vrai ou faux, 5 var. : une proportion peut dépasser 100 % (faux) ; 0,4 = 4 % (faux) ; 12 élèves sur 48, c'est 25 %
   (vrai) ; si 30 % des élèves sont 60 élèves, il y a 200 élèves (vrai) ; 3/8 = 37,5 % (vrai). ×2 — 2-375
3. M1 « Que calcule-t-on ? » choix simple, 4 var. : partie et tout connus → n/N ; proportion et tout → p × N ; proportion
   et partie → n ÷ p ; 40 % internes, 25 % des internes en 2de → 0,4 × 0,25. Pièges : N ÷ n, p × n, 40 % + 25 %. ×3 — 2-490

**B. Pourcentage de pourcentage**

4. C3 Vrai ou faux, 5 var. : 50 % de 40 % = 20 % (vrai) ; 50 % de 40 % = 90 % (faux) ; 10 % de 10 % = 1 % (vrai) ; « 20 %
   des filles sont internes, donc 20 % des élèves sont des filles internes » (faux) ; la proportion d'une partie d'une
   partie est le produit des proportions (vrai). ×2 — 2-364

**C. Comparer par une différence ou un rapport**

5. C4 Carte « Comparer deux nombres » : a − b > 0 ⇔ a > b ; pour a, b > 0, a/b > 1 ⇔ a > b ; la différence dit « combien
   de plus », le rapport « combien de fois plus » ; a/b = 1,2 : a est 20 % plus grand que b. — 2-425
6. C5 Vrai ou faux, 5 var. : a − b = 3 donc a est 3 fois plus grand que b (faux) ; a/b = 0,8, a, b > 0, donc a < b (vrai) ;
   a/b > 1 donc a > b quels que soient a et b (faux, b < 0) ; a/b = 1,5 : a est 50 % plus grand que b (vrai) ; a − b < 0
   donc a < b (vrai). ×2 — 2-428
7. M2 « Différence ou rapport ? » choix simple, 5 var. : « combien d'euros de plus ? » → différence ; « combien de fois
   plus d'habitants ? » → rapport ; comparer 7/9 et 5/6 → différence ; 3 × 10⁸ et 4 × 10⁹ → rapport ; x² + 9 et 6x →
   différence ((x − 3)²). Pièges : rapport pour « de plus », différence pour « fois plus », rapport de nombres de signe
   inconnu. ×3 — 2-427

**D. Variation absolue, coefficient multiplicateur, taux**

8. C6 Carte « Évolution d'une grandeur » : de V₁ à V₂ : variation absolue V₂ − V₁, coefficient V₂/V₁, taux
   (V₂ − V₁)/V₁ ; coefficient = 1 + taux ; +5 % = × 1,05, −5 % = × 0,95 ; hausse ⇔ coefficient > 1. — 2-366
9. C7 Vrai ou faux, 5 var. : +150 % multiplie par 2,5 (vrai) ; une baisse de 120 % est possible (faux) ; × 0,3 = −30 %
   (faux) ; taux −20 % → coefficient 0,8 (vrai) ; doubler = +200 % (faux). ×2 — 2-366
10. C8 « Proportion ou évolution ? » choix simple, 4 var. : « 30 % des élèves sont internes » → proportion ; « les prix
    ont augmenté de 3 % » → évolution ; « la part des filles est de 52 % » → proportion ; « le nombre d'abonnés a baissé
    de 12 % » → évolution. ×1 — 2-367
11. M3 « Quel calcul ? » choix simple, 4 var. : V₁ et t → V₁ × (1 + t) ; V₂ et t → V₂ ÷ (1 + t) ; V₁ et V₂ →
    (V₂ − V₁)/V₁ ; « le prix a doublé » → t = 100 %. Pièges : V₁ = V₂ × (1 − t), diviser par V₂, t = V₂ − V₁. ×3 — 2-377

**E. Évolutions successives et réciproque**

12. C9 Carte « Évolutions successives et réciproque » : coefficients c₁ puis c₂ → c₁ × c₂ ; réciproque → 1/c ; + t % puis
    − t % ne ramène pas au départ ; −20 % se compense par +25 %. — 2-368
13. C10 Vrai ou faux, 5 var. : +10 % puis +20 % = +30 % (faux) ; +50 % puis −50 % ramène au départ (faux) ; −20 % puis
    +25 % ramène au départ (vrai) ; coefficient global = produit (vrai) ; réciproque de +10 % = −10 % (faux). ×2 — 2-378
14. M4 « Quelle démarche ? » choix simple, 4 var. : taux global → multiplier les coefficients ; taux qui ramène au départ →
    inverse du coefficient ; n hausses de t % → (1 + t)ⁿ ; second taux connaissant le global et le premier → diviser les
    coefficients. Pièges : ajouter les taux, l'opposé du taux, n × t. ×2 — 2-379

Bilans : chaque neuf évaluable y entre une fois : partie 1 → C2, M1, C3 ; partie 2 → C5, M2, C7, C8, M3, C10, M4.

**Publiés à compléter (18 ; « 19 » plus haut était une erreur de compte)** : erreurs prévues sur leurs cases d'écriture (export, puis `update-published-questions.ts`
lancé par David). Variations depuis 0. Les cases à choix n'en demandent pas. Une erreur qui vaut la réponse pour un
tirage est retirée ou bornée par condition, et dite au journal.

- `afbfa8c6` v0 → n × p₁ % (second pourcentage oublié), n × p₂ %, n × (p₁ + p₂) % ; v1 → p₁ + p₂ + p₃ (ajoutés),
  p₂ × p₃ % (p₁ oublié).
- `5ffcde13` v0 → prix B − prix A (ordre), −g × h (inscription oubliée), f − b × h (tarif horaire de A oublié) ; v1 →
  distance de Tom − distance de Léa, t − tom (un seul tour), n × t (rien soustrait).
- `313ae1a2` v0, v1 → 20/r (rapport renversé), (r − 20) × w (la différence au lieu du rapport).
- `52516a54` v0 case 2 → y − 10d (sens inversé), 10d (la différence seule) ; v1 case 2 → s − d, d.
- `1d25a492` v0 case 2 → q (le rapport × 100), |q − 100|/100 (taux en écriture décimale) ; v1 → m (le coefficient lu
  en pourcentage), (m − 100)/100.
- `e12e58cb` → a/100 (taux seul), 1 + a (pourcentage non divisé), 1 − a/100 (baisse).
- `d98aa53a` → a/100 (taux seul), 1 + a/100 (hausse), 1 − a (non divisé) ; a/100 vaut la réponse pour a = 50.
- `2562438e` → (100 + a) % (coefficient × 100), a/100 (écriture décimale), −a %.
- `e05bb79b` → (100 − a) % (coefficient × 100), 1 − a/100 (coefficient recopié).
- `de146ac1` v0 → v₁ − v₂ (ordre), v₂ (valeur finale).
- `c4372fd8` v0 → v × t/100 (la hausse seule), v + t (pourcentage ajouté en euros), v × (1 − t/100) ; v1 → v × t/100,
  v − t, v × (1 + t/100).
- `1c443c35` v0 → p × (1 − t/100) (retirer t % du prix final), p − t ; v1 → p × (1 + t/100), p + t.
- `2dec310f` v0 → c₁ + c₂, c₁ + c₂ − 1 (taux ajoutés) ; v1 → global − c₁, global × c₁.
- `36abc642` v0 à v2 case 1 → 1 + (a ∓ b)/100 (taux ajoutés), c₁ + c₂ ; case 2 → a ∓ b (taux ajoutés), coefficient − 1
  (taux en écriture décimale), coefficient × 100.
- `7a763528` v0, v1 → 1 − t/100 (l'opposé du taux), 1 + t/100 (coefficient recopié).
- `bbd511cb` v0, v2 → −t % (l'opposé), t % ; v1 → −t %, t %.
- `8b59ca4b` v0, v1 → 1 ± n × t/100 (taux multiplié par n), n × (1 ± t/100), (1 ± t)ⁿ.
- `2ffa6d80` v0 → range(n) compris jusqu'à n (n(n + 1)/2, k(n + 1)), un tour de moins ; v1 → a × qⁿ⁻¹, a × qⁿ⁺¹,
  a × q × n.

Préparation : ses modèles du collège retenus ont déjà leurs erreurs prévues (variations choisies pour cela).

## Journal

- 2026-12-13 : chapitre retrouvé, 21 points relevés, ~45 modèles lus ; découpage et composition publiés sur une seule
  page.
- 2026-12-13 : découpage et composition validés par David (« oui ») ; phase 0 du lot proposée.
- 2026-12-13 : phase 0 du lot validée (« oui ») ; worktree ouvert.
- 2026-12-13 : lot écrit. **14 neufs** (`docs/wip/questions/series-seconde-information.py`
  → `scripts/questions/2-series-information/`) : specs vertes, aucun avertissement ; simulation contre la prod : 14 à
  créer, 0 homonyme ; essai en base locale (copie) : 14 brouillons, aperçu admin de M1 et C6 vu sur iPhone (`pnpm voir`),
  0 erreur de console (verso de la carte en miroir : artefact connu de la capture WebKit). **18 publiés**
  (`docs/wip/questions/series-seconde-information-publies.py` →
  `scripts/questions/2-series-information-publies/`, lot `series-2de-information` de `update-published-questions.ts`) :
  80 erreurs prévues, specs vertes (50 tirages par variation), simulation : 18 cibles, preuves rouges sur le contenu
  actuel. Écarts à la phase 0 (une erreur qui peut valoir la réponse n'est pas retenue) : `d98aa53a` sans a/100 (vaut
  la réponse pour a = 50) ; `2562438e` sans a/100 (0,34 = 34 % : même valeur, jugée « forme ») ; `e05bb79b` une seule
  erreur ((100 − a) %, le coefficient recopié vaut la même valeur) ; `1d25a492` v0 sans « q » (vaut la réponse pour
  q = 50), v1 « m/100 » (coefficient recopié) au lieu de « (m − 100)/100 » ; `2dec310f` v0 sans c₁ + c₂ (vaut la
  réponse pour 2 et 2), v1 « global − c₁ + 1 » au lieu de « global − c₁ » (même raison) ; `36abc642` case 2 sans
  « coefficient − 1 » (vaut 0 quand le global est nul : + 25 % puis − 20 %) ; `afbfa8c6` v1 a une troisième erreur
  (dernier pourcentage oublié). PR #4025.

- 2026-12-13 : #4025 mergée (un conflit avec `main` sur la liste des lots, résolu en gardant les deux).

Écritures en prod, par David, après le merge de #4025 (depuis le dépôt principal à jour) :

```bash
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-seconde-information-rangement/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-seconde-information-rangement/scripts/questions/2-series-information --publier
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-seconde-information-rangement/scripts/update-published-questions.ts --lot series-2de-information --publier
```

- 2026-12-13 : David a créé les 14 brouillons (create-questions) et mis à jour les 18 publiés (18 modifiés, relus
  conformes ; `expectedErrors` présents sur les 18 en prod). Ids commités sur la branche de rangement ; migration
  `20261213202221_questions_2de_information_rangement_tags.sql` : test 600 verts avec, 5 échecs sans.
- 2026-12-13 : `security-auditor` sans finding bloquant (corps identique à la migration sœur du cercle de 6e) ;
  #4026 mergée (3 timeouts d'outillage hors sujet, job relancé) ; `migration list --linked` : seule
  `20261213202221` en attente.
- 2026-12-13 : `db:migrate` lancé par David ; en prod, les 14 brouillons sont rangés et tagués comme prévu. Relecture
  demandée à David.
- 2026-12-13 : relecture validée par David (« je valide »). Simulation de `publier-lot` : 14 brouillons passent le
  contrôle. Publication à lancer par David :
  `pnpm tsx scripts/questions/publier-lot.ts --dir scripts/questions/2-series-information --publier`
- 2026-12-13 : `publier-lot --publier` par David : 14/14 publiés. Fichier des séries généré
  (`docs/wip/questions/series-seconde-information-fichier.py`) : simulation contre la prod, 20 séries prêtes, 0 lié.
  Essai local (modèle « Information chiffrée 2de (essai) » `1f0c0000…`, classe Seconde Locale ; brouillons publiés en
  local ; `45c55dcc` absent en local, ôté de la copie) : 20 enregistrées, rattachées, publiées ; relance = 0 écriture ;
  vu côté prof (iPhone, `pnpm voir`) : Préparation, deux parties, groupes, bilans en fin de partie, 0 erreur de console.
  Écriture en prod, par David :
  `pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-seconde-information/scripts/series/creer-series-chapitre.ts --fichier /Users/david/Coding/js/ubumaths-wt-series-seconde-information/scripts/series/chapitres/2-information-chiffree.json --publier`
- 2026-12-13 : `creer-series-chapitre --publier` lancé par David : 20 enregistrées, 20 rattachées, 0 publication
  (0 chapitre lié). Vérifié en prod : 20 séries, 20 rattachements au modèle, aucune sans notion ni partie, 1 en section
  Préparation. #4033 mergée (fichier, ids, piège `docker exec -i` ajouté au skill). Aucune ligne « Préparations à
  revoir » des niveaux suivants n'attendait ce chapitre. Chantier clos, journal archivé.
