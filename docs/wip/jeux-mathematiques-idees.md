# Jeux mathématiques : idées venues d'ailleurs

> Réflexion, rien de tranché (2026-12-19). Recherche sur le web de jeux mathématiques, et de jeux
> qu'on pourrait rendre mathématiques, pour en tirer des mécaniques pour Chiphre. Règle `extern/` :
> **s'inspirer des mécaniques, ne jamais copier un jeu** (ni nom, ni graphismes, ni niveaux) ;
> l'habillage vient du Royaume. Tout chantier qui en sort passe par une phase 0.
>
> Approfondi le 2026-12-19 : lore (Compendium), moteurs du dépôt, règles du site, recherche sur
> l'intérêt pédagogique.
>
> Euclidea, NRICH, Graphwar et Slice Fractions ont été vérifiés par d'autres pages (magasins
> d'applis, avis, wikis), pas sur leur propre site.

## Ce que Chiphre a déjà (à ne pas refaire)

Chiphre a déjà trois familles de jeux, chacune avec ses règles :

| Famille                                                   | Jeux                                                                 | La réponse compte comme du travail ?          | Gidouilles                                                    |
| --------------------------------------------------------- | -------------------------------------------------------------------- | --------------------------------------------- | ------------------------------------------------------------- |
| **Jeux de classe** tirés d'une série, projetés au tableau | Grand Prix, Bataille contre le Czar                                  | Oui (`recordGameAnswer` → révisions espacées) | Non                                                           |
| **Jeu de l'élève** qui part de ses besoins                | Descente de la Vistule (pas encore ouverte)                          | Oui (`recordStudentAttempt`)                  | Oui, plafonnées                                               |
| **Récréation**                                            | Trio (a × b ± c), Mathémo, Démineur, 2048, énigmes, Dépêches du Czar | Non                                           | 1 par jour et par jeu, plus la meilleure partie de la semaine |

