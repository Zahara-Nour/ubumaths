# Chantier `series-5e-relatifs-calculs` — séries « Je vérifie que j'ai compris », Addition et soustraction des relatifs (5e)

## Reprendre ici

_Mis à jour le 2026-12-19, chantier clos._

- **État** : clos. 21 modèles publiés, 17 séries en prod (`5-relatifs-calculs.json`, #4287) ; Préparations de 4e
  (ch. 1) complétées des cartes de 5e · **Prochaine action** : aucune · **En attente de David** : rien ·
  **Pièges en cours** : 0 chapitre de classe lié · **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Calculer sous zéro : additionner et soustraire des relatifs »**,
  `14fc8659-c9c9-4a82-8028-5a3627fb067c`, grades `5`, `draft`, six sections dont « Préparation ». Chapitres de classe
  liés : **0**. Aucune série rattachée.
- 7 points reliés. Arbre (`curriculum_points.node_id`) : 5-018, 5-019 → « sommes » ; 5-020 → « différences » ;
  5-021, 5-022, 5-023 → « sommes algébriques » ; 5-024 → « Relatifs : calculs » (notion, parent des trois).
- BO : ni démonstration, ni algorithme, ni approfondissement ; prolongement historique (Brahmagupta). Automatismes
  (additionner, soustraire des décimaux ; addition à trou par une soustraction) → Préparation.

## Inventaire (prod, publiés, 2026-12-19)

28 modèles publiés sur les quatre nœuds, tous exportés et lus variation par variation (`question:specs --file`,
28/28 code 0, specs vertes ; tirages des expressions générées : entiers de 1 à 9). 22 de 5e, 6 de 4e (enchaînements
avec produits et quotients, opposés). **Aucun Cours ni Méthode de 5e** ; décimaux presque absents (d5d1f676 et les
demis de 5b53b1be seulement).

| Nœud               | Modèles publiés de 5e (id8)                                                                         |
| ------------------ | --------------------------------------------------------------------------------------------------- |
| sommes             | 32469cec, 31144f5f, 3c0464a3, fd2c3e4b, b896b6ce, 6e44d741, b92b4b51, d5d1f676                      |
| différences        | 1b866448, 1d41e370, 26cfe6ef, a7ba721b, 0a34e472, 347eb0d0, db4f1dde, 5b53b1be (ces trois : + et −) |
| sommes algébriques | 7f9d7df5, 8c7942e4, abc5d417                                                                        |
| Relatifs : calculs | 469f1c9d, 0b491d0e                                                                                  |

4e (non empruntés) : 9f2b3bdf, a4b9d310, 003813b8, 50d4e1d8, bd299659, 0726bbf4, 92be516e.

**Erreurs prévues** : retenus sans erreur prévue : 0b491d0e, 1b866448, 26cfe6ef, 31144f5f, 347eb0d0, 3c0464a3,
469f1c9d, 5b53b1be, abc5d417, b896b6ce, d5d1f676, et 6661b9ae (Préparation, CM2). Choix sans case à saisie :
6e44d741, 7f9d7df5.

Préparation (6e, CM2) : e5f7989a (carte), a8565b30, b586bdf8, 4b0b03b7, 7d57fb3b, 6a16303a, 6661b9ae.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-5e-relatifs-calculs-composition.py`](../../wip/questions/series-5e-relatifs-calculs-composition.py)
(totaux par script). Page à cocher : https://claude.ai/artifact/GVfHRUCwgphSVNZeeMvgpa (capacité `db`).

| Partie                       | Groupes (rangement) · types                                                                                                                                                                                                   | Séries | À écrire |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Additionner et soustraire | Additionner deux relatifs (sommes) C M A · Additionner plusieurs relatifs (sommes) M A · Soustraire un relatif (différences) C M A · Bilan (Relatifs : calculs, 15)                                                           | 9      | 12       |
| 2. Enchaîner les calculs     | Parenthèses et écriture simplifiée (sommes algébriques) C M A · Enchaîner additions et soustractions (sommes algébriques) M A · Calculer des écarts et des variations (Relatifs : calculs) P · Bilan (Relatifs : calculs, 14) | 7      | 9        |
| Préparation                  | Additionner et soustraire des décimaux en 6e : e5f7989a (carte), a8565b30 ×2, b586bdf8 ×2 (v0, v1), 4b0b03b7 ×2 (v0, v1), 7d57fb3b, 6a16303a, 6661b9ae (CM2)                                                                  | 1      | 0        |

16 séries typées + 1 de Préparation, **108 questions + 3 cartes** dans le bloc (compte du script) ; Préparation 9
questions + 1 carte. **21 modèles à écrire** (`grades: ['5']`) : 3 cartes, 3 vrai/faux, 8 Méthodes, 5 Applications
en décimaux, 2 Problèmes (solde d'un compte, dates avant notre ère). Chaque groupe a un nom de groupe. 6e44d741
(signe d'une somme) placé en Méthodes : première étape de la méthode, sans calcul. Écartés : 0a34e472, db4f1dde
(doublons de 347eb0d0), fd2c3e4b, a7ba721b (couverts par 3c0464a3, 26cfe6ef), les 6 de 4e.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Additionner et soustraire des décimaux en 6e », `niveauxPreparation: ["6", "CM2"]` ?
   Recommandation : oui.
3. Erreurs prévues des 12 modèles publiés repris qui n'en ont pas (11 du bloc + 6661b9ae de la Préparation) : dans ce
   chantier, phase 0 à part ? Recommandation : oui.

### Réponse de David (2026-12-19)

« oui », en réponse au message qui reprenait la composition et les trois recommandations : composition validée ;
**2. oui** (`niveauxPreparation: ["6", "CM2"]`) ; **3. oui** (erreurs prévues des 12 modèles repris dans ce chantier,
phase 0 à part).

## Lot des modèles : phase 0 (proposée le 2026-12-19)

21 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle, rangement = nœud du point (vérifié en
prod : 5-018, 5-019 sur « sommes » ; 5-020 sur « différences » ; 5-021 à 5-023 sur « sommes algébriques » ; 5-024 sur
la notion « Relatifs : calculs »). Formes : **Cours** = 3 cartes (`courseCard`, chacune un modèle à part, non
évaluable) et 3 vrai/faux ; **Méthodes** = choix **simple**, sans calcul, ou étapes à ranger ; Applications et
Problèmes à saisie. Chaque variation a un coup de pouce. Énoncés selon
[enonces-redaction.md](../../pratiques/enonces-redaction.md) : phrase à trou, consigne commune en `exerciseInstruction`
(`Calcule.`, `Complète.`), formules dans la ligne (`$$…$$` seule ou en fin de phrase). Décimaux à une ou deux
décimales, tirés distincts ; aucune variable `e` ni `i`. Titres grepés en prod le 2026-12-19 : aucun pris. Erreurs
prévues : trois par case à saisie (moins quand une autre ne serait pas une vraie erreur d'élève, dit au modèle),
parcourues par script sur tous les tirages (aucune égale à la réponse, aucune égale à une autre de la case ; sinon garde
`{{if}}`). Les choix n'en reçoivent pas : le piège de chaque option va dans la correction. Question d'accès : personne
ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Additionner deux relatifs** (« sommes »)

1. C1 « Cours : additionner deux nombres relatifs », carte : mêmes signes → on ajoute les distances à zéro et on garde
   le signe ($(-3) + (-5) = -8$) ; signes contraires → on soustrait les distances à zéro et on prend le signe de celui
   qui a la plus grande ($(-7{,}5) + 3{,}2 = -4{,}3$) ; deux opposés ont pour somme 0. (5-018)
2. C2 « Cours : vrai ou faux sur la somme de deux relatifs », 4 var. : « la somme de deux négatifs est négative »
   (vrai) ; « la somme d'un positif et d'un négatif est toujours négative » (faux) ; « $(-a) + b$ a le signe de celui
   qui a la plus grande distance à zéro » (vrai) ; « $(-a) + (-b) = a + b$ » (faux), nombres tirés. (5-018)
3. M1 « Méthode : additionner deux relatifs, que fait-on ? », choix simple, 3 var. ($(-a{,}b) + c{,}d$, le négatif
   plus loin de 0 ; le positif plus loin ; deux négatifs) : la bonne démarche (soustraire les distances et prendre le
   signe de la plus grande ; ou ajouter les distances et garder le signe −) ; pièges : l'autre opération sur les
   distances, le signe +, le signe du premier nombre. (5-018)
4. M2 « Méthode : les étapes pour additionner deux relatifs », 3 étapes à ranger (comparer les distances à zéro ;
   soustraire la plus petite de la plus grande ; mettre le signe de celui qui a la plus grande distance), 2 var.
   (décimaux tirés). (5-018)
5. A1 « Additionner deux décimaux relatifs », `Calcule.`, 3 var. : $(-x) + y$ ; $x + (-y)$ ; $(-x) + (-y)$.
   Erreurs prévues : v0 et v1 → $-(x + y)$ ou $x + y$ (distances ajoutées), l'opposé de la réponse (signe du mauvais
   nombre), $x + y$ sans signe (signes oubliés) ; v2 → $x + y$ (signe oublié), $-|x - y|$ et $|x - y|$ (distances
   soustraites). (5-018)

**B. Additionner plusieurs relatifs** (« sommes »)

6. M3 « Méthode : quel regroupement pour additionner plusieurs relatifs ? », choix simple, 2 var. ($(-a) + b + a +
   (-c)$ : les deux opposés ; $a + (-b) + c + (-d)$ : les positifs ensemble et les négatifs ensemble) ; pièges : de
   gauche à droite deux par deux, les deux premiers, les deux plus grands. (5-019)
7. A2 « Additionner cinq relatifs en regroupant », `Calcule.`, 2 var. : cinq entiers relatifs dont deux opposés ; cinq
   décimaux à une décimale. Erreurs prévues : somme des distances à zéro (signes perdus) ; opposé de la réponse ;
   somme des seuls positifs. (5-019)

**C. Soustraire un relatif** (« différences »)

8. C3 « Cours : soustraire un nombre relatif », carte : soustraire un nombre, c'est ajouter son opposé ; $a - b = a +
   (-b)$ ; $3 - 8 = 3 + (-8) = -5$ ; $(-2) - (-6) = (-2) + 6 = 4$. (5-020)
9. C4 « Cours : vrai ou faux sur la soustraction des relatifs », 4 var. : « soustraire $-a$, c'est ajouter $a$ »
   (vrai) ; « $b - (-a) = b - a$ » (faux) ; « $a - b = b - a$ » (faux) ; « $(-a) - b$ est négatif » (vrai), nombres
   tirés. (5-020)
10. M4 « Méthode : soustraire un relatif, que fait-on d'abord ? », choix simple, 2 var. ($(-a) - (-b)$ ; $a - b$ avec
    $b > a$) : remplacer la soustraction par l'addition de l'opposé ; pièges : soustraire les distances à zéro,
    changer le signe du premier nombre, enlever les parenthèses sans rien changer. (5-020)
11. M5 « Méthode : les étapes pour soustraire un relatif », 3 étapes à ranger (écrire l'addition de l'opposé ; comparer
    les distances à zéro ; calculer la somme), 2 var. (5-020)
12. A3 « Soustraire deux décimaux relatifs », `Calcule.`, 3 var. : $x - (-y)$ ; $(-x) - y$ ; $x - y$ avec $y > x$.
    Erreurs prévues : v0 → $x - y$ (« − (−) » gardé en −), $-(x + y)$, $y - x$ ; v1 → $y - x$ ou $x - y$ selon le
    tirage (on ajoute $y$ au lieu de l'enlever), $x + y$ (signe oublié), l'écart des deux ; v2 → $y - x$ (ordre
    inversé), $x + y$, $-(x + y)$. (5-020)

**D. Parenthèses et écriture simplifiée** (« sommes algébriques »)

13. C5 « Cours : parenthèses et écriture simplifiée », carte : parenthèses indispensables quand deux signes se suivent
    ($5 + (-3)$) ; en tête, $-3 + 5$ s'écrit sans parenthèses ; $5 + (-3) = 5 - 3$ et $5 - (-3) = 5 + 3$ ; $5 - 3 + 2$
    se lit comme la somme $5 + (-3) + 2$. (5-021)
14. C6 « Cours : vrai ou faux sur les parenthèses et les doubles signes », 4 var. : « on peut écrire $a + -b$ » (faux) ;
    « $a - (-b) = a + b$ » (vrai) ; « $a + (-b) = a - b$ » (vrai) ; « dans $(-a) + b$, les parenthèses sont
    indispensables » (faux). (5-021)
15. M6 « Méthode : supprimer les doubles signes », choix simple, 2 var. ($a - (-b) + (-c)$ ; $(-a) + (-b) - (-c)$) : la
    bonne écriture simplifiée ; pièges : les deux signes gardés, un seul double signe changé, tout en +. (5-022)
16. A4 « Écrire une suite de calculs comme une somme de relatifs », `Complète.` ($a - b + c - d = ?$, une case
    expression), 2 var. (premier terme positif ; négatif). Erreurs prévues : $a + b + c + d$ (signes perdus) ;
    $a + (-b) + c + d$ (un signe − oublié) ; $a + (-b) + (-c) + (-d)$ (signe d'un terme positif changé). (5-022)

**E. Enchaîner additions et soustractions** (« sommes algébriques »)

17. M7 « Méthode : repérer les termes d'une somme algébrique », choix simple, 2 var. (« Dans $a - b + c - d$, les termes
    sont… ») : $a$, $-b$, $c$, $-d$ ; pièges : $a$, $b$, $c$, $d$ ; $a$, $-b$, $-c$, $-d$ ; on ne peut pas le dire sans
    parenthèses. (5-023)
18. M8 « Méthode : les étapes pour enchaîner additions et soustractions », 4 étapes à ranger (lire la somme
    $a + (-b) + c + (-d)$ ; ajouter les termes positifs ; ajouter les termes négatifs ; additionner les deux
    résultats), 2 var. (5-023)
19. A5 « Enchaîner additions et soustractions de décimaux relatifs », `Calcule.`, 3 var. : $x - y + z$ ; $-x + n - y$ ;
    $n - (-x) + y$ (décimaux tirés). Erreurs prévues : calcul de droite à gauche (ex. $x - (y + z)$) ; un signe perdu ;
    opposé de la réponse. (5-023)

**F. Calculer des écarts et des variations** (« Relatifs : calculs »)

20. P1 « Problème : le solde d'un compte », `Complète.`, 2 var. : solde de $-x$ €, une dépense de $y$ €, puis un dépôt
    de $z$ € → nouveau solde ; un solde passe de $-x$ € à $y$ € → de combien a-t-il augmenté ? Erreurs prévues : v0 →
    $x - y + z$ (signe du solde oublié), $-x + y + z$ (dépense ajoutée), $-x - y - z$ (dépôt retiré) ; v1 → $y - x$
    (différence des distances), $x$, $-(x + y)$. (5-024)
21. P2 « Problème : dates avant notre ère », `Complète.`, 2 var. : une personne née en $-a$, morte en $-b$ → âge ; un
    monument construit en $-a$, détruit en $-b$ → durée. Les deux dates restent avant notre ère (pas de piège de
    l'année 0, hors programme). Erreurs prévues : $a + b$ (distances ajoutées) ; $b - a$ (négatif). Deux seulement : une
    troisième ne serait pas une vraie erreur d'élève. (5-024)

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-19)

12 modèles repris, toutes les cases sans erreur prévue. Message au tutoiement et spec `incorrect` par erreur ;
parcourues par script sur tous les tirages (garde `{{if}}` si une erreur tombe sur la réponse ou sur une autre erreur).
Ensuite : export, `update-published-questions.ts` en simulation, lancé par David. Messages sur le modèle de ceux de
32469cec et 1d41e370 (déjà publiés).

- **0b491d0e** écart de températures : v0 ($-a$, $b$ → $a + b$) : $b - a$ (signe de $-a$ oublié), $-(a + b)$ ; v1
  ($-a$, $-b$ → $a - b$) : $a + b$ (distances ajoutées), $-(a - b)$ ; v2 (décimaux, comme v0). 2 par case.
  **Défaut relevé (faux : la variation a déjà `conditions: ["b<a"]`)** : v1 tire $a$ de 3 à 20 et $b$ de 1 à 19 sans contrainte, donc l'écart attendu $a - b$ est négatif
  ou nul quand $b \geqslant a$ (lu sur 600 tirages). Correction proposée dans le même lot : $b$ de 1 à $a - 1$.
- **1b866448** réécrire en addition : v0 $(-a) - (-b)$ → $-a + (-b)$ (signe du nombre soustrait gardé), $a + b$ ; v1
  $a - (-b)$ → $a + (-b)$, $-a + b$ ; v2 $a - b$ → $a + b$, $-a + b$ ; v3 $(-a) - b$ → $-a + b$, $a + (-b)$. 2 par
  case.
- **26cfe6ef** $a - (a + b) = -b$ : $b$ (signe oublié) ; $2a + b$ (distances ajoutées). 2.
- **31144f5f** $(-a) + (-b)$ : $a + b$ (signe oublié) ; $-|a - b|$ et $|a - b|$ (distances soustraites, gardées
  pour $a = b$). 3.
- **347eb0d0** droite graduée : v0 $-a + b$ → comme 32469cec ; v1 $(-a) - b$ → $b - a$, $a + b$, $a - b$ ; v2 $a - b$
  ($b > a$) → $b - a$ (ordre inversé), $a + b$, $-(a + b)$. 3 par case.
- **3c0464a3** $(-a) + (a + b) = b$ : $-b$ ; $2a + b$ ; $-(2a + b)$. 3.
- **469f1c9d** température et altitude : v0, v2 ($-a$ puis $+b$) → $a + b$, $-(a + b)$, $a - b$ ; v1 ($a$ puis $-b$) →
  $a + b$, $b - a$, $-(a + b)$ ; v3 ($-a$ puis $-b$) → $b - a$, $a - b$, $a + b$. Gardes pour $a = b$. 3 par case.
- **5b53b1be** droite graduée en demis : comme 347eb0d0, en décimaux. 3 par case.
- **abc5d417** quatre relatifs tirés avec leur signe : somme des distances à zéro ; opposé de la réponse (gardé pour 0) ;
  dernier terme pris avec le mauvais signe. 3.
- **b896b6ce** deux opposés : $-2a$ ; $2a$. 2 (une troisième ne serait pas une vraie erreur).
- **d5d1f676** décimaux : v0 $-x + y - z$ → $x + y + z$, $-(x + y + z)$, l'opposé de la réponse ; v1 $-x + y + x - z$
  → $y + z$, $-y + z$ (ou l'opposé), $2x + y - z$. 3 par case.
- **6661b9ae** (Préparation, CM2) addition à trou $n + ? = s$ : $n + s$ (addition au lieu de soustraction) ; $s$ (le
  total recopié). 2.

### Question posée à David

Les deux phases 0 (21 modèles neufs ; erreurs prévues des 12 modèles repris, avec la correction du tirage de 0b491d0e
v1) : oui ? Recommandation : oui.

### Réponse de David (2026-12-19)

« oui » : les deux phases 0 validées telles quelles, avec la correction du tirage de 0b491d0e v1.

## Erreurs prévues des modèles publiés : écriture (2026-12-19)

- Générateur `docs/wip/questions/series-5e-relatifs-calculs-erreurs.py`, instantané
  `scripts/questions/5e-series-relatifs-calculs-publies/` → `scripts/questions/5e-series-relatifs-calculs-erreurs/` :
  12 modèles, **67** erreurs prévues, une spec `incorrect` par erreur ; lot `relatifs-calculs-erreurs-5`.
- **0b491d0e v1 laissé tel quel** : le « défaut » de la phase 0 n'existe pas, la variation porte déjà
  `conditions: ["b<a"]` en prod (mon résumé des variations n'affichait pas les conditions ; relu le 2026-12-19).
- Vérifié : tous les tirages parcourus (1 163 351), gardes `{{if}}` sur 1b866448, 31144f5f, 347eb0d0, 469f1c9d,
  abc5d417, d5d1f676 (doublon inerte d'une autre erreur de la case) ; `question:specs` 12/12 code 0, plus aucun
  « aucune erreur prévue » (rejoué par la session) ; seuls `expectedErrors` et les specs ajoutées changent ;
  simulation `update-published-questions` : 12 cibles, 67 specs rouges sur le contenu actuel, vertes sur le nouveau.

## Lot des modèles : écriture (2026-12-19)

- Générateur `docs/wip/questions/series-5e-relatifs-calculs.py` → `scripts/questions/5e-series-relatifs-calculs/` :
  **21** modèles, `grades: ['5']`, brouillons, `intent` course/method (rien pour A1 à A5, P1, P2), rangement = nœud du
  point.
- Vérifié : 1 413 453 cases parcourues (toutes les saisies, tous les tirages ; A2 v1 par classes de sommes) : aucune
  erreur égale à la réponse, aucune paire d'erreurs égales, aucune réponse nulle ; `question:specs` 21/21 code 0, specs
  vertes, aucun « aucune erreur prévue » (rejoué par la session) ; simulation `create-questions` : 21 à créer, 0 déjà
  en base.
- Ordres affichés (`ranger-attendus.ts`) : M2, M5 `['2', '0', '1']` (v0, v1) ; M8 `['3', '0', '1', '2']` (v0, v1).
- A4 : `requiredForm: 'additionOnly'` et `constraints.signs: 'off'`, comme 1b866448 ; specs : résultat calculé et
  recopie refusés (`bad_form`), `(-4)+…` en tête jugé perfectible (`brackets`).
- Écarts à la phase 0 : A4 sans `Complète.` (l'énoncé dit la forme exigée : « Écris ce calcul comme une somme de
  nombres relatifs, sans le calculer. ») ; M3 : piège « les deux plus grands » → « les deux nombres les plus loin de
  zéro » (en v1, les deux plus grands sont la bonne réponse) ; M4 v1 : piège « enlever les parenthèses » → « le calcul
  est impossible » (pas de parenthèses dans $a - b$) ; M8 : « ajouter les positifs / les négatifs » pouvaient
  s'échanger, devenus « regrouper ; calculer chaque groupe » ; C6 v0 écrit `${{a}} + {-}{{b}}$` (le moteur réécrivait
  `a + -b` en `a + (-b)`) ; M2 : dernière étape « écrire le résultat avec le signe… » (soustraire et mettre le signe
  pouvaient s'échanger) ; P1 v1 : l'erreur « remontée jusqu'à zéro seulement » ($x$) remplacée par « nouveau solde
  recopié » ($y$), plus vraisemblable.

## Rangement en prod (2026-12-19)

- PR du lot #4281 mergée (2026-12-19, 09:49 UTC). Worktree de rangement `series-5e-relatifs-calculs-rangement`.
- `create-questions --publier` lancé par David : 21 brouillons créés, ids écrits dans les fichiers (branche de
  rangement).
- `migration-rangement.ts --nom 5_series_relatifs_calculs` →
  `20261219101656_questions_5_series_relatifs_calculs_rangement_tags.sql` + fixture : 21 rangés ; test
  `migrations-rangement-tags` vert avec, **rouge sans** (5 échecs ; fichier écarté puis remis, à l'identique).
- `security-auditor` : aucun finding bloquant (21 ids seulement, gabarit identique au lot des relatifs, statut et
  `updated_at` inchangés, rollback gardé). Question d'accès : personne ne lit rien de neuf, personne ne perd d'accès.
- #4285 mergée (10:28 UTC). Migrations en attente en prod : seule la nôtre (`db push --dry-run`). `db:migrate` lancé
  par David : appliquée. Vérifié en prod : 21 brouillons rangés (sommes 7, différences 5, sommes algébriques 7,
  Relatifs : calculs 2), tags 5-018 à 5-024.
- `update-published --lot relatifs-calculs-erreurs-5 --publier` (David) : 12/12 ; simulation relancée : 12
  « identique ».

## Fichier des séries (2026-12-19)

- Générateur `docs/wip/questions/series-5e-relatifs-calculs-fichier.py` → `scripts/series/chapitres/5-relatifs-calculs.json` :
  17 séries (16 typées + Préparation), 121 items (108 questions + 3 cartes dans le bloc, 9 + 1 carte en Préparation).
  Ids des 24 modèles repris et des 4 nœuds lus en prod (lecture seule) : tous publiés. Carte e5f7989a : `quantity: 1`.
- Simulation contre la prod : 17 « à créer », 0 chapitre lié ; 34 refus, tous « pas publié (draft) » sur les 21
  brouillons (aucun refus de niveau).
- Essai local : copie du lot sans ids (scratchpad) créée en local (21 modèles, publiés en SQL, base locale seulement) ;
  modèle « Relatifs : calculs 5e (essai) » (`5e5e0000-…-0031`, prof local) lié à un chapitre de 6B West Bay
  (`…-0032`), Préparation du modèle `…-0033`. 17 enregistrées, 17 rattachées, 17 publications ; relance : 0 écrit.
  Capture prof (`pnpm voir`, ordi) : deux parties, six groupes, bilans en fin de partie, Préparation dans sa section,
  0 erreur de console (seconde « Préparation » vide, semée par trigger, comme aux relatifs). Piège : le script refuse
  une copie dont le chemin contient `scripts/series/chapitres/`, même hors du dépôt.

- Relecture des 21 brouillons validée par David (« Je valide », aucun avis en base) ; `publier-lot --publier` (David) :
  21/21 publiés. Simulation relancée : 17 séries prêtes, 0 refus.
- `creer-series-chapitre --publier` (David) : 17 enregistrées, 17 rattachées, 0 publication (0 chapitre lié) ; ids et
  `base` écrits dans le fichier du worktree (dépôt principal propre). Vérifié en prod : 17 `chapter_series` du modèle,
  17 séries distinctes, parties « Additionner et soustraire » et « Enchaîner les calculs », seule la Préparation sans
  notion ni partie (en section).

## Préparations de 4e complétées (2026-12-19)

- Ligne 1 de « Préparations à revoir » de `quatrieme-progress.md` : David valide (« oui ») d'ajouter en tête les
  cartes C1, C3, C5 (« Additionner et soustraire des relatifs ») et 6342c1a4 (« Priorités opératoires », de
  `series-5e-priorites`). `4-relatifs.json` modifié (ajouts seuls) ; simulation : 18 inchangées, 2 « à compléter ».
- `creer-series-chapitre --publier` (David) : 2 complétées. Vérifié en prod : ordre ad0e2fb7, 681e2bdc, 8beb9169,
  puis les 4 d'avant ; 6342c1a4 puis 8e571049. Ligne de 4e fermée. Chantier clos, journal archivé.
