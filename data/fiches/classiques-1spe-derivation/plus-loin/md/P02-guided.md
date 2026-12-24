La courbe de la fonction carré semble posée sur chacune de ses tangentes. On cherche quelles fonctions ont cette propriété et comment la reconnaître par le calcul.

**Fonction convexe, fonction concave.** Soit ~f~ une fonction dérivable sur un intervalle $I$.

- ~f~ est **convexe** sur $I$ si sa courbe est au-dessus de toutes ses tangentes : pour tous nombres ~a~ et ~x~ de $I$, $f(x)\geqslant f(a)+f'(a)(x-a)$.
- ~f~ est **concave** sur $I$ si sa courbe est en dessous de toutes ses tangentes : pour tous nombres ~a~ et ~x~ de $I$, $f(x)\leqslant f(a)+f'(a)(x-a)$.

« Au-dessus » et « en dessous » se comprennent au sens large : la courbe touche la tangente au point de contact. En Terminale, on définit ces mots avec les cordes de la courbe ; on admet que, pour une fonction dérivable, les deux définitions disent la même chose.

La première figure montre la courbe d'une fonction convexe, la seconde celle d'une fonction concave. Trois tangentes sont tracées en tirets sur chacune.

```courbe
x: 0 ; 5
y: 0 ; 5
grille: 1 ; 1
f(x) = 0.5*(x-2.5)^2+1   bleu
tangente: f ; 0.8
tangente: f ; 2.5
tangente: f ; 3.9
taille: petite
description: La courbe d'une fonction convexe et trois de ses tangentes, en tirets. La courbe est au-dessus de chacune des tangentes.
```

```courbe
x: 0 ; 5
y: 0 ; 5
grille: 1 ; 1
f(x) = 4-0.5*(x-2.5)^2   orange
tangente: f ; 1.1
tangente: f ; 2.5
tangente: f ; 4.2
taille: petite
description: La courbe d'une fonction concave et trois de ses tangentes, en tirets. La courbe est en dessous de chacune des tangentes.
```

**Dérivée seconde.** Quand la fonction ~f'~ est elle-même dérivable, sa dérivée se note ~f''~ et s'appelle la **dérivée seconde** de ~f~. Par exemple, si ~f(x)=x^3~, alors ~f'(x)=3x^2~ et ~f''(x)=6x~.

1. Un premier exemple : la fonction carré, ~f(x)=x^2~.
   a. Soit ~a~ un réel. Démontrer que la tangente à la courbe au point d'abscisse ~a~ a pour équation ~y=2ax-a^2~.
   b. Factoriser ~x^2-(2ax-a^2)~. En déduire que la fonction carré est convexe sur $\mathbb{R}$. Calculer ~f''(x)~ : quel est son signe ?
2. Le cas général. Soit ~f~ une fonction dont la dérivée seconde est **positive ou nulle** sur un intervalle $I$, et ~a~ un nombre de $I$. Pour tout ~x~ de $I$, on note ~g(x)~ l'écart entre la courbe et la tangente au point d'abscisse ~a~ :

   $$g(x)=f(x)-f(a)-f'(a)(x-a)$$

   a. Calculer ~g(a)~. Démontrer que ~g'(x)=f'(x)-f'(a)~ (~a~, ~f(a)~ et ~f'(a)~ sont des constantes).
   b. Quel est le sens de variation de ~f'~ sur $I$ ? En déduire le signe de ~g'(x)~ pour ~x<=a~, puis pour ~x>=a~.
   c. Dresser le tableau de variations de ~g~. En déduire que ~f~ est convexe sur $I$.
   d. On suppose maintenant que ~f''~ est **négative ou nulle** sur $I$. En appliquant ce qui précède à la fonction ~-f~, démontrer que ~f~ est concave sur $I$.
3. Applications.
   a. Démontrer que la fonction inverse est convexe sur $]0\,;+\infty[$.
   b. Démontrer que la fonction ~f(x)=x^4~ est convexe sur $\mathbb{R}$. Déterminer sa tangente au point d'abscisse ~1~, puis en déduire que ~x^4>=4x-3~ pour tout réel ~x~.
   c. Soit $f(x)=\sqrt{x}$ sur $]0\,;+\infty[$. En dérivant $\dfrac{1}{2\sqrt{x}}$ comme l'inverse de la fonction $2\sqrt{x}$, démontrer que $f''(x)=-\dfrac{1}{4x\sqrt{x}}$. La fonction racine carrée est-elle convexe ou concave ?
   d. En utilisant la tangente au point d'abscisse ~1~, démontrer que $\sqrt{x}\leqslant\dfrac{x+1}{2}$ pour tout ~x>0~.
   e. Soit ~a~ et ~b~ deux nombres strictement positifs. En remplaçant ~x~ par $\dfrac{a}{b}$, démontrer que $\sqrt{ab}\leqslant\dfrac{a+b}{2}$.
4. Quand la courbe traverse sa tangente. Un point où la courbe d'une fonction **traverse** sa tangente, c'est-à-dire passe d'un côté à l'autre de cette droite, s'appelle un **point d'inflexion**. Soit ~f(x)=x^3-6x^2+9x~ pour tout réel ~x~.
   a. Calculer ~f'(x)~, puis ~f''(x)~. Étudier le signe de ~f''(x)~. Sur quel intervalle la fonction ~f~ est-elle concave ? Sur quel intervalle est-elle convexe ?
   b. Déterminer l'équation réduite de la tangente $T$ à la courbe au point d'abscisse ~2~.
   c. Développer ~(x-2)^3~, puis démontrer que ~f(x)-(-3x+8)=(x-2)^3~. En déduire la position de la courbe par rapport à $T$, et conclure.
