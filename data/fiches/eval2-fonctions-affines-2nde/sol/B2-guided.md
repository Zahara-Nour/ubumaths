**Partie A**

1. ~f~ est affine, donc ses images augmentent toujours de la même quantité quand ~x~ augmente de ~1~ : de ~x=3~ à ~x=4~, puis de ~x=4~ à ~x=5~, l'image augmente de ~3~.
   - De ~x=0~ à ~x=3~, ~x~ augmente de ~3~, donc l'image augmente de ~3*3=9~ : ~f(0)=6-9=-3~.
   - De ~x=5~ à ~x=9~, ~x~ augmente de ~4~, donc l'image augmente de ~4*3=12~ : ~f(9)=12+12=24~.

Tableau complété :

| $x$ | $0$ | $3$ | $4$ | $5$ | $9$ |
| --- | --- | --- | --- | --- | --- |
| $f(x)$ | $-3$ | $6$ | $9$ | $12$ | $24$ |

2. On note ~f(x)=mx+p~.
   - $m=\dfrac{f(4)-f(3)}{4-3}=\dfrac{9-6}{1}=3$.
   - ~p=f(0)=-3~ : c'est l'ordonnée à l'origine.

   Donc ~f(x)=3x-3~. Vérification : ~f(5)=3*5-3=12~.
3. Le coefficient directeur ~m=3~ est strictement positif, donc ~f~ est **croissante** sur $\mathbb{R}$.
4. ~f(x)=0~ équivaut à ~3x-3=0~, soit ~x=1~. Comme ~f~ est croissante, ~f(x)~ est négatif avant ~1~ et positif après.

```variation
variable: x
domain: -inf, 1, +inf

sign: f(x)
  -inf,1: -
  1: z
  1,+inf: +
```

5. ~3x-3=15~ équivaut à ~3x=18~, soit ~x=6~. La solution est ~6~.
6. $3x-3\geqslant 21$ équivaut à $3x\geqslant 24$, soit $x\geqslant 8$ (on divise par ~3~, qui est positif : le sens de l'inégalité ne change pas). $\mathcal{S}=[8\,;+\infty[$.

**Partie B**

1. On lit que $\mathcal{D}_g$ coupe l'axe des ordonnées au point $(0\,;7)$, donc ~p=7~. Elle passe aussi par le point $(3\,;6)$, donc $m=\dfrac{6-7}{3-0}=-\dfrac{1}{3}$. Ainsi $g(x)=-\dfrac{1}{3}x+7$.
2. On place deux points du tableau de ~f~, par exemple $(0\,;-3)$ et $(3\,;6)$, et on trace la droite qui passe par eux.

```courbe
x: -1 ; 10
y: -4 ; 10
grille: 1 ; 1
g(x) = -x/3+7   orange   nom=\mathcal{D}_g
f(x) = 3*x-3   bleu   nom=\mathcal{D}_f
points: I(3 ; 6)
taille: grande
description: Les droites Df et Dg dans le même repère : Df monte et passe par (0 ; -3) et (3 ; 6) ; Dg descend ; elles se coupent au point I(3 ; 6).
```

3. Les droites $\mathcal{D}_f$ et $\mathcal{D}_g$ se coupent au point $I(3\,;6)$. La solution de l'équation ~f(x)=g(x)~ est l'abscisse de ce point : ~x=3~.
4. $3x-3=-\dfrac{1}{3}x+7$ équivaut à $3x+\dfrac{1}{3}x=7+3$, soit $\dfrac{10}{3}x=10$, donc $x=10\times\dfrac{3}{10}=3$. On retrouve bien ~x=3~ (et ~f(3)=g(3)=6~).
