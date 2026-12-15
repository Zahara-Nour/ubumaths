# Chantier `series-6e-probabilites` — séries « Je vérifie que j'ai compris », données et probabilités (6e)

## Reprendre ici

_Mis à jour le 2026-12-15 : rangement et erreurs des publiés en prod, relecture demandée._

- **État** : 30 brouillons rangés en prod (migration appliquée, 30/30 avec nœud et point) ; erreurs prévues des
  11 publiés écrites en prod · **Prochaine action** : après la relecture, `publier-lot.ts --dir
scripts/questions/6e-series-probabilites --publier` (David, depuis le dépôt principal), puis fichier des séries
  dans un worktree neuf `ubumaths-wt-series-6e-probabilites-fichier` (fichier déjà sur `main`, sans ids)
  · **En attente de David** : relecture des 30 dans `/dev/modeles?noeud=6&statut=draft` · **Pièges en cours** :
  C1, C2, M1 sont aussi CM2 · **Worktree** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Mesurer la chance : données et probabilités »**, `f6b65087-fd5c-4ab2-99b6-66b4b69598c0`,
  grades `6`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court : « 6e ».
- 7 points reliés : 6-182 (planifier une enquête) sur « Statistiques › Représenter des données » (`d5f49f81`) ;
  6-183 (mesures dans un tableau), 6-184 (construire un tableau), 6-185 (filtrer) sur « tableaux » (`5b23f7ba`) ;
  6-186 (probabilité de 0 à 1) sur « probabilité simple » (`a96ca5c4`), 6-187 (équiprobabilité) sur
  « équiprobabilité » (`52f15108`), 6-188 (fréquences) sur « fréquences » (`fee494e2`), sous « Probabilités ›
  Expériences aléatoires » (`ef42f135`).
- BO (`cycle-3/6-donnees.md`) : automatisme « lire un tableau, un diagramme en barres, un diagramme circulaire ou
  une courbe » (sans point) ; passer de « a chances sur b » au quotient a/b (fraction, décimal, pourcentage) ;
  approche fréquentiste. Ni démonstration, ni algorithme, ni approfondissement.

## Inventaire (prod, publiés, 2026-12-15)

Aucun brouillon sur ces nœuds. Exportés et lus variation par variation (scratchpad).

| Point / usage    | Modèles publiés (id8, nb de var.)                                                                                                   |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| 6-182, 6-183     | **aucun**                                                                                                                           |
| 6-184            | 6cabd2db (5 ; v3, v5 sont des mesures consignées : 6-183)                                                                           |
| 6-185            | b371908d (4)                                                                                                                        |
| 6-186            | 78dcb478 (7, 6e et 2de)                                                                                                             |
| 6-187            | 101cd4bd (5), cc4bd4ba (3)                                                                                                          |
| 6-188            | 4290259a (3)                                                                                                                        |
| lecture (autom.) | CM2-6e : c382e240 (tableau, 4), 04cccd58 (emploi du temps, 4), 9d601156 (barres, 5), d8a1484c (circulaire, 5), 4e196673 (courbe, 4) |
| Préparation      | CM1-CM2 : 5081e180, c8ea1f9a, 07fdaf1b, 0f60db1a, 400f5c43 (bf378626, deux épreuves, écarté)                                        |