Trio est déjà un « compte est bon » simplifié, et Mathémo un Wordle (de mots, pas d'égalités).

**Règles du site que tout nouveau jeu doit tenir** (docs `jeux-et-economie`, `bataille-czar`,
`buddy-palotins`, Compendium) :

- jouer ne rapporte jamais plus que travailler ; c'est le serveur qui décide des gains ;
- perdre ne coûte rien ; aucune série perdue n'est affichée ; une erreur ne fait jamais perdre la
  classe ;
- au tableau, jamais un prénom ; l'école est la frontière (classements, adversaires) ;
- vocabulaire : ni « score », « niveau », « boss », « XP », « Bravo », « Oups » ; énoncés et
  corrections jamais déguisés, seul le décor l'est ; une voix par paragraphe ; le Czar ne se
  rattache à aucun pays réel ;
- jouable sur téléphone, sans chronomètre imposé hors des jeux de classe.

## Ce que dit la recherche (et ce qu'on en tire)

1. **L'effet est réel mais modeste et très variable.** Les méta-analyses sur les jeux en maths
   donnent de 0,13 à 0,65 d'écart-type selon ce qu'elles retiennent (les études publiées
   gonflent l'effet). Un jeu ne remplace pas une séance ; il donne surtout **du temps passé de
   plein gré** sur une notion.
2. **Le jeu doit être la notion, pas un obstacle posé dessus.** C'est l'« intégration
   intrinsèque » (Habgood et Ainsworth, Zombie Division ; confirmée en 2022 par Cutting et
   Iacovides sur 210 joueurs : on apprend plus quand la mécanique est la notion, et l'effet passe
   par l'attention, pas par la motivation). La Bataille et le Grand Prix sont « extrinsèques » :
   la question est un ticket pour avancer. Les pistes ci-dessous sont, elles, intrinsèques : on
   ne peut pas jouer sans faire les maths.
3. **Ce qu'on apprend dans le jeu passe mal à l'écrit.** Une étude de Carnegie Mellon sur
   DragonBox : les joueurs progressent dans le jeu, pas aux équations sur papier. L'éditeur
   lui-même conseille de recopier chaque étape sur papier. **Conséquence : un jeu Chiphre écrit
   les maths en notation normale dès le début**, et renvoie ensuite à des questions ordinaires de
   la même notion.
4. **Il faut un retour en classe.** Sumaze : les élèves aiment, sans preuve qu'ils apprennent ; les
   études sur la géométrie dynamique montrent que le résultat dépend du prof. Les jeux de classe
   de Chiphre ont déjà ce moment (« le prof revient sur les questions les moins réussies ») ; les
   nouveaux jeux doivent en donner un au prof (quelle salle bloque, quelle erreur revient).

## La proposition qui change tout : un défi = un bloc de question

Aujourd'hui, chaque jeu est câblé à la main (pas de cadre commun) et une réponse de récréation ne
compte pas comme du travail. **Proposition (à trancher par David)** : faire de chaque nouveau défi
un **bloc de question**, comme le sont déjà la figure à compléter et le robot. Un défi devient
alors :

- une question qu'un prof met dans une série, corrigée par le serveur et **comptée comme du
  travail** (maîtrise, révisions espacées, Mathoux, pansées) ;
- **gratuitement** un coup de la Bataille contre le Czar ou une foulée du Grand Prix, et un coup
  possible dans la Descente (**abandonné** le 2026-12-19 : trop long pour ces jeux, voir les
  décisions ci-dessous) ;
- en plus, rangé en « campagne » dans l'Arène (le catalogue des jeux), en récréation, avec la
  gidouille du jour.

Le bloc fait le travail une fois, les jeux le réutilisent. La limite : un défi long (une
construction en 6 gestes) ne convient pas au rythme du Grand Prix ; le bloc devra dire sa durée
pour qu'une série de classe l'écarte.

## Les pistes, une par une

Les noms sont **provisoires**, pris dans le Compendium ; ils sont à valider avec lui. Taille :
**S** = une PR, **M** = 2 à 4 PR, **L** = un chantier.

### 1. Les Comptes de Mère Ubu (grilles de sommes, comme Sumplete) — S à M

**Le jeu.** Une grille de nombres avec, au bout de chaque ligne et colonne, le total attendu. On
**raye les fausses écritures** jusqu'à ce que tous les totaux tombent juste. Exemple (3 × 3) :
ligne « 4 · 7 · 2 → 6 » : il faut rayer le 7.

**Lore.** Mère Ubu, gouverneure de Nombrilie et intendante du Marché, « ne croit pas aux maths mais
adore les comptes » : elle a trouvé des écritures falsifiées dans les registres d'Empoche-les-Bains.

**Moteurs.** Rien à réutiliser de lourd : un générateur et une grille. **À créer** : le générateur
avec un **solveur qui garantit une seule solution** (un jeu d'applis du même genre est critiqué
pour ses grilles impossibles), le composant de grille tactile.

**Pédagogie.** Calcul mental et raisonnement (« si je raye celui-ci, la colonne ne tombe plus
juste »). Se décline par niveau sans changer le jeu : entiers (cycle 3), **relatifs** (5e), décimaux,
fractions (4e), produits au lieu de sommes, expressions littérales avec x donné (3e). Notion
travaillée, mais surtout de l'entraînement : intégration moyenne.

**Attrait.** Fort : partie de 2 minutes, parfait sur téléphone, se prête à un **« Compte du jour »**
pareil pour toute l'école (comme l'énigme du jour), avec classement de l'école.

### 2. Les Péages d'Empoche-les-Bains (portes à conditions, comme Sumaze) — M

**Le jeu.** Une gidouille de bronze traverse une ville de guichets. Certains **transforment** sa
valeur (« × (−2) », « + 5 », « au carré »), d'autres **filtrent** (« passe si > 3 », « passe si
pair »). Il faut atteindre la sortie avec la valeur demandée. Exemple : départ 3, sortie « 10 » ;
chemin × (−2) → −6, puis « au carré » → 36… non ; chercher un autre chemin.

**Lore.** Empoche-les-Bains a ses **guichets de péage** et sa gidouille de bronze (Compendium). La
version lycée passe à Turingrad et ses **Écluses** : les portes deviennent « passe si |x − 2| < 1 »,
« passe si log₂ x est entier ».

**Moteurs.** mathAST : `substitute` + `evaluate` pour appliquer une porte, comparaison pour un
filtre (pas de fonction « vérifie une inégalité » : à composer). **À créer** : l'éditeur de salles
(pour David ou le prof), un **solveur qui vérifie qu'une salle a une solution** et compte les plus
courtes, le composant (plan tactile).

**Pédagogie.** Très intégrée : on ne peut pas avancer sans prévoir l'effet d'une opération.
Collège : relatifs, priorités, puissances, effet de « × (−1) » sur l'ordre. Lycée : inégalités et
valeur absolue comme **filtres** (exactement leur sens), puissances, logarithmes. C'est la piste qui
couvre le plus de programme de lycée, là où Chiphre a peu de jeux.

**Attrait.** Bon : énigme courte avec une vraie surprise. Plus de 15 salles par chapitre suffisent.
Risque : les plus faibles bloquent → un coup de pouce de Conscience (montre la porte suivante).

### 3. Les Épures d'Achras (défis de construction, comme Euclidea) — M

> **Fait** (décembre 2026) : `/games/epures`, campagne, épure du jour et classement de l'école. Journal :
> [epures-achras](../archive/wip/epures-achras-progress.md). Suite possible, une deuxième campagne :
> [futurs-chantiers.md](futurs-chantiers.md). Le texte ci-dessous est l'idée de départ.

**Le jeu.** « Construis le milieu de [AB] », « la perpendiculaire passant par C », « le centre de ce
cercle »… avec les instruments, en un **nombre de gestes limité**. Une étoile pour une
construction juste, deux en dessous du budget, trois pour la plus courte connue. La figure reste
déformable : on vérifie que la construction tient quand on bouge A.

**Lore.** Le Professeur Achras, gouverneur du Bedonstan (la géométrie), capitale Lobatchevsk ; sa
devise : « La route est droite, mais la courbe est forte ».

**Moteurs.** C'est la piste **la plus avancée côté code** : la figure à compléter existe déjà, avec
les instruments (règle, équerre, compas, rapporteur, report) et un juge automatique
(`judgeConstruction`, `src/lib/questions/construction/judge.ts`). **À créer** : le **compteur de
gestes** et le budget, le juge « la construction tient quand on déforme » (sinon un tracé à l'œil
passe), les étoiles, une campagne.

**Pédagogie.** Forte et directement au programme : médiatrice, bissectrice, perpendiculaire,
parallèle, triangles (6e-4e) ; le budget de gestes force à **comprendre pourquoi** une construction
marche (pourquoi deux cercles donnent la médiatrice), ce qui mène à la démonstration.

**Attrait.** Fort pour une partie des élèves, faible pour d'autres. **Risque téléphone** : la
précision au doigt (l'aimantation existe déjà, à éprouver sur iPhone avant tout).

### 4. Les Gidouilles de Sinusborg (courbes à régler, comme Marbleslides) — M à L

**Le jeu.** Des balises sont posées sur le plan. On règle les paramètres d'une fonction (par
curseurs, ou en tapant la formule) ; une gidouille **suit la courbe** et ramasse les balises
qu'elle touche. Exemple (2de) : « f(x) = a x + b » doit passer par les trois balises → trouver a et
b. Variante plus dure : éviter des obstacles (domaine de définition, comme Graphwar).

**Lore.** Sinusborg, capitale de Yoyolande (les fonctions), ville-port aux toits sinusoïdaux et au
phare oscillant ; le gouverneur Bougrelas. On reste **non violent** : on ne tire sur personne, on
ramasse.

**Moteurs.** Grapheur : tracé, curseurs (`src/lib/grapheur/slider.ts`), analyse. Pas besoin de
physique : la gidouille suit la courbe, et toucher une balise se vérifie par un calcul (f(xᵢ) proche
de yᵢ). **À créer** : la **boucle d'animation** (aucune dans le grapheur), les balises et la
vérification, la campagne.

**Pédagogie.** L'effet d'un paramètre se **voit** : coefficient directeur et ordonnée à l'origine
(3e-2de), forme canonique a(x − α)² + β (1re), exponentielles, cos/sin (1re-Tle). Bon pour
l'intuition, moins pour le calcul : à doubler d'une question ordinaire (« donne l'équation de la
droite »).

**Attrait.** Fort, surtout au lycée (rare : un jeu qui leur parle). L'animation compte beaucoup.

### 5. Les Devinettes à Phynance (équations par gestes, comme DragonBox) — L

**Le jeu.** L'équation est **écrite normalement** (2x + 3 = 11). L'élève touche un terme et choisit
un geste (« retirer 3 des deux côtés », « diviser les deux côtés par 2 ») ; l'équation se réécrit.
But : isoler x en peu de gestes. Un geste faux (retirer 3 d'un seul côté) est refusé avec la
raison.

**Lore.** Dans le lexique, une équation est une « Devinette à Phynance ».

**Moteurs.** mathAST : `areEquivalent` pour juger un geste (avant / après), la résolution pas à
pas (`generateEquationSteps`) pour donner le coup de pouce et le nombre de gestes optimal. **À
créer** : le **juge d'étape** (aucune API ne vérifie une transformation aujourd'hui), l'interface à
gestes sur MathLive (le plus gros morceau).

**Pédagogie.** Au cœur de la 4e-3e. En gardant la notation normale, on évite le piège de DragonBox
(transfert vers le papier). Le compte des gestes apprend à choisir le bon ordre.

**Attrait.** Moyen : c'est vite « de l'exercice déguisé ». Le plus coûteux pour le gain d'attrait ;
plutôt après les autres.

### 6. Le Compte est bon et le Mathémo des égalités — S

**Le jeu.** Élargir Trio en vrai « compte est bon » (atteindre une cible avec 4 ou 5 nombres et les
quatre opérations), et ajouter à Mathémo un mode **égalités** (deviner « 12+35=47 » en 6 essais,
case verte, jaune, grise).

**Lore.** Trio et Mathémo existent déjà : on garde leurs habits.

**Moteurs.** Trio (`src/routes/(public)/games/trio/`) et Mathémo existent ; mathAST évalue une
expression tapée. **À créer** : le générateur de cibles avec solution garantie, le mode égalités.

**Pédagogie.** Priorités opératoires et parenthèses, calcul mental. Faible intégration (c'est de
l'entraînement), mais rien de plus simple.

**Attrait.** Très fort pour Nerdle (habitude quotidienne) ; un **« Mathémo du jour »** commun à
l'école.

### 7. La Trappe (jeux de stratégie contre Ubu, comme Nim) — S

**Le jeu.** Un tas de gidouilles ; chacun en prend 1, 2 ou 3 ; celui qui prend la dernière la
fait tomber dans la Trappe et perd. On joue **contre Ubu**, qui gagne toujours quand il le peut :
« Ubu triche-t-il ? ». Le vrai défi : **trouver la stratégie**, puis l'expliquer.

**Lore.** « Passer à la trappe » est déjà un mot de l'interface ; Ubu est vénal et de mauvaise foi ;
la logique est la Province du Docteur Faustroll (Patatovie).

**Moteurs.** Rien de lourd (calcul de la bonne position). L'explication finale peut passer par les
**énigmes à validation manuelle** qui existent déjà. **À créer** : le jeu et 4 ou 5 variantes de
plus en plus dures (prendre 1 à k ; plusieurs tas, dont la vraie solution passe par l'écriture en
base 2, pour la NSI et les maths expertes).

**Pédagogie.** La recherche, la conjecture, le raisonnement à rebours, les multiples (« laisser un
multiple de 4 ») ; le Nim à plusieurs tas fait toucher le binaire. Peu de programme, beaucoup de
« faire des maths ».

**Attrait.** Fort : battre la machine, découvrir le truc et le montrer aux copains. **Contre la
machine d'abord** : un duel entre deux élèves demande un anti-triche et un rail temps réel (le
démineur à deux ne rapporte rien pour cette raison).

### 8. La série à colorier (coloriage magique) — S

**Le jeu.** Un mode de série : chaque bonne réponse colore une zone d'une image cachée (une
Province, un Mathou, une scène du Royaume), dévoilée à la fin.

