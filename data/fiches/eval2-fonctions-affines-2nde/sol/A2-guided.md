**Partie A**

1. ~f~ est affine, donc ses images augmentent toujours de la même quantité quand ~x~ augmente de ~1~ : de ~x=3~ à ~x=4~, puis de ~x=4~ à ~x=5~, l'image augmente de ~2~.
   - De ~x=0~ à ~x=3~, ~x~ augmente de ~3~, donc l'image augmente de ~3*2=6~ : ~f(0)=2-6=-4~.
   - De ~x=5~ à ~x=9~, ~x~ augmente de ~4~, donc l'image augmente de ~4*2=8~ : ~f(9)=6+8=14~.

Tableau complété :

| $x$ | $0$ | $3$ | $4$ | $5$ | $9$ |
| --- | --- | --- | --- | --- | --- |
| $f(x)$ | $-4$ | $2$ | $4$ | $6$ | $14$ |

2. On note ~f(x)=mx+p~.
   - $m=\dfrac{f(4)-f(3)}{4-3}=\dfrac{4-2}{1}=2$.
   - ~p=f(0)=-4~ : c'est l'ordonnée à l'origine.

   Donc ~f(x)=2x-4~. Vérification : ~f(5)=2*5-4=6~.
3. Le coefficient directeur ~m=2~ est strictement positif, donc ~f~ est **croissante** sur $\mathbb{R}$.
4. ~f(x)=0~ équivaut à ~2x-4=0~, soit ~x=2~. Comme ~f~ est croissante, ~f(x)~ est négatif avant ~2~ et positif après.

```variation
variable: x
domain: -inf, 2, +inf

sign: f(x)
  -inf,2: -
  2: z
  2,+inf: +
```

5. ~2x-4=5~ équivaut à ~2x=9~, soit ~x=9/2=4.5~. La solution est $4{,}5$.
6. $2x-4\geqslant 10$ équivaut à $2x\geqslant 14$, soit $x\geqslant 7$ (on divise par ~2~, qui est positif : le sens de l'inégalité ne change pas). $\mathcal{S}=[7\,;+\infty[$.

**Partie B**

1. On lit que $\mathcal{D}_g$ coupe l'axe des ordonnées au point $(0\,;6)$, donc ~p=6~. Elle passe aussi par le point $(4\,;4)$, donc $m=\dfrac{4-6}{4-0}=\dfrac{-2}{4}=-\dfrac{1}{2}$. Ainsi $g(x)=-\dfrac{1}{2}x+6$.
2. On place deux points du tableau de ~f~, par exemple $(0\,;-4)$ et $(4\,;4)$, et on trace la droite qui passe par eux.

```courbe
x: -1 ; 12
y: -5 ; 10
grille: 1 ; 1
g(x) = -x/2+6   orange   nom=\mathcal{D}_g
f(x) = 2*x-4   bleu   nom=\mathcal{D}_f
points: I(4 ; 4)
taille: grande
description: Les droites Df et Dg dans le même repère : Df monte et passe par (0 ; -4) et (4 ; 4) ; Dg descend ; elles se coupent au point I(4 ; 4).
```

3. Les droites $\mathcal{D}_f$ et $\mathcal{D}_g$ se coupent au point $I(4\,;4)$. La solution de l'équation ~f(x)=g(x)~ est l'abscisse de ce point : ~x=4~.
4. $2x-4=-\dfrac{1}{2}x+6$ équivaut à $2x+\dfrac{1}{2}x=6+4$, soit $\dfrac{5}{2}x=10$, donc $x=10\times\dfrac{2}{5}=4$. On retrouve bien ~x=4~ (et ~f(4)=g(4)=4~).
