Ce puzzle amusait Lewis Carroll, l'auteur d'*Alice au pays des merveilles*. On découpe un carré de côté ~8~ en quatre pièces : deux triangles rectangles de côtés ~3~ et ~8~, et deux trapèzes rectangles de bases ~3~ et ~5~ et de hauteur ~5~.

```figure
fenetre: -0.4 ; 8.4 ; -0.4 ; 8.4
taille: petite
grille: 1
description: Un carré de 8 carreaux de côté, découpé en quatre pièces. En haut, deux triangles rectangles de côtés 3 et 8, numérotés 1 et 2. En bas, deux trapèzes rectangles de bases 3 et 5 et de hauteur 5, numérotés 3 et 4.
---
polygone(point(0, 5, visible=faux), point(8, 5, visible=faux), point(8, 8, visible=faux), couleur="noir", epaisseur=1, remplissage="bleu", opacite_fond=0.35)
polygone(point(0, 5, visible=faux), point(8, 8, visible=faux), point(0, 8, visible=faux), couleur="noir", epaisseur=1, remplissage="orange", opacite_fond=0.35)
polygone(point(0, 0, visible=faux), point(5, 0, visible=faux), point(3, 5, visible=faux), point(0, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="jaune", opacite_fond=0.35)
polygone(point(5, 0, visible=faux), point(8, 0, visible=faux), point(8, 5, visible=faux), point(3, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="vert", opacite_fond=0.35)
texte(5.5, 5.95, "1")
texte(2.5, 7.05, "2")
texte(2, 2.5, "3")
texte(6, 2.5, "4")
```

On assemble les mêmes pièces autrement. Elles semblent former un rectangle de ~13~ sur ~5~.

```figure
fenetre: -0.4 ; 13.4 ; -0.4 ; 5.4
taille: moyenne
grille: 1
description: Les quatre mêmes pièces, assemblées autrement. Elles semblent former un rectangle de 13 carreaux sur 5. En bas, le triangle 1 puis le trapèze 3. En haut, le trapèze 4 puis le triangle 2. Un trait épais suit la diagonale.
---
polygone(point(0, 0, visible=faux), point(8, 0, visible=faux), point(8, 3, visible=faux), couleur="noir", epaisseur=1, remplissage="bleu", opacite_fond=0.35)
polygone(point(5, 2, visible=faux), point(13, 5, visible=faux), point(5, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="orange", opacite_fond=0.35)
polygone(point(8, 0, visible=faux), point(13, 0, visible=faux), point(13, 5, visible=faux), point(8, 3, visible=faux), couleur="noir", epaisseur=1, remplissage="jaune", opacite_fond=0.35)
polygone(point(0, 0, visible=faux), point(5, 2, visible=faux), point(5, 5, visible=faux), point(0, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="vert", opacite_fond=0.35)
segment(point(0, 0, visible=faux), point(13, 5, visible=faux), couleur="noir", epaisseur=3)
texte(5.5, 0.95, "1")
texte(7.5, 4.05, "2")
texte(10.5, 2, "3")
texte(2.5, 3, "4")
```

L'unité est le côté d'un carreau. Dans le rectangle, on pourra choisir un repère dont l'origine est le coin en bas à gauche.

1. Comparer l'aire du carré, celle du rectangle et celle des pièces. D'où vient le carré en trop ? Démontrer la réponse : donner la forme exacte et l'aire de ce qui cloche.
2. On découpe de la même façon un carré de côté ~13~ : deux triangles rectangles de côtés ~5~ et ~13~, et deux trapèzes rectangles de bases ~5~ et ~8~ et de hauteur ~8~. Les pièces semblent former un rectangle de ~21~ sur ~8~. Que se passe-t-il cette fois ?
3. Un puzzle honnête ? Le carré a maintenant pour côté ~c~. On le découpe avec les longueurs ~u~ et ~c-u~, où ~c-u~ est positif et plus petit que ~u~. Le rectangle annoncé mesure ~c+u~ sur ~u~. Par exemple, le premier puzzle correspond à ~c=8~ et ~u=5~.
   a. On pose $r=\dfrac{c}{u}$. Montrer que les deux aires sont égales quand ~r^2=r+1~.
   b. Vérifier que le nombre $\dfrac{1+\sqrt{5}}{2}$, appelé nombre d'or, convient. Expliquer pourquoi les deux puzzles trompent si bien l'œil.
