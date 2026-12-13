# Relevé « Pensée informatique » de 6e (2026-11-29)

Chantier [`idees-6e-informatique`](idees-6e-informatique-progress.md). Les 10 exercices de la rubrique
« Pensée informatique » de 6e d'une autre plateforme (codes 6I1), lus dans le code source de la copie
locale (les `Old`, `-old` et `-old-old` sont ignorés). Ils sont comparés à nos modèles de tous les
niveaux, relevés en prod. Les ids sont ceux de la plateforme. La phase 0 tirée de ce relevé est dans le
journal.

## Le BO

`src/lib/server/programmes/transcriptions/cycle-3/6-informatique.md` : « instructions, séquences
d'instructions, entrées, sorties, répétitions », avec ou sans machine (robot, Scratch). « L'utilisation
d'un tableur peut également être envisagée pour l'étude des suites évolutives de nombres » : c'est une
piste, pas un objectif. Les quatre objectifs sont nos points 6-194 à 6-197, plus 6-210. Leurs bornes
(`bornes/cycle3.json`) : aucune borne propre, ils héritent de « general ».

## Nos modèles (prod, 2026-11-29)

Un modèle publié par point de 6e :

- **4aa51892** « Identifier une instruction dans un programme » (6-194) : 3 variations ` ```scratch `.
- **f1295102** « Exécuter un programme pour un nombre de départ » (6-195) : programmes de calcul (liste ou
  Scratch). **Aucun déplacement, aucun tracé.**
- **befab91c** « Programme pour un résultat donné » (6-210) : ` ```calcul `.
- **a8ec4c14** « Répéter à la main une séquence d'instructions » (6-196) : v1 « répéter r fois → → ↑ »,
  figure à quadrillage et points A, B, C, case choix ; v2 lutin qui trace un polygone (`répéter`,
  choix des noms de figures) ; v3 « quel nombre mettre dans répéter (n) fois ».
- **94d75415** « Programmer un chemin sur quadrillage » (6-197) : 4 variations ` ```tortue ` (chemin
  gris de 3 à 6 traits). **Aucun robot ` ```robot ` à produire en 6e.**

Autres niveaux : **a36679be** « Où regarde le robot ? » (CM1-117, CM2-103, ` ```robot ` en avance-pivote,
choix du sens) ; **10f2e60e** « Où arrive le robot ? (code en mots) » (CM1-118, CM2-104, une
variation, figure et points) ; **7714c08c** « Écrire le code du robot » (CM, ` ```robot produire `) ;
**5768bed7**, **51636342**, **7cb0e200** (tortue, 5e) ; **5c092e43** « Formules du tableur » (4e, 3e,
3-032 : choix de la formule MOYENNE, MEDIANE, étendue).

Outils lus : ` ```robot ` (`docs/systeme/ubumark.md` : sans `produire:` un dessin seul, cases grises,
case verte, sens du robot ; avec `produire: oui` le code est jugé en le rejouant), ` ```scratch `
(affichage seul, aussi dans une case choix), ` ```choix ` à plusieurs bonnes réponses (`"0;2"`), case
texte sans erreurs prévues (outil n° 103). **Aucun tableur** chez nous : 3-032 a été tranché le
2026-11-04 en formule écrite en texte ou choisie.

## Les exercices

| Id     | Ce qu'on demande                                                                                                                                                                         | Forme de réponse chez eux                                    | Nos modèles             | Verdict                                                                 |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ | ----------------------- | ----------------------------------------------------------------------- |
| 6I1B   | Programme « aller à gauche / droite / en haut / en bas » + « colorier », 3 à 5 déplacements, option « répéter 3 fois », option sans retour sur ses pas                                   | deux cases texte : première et dernière case coloriée (`C4`) | a8ec4c14 v1 (boucle)    | 🟡 sans boucle : aucun modèle de 6e ; avec boucle : a8ec4c14 v1 le fait |
| 6I1B-1 | Même chose en déplacements relatifs : « tourner à gauche / droite », « avancer », option « reculer », option boucle                                                                      | deux cases texte                                             | 10f2e60e (CM)           | ❌ en 6e                                                                |
| 6I1B-2 | « Note la couleur » : plateau de cases colorées, programme Scratch en pas (`aller à x: y:`, `avancer de 30`, `tourner de 90`), noter la couleur des cases où le lutin s'arrête           | une liste déroulante par couleur                             | aucun                   | ❌ ; coordonnées Scratch négatives hors bornes : en cases chez nous     |
| 6I1B-3 | Programme Scratch stylo baissé (avancer de 20 à 80, tourner de 90, 5 à 15 instructions) : quel tracé parmi 4 ou 5 ? Les faux tournent dans le mauvais sens ou avancent trop              | QCM de figures                                               | a8ec4c14 v2 (polygones) | ❌ pour un tracé quelconque                                             |
| 6I1B-4 | Chaîne d'opérations (+, −, ×, ÷) à programmer cellule par cellule (B1 à partir de A1, C1 à partir de B1…), formules qui marchent si A1 change                                            | tableur à l'écran, formules rejouées sur un autre A1         | aucun en 6e             | ❌ ; hors objectifs du BO                                               |
| 6I1B-5 | Formule pour le double, le triple, la moitié, le quart, le dixième d'un nombre, la somme, la différence, le produit, le quotient de deux nombres                                         | tableur à l'écran, formules rejouées                         | aucun en 6e             | ❌ ; hors objectifs du BO                                               |
| 6I1B-6 | Cocher parmi 5 programmes Scratch tous ceux qui tracent un segment de N pas, tournent de X degrés, affichent un nombre (variable), tracent un carré de périmètre P (erreurs d'une unité) | sélection de plusieurs programmes                            | a8ec4c14 v3 (proche)    | 🟡 ; « afficher » demande une variable (4e chez nous)                   |
| 6I1B-7 | Formule de tableur : somme de lancers de dés, volume d'un pavé, quatrième proportionnelle, nombre décimal par ses unités                                                                 | tableur à l'écran                                            | 5c092e43 (4e, 3e)       | ❌ en 6e ; hors objectifs du BO                                         |
| 6I1B-8 | Robot sur une grille numérotée : « s'orienter vers le Nord », avancer, reculer, tourner ; direction finale, positions successives, directions successives                                | cases texte (flèches, liste de numéros)                      | a36679be (CM)           | 🟡 direction finale : a36679be en CM ; positions : ❌                   |
| 6I1D   | Parcours d'un bus entre deux villes sur un graphe en grille : retrouver les instructions « avancer », « tourner à gauche / droite »                                                      | blocs à cliquer                                              | 94d75415 (tortue)       | 🟡 chemin imposé en avance-pivote : aucun en 6e                         |

## Ce que leur format fait et pas le nôtre

- **Toucher une case du quadrillage** du robot pour répondre « où arrive-t-il ? » : chez eux, le nom de la
  case est tapé (`C4`). Chez nous, ` ```robot ` sans `produire:` est un dessin seul ; il faut une figure à
  part avec des points A, B, C, D et une case choix. Outil proposé (phase 0).
- **Cases colorées** sur le quadrillage du robot (« Note la couleur ») : ` ```robot ` n'a que des cases
  grises et une case verte. Faisable dans une ` ```figure ` (polygones remplis).
- **Tableur** : ils jugent une formule en la rejouant dans une vraie feuille. Chez nous, rien : choix de
  la formule ou texte comparé (3-032). Outil proposé (phase 0).
