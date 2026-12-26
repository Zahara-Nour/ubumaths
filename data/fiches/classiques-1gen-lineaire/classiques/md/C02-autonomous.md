Un bassin carré est entouré d'une bordure de dalles. Le bassin mesure ~n~ mètres de côté, où ~n~ est un entier. Les dalles sont des carrés de ~1~ m de côté. La bordure a l'épaisseur d'une seule dalle et fait tout le tour du bassin, coins compris.

```figure
fenetre: -0.2 ; 14.2 ; -1.2 ; 5.2
taille: grande
description: Trois bassins carrés bleus de 1, 2 et 3 mètres de côté, dessinés côte à côte. Chacun est entouré d'une bordure de dalles carrées orange, d'une seule épaisseur.
---
pour i de 0 a 2:
    polygone(point(0+i, 0, visible=faux), point(0+i+1, 0, visible=faux), point(0+i+1, 0+1, visible=faux), point(0+i, 0+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(0+i, 2, visible=faux), point(0+i+1, 2, visible=faux), point(0+i+1, 2+1, visible=faux), point(0+i, 2+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour j de 1 a 1:
    polygone(point(0, j, visible=faux), point(0+1, j, visible=faux), point(0+1, j+1, visible=faux), point(0, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(2, j, visible=faux), point(2+1, j, visible=faux), point(2+1, j+1, visible=faux), point(2, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour i de 1 a 1:
    pour j de 1 a 1:
        polygone(point(0+i, j, visible=faux), point(0+i+1, j, visible=faux), point(0+i+1, j+1, visible=faux), point(0+i, j+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
texte(1.5, -0.7, "n = 1")
pour i de 0 a 3:
    polygone(point(4+i, 0, visible=faux), point(4+i+1, 0, visible=faux), point(4+i+1, 0+1, visible=faux), point(4+i, 0+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(4+i, 3, visible=faux), point(4+i+1, 3, visible=faux), point(4+i+1, 3+1, visible=faux), point(4+i, 3+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour j de 1 a 2:
    polygone(point(4, j, visible=faux), point(4+1, j, visible=faux), point(4+1, j+1, visible=faux), point(4, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(7, j, visible=faux), point(7+1, j, visible=faux), point(7+1, j+1, visible=faux), point(7, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour i de 1 a 2:
    pour j de 1 a 2:
        polygone(point(4+i, j, visible=faux), point(4+i+1, j, visible=faux), point(4+i+1, j+1, visible=faux), point(4+i, j+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
texte(6.0, -0.7, "n = 2")
pour i de 0 a 4:
    polygone(point(9+i, 0, visible=faux), point(9+i+1, 0, visible=faux), point(9+i+1, 0+1, visible=faux), point(9+i, 0+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(9+i, 4, visible=faux), point(9+i+1, 4, visible=faux), point(9+i+1, 4+1, visible=faux), point(9+i, 4+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour j de 1 a 3:
    polygone(point(9, j, visible=faux), point(9+1, j, visible=faux), point(9+1, j+1, visible=faux), point(9, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(13, j, visible=faux), point(13+1, j, visible=faux), point(13+1, j+1, visible=faux), point(13, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour i de 1 a 3:
    pour j de 1 a 3:
        polygone(point(9+i, j, visible=faux), point(9+i+1, j, visible=faux), point(9+i+1, j+1, visible=faux), point(9+i, j+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
texte(11.5, -0.7, "n = 3")
```

On note ~u(n)~ le nombre de dalles nécessaires.

1. Trouver une formule qui donne ~u(n)~ en fonction de ~n~. L'expliquer de deux façons différentes, en découpant la bordure de deux manières.
2. Une suite.
   a. Montrer que la suite ~u~ est arithmétique. Expliquer sa raison à l'aide de la figure.
   b. Combien de dalles faut-il pour un bassin de ~25~ m de côté ?
3. On dispose de ~150~ dalles. Quel est le côté du plus grand bassin que l'on peut entourer ? Combien de dalles reste-t-il ?
4. Des bordures successives. On pose au sol une dalle grise de ~1~ m de côté. On l'entoure d'une première bordure de dalles, puis on entoure le carré obtenu d'une deuxième bordure, et ainsi de suite. On note ~v(k)~ le nombre de dalles de la bordure numéro ~k~.
   a. Expliquer pourquoi la bordure numéro ~k~ entoure un carré de ~2k-1~ mètres de côté. En déduire ~v(k)~ en fonction de ~k~, puis la nature de la suite ~v~.
   b. On a posé ~10~ bordures. Quel est le côté du grand carré obtenu ? Combien de dalles contient-il en tout, dalle grise comprise ?
