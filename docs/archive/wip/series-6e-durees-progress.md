# Chantier `series-6e-durees` — séries « Je vérifie que j'ai compris », horaires et durées (6e)

## Reprendre ici

_Mis à jour le 2026-12-15, chantier clos._

- **État** : clos — 17 séries en prod (16 typées + 1 Préparation), rattachées au modèle de chapitre (0 chapitre de
  classe lié), 21 modèles neufs publiés, erreurs prévues de 22 publiés · **Prochaine action** : aucune (ch. 14 :
  `/series-chapitre 6`) · **En attente de David** : rien · **Pièges en cours** : aucun · **Worktree / branche** :
  aucun après le merge.

---

## Chapitre (prod, lecture seule, 2026-12-15)

- Modèle de chapitre **« Organiser son temps : horaires et durées »**, `4d84b36f-8e75-42d5-91ed-219b241e626b`, grades
  `6`, brouillon. Chapitres de classe liés : **0**. Aucune série rattachée. Nom court du niveau : « 6e ».
- 5 points reliés : 6-156 (jours d'une année, siècle, millénaire) et 6-159 (convertir des durées) sur « Grandeurs et
  mesures › Durées › conversions » (`04611ba1`) ; 6-157 (horaire ou durée à partir des deux autres), 6-158
  (problèmes), 6-206 (calculer sur des durées) sur « … › calcul de durées » (`04cc82a4`). Troisième sous-notion de
  « Durées » (`e03bc9cc`) : « lecture de l'heure » (`22a537d4`), sans point de 6e.
- BO (`cycle-3/6-grandeurs.md`, « Le repérage dans le temps et les durées ») : automatismes (lire l'heure à la
  seconde, placer les aiguilles, unités et relations, jours d'une année, siècle, millénaire, quart et demi-heure) ;
  objectifs : calculs sur horaires et durées, problèmes, conversions. Ni démonstration, ni algorithme, ni
  approfondissement (calendriers et clepsydres : mise en perspective historique). `6-nombres.md` relie la
  numération sexagésimale à la division euclidienne.

## Inventaire (prod, publiés, 2026-12-15)

Tous publiés, aucun brouillon ; exportés et lus variation par variation (scratchpad). **Aucun Cours** (sauf
fa2e1ec0 v2, « À savoir » à choix), **aucune Méthode**, **aucune soustraction de deux durées** (663fafd3 et 0bb7a4ca
partent de deux horaires).

| Point | Modèles publiés de 6e (id8, nb de var.)                                                                                                                                                                                                                                                                |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 6-156 | ffca5b4a (3, siècles, millénaires, jours d'une année)                                                                                                                                                                                                                                                  |
| 6-159 | 11 « Convertir des durées » à 1 var. (018c28a6, 0d7faf05, 5c5b5d76, b409c04c, ebdc9d34, 3e21300d, ed61b1c5, 4c1139bc, 65c32979, 35ce2472, 38ba3458) + 311bf024 (2) ; fc244fa1 (6, j, semaines, mois) ; d48bdef9 (4, avec les s) ; ee8d7130 (4, heures décimales) ; fa2e1ec0 (4, unités, quart d'heure) |
| 6-206 | de806bd6, 90aaf9dd, 7a1bce0f, 2f3b42a3, 66348f97, 75956b22 (1 chacun, « Ajouter des durées » ×3 niveaux, en cases h/min ou en réponse libre) ; 4e63215d (3, avec les s)                                                                                                                                |
| 6-157 | c98a5fc6 (4, horaire de fin, de début, après minuit) ; 663fafd3, 0bb7a4ca (1 chacun, durée d'après deux horaires)                                                                                                                                                                                      |
| 6-158 | ee82f057 (3)                                                                                                                                                                                                                                                                                           |

Doublons : 5c5b5d76 et b409c04c, ebdc9d34 et 3e21300d diffèrent par les minutes tirées (dizaines ou quelconques) ;
90aaf9dd, 2f3b42a3, 75956b22 sont les « Ajouter » de de806bd6, 7a1bce0f, 66348f97 en réponse libre.

Préparation : CM1-CM2 sous « lecture de l'heure » et « calcul de durées » (16d78592, 35ba6a94, 9e655e1a, dd81eefb,
f3f00294, 68134013, cdec9199, 99f80f5e, 2fda6db8, 57846784) ; CE1-CE2 écartés.

**Erreurs prévues** : 22 modèles retenus (Préparation comprise) ont des cases sans erreur prévue, 41 cases (liste
dans le fichier de composition, `ERREURS_A_ECRIRE`). fa2e1ec0, fc244fa1, d48bdef9, ee8d7130, 4e63215d, c98a5fc6 en
ont.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-15)

Données : [`questions/series-6e-durees-composition.py`](../../wip/questions/series-6e-durees-composition.py) (séries,
modèles × quantité, variations retenues, à écrire, notes, écartés ; totaux par le script). Page à cocher par série :
https://claude.ai/artifact/J37aRN751pkGWezjJbrzXu (capacité `db`).

| Partie                      | Groupes · types                                                                                                                          | Séries | À écrire |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Convertir des durées     | Unités de durée C A · Heures, minutes et secondes M A · Heures décimales C M A · Bilan (14)                                              | 8      | 8        |
| 2. Calculer avec des durées | Ajouter et soustraire des durées C M A · Horaires et durées C M A · Problèmes d'horaires et de durées P · Bilan (17)                     | 8      | 13       |
| Préparation                 | Lire l'heure et calculer des durées au CM1 et au CM2 : 16d78592 v1 · 35ba6a94 v1 · 9e655e1a v3 · f3f00294 v2 · 2fda6db8 v2 · 68134013 v1 | 1      | 0        |

Rangement : partie 1 → « conversions », partie 2 → « calcul de durées » (bilans compris) ; chaque groupe a un nom
de groupe. 17 séries, 101 questions (script de la composition ; cartes pour 0). **21 modèles à écrire**
(`grades: ['6']`) : 4 cartes (unités, heures décimales, ajouter et soustraire, horaire et durée), 4 vrai/faux,
8 Méthodes, 1 Application (soustraire des durées), 4 Problèmes (correspondance, nuit, matinée de cours, gâteau).

### Questions posées à David

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation « Lire l'heure et calculer des durées au CM1 et au CM2 », `niveauxPreparation: ["CM1", "CM2"]` (lire
   l'heure et placer les aiguilles : automatismes de 6e sans point de 6e) ? Recommandation : oui.
3. Erreurs prévues des 22 modèles repris (41 cases) dans ce chantier, phase 0 à part ? Recommandation : oui.
4. Écarter les 5 doublons (90aaf9dd, 2f3b42a3, 75956b22 ; 5c5b5d76, 3e21300d) ? Recommandation : oui.

### Réponse de David (2026-12-15)

« oui » : composition validée ; **2. oui** (Préparation « Lire l'heure et calculer des durées au CM1 et au CM2 »,
`niveauxPreparation: ["CM1", "CM2"]`) ; **3. oui** (erreurs prévues des modèles repris dans ce chantier, phase 0 à
part) ; **4. oui** (5 doublons écartés).

## Lot des modèles : phase 0 (proposée le 2026-12-15)

21 modèles neufs, en brouillon, `grades: ['6']`. Rangement : A à D sous « conversions » (`04611ba1`, points 6-156 et
6-159), E à G sous « calcul de durées » (`04cc82a4`, points 6-157, 6-158, 6-206) : chaque point est sur le nœud du
modèle, aucun refus de rangement à prévoir. Formes : **Cours** = 4 cartes (`courseCard`, un modèle chacune, non
évaluable) et 4 vrai/faux ; **Méthodes** = choix **simple** de la démarche, sans calcul, ou étapes à ranger ;
**Application et Problèmes** = cases à saisie (h et min séparées, comme c98a5fc6), **3 erreurs prévues par case**,
de vraies erreurs d'élèves, message au tutoiement, vérifiées sur tous les tirages (aucune n'égale la bonne réponse,
deux erreurs d'une case jamais égales ; sinon `{{if}}` ou tirage restreint). Chaque variation a un coup de pouce et
une correction (les étapes ne sont pas numérotées à la main). Cases à choix : pas d'erreur prévue (refusée par le
générateur), le piège de chaque option va dans la correction. Énoncés (`enonces-redaction.md`) : phrases à trou,
consigne courte à l'impératif de la liste commune en `exerciseInstruction`. Horaires écrits « 9 h 05 »
(`\unit{h}`), minutes à deux chiffres. Titres vérifiés : aucun en prod (« Soustraire deux durées » distinct du
publié « Soustraire des durées »). Question d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls
admin et prof).

**A. Unités de durée · Cours** (6-159 ; C2 : 6-156)

1. C1 Carte « Cours : les unités de durée » : 1 min = 60 s ; 1 h = 60 min ; 1 j = 24 h ; 1 semaine = 7 j ; 1 an =
   365 j, 366 une année bissextile (une tous les 4 ans) ; 1 siècle = 100 ans ; 1 millénaire = 1 000 ans ; quart
   d'heure 15 min, demi-heure 30 min, trois quarts d'heure 45 min ; « les durées ne se comptent pas par 100 ».
2. C2 « Vrai ou faux : les unités de durée », 4 var. : une année compte toujours 365 jours (faux) ; un siècle, c'est
   100 ans (vrai) ; une heure, c'est 100 minutes (faux) ; trois quarts d'heure, c'est 45 minutes (vrai). ×2

**B. Heures, minutes et secondes · Méthodes** (6-159)

1. M1 « Méthode : changer d'unité de durée » choix simple, 3 var. (valeur tirée dans l'énoncé) : h → min, × 60
   (pièges : × 100 ; ÷ 60 ; × 10) ; min → s, × 60 (pièges : × 100 ; ÷ 60 ; + 60) ; min → h, ÷ 60 (n multiple de
   60 ; pièges : ÷ 100 ; × 60 ; − 60). ×2
