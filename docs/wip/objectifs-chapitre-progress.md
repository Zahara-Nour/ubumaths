# Objectifs des chapitres

## Reprendre ici

- **État** : étapes 1 et 2 validées ; étape 3 (le site) finie et **en prod** (0.185.0, 2026-12-27). Les 103 modèles
  neufs des 32 objectifs sont écrits, simulation verte, joués en base locale, vus à l'écran par sondage (12 modèles) :
  Formes 13, Racines 28, Parabole 18, Équations 20, Signe et inéquations 17, Problèmes et raisonnement 7.
- **Prochaine action** : le pilote est en place en prod (2026-12-27) : 103 modèles publiés, 32 objectifs dans
  « Les exercices » (#4739), 7 séries en double retirées (#4742). Reste l'étape 4, l'essai par quelques élèves, puis
  l'étape 5 : les 110 autres chapitres, par le skill `/objectifs-chapitre`, un chapitre par
  session, réservé dans [objectifs-lots.md](objectifs-lots.md) (`pnpm objectifs`).
- **En attente de David** : regarder l'aperçu
  `/dashboard/teacher/contenu/templates/0be4f7e7-9e33-48b8-857c-417dcc974dae/apercu` ; dire dans quelle classe et par
  quel modèle de chapitre faire l'essai.
- **Deux modèles de chapitre en 1re spé** : les objectifs sont dans « Sortir du modèle linéaire : le second degré »
  (`0be4f7e7`, aucune classe). Les PDF de David et ses classes 1SPE 1 et 1SPE 2 sont sur « Le modèle quadratique »
  (`f74e72c8`). David n'a pas voulu y ajouter les objectifs le 2026-12-27 ; à lui reposer pour l'étape 4.
- **Pièges** : une carte de cours ne compte jamais dans « me tester » ; ranger les objectifs d'un chapitre dans
  une seule section ; un modèle partagé ne se découpe pas sur place (voir plus bas) ; `pool` n'est jamais montré à
  l'élève : un choix de mots s'écrit en bloc `choix`.
- **Worktree** : aucun (celui du remplissage est retiré au merge de sa PR).
- `9adefa88` (1re techno) n'est dans aucun paquet : O8i et les modèles neufs le remplacent.

## Tranché par David (2026-12-27)

- Pas de nombre limité d'objectifs ; ne pas calquer les points du programme.
- Énoncé clair pour un élève ; un savoir-faire, jamais une question de cours.
- Un objectif se relie à des modèles de questions qui le font travailler et le valident.
- Modifier, retirer ou ajouter des modèles est permis : c'est le moment, peu d'élèves utilisent le site.
- **Un objectif ne promet que ce que la réponse de l'élève peut montrer** : le résultat, par n'importe
  quelle méthode. Le choix de la méthode est un objectif séparé. Donc jamais « sans le discriminant ».
- **Chaque objectif a deux paquets de modèles de questions** : « m'entraîner » (avec aide) et « me tester »
  (sans aide). Un modèle peut être dans les deux. Pas de « sur-modèle » : l'objectif rassemble des
  modèles ordinaires.
- **« Me tester » : un modèle par type de question**, tous à réussir pour valider l'objectif. Les types
  suivent les erreurs possibles, pas les méthodes (factoriser : a = 1, a ≠ 1, racine double, pas de
  racine). Beaucoup d'objectifs n'en ont qu'un.
- **Validation : la règle des séries, telle quelle** (`series-mastery.ts`, ADR 0060) : chaque modèle de
  « me tester » juste sur les deux derniers jours où l'élève y a répondu, la dernière réponse du jour
  comptant seule. Un objectif validé peut se perdre. Aucun indice dans « me tester ».
- **Case cochée par l'élève** : retirée quand l'objectif a des questions, remplacée par un état calculé
  (gris, orange avec « 2 / 4 », vert, comme les séries). Gardée pour un objectif sans question, avec la
  mention « à cocher toi-même ».
- **Un approfondissement du programme n'est jamais un objectif** (`exigence = approfondissement`) : les
  séries « Pour aller plus loin » restent, sans compter.

## Ordre du chantier (validé le 2026-12-27)

Pilote : le second degré de 1re spé en entier, avant les 110 autres chapitres.

1. La liste des objectifs, validée par David.
2. Pour chaque objectif, ses deux paquets : modèles à découper, à créer, à retirer.
3. Le site : lien objectif ↔ modèles, état calculé, boutons « M'entraîner » et « Me tester ».
4. Essai par quelques élèves (le modèle de chapitre est en brouillon : il faudra le rendre visible à une classe).
5. Les 110 autres chapitres, par le skill `/objectifs-chapitre` (à part de `/series-chapitre`, David, 2026-12-27).

## Second degré (1re spé) : les 32 objectifs (validés par David le 2026-12-27)

**Formes**

1. Reconnaître une fonction du second degré et dire sous quelle forme elle est écrite
2. Développer une forme factorisée ou canonique
3. Mettre une expression du second degré sous forme canonique
4. Choisir la forme la plus pratique pour répondre à une question

**Racines et factorisation**

5. Vérifier qu'un nombre est une racine
6. Donner les racines d'une expression factorisée
7. Trouver l'autre racine quand j'en connais une
8. Factoriser une expression du second degré
9. Choisir la méthode la plus rapide pour factoriser
10. Écrire les fonctions du second degré qui s'annulent en deux nombres donnés
11. Donner la somme et le produit des racines

**Parabole et variations**

12. Trouver le sommet et l'axe de symétrie d'une parabole
13. Trouver le maximum ou le minimum d'une fonction du second degré, et dire où il est atteint
14. Dresser le tableau de variations d'une fonction du second degré
15. Comparer deux images par une fonction du second degré
16. Associer une parabole à son expression
17. Retrouver l'expression d'une fonction à partir de sa parabole
18. Lire sur une parabole les racines, le signe de a et celui du discriminant

**Équations**

19. Dire combien de solutions a une équation du second degré
20. Résoudre une équation du second degré
21. Choisir la méthode la plus rapide pour résoudre une équation du second degré
22. Trouver pour quelles valeurs de m une équation a deux solutions, une seule ou aucune

**Signe et inéquations**

23. Étudier le signe d'une expression du second degré
24. Lire le signe d'une fonction sur sa courbe
25. Résoudre une inéquation du second degré
26. Dire où une parabole est au-dessus ou en dessous d'une droite
27. Trouver l'ensemble de définition d'une fonction avec une racine carrée ou un quotient

**Problèmes et raisonnement**

28. Résoudre un problème concret avec une fonction du second degré
29. Distinguer une identité d'une équation
30. Dire si une lettre est une variable, une inconnue ou un paramètre
31. Reconnaître une condition nécessaire, une condition suffisante
32. Utiliser une contraposée

N° 14 (tableau de variations) : aucun modèle dans les séries du chapitre ; regarder `0113c53d`
« Variations et extremum d'une fonction du second degré » (1re spé, publié).
N° 8 : trouver deux entiers de somme et de produit donnés va dans « m'entraîner ».

## Les deux paquets de chaque objectif (étape 2)

**Formes : validé par David le 2026-12-27.** « Me tester » cache les indices.

1. Reconnaître une fonction du second degré, et sa forme
   - M'entraîner : `2871990c` (oui / non, trop facile pour valider), `44b58fce`, `64e53490`.
   - Me tester : **à créer** « parmi quatre expressions, cocher celles du second degré » ; `44b58fce`.
2. Développer une forme factorisée ou canonique
   - M'entraîner : (x − 3)² + 5 (variation 2 de `45e47034`) ; coefficient en fraction (variation 1 de `5d8d9436`).
   - Me tester : 2(x − 3)² + 5 (variation 1) ; 2(x − 1)(x + 4) (variation 3). **Découper `45e47034`.**
3. Forme canonique
   - M'entraîner : `4bbc0109` ; **à créer** « compléter x² − 6x = (x − …)² − … » ; variations 3 (b impair) et
     4 (depuis la forme factorisée) de `a9aece33`.
   - Me tester : a = 1 (variation 1), a ≠ 1 (variation 2). **Découper `a9aece33`.** Pas de fraction : le BO
     demande des « cas simples ».
4. Choisir la forme la plus pratique
   - M'entraîner : `b280b04b` (cinq questions fixes, sans nombres), `9e5c79e3` (montre le résultat, pas le choix).
   - Me tester, **3 à créer** : les trois écritures données avec des nombres, laquelle choisir pour résoudre
     f(x) = 0 / trouver le sommet / calculer f(0).

**Racines et factorisation : validé par David le 2026-12-27.** (vN = variation N)

5. Vérifier qu'un nombre est une racine
   - M'entraîner : `a0089728` (oui / non).
   - Me tester : **à créer** « calculer P(3), puis conclure ».
6. Racines d'une expression factorisée — **découper `1b1a6d7b`**
   - M'entraîner : v1, v2, (2x − 6)(x + 5).
   - Me tester : **à créer** 2(x − 3)(x + 5) ; v3, x(2x + 6) ; v4, (3x − 2)(x + 4).
7. L'autre racine quand j'en connais une
   - M'entraîner : `f6219e5a`, `a408fd96`, v2 de `9adefa88`.
   - Me tester : **à créer** même question, sans dire la méthode.
8. Factoriser — **découper `604f83b7`**
   - M'entraîner : racines données (v1, v3) ou à calculer (v2), racines avec √ (v5), identité remarquable
     (v6, v7), facteur commun (v8, et v3 de `9adefa88`), racine évidente (`2dd2b712`) ; **à créer** « deux
     entiers de somme et de produit donnés ».
   - Me tester, même énoncé « Factorise, si c'est possible » (tiré de v9 à v11) : a = 1 ; a ≠ 1 ; racine
     double ; pas de racine.
9. Méthode la plus rapide pour factoriser — **découper `34833ca9`**
   - M'entraîner : `34833ca9` avec indices, racine évidente comprise (v4).
   - Me tester, mêmes quatre choix partout : identité remarquable, facteur commun, deux entiers,
     discriminant (v5 a des nombres fixes : les faire varier).
10. Fonctions qui s'annulent en deux nombres donnés — **découper `aab8e41c`**
    - M'entraîner : a donné (v1), a par P(0) (v2).
    - Me tester : toutes ces fonctions (v3) ; celle qui passe par A (v4).
11. Somme et produit des racines — **découper `0dee4515` et `88a4432e`**
    - M'entraîner : a = 1 (v1 de chacun).
    - Me tester : a ≠ 1 (v2 de chacun).

**Modèle partagé = jamais découpé ni supprimé sur place** : il sert à d'autres chapitres (relevé en prod du
2026-12-27 : `1b1a6d7b`, `9adefa88`, `aab8e41c`, `56b1803f`, `1acb6d47`, `7efa9e79`, `493adeb4`, `f81b8735`
servent aussi au second degré de 1re générale). On crée les nouveaux à côté. `9adefa88` : seulement retiré de
ce chapitre-ci. `604f83b7`, `a9aece33`, `56b1803f`, `87140df3`, `aab8e41c` : aussi dans une série hors chapitre.

