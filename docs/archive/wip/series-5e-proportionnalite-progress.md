# Chantier `series-5e-proportionnalite` — séries « Je vérifie que j'ai compris », Proportionnalité et pourcentages (5e)

## Reprendre ici

_Mis à jour le 2026-12-20, chantier clos._

- **État** : clos. 21 séries en prod, rattachées au modèle de chapitre (0 chapitre de classe lié).
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Worktree** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-19)

- Modèle de chapitre **« Raisonner sur des parts : proportionnalité et pourcentages »**,
  `a703e2b8-7f74-4138-bda0-3cdc2a49183b`, grades `5`, `draft`, six sections dont « Préparation ». Chapitres de classe
  liés : **0**. Aucune série rattachée.
- 9 points reliés. Arbre (`curriculum_points.node_id`) : 5-085, 5-086, 5-140 → « calculs de pourcentages »
  (`a013145c`, sous « Pourcentages ») ; 5-087, 5-090, 5-141, 5-091 → « caractérisation » (`026bc8f6`) ; 5-088 →
  « coefficient de proportionnalité » (`71f16931`) ; 5-089 → « Situations de proportionnalité » (`4c009853`, parent
  des deux précédents).
- BO : ni démonstration, ni algorithme, ni approfondissement. Automatismes : reconnaître la proportionnalité ;
  linéarité et retour à l'unité (recette pour 4 → 2, 8, 6 personnes ; prix de 4,3 kg) ; pourcentages des voix d'une
  élection (6, 12, 3, 3 sur 24) ; prendre 1 %, 10 %, 50 % d'un nombre (rubrique Nombres).

## Inventaire (prod, publiés, 2026-12-19)

69 modèles publiés de 5e, 6e et CM sous « Proportionnalité » exportés et lus variation par variation (instantané dans
le scratchpad de la session).

| Nœud                           | 5e                                                                                                                                               | 6e (empruntables)                                                                                                                                                               |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| caractérisation                | 06df72fd (situations, choix multiple, 3 var.) ; 570a6e6b (quotients, erreurs) ; 9567cb1d, 6191801f (graphique, choix) ; 40a9edf0 (5-099, ch. 14) | cartes e39bbc4f, 73f8782c, 1843ccd9 ; V/F 223de1d8, e289a547 ; Méthodes c1ff646a, 521bb830 ; 496ac62e, d01e97d6 (tableau, choix) ; d960edfb, c26597b4, 376e7768, 5600e665       |
| Situations de proportionnalité | 5ae1954a (placer les points d'un tableau)                                                                                                        | cartes 5465dec6, dabfc4a5 ; V/F 2a8958d3, 6755bb84 ; Méthodes d1aac3e8, 17eefe40 ; 3838457d (tableau, coefficient) ; e0ccaf84                                                   |
| coefficient                    | 8a3191ce (entier, sans erreur, sans point) ; ae7a332e (fractionnaire, sans point) ; 24a8e2b1, c1a54695 (échelle, sans erreur, sans correction)   | —                                                                                                                                                                               |
| calculs de pourcentages        | 950cfa36 (1 %, sans erreur) ; ade95ae4 (proportion → %, sans erreur) ; ef08a256 (réduction, erreurs)                                             | cartes f68cfe27, 278487f5 ; V/F e862989b, f6b91980 ; Méthodes da43d9e0, cd20df0e ; 892540a1, 0e4284e3, 625ef069, ab9fa42c, 75b46e1c, fc34853f, f2ffb9fd, 35754c24, 5c8a6da6     |
| définition, quatrième prop.    | —                                                                                                                                                | carte 52b7b516 ; f9e9637c, 62590cd3, 8fd459da, a7e84152 ; 447b5613, 4b080eed, 33d2cad7, 057a1424, 3cfccd63 ; échelle 52bf3fb9, 5e4e5e9d, 2a976308, c4c39f2c, 0875dd5f, 7ca80535 |

**Aucun Cours ni Méthode de 5e.** Ce qui est propre à la 5e manque presque partout : le critère des quotients (un seul
modèle, 570a6e6b), le graphique (pas de carte), le coefficient dans les contextes du BO (prix unitaire, **vitesse
moyenne** : aucun modèle, échelle sans erreur ni correction), la proportion à **total quelconque** (12 sur 48 :
ade95ae4 seul), le **pourcentage quelconque** d'une quantité (950cfa36 seul, par 1 %).

**Erreurs prévues** : retenus sans erreur, à compléter dans le lot : **950cfa36** (3 var., 4 cases), **ade95ae4**
(3 var.), **8a3191ce**. Les autres retenus en ont, ou sont des choix ou des points à placer.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-19)