2. M2 « Méthode : convertir des minutes en heures et minutes » choix simple : n de 70 à 290, pas multiple de 60 ;
   « chercher combien de fois 60 dans n : le quotient donne les heures, le reste les minutes » (pièges : diviser par
   100, n = 1 h et le reste ; écrire n ÷ 60 = 2,9… et lire 2 h 9 min ; retirer 60 une seule fois). ×1

**C. Heures décimales · Cours et Méthodes** (6-159)

1. C3 Carte « Cours : durées et nombres décimaux » : 0,5 h = 30 min ; 0,25 h = 15 min ; 0,75 h = 45 min ; 0,1 h =
   6 min ; 1,5 h = 1 h 30 min et non 1 h 50 min ; heures décimales → minutes : partie décimale × 60 ; minutes →
   heures : ÷ 60 (1 h 45 min = 1,75 h).
2. C4 « Vrai ou faux : durées et nombres décimaux », 4 var. : 1,5 h = 1 h 50 min (faux) ; 0,5 h = 30 min (vrai) ;
   2 h 30 min = 2,30 h (faux) ; 0,1 h = 6 min (vrai). ×2
3. M3 « Méthode : convertir des heures décimales en heures et minutes » choix simple : a,d h (d de 1 à 9, d ≠ 5) →
   « a h, puis 0,d × 60 min » (pièges : a h d min ; a h d0 min, on recopie les chiffres ; 0,d × 100 min). ×1
