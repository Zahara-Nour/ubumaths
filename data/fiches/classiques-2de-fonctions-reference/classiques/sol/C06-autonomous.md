L'idée est qu'échanger les deux coordonnées d'un point revient à le refléter dans la droite $d$.

1. Quelques valeurs, puis le tracé :

   | $x$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |
   | --- | --- | --- | --- | --- | --- |
   | $f(x)$ | $0$ | $0.25$ | $1$ | $2.25$ | $4$ |

   | $x$ | $0$ | $0.25$ | $1$ | $2.25$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | $g(x)$ | $0$ | $0.5$ | $1$ | $1.5$ | $2$ |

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

   **On conjecture que les deux courbes sont symétriques par rapport à la droite $d$.**

   **Échanger les coordonnées.** Soit ~a>=0~ et ~b>=0~. Si ~b=a^2~, alors ~a~ est le nombre positif ou nul dont le carré est ~b~, donc $a=\sqrt{b}$. Réciproquement, si $a=\sqrt{b}$, alors ~a^2=b~. Donc $M(a\,;b)$ est sur la courbe de ~f~ si et seulement si $N(b\,;a)$ est sur la courbe de ~g~.

   **Le miroir.** On suppose que ~a~ et ~b~ sont différents. Les points $E(a\,;a)$ et $F(b\,;b)$ sont sur $d$. Les segments $[EN]$ et $[MF]$ sont horizontaux, les segments $[EM]$ et $[NF]$ sont verticaux, et tous ont pour longueur $|b-a|$, qui n'est pas nul. Donc $ENFM$ est un carré. Voici l'exemple ~a=1~ et ~b=3~ :

   ```figure
   fenetre: -0.6 ; 4.6 ; -0.6 ; 4.4
   axes: oui
   graduations: 1
   taille: moyenne
   description: Les points E(1 ; 1), N(3 ; 1), F(3 ; 3) et M(1 ; 3), reliés dans cet ordre. La droite d, en pointillés, passe par E et F. Le segment [MN] est tracé.
   ---
   segment(point(0, 0, visible=faux), point(4.1, 4.1, visible=faux), couleur="gris", trait="tirets", epaisseur=2)
   E = point(1, 1, etiquette="bas-droite")
   N = point(3, 1, etiquette="bas-droite")
   F = point(3, 3, etiquette="bas-droite")
   M = point(1, 3, etiquette="haut-gauche")
   segment(E, N, couleur="orange", epaisseur=2)
   segment(N, F, couleur="orange", epaisseur=2)
   segment(F, M, couleur="orange", epaisseur=2)
   segment(M, E, couleur="orange", epaisseur=2)
   segment(M, N, couleur="bleu", epaisseur=2)
   texte(4.3, 3.8, "d")
   ```

   Les diagonales d'un carré sont perpendiculaires et se coupent en leur milieu. L'une, $[EF]$, est portée par $d$. Donc $d$ est la médiatrice de l'autre, $[MN]$ : les points ~M~ et ~N~ sont symétriques par rapport à $d$. Si ~a=b~, les points ~M~ et ~N~ sont confondus et ils sont sur $d$ : ~M~ est son propre symétrique.

   Tout point d'une courbe a donc son symétrique sur l'autre. **Les deux courbes sont symétriques par rapport à la droite $d$.**

2. ~x^2-x=x(x-1)~. Pour ~x>0~, ce produit a le signe de ~x-1~. **Donc ~x^2<x~ si ~0<x<1~, et ~x^2>x~ si ~x>1~.** Il y a égalité pour ~x=1~.

   On applique ce résultat au nombre $\sqrt{x}$, dont le carré est ~x~. La fonction racine carrée est croissante et $\sqrt{1}=1$ : $\sqrt{x}$ et ~x~ sont donc du même côté de ~1~.

   - Si ~0<x<1~, alors $0<\sqrt{x}<1$, donc **$x<\sqrt{x}$**.
   - Si ~x>1~, alors $\sqrt{x}>1$, donc **$x>\sqrt{x}$**.

   Ainsi, $x^2<x<\sqrt{x}$ si ~0<x<1~, et $\sqrt{x}<x<x^2$ si ~x>1~. Les courbes ne peuvent se couper que pour ~x=0~ ou ~x=1~, et ~f(x)=g(x)~ dans ces deux cas. **Les points communs sont $(0\,;0)$ et $(1\,;1)$.**

3. Les points $(2\,;4)$ et $(-2\,;4)$ sont sur la parabole. Leurs symétriques $(4\,;2)$ et $(4\,;-2)$ sont sur le reflet. Le nombre ~4~ aurait donc deux images. **Ce n'est pas la courbe d'une fonction.**

   Pour ~x>=0~, $\sqrt{x^2}=x$. Pour ~x<0~, $\sqrt{x^2}=-x$ : par exemple, $\sqrt{(-3)^2}=\sqrt{9}=3$. **Pour tout réel ~x~, $\sqrt{x^2}=|x|$.**

4. Soit ~a~ un nombre non nul. Le point $\left(a\,;\dfrac{1}{a}\right)$ est sur la courbe de la fonction inverse. Son symétrique est $\left(\dfrac{1}{a}\,;a\right)$. L'inverse de $\dfrac{1}{a}$ est ~a~, donc ce point est aussi sur la courbe. **La courbe de la fonction inverse est son propre reflet.**

   ~2^3=8~, donc **~c(8)=2~**. ~(-3)^3= -27~, donc **~c(-27)= -3~**. Tout réel a un antécédent par la fonction cube : **la fonction ~c~ est définie sur $\mathbb{R}$**.

   Le point $M(a\,;b)$ est sur la courbe de la fonction cube quand ~b=a^3~, c'est-à-dire quand ~a=c(b)~. Cela signifie que $N(b\,;a)$ est sur la courbe de ~c~. **La courbe de ~c~ est le reflet de la courbe de la fonction cube dans la droite $d$.** La fonction racine carrée, elle, est définie seulement sur $[0\,;+\infty[$, car un carré n'est jamais négatif.