Données : [`questions/series-5e-proportionnalite-composition.py`](../../wip/questions/series-5e-proportionnalite-composition.py)
(totaux par script). Page à cocher : https://claude.ai/artifact/9MGC9vQusCi78JgRkeqLzD.

| Partie                                         | Groupes (rangement) · types                                                                                                                                                                                                      | Séries | À écrire |
| ---------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Reconnaître et utiliser la proportionnalité | Reconnaître une situation de proportionnalité C M A (« caractérisation ») · Proportionnalité et graphique C M A (« Situations de proportionnalité ») · Le coefficient de proportionnalité C M A P (« coefficient ») · Bilan (16) | 11     | 16       |
| 2. Proportions et pourcentages                 | Exprimer une proportion en pourcentage C M A P · Appliquer un pourcentage C M A P · Bilan (15) ; tous rangés sous « calculs de pourcentages »                                                                                    | 9      | 12       |
| Préparation                                    | Proportionnalité et pourcentages en 6e : dabfc4a5 (carte), 057a1424 v0, 3cfccd63 v0, 33d2cad7 v0, 52b7b516 (carte), f9e9637c v0, 892540a1, 0e4284e3                                                                              | 1      | 0        |

20 séries typées + 1 de Préparation, **120 questions + 5 cartes** dans le bloc (compte du script) ; Préparation
6 questions + 2 cartes. **28 modèles à écrire** (`grades: ['5']`) : 5 cartes, 5 vrai/faux, 9 Méthodes (dont 2 étapes à
ranger), 4 Applications, 5 Problèmes. Bilan de la partie 1 : notion « Situations de proportionnalité », nœud commun
aux trois groupes.

Écartés (raisons dans la page et le script) : 24a8e2b1, c1a54695 (échelle sans erreur ni correction, remplacés par
A4) ; ae7a332e (couples écrits en lignes, lecture de travers) ; 40a9edf0 (ch. 14) ; cartes de 6e sans le geste de 5e ;
quatrième proportionnelle et linéarité de 6e (en Préparation) ; échelle de 6e (longueur réelle) ; CM ; 4e et 3e.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation, `niveauxPreparation: ["6"]`, et `niveauxAcceptes: ["6"]` pour les emprunts du bloc ? Recommandation :
   oui.
3. Erreurs prévues des 3 publiés de 5e repris (950cfa36, ade95ae4, 8a3191ce) dans ce chantier ? Recommandation : oui.
4. Échelle : écarter 24a8e2b1 et c1a54695 (sans erreur prévue, c1a54695 sans correction) et écrire A4 à la place,
   plutôt que de les compléter ? Recommandation : oui.

### Réponse de David (2026-12-19)

« je valide », en réponse au message qui donnait une recommandation pour chacune des quatre questions (lu comme aux
chapitres précédents) : composition validée ; **2. oui** (`niveauxPreparation: ["6"]`, `niveauxAcceptes: ["6"]`) ;
**3. oui** (erreurs prévues de 950cfa36, ade95ae4, 8a3191ce dans ce chantier) ; **4. oui** (24a8e2b1 et c1a54695
écartés, A4 écrit).

## Lot des modèles : phase 0 (proposée le 2026-12-19)

28 modèles neufs, en brouillon, `grades: ['5']`, un point de 5e par modèle, rangement = nœud du point (lu en prod :
5-090, 5-141 sur « caractérisation » ; 5-089 sur « Situations de proportionnalité » ; 5-088 sur « coefficient de
proportionnalité » ; 5-085, 5-086, 5-140 sur « calculs de pourcentages »). Formes : **Cours** = 5 cartes
(`courseCard`, chacune un modèle à part) et 5 vrai/faux, `intent: course` ; **Méthodes** = choix **simple**, sans
calcul, ou étapes à ranger, `intent: method` ; Applications et Problèmes à saisie, sauf P1 et P4 (choix nommé). Chaque
variation a un coup de pouce et une correction en étapes (sans « 1. » en tête). Énoncés selon
[enonces-redaction.md](../../pratiques/enonces-redaction.md) : phrase à trou (« La vitesse moyenne est de ? km/h. »),
consigne commune en `exerciseInstruction` quand l'énoncé n'est qu'une formule (`Calcule.` pour A5), `$$…$$` seule ou
en fin de phrase. Aucune variable `e` ni `i`. Titres grepés en prod le 2026-12-19 : 27 libres, « Calculer une vitesse
moyenne » pris (4e) → **« Calculer une vitesse moyenne en km/h »**. **Erreurs prévues** : trois par case à saisie,
parcourues par script sur tous les tirages (aucune égale à la réponse ni à une autre de la case ; sinon garde `{{if}}`).
Les choix n'en reçoivent pas : le piège de chaque option va dans la correction. Réponses décimales acceptées
(`acceptDecimal` où la réponse est une fraction décimale). Question d'accès : personne ne lit rien de neuf (brouillons,
visibles des seuls admin et prof).

