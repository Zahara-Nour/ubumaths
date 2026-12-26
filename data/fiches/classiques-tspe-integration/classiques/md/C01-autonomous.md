Au IIIe siècle av. J.-C., Archimède calcule, sans intégrale, l'aire comprise entre une parabole et une de ses cordes : il la compare à l'aire d'un triangle. La parabole a pour équation $y=x^2$. Les points ~A~ et ~B~ de la parabole ont pour abscisses ~a~ et ~b~, avec ~a<b~. La figure montre le cas où ~a=-1~ et ~b=2~.

```courbe
x: -3 ; 3
y: -1 ; 6
grille: 1 ; 1
f(x) = x^2   bleu
g(x) = x+2   orange
aire: f ; g ; -1 ; 2
points: A(-1 ; 1), B(2 ; 4), C(0.5 ; 0.25)
taille: moyenne
description: La parabole d'équation y = x² et la droite (AB), où A(-1 ; 1) et B(2 ; 4) sont sur la parabole. Le domaine compris entre la corde [AB] et la parabole est coloré. C est le point de la parabole d'abscisse 1/2.
```

1. Calculer, en fonction de ~a~ et ~b~, l'aire comprise entre la corde $[AB]$ et la parabole.
2. Soit ~C~ le point de la parabole d'abscisse $\dfrac{a+b}{2}$. Démontrer le théorème d'Archimède : l'aire de la question 1) est égale aux $\dfrac{4}{3}$ de l'aire du triangle ~ABC~.
3. Voici la méthode d'Archimède. Les cordes $[AC]$ et $[CB]$ délimitent avec la parabole deux nouveaux domaines. Dans chacun, on place un triangle de la même façon : son troisième sommet est le point de la parabole dont l'abscisse est au milieu. C'est l'étape 1. On recommence avec les quatre nouvelles cordes, et ainsi de suite. On note ~T~ l'aire du triangle ~ABC~.
   a. Exprimer en fonction de ~n~ et de ~T~ l'aire totale $S_n$ des triangles, celui de départ compris, après ~n~ étapes.
   b. Les triangles finissent-ils par remplir tout le domaine ?