4. M4 « Méthode : écrire une durée en heures décimales » choix simple : a h m min (m = 15, 45, 6, 12, 18, 24…) →
   « a + m ÷ 60 » (pièges : a,m h ; a + m ÷ 100 ; a + 60 ÷ m). ×1

**D. Ajouter et soustraire des durées · Cours, Méthodes, Application** (6-206)

1. C5 Carte « Cours : ajouter et soustraire des durées » : heures avec heures, minutes avec minutes ; 60 min ou plus →
   1 h de plus (1 h 40 min + 2 h 35 min = 3 h 75 min = 4 h 15 min) ; pour soustraire, si les minutes ne suffisent
   pas, on échange 1 h contre 60 min (5 h 10 min − 2 h 40 min = 4 h 70 min − 2 h 40 min = 2 h 30 min) ; jamais de
   retenue de 100.
2. C6 « Vrai ou faux : calculer avec des durées », 4 var., durées tirées : « 2 h 50 min + 20 min = 2 h 70 min » est
   le résultat (faux) ; 1 h 45 min + 1 h 45 min = 3 h 30 min (vrai) ; 3 h − 1 h 20 min = 1 h 40 min (vrai) ;
   4 h 10 min − 1 h 30 min = 2 h 80 min (faux). ×2
3. M5 « Méthode : plus de 60 minutes dans un résultat » choix simple : « on trouve a h m min (m de 61 à 99) : retirer
   60 min et ajouter 1 h » (pièges : c'est fini ; retirer 100 min et ajouter 1 h ; écrire (a + m) h). ×1
4. M6 « Méthode : soustraire quand les minutes ne suffisent pas » choix simple : a h b min − c h d min, b < d →
   « échanger 1 h contre 60 min : (a − 1) h (b + 60) min − c h d min » (pièges : calculer d − b ; échanger 1 h contre
   100 min ; écrire des minutes négatives). ×1
5. A1 « Soustraire deux durées », 3 var., 2 cases (h, min), une heure toujours à échanger : v1 a h b min − c min
   (c > b) ; v2 a h b min − c h d min (b < d) ; v3 a h − c h d min. Erreurs, sur les trois : heures : l'heure échangée
   non retirée (a, a − c) ; minutes : soustraction à l'envers (c − b, d − b ; en v3 : d recopiée) et échange de 100
   (b + 100 − c, b + 100 − d, 100 − d). **Deux erreurs sur la case des minutes, une sur celle des heures** : pas
   d'autre erreur réelle (dit au journal à l'écriture). ×3

