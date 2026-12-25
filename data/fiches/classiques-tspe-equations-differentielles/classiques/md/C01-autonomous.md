Vers 1638, Florimond de Beaune propose à Descartes des problèmes « à l'envers » : retrouver une courbe quand on connaît ses tangentes. Leibniz publie en 1684 une solution de l'un d'eux. Voici deux problèmes de ce genre.

Pour le premier, ~f~ est une fonction dérivable sur $\mathbb{R}$, à valeurs strictement positives. Soit ~M~ le point de sa courbe d'abscisse ~a~. On note ~H~ le projeté orthogonal de ~M~ sur l'axe des abscisses et ~T~ le point où la tangente en ~M~ coupe cet axe. La figure montre un cas où ~f~ est croissante.

```figure
fenetre: -1.9 ; 3.6 ; -0.8 ; 4.4
taille: moyenne
description: Une courbe croissante au-dessus de l'axe des abscisses. La tangente en un point M de la courbe coupe l'axe des abscisses en T. H est le projeté de M sur cet axe, à droite de T. Le segment TH est en orange.
---
vecteur(point(-1.8, 0, visible=faux), point(3.5, 0, visible=faux), couleur="gris")
vecteur(point(0, -0.5, visible=faux), point(0, 4.3, visible=faux), couleur="gris")
pour i de 0 a 40:
    P[i] = point(-1.8 + 4.6*(i/40), 2.71828^(-0.9 + 2.3*(i/40)), visible=faux)
pour i de 0 a 39:
    segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
segment(point(-0.8, -0.4451, visible=faux), point(2.7, 3.4494, visible=faux), couleur="noir")
T = point(-0.4, 0, etiquette="bas", couleur="noir")
H = point(1.6, 0, etiquette="bas", couleur="noir")
M = point(1.6, 2.2255, etiquette="haut-gauche", couleur="noir")
segment(M, H, couleur="gris", trait="pointilles")
segment(T, H, couleur="orange", epaisseur=3)
```


1. On suppose que $f'(x)>0$ pour tout réel ~x~. Déterminer toutes les fonctions ~f~ telles que ~TH=2~ pour tout point ~M~ de la courbe, puis celle qui vérifie ~f(0)=1~. En déduire une façon de tracer les tangentes à la courbe à la règle graduée, sans calculer de dérivée.
2. On suppose maintenant que $f'(x)<0$ pour tout réel ~x~. Déterminer toutes les fonctions ~f~ telles que ~TH=2~ pour tout point ~M~ de la courbe.
3. Le second problème. On cherche les fonctions ~g~, dérivables sur $\mathbb{R}$, dont la courbe a la propriété suivante : en tout point de coordonnées $(x\,;y)$, la pente de la tangente est égale à la moitié de ~x-y~. Vérifier que la fonction $x\mapsto x-2$ convient, puis déterminer toutes les fonctions ~g~ et celle dont la courbe passe par l'origine du repère.
4. Étudier les variations de cette dernière fonction. Comparer sa courbe à la droite d'équation ~y=x-2~ quand ~x~ tend vers $+\infty$, puis tracer les deux.