**Parabole et variations : validé par David le 2026-12-27.**

12. Sommet et axe de symétrie
    - M'entraîner : `9f00da01`, `f81b8735`, `493adeb4`, lire le sommet sur la courbe (v4 de `56b1803f`).
    - Me tester, sommet **et** axe demandés (tirés de `56b1803f`) : forme canonique (v1), factorisée (v3),
      développée (v2).
13. Maximum ou minimum, et où il est atteint
    - M'entraîner : `1acb6d47`.
    - Me tester, **2 à créer** : depuis la forme canonique, depuis la forme développée.
14. Tableau de variations
    - M'entraîner : `0113c53d` (phrase à compléter), `e539088a` (tableau, forme factorisée et ax² + c).
    - Me tester, **2 à créer** : tableau depuis la forme canonique, depuis la forme développée.
15. Comparer deux images — **découper `6ea9ece7`** (vérifier ce que tire chacune des 3 variations)
    - M'entraîner : `6ea9ece7`, avec indice.
    - Me tester : même côté de l'axe ; de part et d'autre de l'axe.
16. Associer une parabole à son expression
    - M'entraîner : ax² (v1), ax² + c (v2) de `7efa9e79`.
    - Me tester : forme factorisée → courbe (v3), courbe → expression (v4) ; **à créer** forme canonique → courbe.