**E. Horaires et durées · Cours et Méthodes** (6-157)

1. C7 Carte « Cours : horaire et durée » : un horaire dit quand (9 h 40), une durée combien de temps (1 h 35 min) ;
   fin = début + durée ; durée = fin − début ; début = fin − durée ; compter par bonds jusqu'à l'heure pile ; après
   minuit, on repart de 0 h ; frise.
2. C8 « Vrai ou faux : horaires et durées », 4 var., horaires tirés : de 9 h 40 à 11 h 15, il s'écoule 1 h 35 min
   (vrai) ; « 14 h 30 » est une durée (faux) ; de 23 h à 1 h, il s'écoule 22 h (faux) ; un film de 1 h 50 min qui
   commence à 20 h 30 finit à 22 h 20 (vrai). ×2
3. M7 « Méthode : horaire ou durée, que calculer ? » choix simple, 3 var. (situation en mots, horaires tirés) : début
   et durée → début + durée ; début et fin → fin − début ; fin et durée → fin − durée (pièges : les deux autres
   calculs et début − fin). ×2
4. M8 « Méthode : calculer une durée par bonds » : 4 étapes à ranger, de h1 h m1 à h2 h m2 (m1 > m2, h2 − h1 de 2 à 3) : jusqu'à l'heure pile (60 − m1 min) ; d'heure pile en heure pile ; jusqu'à h2 h m2 (m2 min) ; ajouter les
   bonds. ×1

**F. Problèmes d'horaires et de durées** (6-158), 2 cases (h, min) chacun, 3 erreurs par case :

1. P1 « Problème : le train et sa correspondance » : départ h h m ; premier trajet a h b min ; attente w min ; second
   trajet c min ; arrivée ? Erreurs : l'attente oubliée ; minutes au-delà de 60 laissées (case minutes, et l'heure
   sans retenue) ; l'heure de retenue oubliée. Tirages tels que les minutes dépassent 60.
2. P2 « Problème : la nuit de sommeil » : couché à h1 h m1 (20 h 30 à 22 h 45), levé à h2 h m2 (6 h à 7 h 45, m2 <
   m1) ; durée ? Erreurs : coucher − lever (h1 − h2 h, m1 − m2 min) ; 24 h oubliées (h2 − h1 négatif remplacé :
   h2 + 12 − h1) ; minutes soustraites à l'envers (m1 − m2).
