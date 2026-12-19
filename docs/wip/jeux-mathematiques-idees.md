# Jeux mathématiques : idées venues d'ailleurs

> Réflexion, rien de tranché (2026-12-19). Recherche sur le web de jeux mathématiques, et de jeux
> qu'on pourrait rendre mathématiques, pour en tirer des mécaniques pour Chiphre. Règle `extern/` :
> **s'inspirer des mécaniques, ne jamais copier un jeu** (ni nom, ni graphismes, ni niveaux) ;
> l'habillage vient du Royaume. Tout chantier qui en sort passe par une phase 0.
>
> Euclidea, NRICH, Graphwar et Slice Fractions ont été vérifiés par d'autres pages (magasins
> d'applis, avis, wikis), pas sur leur propre site.

## Pistes pour Chiphre (par ordre d'intérêt)

1. **Salles à portes conditionnelles (lycée)**, comme dans Sumaze : un jeton traverse des portes
   (« x > 3 », « |x − 2| < 1 », « log₂ x entier »…) qui changent sa valeur ou la filtrent. mathAST
   vérifie, et ça s'habille facilement en salles du Royaume.
2. **Grilles de sommes et de produits** (Sumplete, KenKen) : faciles à générer et à décliner par
   niveau (entiers, relatifs, fractions, expressions).
3. **Défis de construction** (Euclidea) avec le moteur de géométrie et les instruments : « construis
   le centre de ce cercle », le score compte les coups, la figure reste déformable.
4. **Courbes qui guident une bille** (Marbleslides) ou **tirs le long d'une fonction** (Graphwar) :
   on règle des paramètres pour toucher des cibles. Graphwar transforme le domaine de définition en
   règle du jeu : un tir qui divise par zéro explose.
5. **Équations par gestes** (DragonBox) : chaque transformation est un geste, et `rewrite` contrôle
   qu'elle est juste.
6. **Atteindre une cible** (le compte est bon, Mathador, jeu du 24) et **Wordle d'égalités**
   (Nerdle, Mathler) pour le calcul mental.
7. **Jeux de stratégie à deux** (Nim, Hex, petits carrés, les jeux « gagne à tous les coups » de
   NRICH) : chercher la stratégie gagnante.
8. **Coloriages magiques** (Pixel Art de l'IREM de Lyon) : chaque bonne réponse colore une case.
9. **Algorithmique** (Lightbot, Human Resource Machine) avec Blockly.

⚠️ **Un jeu seul ne fait pas apprendre.** Une étude en classe sur Sumaze : les élèves aimaient le
jeu, mais sans preuve qu'ils aient appris quelque chose. Les études sur DragonBox sont mitigées. Le
jeu doit être relié aux séries et aux corrections.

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