17. Retrouver l'expression à partir de la parabole — **dédoubler `87140df3`**
    - M'entraîner : sommet et point donnés par écrit (v3), a en fraction (v1).
    - Me tester : on lit le sommet et un point (v2) ; **à créer** on lit les racines et un point.
18. Lire sur une parabole : `eae2ff6a` (racines) et `80489c90` (signes de a et de Δ), dans les deux paquets.

**Équations : validé par David le 2026-12-27.** Les quatre modèles à découper ne servent qu'ici.

19. Combien de solutions — **découper `32993a13`**
    - M'entraîner : `b09c430a`, Δ donné (v1 à v3).
    - Me tester, même énoncé (parler d'équation, pas de polynôme) : deux solutions (v4), une seule (v6),
      aucune (v5).
20. Résoudre — **découper `ab2bfc54`**
    - M'entraîner : `bcb8a4ce`, `d91a0f77`, `f69a6e9e`, `c2e70ba1`, `25a7549a`, `f199b3c7`, a = 1 (v1),
      ax² = bx (v7).
    - Me tester : a ≠ 1 (v2), valeurs exactes avec √ (v5), une solution (v3), aucune (v4), termes des deux
      côtés (v6).
21. Méthode la plus rapide pour résoudre — **découper `a08d33ab`**
    - M'entraîner : `a08d33ab` avec indices, identité remarquable comprise (v4).
    - Me tester, mêmes quatre choix partout : isoler x² (v1), x en facteur (v2), produit nul (v3),
      discriminant (v5, nombres à faire varier).
22. Valeurs de m — **découper `29f4ca68`**
    - M'entraîner : m devant x (v3), mx² (v4).
    - Me tester : deux solutions (v1), une seule (v2) ; **à créer** aucune.

**Signe et inéquations : validé par David le 2026-12-27.** Partagés avec la 1re générale, donc nouveaux
modèles à côté : `afe51ac4`, `568c7bee`, `82e40d16`, `33dffa7a`, `5397c20f`, `389d8354`.

23. Étudier le signe
    - M'entraîner : `568c7bee`, `afe51ac4`, tableau avec (u − x) (v3 de `82e40d16`).
    - Me tester : tableau de signes, forme factorisée (v2 de `82e40d16`) ; **à créer** tableau, forme
      développée ; signe constant ou racine double, cinq choix (`b48d72dd`).
24. Lire le signe sur une courbe
    - M'entraîner : v1 et v3 de `33dffa7a`, tableau d'une droite (v3 de `5397c20f`).
    - Me tester : tableau de signes (v1, v2 de `5397c20f`) ; ensemble où f(x) ≥ 0 (v2 de `33dffa7a`).
25. Résoudre une inéquation — tirer de `9e1d084e` (aussi dans une série hors chapitre : créer à côté)
    - M'entraîner : `4392675d`, `389d8354`, racines avec √ (v9), termes des deux côtés (v10).
    - Me tester : extérieur des racines (v1, v4), entre les racines (v2, v3), Δ < 0 (v5, v6), racine
      double (v7, v8).
26. Parabole et droite : v1 de `878d57c5`, dans les deux paquets.
27. Ensemble de définition : v2 (racine carrée) et v3 (quotient) de `878d57c5`, dans les deux paquets.
    **Découper `878d57c5`** (ne sert qu'ici).

**Problèmes et raisonnement : validé par David le 2026-12-27.**

28. Problème concret
    - M'entraîner : `fc2ea534`, `32a83509`, `345fb23d`, `5ca0aac5` (balle : maximum et équation mêlés).
    - Me tester, mêmes modèles sans indice : `fc2ea534`, `32a83509`, `345fb23d`.
29. Identité ou équation
    - M'entraîner : `536c01bb` (oui / non).
    - Me tester : **à créer** « parmi quatre égalités, cocher celles qui sont vraies pour tout x ».
30. Rôle d'une lettre
    - M'entraîner : `fb3b536c`.
    - Me tester : **à créer** une situation avec deux lettres, donner le rôle de chacune.
31. Condition nécessaire, suffisante — **découper `e5205176`** (ne sert qu'ici)
    - M'entraîner : multiples (v3).
    - Me tester : inégalités (v1), carrés (v2).
32. Contraposée
    - M'entraîner : `40851736` (toujours la même phrase).
    - Me tester, **2 à créer** : trouver la contraposée d'une phrase qui change ; s'en servir pour conclure.

## Phase 0 du site (étape 3) : validée par David le 2026-12-27

Constat du 2026-12-27, en prod : aucun objectif dans aucun chapitre ni modèle, aucune case cochée. Rien à reprendre.

**Élève, dans son chapitre**

- Un objectif qui a des modèles « me tester » n'a plus de case : il montre un état. Gris : pas commencé ;
  orange avec « 2 / 4 » : commencé ; vert : tous réussis. Sous l'énoncé, « M'entraîner » et « Me tester ».
- « M'entraîner » lance ses modèles en Saisie, avec coup de pouce. « Me tester » lance les siens en Saisie,
  une question par modèle, sans coup de pouce.
- L'état suit la règle des séries (`series-mastery.ts`) et peut se perdre. L'avancement du chapitre compte
  les objectifs verts et les cases cochées.
- Un objectif sans modèle garde sa case, avec la mention « à cocher toi-même ».

**Professeur**

- Dans la boîte « Modifier l'objectif » : deux listes, « M'entraîner » et « Me tester », où il ajoute, retire
  et ordonne des modèles. Un modèle peut être dans les deux.
- Saisi dans un modèle de chapitre, le lien vaut aussitôt dans tous les chapitres reliés (ADR 0029).
- Le tableau de la classe montre l'état calculé de chaque élève, sans case.

**Cas limites et erreurs**

- Modèle en brouillon : le prof le voit marqué « brouillon » ; l'élève ne le voit pas, il ne compte pas.
- « Me tester » vide ou tout en brouillon : pas de bouton, l'objectif garde sa case.
- « M'entraîner » vide : pas de bouton.
- Réponses illisibles : « Progression indisponible », les boutons restent.
- Modèle ajouté à « me tester » : un objectif vert redevient orange.

**Les quatre questions, tranchées**

1. **Accès, tranché par David le 2026-12-27** : l'élève actif d'une classe lit la liste des modèles des
   objectifs publiés de ses chapitres visibles. Le visiteur du lien de consultation ne lit que le texte de
   l'objectif : ni bouton, ni liste de modèles. Le prof ne lit aucune réponse de plus.
2. **Coup de pouce, tranché par David le 2026-12-27** : pour les objectifs, toute réponse donnée coup de pouce
   ouvert (`with_help`) est ignorée, juste ou fausse. Sans l'ouvrir, elle compte, même depuis « m'entraîner ».
   Exception à la règle des séries, qui, elles, ne changent pas.
3. **Bloc « Je vérifie que j'ai compris », tranché par David le 2026-12-27** : les objectifs remplacent les
   séries qui font double emploi, ici les 6 Applications et « Choisir une forme pour résoudre » (objectif 4).
   Le bloc garde Cours, Méthodes, Démonstrations, « Pour aller plus loin » et Bilans. Ces 7 séries ne sont
   retirées du modèle de chapitre qu'une fois les objectifs remplis et relus par David ; elles ne sont pas
   supprimées. « Réviser ce chapitre » (`srs/chapter-deck.ts`, nourri par les séries publiées) prend aussi
   les modèles des objectifs publiés.
4. **Rangement, tranché par David le 2026-12-27** : titres repliables avec leur compte (« Formes 4 / 4 »),
   seul le premier groupe inachevé ouvert à l'arrivée. Champ « Groupe » facultatif côté prof ; sans groupe,
   une liste simple.

**Choix technique (PR 1)** : les deux listes et le groupe sont des colonnes de l'objectif, pas une table de
liens. Comme `series.items` (ADR 0035), sans clé étrangère. La recopie vers les chapitres reliés (ADR 0029)
et les droits de lecture sont ceux de l'objectif : aucune policy nouvelle.

**PR 2, côté prof (2026-12-27)** : `ObjectiveTemplateList` dans `ChapterAddDialogs`, liste légère des
modèles par `GET /api/teacher/template-options`, état calculé par `server/objective-mastery.ts`
(`readClassMastery` avec `ignoreHelped`, devenu `provenOnly`). Pour la PR 3 : `readStudentMastery` n'a pas encore
`ignoreHelped`, et l'élève reçoit déjà les deux listes dans `checklistItemsWithProgress`, brouillons et
disparus compris (à écarter à l'affichage).

**PR 3, côté élève (2026-12-27)** : `loadStudentObjectives` (`server/objective-mastery.ts`), `ChecklistSection`,
avancement dans `utils/objective-progress.ts`, `aide=non` pour une Saisie sans coup de pouce, retour au
chapitre (`fromStudentChapter`), paquet « Réviser ce chapitre » (`srs/chapter-deck.ts`), aperçu du modèle
accordé. Vérifié à l'écran par `e2e/verifs/objectifs-eleve.spec.ts`. Choix fait en codant, à confirmer par
David : « M'entraîner » pose au moins 5 questions, réparties entre ses modèles (la phase 0 ne le disait pas).
Limites connues : une liste par section du chapitre, donc des objectifs répartis sur deux sections ouvrent un
groupe dans chacune et y comptent à part (les ranger dans une seule) ; voir aussi ci-dessous.

**Réponses qui comptent, tranché par David le 2026-12-27** : pour l'état d'un objectif, seulement celles que
le site corrige (`provenOnly`). Les séries gardent leur règle. Les révisions en saisie et en QCM,
que le site corrige, comptent aussi (go de David le même jour) : trace `auto` au lieu de `student_self`, partout
où l'on révise, donc « corrigé » dans le suivi du prof ; les anciennes ne sont pas réécrites.

## Modèles à revoir

- « Factoriser un trinôme à l'aide de ses racines » (`604f83b7`) : 11 variations qui mélangent les cas
  (racines données ou non, factorisable ou non) → à découper.
- « Résoudre une équation du second degré » (`ab2bfc54`) : ses indices donnent souvent la méthode.