**A. Reconnaître une situation de proportionnalité** (« caractérisation », 5-090)

1. C1 « Cours : reconnaître la proportionnalité avec les quotients », carte : dans chaque colonne, on calcule (nombre
   du bas) ÷ (nombre du haut) ; tous égaux → proportionnalité, et ce quotient est le coefficient ; un seul différent →
   non ; exemple 2 kg → 5 €, 4 kg → 10 €, 6 kg → 15 € (2,5 partout) ; contre-exemple : le taxi (3 € puis 2 €/km).
2. C2 « Cours : vrai ou faux sur les quotients d'un tableau », 3 var. (nombres tirés) : quotients égaux → proportionnel
   (vrai) ; écarts égaux entre les prix → proportionnel (faux, tableau à montant fixe tiré) ; un seul quotient
   différent suffit pour dire non (vrai).
3. M1 « Méthode : les étapes pour tester un tableau avec les quotients », 3 étapes à ranger (calculer le quotient
   dans chaque colonne ; comparer les quotients ; conclure), tableau tiré.

**B. Proportionnalité et graphique** (C3, C4, M2 : « caractérisation », 5-141 ; A1 : « Situations de
proportionnalité », 5-089)

4. C3 « Cours : proportionnalité et graphique », carte : chaque colonne du tableau donne un point (1re ligne en
   abscisse) ; proportionnalité ↔ points alignés avec l'origine ; figure (bloc `courbe`) : une droite par l'origine
   (prix au kilo) et une qui n'y passe pas (taxi).
5. C4 « Cours : vrai ou faux sur le graphique d'une proportionnalité », 3 var. : des points alignés représentent
   toujours une proportionnalité (faux) ; si le prix est proportionnel à la masse, le point (0 ; 0) est sur la droite
   (vrai) ; les points d'une proportionnalité sont sur une droite qui passe par l'origine (vrai).
6. M2 « Méthode : lire ou placer les points d'une proportionnalité », choix simple, 2 var. : que vérifier sur un
   graphique (alignés **et** droite par l'origine ; pièges : les points montent, les points sont alignés, le premier
   point est en (1 ; 1)) ; quel point pour la colonne (a ; b) (pièges : (b ; a), (a ; a), (0 ; b)), nombres tirés.
