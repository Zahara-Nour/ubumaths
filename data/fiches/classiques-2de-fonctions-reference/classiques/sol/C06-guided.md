L'idée est qu'échanger les deux coordonnées d'un point revient à le refléter dans la droite $d$.

1.
   a. On obtient :

      | $x$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |
      | --- | --- | --- | --- | --- | --- |
      | $f(x)$ | $0$ | $0.25$ | $1$ | $2.25$ | $4$ |

      | $x$ | $0$ | $0.25$ | $1$ | $2.25$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $g(x)$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |

   b. Voici les deux courbes et la droite $d$.

      ```courbe
      x: 0 ; 5.6
      y: 0 ; 4.2
      grille: 0.5 ; 0.5
      f(x) = x^2 sur [0 ; 2]   bleu   nom=C_f
      g(x) = sqrt(x) sur [0 ; 4]   orange   nom=C_g
      h(x) = x sur [0 ; 4]   gris pointillé   nom=d
      taille: moyenne
      description: Les courbes des fonctions f et g et la droite d. Les trois passent par l'origine et par le point (1 ; 1). Les deux courbes semblent être le reflet l'une de l'autre dans la droite d.
      ```

   c. **On conjecture que les deux courbes sont symétriques par rapport à la droite $d$.** D'ailleurs, les deux lignes du premier tableau sont échangées dans le second.

2.
   a. Si ~b=a^2~ avec ~a>=0~, alors ~a~ est le nombre positif ou nul dont le carré est ~b~ : c'est $\sqrt{b}$. Réciproquement, si $a=\sqrt{b}$, alors $a^2=\left(\sqrt{b}\right)^2=b$. **Les deux égalités sont équivalentes.**
   b. $M(a\,;b)$ est sur la courbe de ~f~ équivaut à ~b=a^2~. $N(b\,;a)$ est sur la courbe de ~g~ équivaut à $a=\sqrt{b}$. D'après la question 2) a), ces deux égalités sont équivalentes. **Donc ~M~ est sur la courbe de ~f~ si et seulement si ~N~ est sur la courbe de ~g~.**

3.
   a. Les points ~E~ et ~N~ ont la même ordonnée, ~M~ et ~F~ aussi : $[EN]$ et $[MF]$ sont horizontaux, de longueur ~3-1=2~. Les points ~E~ et ~M~ ont la même abscisse, ~N~ et ~F~ aussi : $[EM]$ et $[NF]$ sont verticaux, de longueur ~3-1=2~. Le quadrilatère a quatre angles droits et quatre côtés égaux. **$ENFM$ est un carré.**
   b. Les diagonales d'un carré sont perpendiculaires et se coupent en leur milieu. L'une est $[EF]$ : les points ~E~ et ~F~ sont sur $d$, donc elle est portée par $d$. L'autre est $[MN]$. Ainsi, $d$ est perpendiculaire à $[MN]$ et passe par son milieu : c'est la médiatrice de $[MN]$. **Donc ~M~ et ~N~ sont symétriques par rapport à $d$.**
   c. On prend $E(a\,;a)$ et $F(b\,;b)$, qui sont sur $d$. Les côtés $[EN]$ et $[MF]$ sont horizontaux, les côtés $[EM]$ et $[NF]$ sont verticaux. Leur longueur est la distance entre ~a~ et ~b~, c'est-à-dire $|b-a|$, qui n'est pas nulle. $ENFM$ est donc un carré, et on conclut comme à la question 3) b). **$M(a\,;b)$ et $N(b\,;a)$ sont symétriques par rapport à $d$.**

      Si ~a=b~, les points ~M~ et ~N~ sont confondus et ils sont sur $d$ : **~M~ est son propre symétrique**.

   d. Soit $M(a\,;b)$ un point de la courbe de ~f~. Son symétrique est $N(b\,;a)$, qui est sur la courbe de ~g~ d'après la question 2) b). Dans l'autre sens, tout point de la courbe de ~g~ est le symétrique d'un point de la courbe de ~f~. **Les deux courbes sont symétriques par rapport à la droite $d$.**

4.
   a. ~x^2-x=x(x-1)~. Pour ~x>0~, ce produit a le signe de ~x-1~.

      - Si ~0<x<1~, alors ~x-1<0~, donc **~x^2<x~**.
      - Si ~x=1~, alors **~x^2=x~**.
      - Si ~x>1~, alors ~x-1>0~, donc **~x^2>x~**.

   b. On applique ce résultat au nombre $\sqrt{x}$, dont le carré est ~x~. De plus, $\sqrt{x}$ et ~x~ sont du même côté de ~1~, car la fonction racine carrée est croissante et $\sqrt{1}=1$.

      - Si ~0<x<1~, alors $0<\sqrt{x}<1$. Le carré de $\sqrt{x}$ est plus petit que $\sqrt{x}$ : **$x<\sqrt{x}$**.
      - Si ~x=1~, alors **$\sqrt{x}=x$**.
      - Si ~x>1~, alors $\sqrt{x}>1$. Le carré de $\sqrt{x}$ est plus grand que $\sqrt{x}$ : **$x>\sqrt{x}$**.

      Par exemple, pour ~x=0.5~ : ~x^2=0.25~ et $\sqrt{x}\approx0.707$. On a bien $0.25<0.5<0.707$.

   c. Si ~0<x<1~, alors $x^2<x<\sqrt{x}$. Si ~x>1~, alors $\sqrt{x}<x<x^2$. Dans les deux cas, ~f(x)~ et ~g(x)~ sont différents. Pour ~x=0~ et ~x=1~, ils sont égaux. **Les points communs aux deux courbes sont $(0\,;0)$ et $(1\,;1)$.**

5.
   a. **Non** : $\sqrt{4}=2$, et non ~-2~. Une racine carrée n'est jamais négative.
   b. $\sqrt{3^2}=\sqrt{9}=3$ et $\sqrt{(-3)^2}=\sqrt{9}=3$. On retrouve ~x~ s'il est positif, et ~-x~ s'il est négatif. **Pour tout réel ~x~, $\sqrt{x^2}=|x|$.**
   c. Les points $(2\,;4)$ et $(-2\,;4)$ sont sur la parabole. Leurs symétriques $(4\,;2)$ et $(4\,;-2)$ sont sur le reflet. Le nombre ~4~ aurait donc deux images. **Ce n'est pas la courbe d'une fonction.** C'est pourquoi on a gardé seulement les nombres positifs ou nuls au début.

6.
   a. On échange les coordonnées : le symétrique est $\left(\dfrac{1}{a}\,;a\right)$. L'inverse de $\dfrac{1}{a}$ est ~a~, donc ce point est aussi sur la courbe. **La courbe de la fonction inverse est son propre reflet : la droite $d$ est un axe de symétrie de cette courbe.**
   b. ~2^3=8~, donc **~c(8)=2~**. ~(-3)^3= -27~, donc **~c(-27)= -3~**.
   c. Tout réel a un antécédent par la fonction cube : **la fonction ~c~ est définie sur $\mathbb{R}$**. Le point $M(a\,;b)$ est sur la courbe de la fonction cube quand ~b=a^3~, c'est-à-dire quand ~a=c(b)~. Cela signifie que $N(b\,;a)$ est sur la courbe de ~c~. **La courbe de ~c~ est le reflet de la courbe de la fonction cube dans la droite $d$.** Au contraire, la fonction racine carrée est définie seulement sur $[0\,;+\infty[$, car un nombre strictement négatif n'est le carré d'aucun réel.