Aucun Cours, aucune Méthode. Modèles de 5e (Interpréter un tableau, Calculer une fréquence, issues équiprobables…)
écartés : niveau suivant. Erreurs prévues : presque tous les repris n'en ont pas (101cd4bd v5, cc4bd4ba, 78dcb478
v6, 6cabd2db v4-v5, 9d601156 v5, 04cccd58 v3 en ont) ; liste dans `ERREURS_A_ECRIRE` de la composition.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-6e-probabilites-composition.py`](questions/series-6e-probabilites-composition.py)
(séries, modèles × quantité, variations, à écrire, notes, écartés ; totaux par le script). Page à cocher par
série : https://claude.ai/artifact/5xT95NMJ2esXtm7qgVs3Ao (capacité `db`).

| Partie                           | Groupes · types                                                                                                                                               | Séries | À écrire |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Organiser et lire des données | Lire un tableau, un diagramme ou une courbe C M A · Mener une enquête C M · Construire un tableau C M A · Filtrer les données d'un tableau M A P · Bilan (19) | 12     | 16       |
| 2. Probabilités                  | Une probabilité, de 0 à 1 C A · Calculer une probabilité C M A P · Fréquence et probabilité C M A P · Bilan (15)                                              | 11     | 14       |
| Préparation                      | Le hasard et les chances au CM2 : 5081e180 v1 · c8ea1f9a v1 · 07fdaf1b v1, v2 · 0f60db1a v2 · 400f5c43 v1                                                     | 1      | 0        |

Rangement : groupe « Lire… » et « Mener une enquête » → « Représenter des données » ; « Construire un tableau » et
« Filtrer… » → « tableaux » ; bilan 1 → « Représenter des données » ; groupes de la partie 2 → « probabilité
simple », « équiprobabilité », « fréquences » ; bilan 2 → « Expériences aléatoires ». Chaque groupe a un nom de
groupe. 24 séries, 110 questions (script ; cartes pour 0). **30 modèles à écrire** (`grades: ['6']`) : 6 cartes,
6 vrai/faux, 11 Méthodes, 1 Application (fréquence et probabilité), 6 Problèmes.

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Le hasard et les chances au CM2 », `niveauxPreparation: ["CM1", "CM2"]` ? Recommandation : oui.
3. Erreurs prévues des modèles repris qui n'en ont pas, dans ce chantier, phase 0 à part ? Recommandation : oui.
4. Lecture d'un tableau, d'un diagramme, d'une courbe (automatisme sans point de 6e) en groupe 1, avec les modèles
   CM2-6e ? Recommandation : oui.

### Réponse de David (2026-12-15)

« oui » : composition validée ; **2. oui** (Préparation « Le hasard et les chances au CM2 », `niveauxPreparation:
["CM1", "CM2"]`) ; **3. oui** (erreurs prévues des modèles repris, phase 0 à part) ; **4. oui** (lecture en
groupe 1, modèles CM2-6e).

## Lot des modèles : phase 0 (proposée le 2026-12-15)

30 modèles neufs, en brouillon. Formes : **Cours** = 6 cartes (`courseCard`, un modèle chacune, non évaluable) et
6 vrai/faux à 4 var. ; **Méthodes** = choix **simple** de la démarche, sans calcul, ou étapes à ranger ;
**Application et Problèmes** = cases à saisie, **3 erreurs prévues par case**, de vraies erreurs d'élèves, message
au tutoiement, vérifiées sur tous les tirages (aucune n'égale la bonne réponse, deux erreurs d'une case jamais
égales ; sinon `{{if}}` ou tirage restreint). Cases à choix : pas d'erreur prévue, le piège de chaque option va
dans la correction. Chaque variation a un coup de pouce et une correction (étapes non numérotées à la main).
Énoncés (`enonces-redaction.md`) : phrases à trou, consigne courte de la liste commune en `exerciseInstruction`.
Probabilités attendues en fraction (`acceptDecimal` là où le décimal est juste aussi), fréquences en décimal.
Tableaux de plus de 4 colonnes : verticaux (petit téléphone). Titres vérifiés : aucun en prod. Question d'accès :
personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**Rangement** (point sur le nœud du modèle ou sur sa notion, `node_id` lus en prod) :

- A (lecture) : « Représenter des données » (`d5f49f81`), point **CM2-108** (« problèmes avec les données d'un
  tableau, d'un diagramme en barres, d'un diagramme circulaire ou d'une courbe », seul point CM2 sur la notion),
  donc `grades: ['CM2', '6']`, comme les 5 modèles de lecture repris : la lecture est un automatisme de 6e sans
  point de 6e ;
- B (enquête) : « Représenter des données », **6-182** ; C (tableau) : « tableaux », **6-184** (C5 couvre aussi
  6-183 : un seul point par programme) ; D (filtrer) : « tableaux », **6-185** ;
- E : « probabilité simple », **6-186** ; F : « équiprobabilité », **6-187** ; G : « fréquences », **6-188** ;
  tous `grades: ['6']`.

**A. Lire un tableau, un diagramme ou une courbe** (CM2-108)

1. C1 Carte « Cours : lire un tableau, un diagramme, une courbe » : titre, en-têtes ou axes et leurs unités ; pas de
   la graduation (écart entre deux nombres écrits ÷ nombre d'intervalles) ; barre : hauteur lue sur l'axe vertical ;
   disque entier = le total, demi-disque = la moitié, quart = 25 % ; courbe : de l'axe horizontal à la courbe, puis
   lecture sur l'axe vertical.
2. C2 « Vrai ou faux : lire un tableau, un diagramme, une courbe », 4 var. : disque entier = tous les élèves (vrai) ;
   0 à 1 000 en 10 intervalles, une graduation vaut 10 (faux) ; quart de disque = 25 % (vrai) ; hauteur d'une barre
   lue sur l'axe horizontal (faux). ×2
3. M1 « Méthode : trouver le pas d'une graduation » choix simple, 2 var. (axe d'un diagramme en barres, axe d'une
   courbe ; deux nombres écrits et n intervalles tirés) : écart ÷ nombre d'intervalles (pièges : ÷ nombre de traits ;
   1 par intervalle ; le premier nombre écrit). ×2

**B. Mener une enquête** (6-182)

1. C3 Carte « Cours : les étapes d'une enquête » : question précise ; qui interroger (assez de personnes, pas
   seulement ses amis) ; recueillir réponses ou mesures ; ranger dans un tableau ; représenter ; conclure.
2. C4 « Vrai ou faux : mener une enquête », 4 var. : interroger ses amis suffit (faux) ; tableau avant le diagramme
   (vrai) ; « Aimes-tu le sport ? » donne le nombre d'heures de sport (faux) ; la conclusion répond à la question
   (vrai). ×2
3. M2 « Méthode : ranger les étapes d'une enquête » : 5 étapes à ranger, sujet tiré (sport préféré, temps d'écran,
   trajet du matin). ×1
4. M3 « Méthode : quelle question poser dans une enquête ? » choix simple, 3 var. (heures de sommeil, moyen de
   transport, livres lus) : la question précise, à réponse comptable (pièges : vague ; qui souffle la réponse ; hors
   sujet). ×1
5. M4 « Méthode : qui interroger dans une enquête ? » choix simple, 2 var. (avis des élèves du collège, temps de
   trajet des 6e) : des élèves de toutes les classes concernées, assez nombreux (pièges : ses trois meilleurs amis ;
   les professeurs ; une seule classe d'un autre niveau). ×1

**C. Construire un tableau** (6-184)

1. C5 Carte « Cours : présenter des données dans un tableau » : une ligne par catégorie ; effectif ; case Total =
   nombre de données ; unité dans l'en-tête ; barrer chaque donnée comptée.
2. C6 « Vrai ou faux : présenter des données dans un tableau », 4 var. : total = nombre de personnes interrogées
   (vrai) ; unité une seule fois, dans l'en-tête (vrai) ; effectif = nombre de catégories (faux) ; total faux, pas
   grave (faux). ×2
3. M5 « Méthode : ranger des réponses dans un tableau » : 4 étapes à ranger (catégories ; compter en barrant ;
   effectifs ; vérifier le total), sujet tiré. ×1
4. M6 « Méthode : le total ne tombe pas juste » choix simple, 2 var. (total n − 1, n + 1) : recompter, une réponse
   oubliée ou comptée deux fois (pièges : changer une case pour tomber juste ; garder le tableau ; enlever une
   catégorie). ×1

**D. Filtrer les données d'un tableau** (6-185)

1. M7 « Méthode : filtrer selon un critère » choix simple, 2 var. (villes et pluie ; forfaits et prix) : la colonne
   du critère, garder les lignes qui le vérifient (pièges : la plus grande valeur seulement ; l'autre colonne ; les
   lignes qui ne le vérifient pas). ×1
2. M8 « Méthode : filtrer selon deux critères » choix simple : garder les lignes qui vérifient les deux (pièges :
   une des deux suffit ; le premier seulement ; la moins chère de toutes). ×1
3. P1 « Problème : choisir une sortie » : 5 activités (prix par personne, durée, âge minimum), tableau vertical par
   activité ; budget, âge du plus jeune, temps disponible ; combien d'activités conviennent ? (1 case) ; erreurs :
   prix seul appliqué ; âge minimum lu à l'envers ; « au plus » pris au sens strict.
4. P2 « Problème : le trajet le moins cher qui arrive à l'heure » : 4 trajets (départ, arrivée, prix) ; arrivée avant
   une heure donnée ; prix pour n personnes ? (1 case) ; erreurs : le moins cher sans le critère d'heure ; le prix
   pour une personne ; le premier trajet qui arrive à l'heure (n × son prix).

**E. Une probabilité, de 0 à 1** (6-186)

1. C7 Carte « Cours : une probabilité est un nombre de 0 à 1 » : impossible 0 ; certain 1 ; une chance sur deux 1/2 =
   0,5 = 50 % ; proche de 1 = plus probable ; fraction, décimal, pourcentage ; jamais plus de 1 ni moins de 0.
2. C8 « Vrai ou faux : une probabilité, de 0 à 1 », 4 var. : 1,5 (faux) ; impossible → 0 (vrai) ; 3/4 = 0,75 = 75 %
   (vrai) ; 0,9 moins probable que 0,3 (faux). ×2

**F. Calculer une probabilité** (6-187)

1. C9 Carte « Cours : calculer une probabilité » : issues de même chance (dé équilibré, boules pareilles au toucher,
   roue aux parts égales) ; a chances sur b → a/b = favorables ÷ total ; exemple du dé ; 1/4 = 0,25 = 25 %.
2. C10 « Vrai ou faux : calculer une probabilité », 4 var. : 3 chances sur 4 = 3/4 (vrai) ; dé truqué, chaque face
   1/6 (faux) ; roue aux parts inégales, autant de chances (faux) ; 2/5 = 40 % (vrai). ×2
3. M9 « Méthode : calculer une probabilité, que divise-t-on ? » choix simple, 2 var. (dé, sac ; évènement tiré) :
   favorables ÷ total (pièges : total ÷ favorables ; favorables ÷ défavorables ; 1 ÷ favorables). ×2
4. M10 « Méthode : les issues ont-elles autant de chances ? » choix simple, 3 var. : roue aux parts égales (oui, a/b) ;
   parts inégales (non) ; somme de deux dés, 11 sommes (non : 7 sort plus souvent que 2). ×1
5. P3 « Problème : on ajoute des boules » : r rouges, b bleues, k rouges ajoutées ; probabilité de rouge ? (fraction) ;
   erreurs : k aux rouges mais pas au total ; ancienne probabilité ; k au total seulement.
6. P4 « Problème : la roue de la kermesse » : n parts égales, g « gagné », s « rejoue », le reste « perdu » ;
   probabilité de ne pas perdre ? (fraction) ; erreurs : g seulement ; probabilité de perdre ; (g + s) ÷ parts
   perdues.
7. P5 « Problème : quel sac choisir ? » : sac A (a rouges sur t), sac B (c rouges sur u), t et u multiples l'un de
   l'autre ; probabilité de rouge dans le meilleur sac ? (fraction) ; erreurs : le sac qui a le plus de rouges (tirage
   tel qu'il soit l'autre) ; rouges ÷ bleues du bon sac ; probabilité de l'autre sac.

**G. Fréquence et probabilité** (6-188)

1. C11 Carte « Cours : fréquence et probabilité » : fréquence = nombre de fois ÷ nombre de lancers ; loin de la
   probabilité sur peu de lancers ; s'en rapproche sur un grand nombre ; le hasard n'a pas de mémoire.
2. C12 « Vrai ou faux : fréquence et probabilité », 4 var. : 10 lancers, toujours 5 piles (faux) ; 10 000 lancers,
   fréquence proche de 0,5 (vrai) ; après 5 piles, face plus probable (faux) ; fréquence = fois ÷ lancers (vrai). ×2
3. M11 « Méthode : le dé est-il truqué ? » choix simple, 3 var. : 20 lancers, fréquence 0,3 (on ne peut pas
   conclure) ; 6 000 lancers, proche de 1/6 (rien ne le montre) ; 6 000 lancers, 0,3 (sans doute truqué). ×2
4. A1 « Comparer une fréquence à la probabilité », 2 var. (dé, pièce), 2 cases : fréquence (décimal) ; probabilité
   (fraction) ; erreurs : fréquence : lancers ÷ fois ; nombre de fois recopié ; fois ÷ nombre de faces ;
   probabilité : la fréquence recopiée ; 1 ÷ nombre de fois ; 1 ÷ (faces − 1). ×2
5. P6 « Problème : le dé de la classe » : tableau vertical des effectifs de 600 lancers, une face nettement à part ;
   fréquence de cette face (décimal) ; erreurs : effectif recopié ; effectif ÷ 6 ; 1/6 en décimal arrondi (0,17).

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-15)

Cases **à saisie** sans erreur prévue des variations retenues (variations depuis 1 ; les cases à choix n'en prennent
pas). Message au tutoiement et spec `incorrect` pour chaque erreur ; une erreur qui égale la réponse ou une autre
erreur sur un tirage est remplacée par un `{{if}}` (ou doublon inerte). Ensuite : export,
`update-published-questions.ts` en simulation, lancé par David.

- **c382e240** v1 (habitants d'un pays) : ligne du dessus ; ligne du dessous ; la plus grande valeur du tableau. v4
  (double entrée) : bonne ville, année voisine ; bonne année, ville voisine ; total des trois années.
- **9d601156** v1 (pas 100) : barre du mois d'avant ; du mois d'après ; nombre de graduations (u). v2 (pas 500) :
  u ; 100u (pas pris pour 100) ; barre voisine. v3 (pas 200, barres entre deux graduations) : graduation du dessous ;
  du dessus ; barre voisine.
- **d8a1484c** v1 (fraction d'un quart de disque) : fraction d'une autre part ; r/3 (dénominateur = nombre de
  parts) ; 4/r. v2 (fraction n/10t) : fraction d'une autre part ; 10t/n ; n/(10t − n). v5 (effectif) : effectif d'une
  autre part ; p (numérateur lu) ; 10t − n.
- **4e196673** v1 (température à une heure) : heure d'avant ; d'après ; l'heure recopiée. v2 (heure d'une
  température) : heure voisine ; la température recopiée ; le rang k. v3 (masse) : nombre de graduations (sans ÷ 2) ;
  mois voisin ; le mois recopié. v4 (distance) : heure d'avant ; d'après ; l'heure recopiée.
- **6cabd2db** v1, v2 (sport préféré, 4 cases, + total en v2) : effectif − 1 (oubli) ; + 1 (compté deux fois) ;
  effectif de la catégorie voisine ; total : 4 (nombre de catégories) ; 17 ; 19. v3 (pluie, phrases dans le
  désordre) : valeur du jour voisin dans le tableau ; valeur de la phrase de même rang ; 0 quand il a plu.
- **b371908d** v2 (combien de villes d'au moins u °C) : « plus de » au sens strict ; 5 − bon compte ; « au plus ».
- **78dcb478** v2 (sac tout rouge) : rouge (1) : n ; 1/n ; 0 ; verte (0) : 1 ; 1/n ; n. v7 (numérateur d'une
  probabilité ni certaine ni impossible) : d (certain) ; 0 (impossible) ; d + 1.
- **101cd4bd** v1 (un nombre) : a ; b/a (b ≥ 2) ; 1/6 (a ≠ 6). v2 (nombre absent) : 1/a ; 1 ; b/a. v3 (pair) : a/2 ;
  2/a ; 1/a. v4 (multiple de b) : c (nombre d'issues) ; 1/b ; b/a.
- **4290259a** v1 : a/c ; c ; c/b. v2 : a/b ; b ; 1/2 (probabilité au lieu de fréquence, b/a ≠ 1/2). v3 : b/a
  (face au lieu de pile) ; a − b ; a/(a − b).
- Préparation : **5081e180** v1 (nombre d'issues) : sac : a + b + c ; dé : 5 ; pièce : 1. **07fdaf1b** v1 (dé, 2
  cases) : 6 − a (les autres issues) ; a + 1 ; « sur » : a ; 5. v2 (sac, 2 cases) : T − a ; nombre de boules d'une
  autre couleur ; « sur » : 3 (nombre de couleurs) ; T − a.

Chaque liste est une intention : à l'écriture, les erreurs qui égalent la réponse sur des tirages sont gardées ou
remplacées, et le journal dit les écarts.

### Question posée à David

Les deux phases 0 (30 modèles neufs ; erreurs prévues des modèles repris) : oui ? Recommandation : oui.

## Lot écrit (2026-12-15)

- Modèles neufs : `questions/series-6e-probabilites.py` → `scripts/questions/6e-series-probabilites/` (30
  fichiers, sans id). Specs vertes sur les 30 (`question:specs --file`, 0 avertissement) ; erreurs vérifiées sur
  479 tirages (valeurs comparées en fractions exactes). `create-questions` simulé contre la prod : 30 à créer, 0 en
  base. Essai local : 30 brouillons créés (copie du dossier), aperçus admin vus (`pnpm voir --chrome`) de C1, M10,
  P1, P5, P6, A1 : 0 erreur de console.
- Écarts à la phase 0 :
  - **P5** : « le sac qui a le plus de rouges » et « la probabilité de l'autre sac » sont la même valeur ; la
    troisième erreur devient « rouges du bon sac sur les boules des deux sacs » ;
  - **P1** : données fixes (2 variations), pour garantir trois erreurs distinctes ; P2 : une variation, n tiré ;
  - tirages restreints là où deux erreurs tombaient ensemble : P4 (g ≠ parts perdues), A1 (c ≠ 5, c² ≠ N,
    c² ≠ 2N) ;
  - M1 : variable `e` renommée `w` (Euler) ; tableaux de P1 et P2 : en-têtes raccourcis (« Âge min. »,
    « Prix (€) ») après la capture sur iPhone, où la 4e colonne sortait de l'écran ; A1 : les deux cases en
    liste.

### Écriture en prod (David)

Brouillons des 30 neufs (écrit leurs ids dans les fichiers de la branche) : taper `!` à la main, puis coller

```
cd /Users/david/Coding/js/ubumaths-wt-series-6e-probabilites && pnpm tsx scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-6e-probabilites/scripts/questions/6e-series-probabilites --publier
```

## Erreurs prévues des modèles publiés : lot écrit (2026-12-15)

- Générateur `questions/series-6e-probabilites-erreurs.py` ; instantané de prod dans
  `scripts/questions/6e-series-probabilites-publies/`, copies modifiées dans `…-erreurs/` ; lot
  `probabilites-erreurs-6` de `update-published-questions.ts`.
- 114 erreurs sur 40 cases, 145 specs ; vérifiées sur 1 703 001 tirages. Specs vertes sur les 11 ; contrôle par
  script : seuls `expectedErrors` et `testSpecs` changent ; simulation : 11 cibles.
- Écarts à la phase 0 :
  - c382e240 v4 : deux cases de pluie égales font tomber « année voisine » ou « ville voisine » sur la réponse
    (0,37 % des tirages) ; garde impossible sous 500 caractères ; le moteur ignore une erreur égale à la réponse ;
  - c382e240 v1 : deux pays de même population (une chance sur 10⁸), non gardé ;
  - 78dcb478 v7 : erreur retirée, la case est jugée par ses règles seules (`rulesSuffice`), le générateur refuse ;
  - d8a1484c v5 : « numérateur lu » = u (étiquettes en fractions irréductibles) ;
  - 4e196673 v1 : heure voisine qui tombe sur la réponse → heure recopiée, ou trait de grille voisin ;
  - ailleurs, une erreur qui égalerait la réponse ou une autre erreur reprend une autre erreur de la case
    (doublon inerte).
- Avertissements restants : 07fdaf1b v3, v4 et c382e240 v3, variations hors des séries.

## Journal

- 2026-12-15 : chapitre retrouvé (7 points, 0 série) ; 33 modèles exportés et lus ; composition et page publiées.
- 2026-12-15 : composition validée (4 × oui) ; phases 0 du lot et des erreurs prévues proposées.
- 2026-12-15 : phases 0 validées (oui) ; worktree ouvert ; 30 neufs écrits et vérifiés ; erreurs des publiés confiées à un agent.
- 2026-12-15 : 30 brouillons en prod (David) ; migration de rangement ; erreurs des 11 publiés ; fichier des séries essayé en local (24 séries) ; PR du lot.
- 2026-12-15 : PR #4165 mergée (job rouge hors sujet relancé, merge à la main : diff trop gros).
- 2026-12-15 : `db:migrate` (avec la racine carrée 3e, session prévenue) ; rangement vérifié ; erreurs des 11 publiés en prod.