7. A1 « Lire un graphique de proportionnalité pour compléter un tableau », bloc `courbe` (droite y = kx, grille), tableau
   à 2 cases, 2 var. : masse → prix (k de 2 à 4 €/kg) ; durée → distance (k de 10 à 20 km/h). Case 1, valeur lue sur la
   grille (k·a) ; erreurs : a recopié, k·(a + 1) (la graduation d'à côté), k + a. Case 2, valeur hors du graphique
   (k·b, b = 10 ou 12) ; erreurs : k + b, k·a + (b − a) (ajouter l'écart des masses), b recopié.

**C. Le coefficient de proportionnalité** (« coefficient de proportionnalité », 5-088)

8. C5 « Cours : le coefficient de proportionnalité », carte : le nombre par lequel on multiplie la 1re grandeur pour
   obtenir la 2de ; prix unitaire (€ par kg), vitesse moyenne (150 km en 2 h → 75 km/h), échelle (1 cm pour 500 m =
   50 000 cm → 1/50 000) ; pour la 2de grandeur on multiplie, pour la 1re on divise.
9. C6 « Cours : vrai ou faux sur le coefficient de proportionnalité », 3 var. (nombres tirés) : d km en t h → v km/h
   (vrai) ; 3 kg pour 12 €, le prix au kilo est 36 € (faux) ; à l'échelle 1/1 000, 1 cm représente 10 m (vrai).
10. M3 « Méthode : multiplier ou diviser par le coefficient », choix simple, 2 var. : 4 € le kilo, la masse pour 18 €
    (diviser 18 par 4 ; pièges : multiplier, soustraire, 4 ÷ 18) ; 60 km/h, la distance en 3 h (multiplier ; pièges :
    diviser, ajouter, 3 ÷ 60), nombres tirés.
11. M4 « Méthode : quel quotient donne le coefficient », choix simple, 2 var. : prix ÷ masse (pièges : masse ÷ prix,
    prix − masse, prix × masse) ; distance ÷ durée (pièges : durée ÷ distance, distance × durée, distance − durée).
12. A2 « Calculer une vitesse moyenne en km/h », « La vitesse moyenne est de ? km/h. », 2 var. : d km en t h (t de 2
    à 5) ; d km en m min (m = 15, 20 ou 30). Erreurs v0 : d × t, t/d, d − t ; v1 : d ÷ m, d × m, d recopié (les minutes
    prises pour une heure).
13. A3 « Compléter un tableau avec le coefficient de proportionnalité », 3 cases (le coefficient, une valeur par
    multiplication, une par division), 2 var. : prix au kilo entier (2 à 9) ; prix au litre décimal (1,5 ; 2,5 ; 0,8).
    Erreurs : coefficient → l'inverse (x/y), y − x, y × x ; valeur multipliée → x ÷ k, x + k, la valeur de la colonne
    d'à côté ; valeur divisée → y × k, y − k, y recopié.
14. A4 « Trouver l'échelle d'un plan ou d'une carte », réponse 1/n, 2 var. : 1 cm pour a m (1/(100a)) ; 1 cm pour
    a km (1/(100 000a)). Erreurs : 1/a (sans conversion), un facteur 10 de trop ou de moins, n (l'inverse). ⚠ Un
    dénominateur de 5 chiffres ou plus peut être jugé « forme non optimale » (espace des milliers) : sondé dans
    `question:specs` ; s'il l'est, v1 passe à 1 cm pour a dam (1/(1 000a)) et la carte en km reste au cours.
15. P1 « Problème : quelle offre est la moins chère ? », choix nommé (« le paquet A », « le paquet B », « le même
    prix »), 2 var. : deux paquets (500 g à 3 € contre 750 g à 4,20 €) ; deux bouteilles (1,5 L contre 2 L) ; prix
    unitaires jamais égaux, la plus grosse offre pas toujours la moins chère ; la correction calcule les deux prix
    unitaires.
16. P2 « Problème : vitesse moyenne, distance et durée », 2 var. : distance en t h à v km/h (erreurs : v ÷ t, v + t,
    v × (t + 1)) ; durée pour d km à v km/h (erreurs : d × v, v/d, d − v).

**D. Exprimer une proportion en pourcentage** (« calculs de pourcentages », 5-086)

17. C7 « Cours : exprimer une proportion quelconque en pourcentage », carte : a sur b = a/b ; simplifier puis écrire
    sur 100 ; 12 sur 48 = 1/4 = 25/100 = 25 % ; élection : 6 voix sur 24 = 25 %.
18. C8 « Cours : vrai ou faux sur une proportion en pourcentage », 2 var. (nombres tirés) : « 12 sur 48, c'est
    12 % » (faux) ; « 18 sur 24, c'est 3/4, donc 75 % » (vrai).
19. M5 « Méthode : simplifier avant d'écrire un pourcentage », choix simple, 2 var. (12 sur 48 ; 21 sur 35, nombres
    tirés) : simplifier la fraction d'abord ; pièges : calculer 48 − 12, écrire 12 %, multiplier 12 par 100.
20. M6 « Méthode : les étapes pour écrire une proportion en pourcentage », 4 étapes à ranger (écrire la fraction ; la
    simplifier ; l'écrire sur 100 ; lire le pourcentage), nombres tirés.
21. P3 « Problème : les pourcentages d'une élection », tableau du BO (4 candidats, total 20, 24, 25, 40 ou 50,
    pourcentages entiers ou en ,5), 4 cases, 2 var. (élection, sondage sur les sports). Erreurs par case : les voix
    recopiées, voix ÷ total sans × 100 (0,25), total ÷ voix.
22. P4 « Problème : quelle classe a la plus grande proportion ? », choix nommé (« la 5e A », « la 5e B »,
    « autant »), 2 var. : 12 sur 25 contre 15 sur 30 ; 9 sur 20 contre 14 sur 40 (nombres tirés, jamais égales, le plus
    grand nombre pas toujours la plus grande proportion).

**E. Appliquer un pourcentage** (« calculs de pourcentages » ; 5-140, sauf M8 et P5 : 5-085)

23. C9 « Cours : appliquer un pourcentage quelconque », carte : p % de N = N × p ÷ 100 ; de tête : 1 % (÷ 100), 10 %
    (÷ 10), 50 % (÷ 2), 25 % (÷ 4) ; 7 % de 300 = 21 ; 25 % de 48 = 12 (BO).
24. C10 « Cours : vrai ou faux sur le pourcentage d'une quantité », 2 var. (nombres tirés) : « 1 % de 350, c'est
    3,5 » (vrai) ; « 25 % de 48, c'est 48 ÷ 25 » (faux).
25. M7 « Méthode : le calcul de p % d'une quantité », choix simple, 2 var. (7 % de 300 ; 35 % de 60, nombres tirés) :
    N × p ÷ 100 ; pièges : N ÷ p, N − p, N × p.
26. M8 « Méthode : le calcul d'un prix après une réduction », choix simple, nombres tirés : N − p % de N ; pièges :
    N − p, p % de N, N + p % de N. (5-085)
27. A5 « Appliquer un pourcentage quelconque », `Calcule.`, $$p\,\% \text{ de } N = ?$$, 2 var. : p de 2 à 99 (ni
    10, 25, 50) et N multiple de 100 ; p usuel (20, 25, 40, 60, 75, 80) et N qui n'est pas un multiple de 100 (25 % de
    48), résultat entier. Erreurs : N × p, N ÷ p, N − p.
28. P5 « Problème : une augmentation en pourcentage », 2 cases (montant de l'augmentation, nouveau prix), 2 var. :
    abonnement + 10 % ; loyer + 5 %. Erreurs case 1 : p recopié, N × p, N ÷ p ; case 2 : N + p, N − montant (une
    réduction), le montant recopié. (5-085)

**F. Erreurs prévues des 3 publiés de 5e repris** (`export-question-templates.ts`, puis `update-published-questions.ts`
lancé par David ; seuls `expectedErrors` et leurs specs changent)

- 950cfa36 (1 % de q, v0 et v1 ; v2 : 1 % puis p %) : q ÷ 10, q ÷ 1 000, q − 1 ; v2 case 2 : p × q, p + q ÷ 100,
  q − p.
- ade95ae4 (n sur t → p %, 3 var.) : n (les voix recopiées), n ÷ t en décimal (0,25), t − n.
- 8a3191ce (coefficient entier c) : 1/c (le sens inverse), a·c − a (la différence), a·c (recopié) ; garde `{{if}}`
  si a·c − a = c (a = 2, c = 2).

### Question à David

Phase 0 du lot : oui ? Recommandation : oui.

### Réponse de David : oui (2026-12-19)

## Lot écrit (2026-12-19)

- Générateur [`questions/series-5e-proportionnalite.py`](../../wip/questions/series-5e-proportionnalite.py) → 28 fichiers dans
  `scripts/questions/5e-series-proportionnalite/` ; 7 317 cases à saisie vérifiées sur tous les tirages (aucune erreur
  égale à la réponse ni à une autre de sa case, toutes décimales finies). `question:specs` : 28 sur 28 importables, sans
  avertissement. Ordre affiché des étapes à ranger relevé par `ranger-attendus.ts` (M1, M6).
- Erreurs prévues des publiés : [`questions/series-5e-proportionnalite-erreurs.py`](../../wip/questions/series-5e-proportionnalite-erreurs.py)
  → `scripts/questions/5e-series-proportionnalite-erreurs/` (instantané : `…-publies/`), 916 tirages vérifiés ; lot
  `proportionnalite-erreurs-5` simulé : 3 cibles, specs vertes sur le nouveau contenu, rouges sur l'actuel.
- `create-questions` simulé contre la prod : 28 à créer, 0 déjà en base. Essai local (copie) : 28 créés ; aperçus admin
  de A1, C3, A3, P3 : 0 erreur de console.
- **A4** : la carte en km (1/(100 000 a)) passe dans `question:specs` : pas de repli sur le dam. Les grands nombres du
  message et de la correction sont écrits en texte (`{{a}}00\,000`), `{{eval}}` omettant l'espace des milliers.
- **Écarts à la phase 0** (à dire à David avant la relecture) :
  - P3 : tableau **vertical** (une ligne par candidat), l'horizontal à 4 noms débordait sur iPhone ; totaux 20, 25, 50
    (v0) et 24 (v1) : le total 40 de la phase 0 n'est pas tiré (à rajouter si David le veut).
  - A3 v1 (coefficient décimal), case « valeur multipliée » : « x ÷ k » remplacé par « virgule oubliée » (x × 15 au lieu
    de x × 1,5) : x ÷ 1,5 n'est pas un décimal.
  - A5 : « N × p » remplacé par « divisé par 10 » : N × p dépasse 10 000 (forme non optimale).
  - P5 v0 (10 %) : « N ÷ p » est la bonne réponse (N ÷ 10) → remplacé par « 1 % » (N ÷ 100).
  - 950cfa36 v2 case 2 : « p + q ÷ 100 » gardé par `{{if}}` (égal à la réponse pour p = c = 2) → « divisé par 10 ».
  - 8a3191ce : « a·c − a » gardé par `{{if}}` (égal à c pour a = c = 2) → « b ÷ a » (quotient de deux colonnes).

## Brouillons et rangement (2026-12-19)

- `create-questions --publier` lancé par David : 28 créés en brouillon, ids écrits dans les fichiers.
- `update-published-questions --lot proportionnalite-erreurs-5 --publier` lancé par David : 950cfa36, ade95ae4,
  8a3191ce modifiés, relus conformes, toujours publiés.
- Migration `supabase/migrations/20261219224734_questions_5_series_proportionnalite_rangement_tags.sql` (4 nœuds,
  points du phase 0). Question d'accès : personne ne lit rien de neuf (brouillons). Test
  `migrations-rangement-tags.test.ts` vert ; `security-auditor` (Opus) : aucun finding bloquant (un seul faible :
  trigger `updated_at` éteint le temps de l'UPDATE, comme la migration sœur des Fractions).
- `db:migrate` lancé par David le 2026-12-20 (seule migration en attente) ; vérifié en prod : 28 modèles rangés,
  28 tags, 28 toujours en brouillon.

## Relecture (2026-12-20)

- David : « je valide » (relecture des 28 brouillons et écarts à la phase 0 ; P3 reste sans le total 40).
- `publier-lot.ts` simulé depuis le dépôt principal : 28 brouillons passent le contrôle ; `--publier` par David.

## Fichier des séries (2026-12-20)

- `publier-lot --publier` par David : 28/28 publiés.
- Générateur `docs/wip/questions/series-5e-proportionnalite-fichier.py` → 21 séries (20 typées + Préparation), 133 items
  (bloc : 120 questions + 5 cartes ; Préparation : 6 questions + 2 cartes). Les 33 empruntés lus en prod : tous publiés.
- Simulation contre la prod : 21 séries prêtes, 0 refus ; modèle de chapitre sans chapitre de classe lié.
- Essai local : modèle « Proportionnalité 5e (essai) » `5e5e0000-…-0071`, chapitre `…-0072` de 6B West Bay,
  Préparation `…-0073` ; 28 neufs publiés en SQL ; 10 empruntés absents en local ôtés de la copie (0875dd5f, 521bb830,
  52b7b516, c1ff646a, cd20df0e, da43d9e0, dabfc4a5, e289a547, e862989b, f6b91980). 21 enregistrées, rattachées,
  publiées ; relance : 0 écrit. Capture prof (`--ordi`) : Préparation dans sa section, deux parties, groupes, bilans en
  fin de partie, 0 erreur de console.

## Fin (2026-12-20)

- `creer-series-chapitre --publier` par David : 21 enregistrées, 21 rattachées, 0 publication (aucun chapitre de
  classe lié). Prod : 21 séries rattachées, 20 typées avec notion et partie, 1 dans la section « Préparation ».
- Journal d'année : ch. 8 coché, ligne « Préparations à revoir » remplie. Niveaux suivants : aucune ligne de 4e
  n'attend ce chapitre (ch. 12 et 13 pas encore faits) ; la ligne de 3e (ch. 7) est déjà close.