3. P3 « Problème : la matinée de cours » : début h h m (8 h ou 8 h 30, etc.), n cours de 55 min (n = 3 ou 4) et une
   récréation de 15 min ; fin ? Erreurs : récréation oubliée ; n × 55 min ajoutées comme n h 55 min ; retenue de 100.
4. P4 « Problème : le gâteau pour le goûter » : prêt à H h M ; préparation p min, cuisson c min ; à quelle heure
   commencer ? Erreurs : durées ajoutées au lieu de retirées ; cuisson seule retirée ; échange de 100 min.

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → C2, C4, M1 à M4 ; partie 2 → C6, M5,
M6, A1, C8, M7, M8, P1 à P4.

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-15)

22 modèles repris, **41 cases** sans erreur prévue (variations depuis 1). Message au tutoiement et spec `incorrect`
pour chaque erreur ; là où une erreur égale la bonne réponse ou une autre erreur sur un tirage, un `{{if}}` la
remplace par une autre vraie erreur (ou reprend une erreur précédente, doublon inerte). Ensuite : export,
`update-published-questions.ts` en simulation, lancé par David.

- **ffca5b4a** v1 (k siècles → ans) : 10k ; 1 000k ; k (recopié). v2 (k millénaires → ans ou siècles) : ans :
  100k ; 10 000k ; k ; siècles : 100k ; 1 000k ; k. v3 (jours d'une année) : bissextile → 365 ; 360 ; 364 ; non
  bissextile → 366 ; 360 ; 364 ; deux années → 732 ; 365 ; 700.
- **0d7faf05** (a h → min) et **ed61b1c5** (a min → s) : 100a ; a (recopié) ; 10a (a = 1 gardé : 10a = 10, distinct).
- **018c28a6** (60a min → h) et **4c1139bc** (60a s → min) : 60a ÷ 100 (décimal) ; 60a (recopié) ; 60a − 60 (gardé
  à a = 1, où il vaut 0 : remplacé par 6a).
- **b409c04c** (a h b min → min) : 100a + b ; a + b ; 60a.
- **ebdc9d34** (n = 60a + b min → h, min ; a = 1 ou 2) : heures : n ÷ 100 en entier quand il diffère de a ; a − 1
  (60 retiré une seule fois, a = 2) ; minutes : n − 100 (si n ≥ 100) ; n − 60 (a = 2) ; n (recopié). `{{if}}` sur
  chaque tirage où une erreur égale la réponse.
- **65c32979** (a,b h → min) : 60a + 10b (« 0,b h = b0 min ») ; 100a + 10b ; 60a + b.
- **35ce2472** (a + k/60 h → min, k = 6, 15, 30 : a,1 ; a,25 ; a,5) : 60a + les chiffres décimaux lus en minutes
  (a,25 → 60a + 25 ; a,5 → 60a + 50 ; a,1 → 60a + 10) ; 100 × la valeur ; 60a. Doublons gardés.
- **38ba3458** (a,b h → h, min) : minutes : b ; 10b ; heures : aucune erreur réelle (a recopiée est juste),
  avertissement gardé. **311bf024** v1 (a + k/60 h → h, min) : minutes : les chiffres décimaux recopiés (1, 25, 5) ;
  10 × ce nombre (10, 50 ; 25 gardé) ; 100 × la partie décimale ; heures : aucune erreur réelle.
- **de806bd6** (a h b min + c min), **7a1bce0f**, **66348f97** (a h c min + b h d min) : erreurs des tirages **avec
  retenue** (somme des minutes ≥ 60) : heures : retenue oubliée ; minutes : non converties (≥ 60) ; somme − 100
  (retenue de 100, quand ≥ 100 ; sinon somme − 40, « 1 h = 100 min » lu à l'envers, ou doublon inerte). Tirages sans
  retenue : aucune erreur réelle, doublon inerte.
- **663fafd3** (durée d'un épisode, réponse avec unité, de a h b min à a h b min + c min) : fin − début en base 100
  quand l'heure change (c − 40 min) ; c h ; c + 60 min. **0bb7a4ca** (durée de a h c min à q h r min) : (q − a) h
  (r − c) min sans échange (minutes à l'envers : c − r) ; base 100 ; durée totale en minutes sans l'unité juste.
- **ee82f057** v1 (n séances de d min) : heures : n ; t ÷ 100 ; minutes : t (non converti) ; t − 100 ; d. v2 (car,
  arrêt) : arrêt oublié ; minutes non converties ; retenue oubliée. v3 (cinéma, publicités) : publicités oubliées ;
  base 100 ; durée totale lue de l'horaire de fin.
- Préparation : **16d78592** v1 (lire h min s) : minutes : ⌊m ÷ 5⌋ (le chiffre lu sous l'aiguille) ; s (aiguilles
  confondues) ; secondes : ⌊s ÷ 5⌋ ; m ; heures : h + 1 (quand m ≥ 30). **9e655e1a** v3 (après-midi) : heures : h
  (sans + 12) ; h + 13 (quand m ≥ 30) ; minutes : q (le chiffre lu) ; 5q (graduations oubliées, r ≠ 0).
  **f3f00294** v2 (durée entre deux horloges) : fin − début en base 100 ; minutes à l'envers ; heures pleines comptées
  une fois de trop. **2fda6db8** v2 (t s → min, s) : t ÷ 100 et le reste ; n + 1 ; t − 60. **68134013** v1 (heure
  d'arrivée) : minutes non converties ; retenue oubliée ; durée prise pour l'horaire.

Chaque liste ci-dessus est une intention : à l'écriture, les erreurs qui égalent la réponse sur des tirages sont
gardées ou remplacées, et le journal dit les écarts.

### Question posée à David

Les deux phases 0 (21 modèles neufs ; erreurs prévues de 41 cases) : oui ? Recommandation : oui. **Réponse : oui.**

## Lot écrit (2026-12-15, PR #4151)

- Modèles neufs : `questions/series-6e-durees.py` → `scripts/questions/6e-series-durees/` (21 fichiers, sans id).
  Specs vertes sur les 21 (`question:specs --file`, 0 avertissement) ; erreurs vérifiées sur 1 191 209 tirages.
  `create-questions` simulé contre la prod : 21 à créer, 0 en base ; aucun titre pris. Essai local : 21 brouillons
  créés, aperçus admin vus (`pnpm voir --chrome`) de A-C1, C-M3, D-C5, D-A1, E-M7, E-M8, F-P2, F-P4 : 0 erreur de
  console. Pièges : variable `i` (P2, P4) refusée (« Complex numbers »), renommée `u` ; P1, l'erreur « attente
  oubliée » égalait la réponse ou la retenue : conditions revues.
- Erreurs prévues des publiés : `questions/series-6e-durees-erreurs.py`, instantané
  `scripts/questions/6e-series-durees-publies/` → `scripts/questions/6e-series-durees-erreurs/`, lot
  `durees-erreurs-6`. **81 erreurs, 115 specs** sur 38 cases, vérifiées sur 353 961 tirages (aucune erreur égale à la
  réponse, une valeur répétée garde son message, aucune valeur négative) ; contrôle par script : seuls
  `expectedErrors` et les specs ajoutées changent. `question:specs` vert sur les 22 ; simulation du lot : 22 cibles.
- Écarts à la phase 0 des erreurs (intention, cf. ci-dessus) :
  - sans erreur, avertissement gardé : heures de **38ba3458**, de **311bf024** v1 et de **ee82f057** v3 (la bonne
    réponse est recopiée de l'énoncé) ; les autres avertissements de `question:specs` portent sur des variations
    hors des séries ;
  - **018c28a6**, **4c1139bc** : « 60a − 60 » remplacé par 3 600a (« multiplié au lieu de divisé ») ;
  - **ebdc9d34** heures : « n ÷ 100 » égale toujours la réponse ou a − 1, seule a − 1 reste ;
  - **0bb7a4ca** : « durée sans l'unité juste » remplacée par « heure de fin recopiée » ; base 100 gardée par un
    `{{if}}` quand d = 40 (elle égalait les minutes à l'envers) ;
  - **ee82f057** v3 : seule « publicités oubliées » (base 100 et durée lue de l'horaire de fin ne se calculent pas
    à partir de ce que l'énoncé donne) ; **68134013** : une erreur par case, en chaîne (retenue, non converties,
    soustrait, durée recopiée) ;
  - **2fda6db8** v2 : t ÷ 100, n − 1, n + 1 (arrondi) en minutes ; t, t mod 100, y + 60 en secondes.

### Écriture en prod (David)

Brouillons des 21 neufs (écrit leurs ids dans les fichiers de la branche) : taper `!` à la main, puis coller

```
cd /Users/david/Coding/js/ubumaths-wt-series-6e-durees && pnpm tsx scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-6e-durees/scripts/questions/6e-series-durees --publier
```

Erreurs prévues des 22 publiés (à lancer maintenant ou après le merge, depuis le worktree tant qu'il existe) :

```
cd /Users/david/Coding/js/ubumaths-wt-series-6e-durees && pnpm tsx scripts/update-published-questions.ts --lot durees-erreurs-6 --publier
```

## Journal

- 2026-12-15 : chapitre retrouvé (5 points, 0 série) ; 28 modèles de 6e et 10 de CM exportés et lus ; composition et
  page publiées.
- 2026-12-15 : composition validée par David (4 × oui) ; phases 0 du lot et des erreurs prévues proposées.
- 2026-12-15 : phases 0 validées (oui) ; lot écrit et vérifié, PR #4151 ouverte ; brouillons à créer par David.
- 2026-12-15 : brouillons créés en prod (21 ids sur la branche) ; migration de rangement générée (8 sous
  « conversions », 13 sous « calcul de durées »), test d'intégration vert ; erreurs prévues écrites en prod par David
  (22 modifiés) ; PR #4151 mergée ; `db:migrate` à lancer par David.
- 2026-12-15 : `db:migrate` (David) : rangement vérifié en prod ; relecture des 21 brouillons demandée.
- 2026-12-15 : relecture validée (David) ; fichier des séries écrit, simulé, essayé en local.

## Fichier des séries (2026-12-15)

- Générateur `questions/series-6e-durees-fichier.py` → `scripts/series/chapitres/6-horaires-et-durees.json` : 16
  séries typées + 1 Préparation, 105 items (101 questions de la composition + 4 cartes) ; aucun titre pris dans les
  fichiers de 6e ; modèles existants tous publiés, de 6e (Préparation : CM1, CM2).
- Simulation contre la prod : 38 refus, tous « pas publié (draft) » des 21 neufs (attendu avant la publication).
- Essai local (vrai modèle de chapitre en local ; chapitre d'essai dans « 6A West Bay », lien, `source_id` de sa
  Préparation ; 21 neufs publiés en local) : 17 enregistrées, rattachées, publiées ; relance : rien d'écrit. Page du
  chapitre côté prof (`--ordi`) : Préparation, deux parties, groupes, bilans en fin de partie, 0 erreur de console.

Commandes de David, dans l'ordre (taper `!` à la main, puis coller) :

```
cd /Users/david/Coding/js/ubumaths && pnpm tsx scripts/questions/publier-lot.ts --dir scripts/questions/6e-series-durees --publier
```

```
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-6e-durees-fichier/scripts/series/creer-series-chapitre.ts --fichier /Users/david/Coding/js/ubumaths-wt-series-6e-durees-fichier/scripts/series/chapitres/6-horaires-et-durees.json --publier
```

- `publier-lot --publier` (David) : 21/21 publiés, statut relu. Simulation relancée : 17 séries prêtes, 0 refus.
- `creer-series-chapitre --publier` (David) : 17 séries enregistrées, 17 rattachées au modèle, 0 publication
  (0 chapitre lié). Vérifié en prod : 17 rattachements, 16 typées toutes avec notion et partie, 1 Préparation.
  Fichier avec ses ids mergé (PR #4156). Chantier clos ; ch. 13 coché dans le journal de 6e.