**Moteurs.** Une série ordinaire : la réponse compte déjà comme du travail. **À créer** : les
images découpées en zones, le mode de série.

**Pédagogie.** Celle de la série (aucune intégration). Utile au collège pour faire faire 20
questions de suite.

**Attrait.** Fort en 6e-5e, faible au lycée. Peu cher : un « plus » d'habillage.

### 9. Les Tubes de Turingrad (algorithmique avec un robot) — M

**Le jeu.** Mener un robot à la sortie dans les Tubes de Turingrad, en ramassant des cartes
perforées, avec le moins de blocs possible ; les boucles (« Tournante de Bosse-de-Nage ») deviennent
indispensables quand le chemin est long.

**Lore.** Turingrad, capitale du Glitchistan (l'algorithmique) : Machine de Turing, Quartier des
Tubes, cartes perforées ; le « ha ha » de Bosse-de-Nage est le bruit de la machine qui boucle.

**Moteurs.** Le **bloc robot** existe déjà (`src/lib/block-catalog/robot.ts` : cartes de
direction, case verte, cases grises), ainsi que Blockly et l'exécution sur des cas cachés. **À
créer** : l'animation du robot, les objets à ramasser, le comptage des blocs, une campagne.

**Pédagogie.** Algorithmique du cycle 4 et de SNT : séquence, boucle, condition ; « le moins de
blocs » fait chercher les boucles.

**Attrait.** Bon au collège (genre connu et apprécié) ; à condition que l'animation soit vivante.

## Les outils à créer, d'un coup d'œil

| Outil                                                                                                                              | Sert aux pistes | Existe en partie ?                                                                                               |
| ---------------------------------------------------------------------------------------------------------------------------------- | --------------- | ---------------------------------------------------------------------------------------------------------------- |
| **Cadre commun de jeu** : route, partie, verdict du serveur, trace de la réponse (nouveau « lieu »), gidouille du jour, classement | toutes          | Non : chaque jeu est câblé à la main ; le modèle de partie de classe (`src/lib/server/class-game/`) sert de base |
| **Générateur + solveur** qui garantit une solution (et compte les plus courtes)                                                    | 1, 2, 6, 7      | Non                                                                                                              |
| **Compteur de gestes / de blocs** et étoiles                                                                                       | 3, 5, 9         | Non                                                                                                              |
| **Juge « la construction tient quand on déforme »**                                                                                | 3               | Le juge de construction existe (positions, tout ou rien)                                                         |
| **Juge d'étape d'équation** (`areEquivalent` avant / après)                                                                        | 5               | `areEquivalent` existe, pas l'API d'étape                                                                        |
| **Boucle d'animation** (gidouille sur une courbe, robot)                                                                           | 4, 9            | Non                                                                                                              |
| **« Du jour » commun à l'école** (Compte, Mathémo des égalités)                                                                    | 1, 6            | L'énigme du jour existe (tirage, archives, classement de l'école)                                                |
| **Éditeur de salles / de niveaux**                                                                                                 | 2, 3, 9         | Non                                                                                                              |

## Ordre proposé (coût face à l'intérêt)

1. **Vite fait, gros attrait** : Les Comptes de Mère Ubu (1) avec un « Compte du jour », le
   Mathémo des égalités (6), la Trappe contre Ubu (7). Une PR chacun, peu de risque.
2. **Le meilleur pour apprendre** : les Épures d'Achras (3), le plus avancé côté code, puis les
   Péages (2), qui couvrent le lycée.
3. **Plus lourd** : les Gidouilles de Sinusborg (4), les Tubes de Turingrad (9), puis les
   Devinettes à Phynance (5).
4. La série à colorier (8) quand il y aura des images.

## Décisions de David (2026-12-19)

- **Un défi = un bloc de question** (option B ci-dessus) : il compte comme du travail et sert dans
  les séries, puis en récréation dans « Jeux » ; **ni dans les jeux de classe ni dans la Descente**,
  trop longs pour leur rythme (1 à 5 min ; étapes 1 et 2 de `comptes-mere-ubu`, David, « oui »). Exception :
  la Trappe (Nim contre Ubu), qui n'est pas une question, reste un jeu de récréation.
- **Collège d'abord**, en commençant par les Comptes de Mère Ubu comme premier essai de la chaîne :
  chantier `comptes-mere-ubu` ([journal archivé](../archive/wip/comptes-mere-ubu-progress.md)) : bloc ` ```rayer ` et 6 modèles
  publiés (outil n° 126), puis jeux de classe, Descente et récréation ; la démarche est dans
  [nouveau-defi.md](../pratiques/nouveau-defi.md), à suivre pour les défis suivants. Ensuite les Épures d'Achras (faites, décembre 2026), puis les Péages pour le lycée.
- **Compendium** : un nom n'y entre que quand son jeu est lancé, en phase 0.

## Ce qui existe (vérifié en décembre 2026)

| Jeu / site                                      | Mécanique                                                                                                                                                                              | Niveau           | État                                                             |
| ----------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------- | ---------------------------------------------------------------- |
| **Sumaze!** (MEI, Royaume-Uni)                  | Jeton qui passe des portes : arithmétique, relatifs, puissances, inéquations, valeur absolue, logarithmes, nombres premiers, complexes (version en ligne). 100 « salles » en sections. | Lycée            | Gratuit (Sumaze! Primary et Adventure aussi)                     |
| **Sumplete**                                    | Retirer des nombres d'une grille pour que chaque ligne et chaque colonne atteigne sa somme (sudoku inversé).                                                                           | Collège          | Gratuit sur le web                                               |
| **KenKen**                                      | Sudoku à cages d'opérations.                                                                                                                                                           | Collège          | Le plus cité pour la classe                                      |
| **Euclidea**                                    | Constructions à la règle et au compas, 127 niveaux, étoiles pour la solution la plus courte, figures déformables.                                                                      | Collège-lycée    | Gratuit avec achats intégrés                                     |
| **Kahoot! Algebra by DragonBox** (ex-DragonBox) | L'équation déguisée en boîte à isoler. Algebra 2 : parenthèses, relatifs, fractions, factorisation, substitution.                                                                      | Collège          | Algebra 1 gratuit, le reste payant                               |
| **Amplify Classroom** (ex-Desmos Classroom)     | Marbleslides (courbes et billes), Polygraph (« Qui est-ce ? » sur des graphiques, 16 cartes).                                                                                          | Collège-lycée    | Gratuit                                                          |
| **Polypad** (Amplify, ex-Mathigon)              | Manipulation libre (tuiles, fractions, géométrie).                                                                                                                                     | Tous             | Gratuit                                                          |
| **Graphwar / Graphwar II**                      | Tirer sur des cibles en tapant une fonction.                                                                                                                                           | Lycée            | Original libre (Java) ; II avec campagne solo                    |
| **Slice Fractions 1 et 2** (Ululab)             | Fractions par la découpe, sans chiffres au début, jusqu'à la multiplication et aux fractions > 1. Conçu avec l'UQAM.                                                                   | Primaire         | Payant ; gain TIMSS de 10,5 % annoncé par le studio, non vérifié |
| **NRICH** (Cambridge)                           | Grosse banque d'interactifs et de jeux de stratégie à deux joueurs.                                                                                                                    | Primaire-collège | Gratuit                                                          |
| **Mathler, Nerdle**                             | Wordle d'égalités.                                                                                                                                                                     | Collège          | Gratuit                                                          |
| **Mathador** (Réseau Canopé)                    | Atteindre une cible avec 2 à 5 nombres. Le concours de classe note la moyenne de la classe.                                                                                            | CE2-3e           | Prix incertain (gratuit ou 15 €/an selon les sources)            |
| **jeuxmaths.fr**                                | Une centaine de jeux, du cycle 2 à la 2de.                                                                                                                                             | Primaire-2de     | Les programmes n'y sont pas toujours suivis                      |
| **Calculatice**, **Mathix**                     | Calcul mental, exerciseurs de collège.                                                                                                                                                 | CP-3e            | Gratuits                                                         |
| **collegemichelservet.itch.io**                 | Jeux faits par l'équipe de maths d'un collège.                                                                                                                                         | Collège          | Gratuit                                                          |

Autres jeux de réflexion à reprendre : SET, Mastermind, Lights Out (algèbre modulo 2), Untangle
(graphes planaires), Picross, Slitherlink, Kakuro, 2048 / Threes (puissances de 2), Rush Hour,
Baba Is You.

## Sources

- NRICH : <https://nrich.maths.org/games-and-interactives-0>
- DragonBox : <https://apps.apple.com/us/app/kahoot-algebra-by-dragonbox/id1550574178>,
  <https://researchwith.montclair.edu/en/publications/a-design-based-approach-to-playful-algebra-learning-with-dragonbo/>
- Euclidea : <https://www.euclidea.xyz/faq>
- Amplify et Desmos : <https://amplify.com/blog/technology-in-the-math-classroom/amplify-and-desmos/>
- Polypad : <https://polypad.amplify.com/faqs>
- Sumaze : <https://mei.org.uk/sumaze>, étude :
  <https://jotter.educ.cam.ac.uk/volume8/453-486-singhs/453-486singhs.pdf>
- Sumplete : <https://sumplete.com/>
- Graphwar : <https://sourceforge.net/projects/graphwar/>
- Slice Fractions : <https://apps.apple.com/ca/app/slice-fractions/id794730213>
- Mathador : <https://irem.univ-lille.fr/panoramath/panoramath7/Concours_Calcul_mental_Mathador.pdf>
- Sites français :
  <https://www.pedagogie.ac-nice.fr/mathematiques/wp-content/uploads/sites/30/2020/04/jeuxmaths_article_site_academique_O_Ginola_final.pdf>,
  <https://eduscol.education.gouv.fr/6849/jouons-avec-des-applications-pour-faire-des-maths>,
  <https://math.univ-lyon1.fr/IREM/IMG/pdf/Pixel_Art_Mathematiques.pdf>
- Listes : <https://www.mathler.com/blog/best-daily-math-puzzles>
- Recherche sur les jeux en maths :
  <https://eric.ed.gov/?id=EJ1175390> (méta-analyse K-12, effet 0,13),
  <https://www.sciencedirect.com/science/article/abs/pii/S1747938X26000552> (méta-analyse de
  second ordre), <https://shura.shu.ac.uk/id/eprint/10652> (Zombie Division),
  <https://eprints.whiterose.ac.uk/id/eprint/189921/> (Cutting et Iacovides 2022, intégration
  intrinsèque), <https://edsurge.com/news/2016-03-13-enter-the-dragonbox-can-a-game-really-teach-third-graders-algebra>
  (DragonBox et le transfert),
  <https://www.educ.cam.ac.uk/people/staff/ruthven/RuthvenCEpreprint.pdf> (géométrie dynamique :
  le rôle du prof), <https://nrich.maths.org/402> (Nim)
