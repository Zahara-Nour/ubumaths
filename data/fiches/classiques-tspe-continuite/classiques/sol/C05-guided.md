Chercher un point fixe de ~f~, c'est chercher un réel où la fonction $x\mapsto f(x)-x$ s'annule. On applique le théorème des valeurs intermédiaires à cette fonction.

1.
   a. L'égalité ~f(c)=c~ signifie que **le point ~c~ du ruban froissé est exactement au-dessus de la graduation ~c~ du ruban plat**. Alors ~g(c)=f(c)-c=0~.
   b. Les valeurs de ~f~ sont dans $[0\,;1]$.

      - $g(0)=f(0)-0=f(0)$, donc **$g(0)\geqslant0$**.
      - ~g(1)=f(1)-1~ et $f(1)\leqslant1$, donc **$g(1)\leqslant0$**.

   c. La fonction ~g~ est continue sur $[0\,;1]$, comme différence de deux fonctions continues : ~f~ et $x\mapsto x$. De plus, $g(1)\leqslant0\leqslant g(0)$, donc ~0~ est compris entre ~g(0)~ et ~g(1)~. D'après le théorème des valeurs intermédiaires, il existe un réel ~c~ de $[0\,;1]$ tel que ~g(c)=0~, c'est-à-dire ~f(c)=c~.

      **~f~ a au moins un point fixe** : un point du ruban froissé est exactement au-dessus de sa propre graduation.

   d. Un point fixe est l'abscisse d'un point commun à la courbe de ~f~ et à la droite d'équation ~y=x~. La courbe part d'un point situé sur cette droite ou au-dessus, pour ~x=0~, et arrive à un point situé sur cette droite ou en dessous, pour ~x=1~. **Comme la courbe est continue, elle rencontre la droite.** Voici un exemple.

      ```courbe
      x: -0.1 ; 1.1
      y: -0.1 ; 1.1
      grille: 0.2 ; 0.2
      f(x) = 0.6+0.3*cos(4*x) sur [0 ; 1]   bleu   nom=C_f
      d(x) = x sur [0 ; 1]   orange pointillé   nom=d
      points: c(0.488 ; 0.488)
      taille: moyenne
      description: Pour x entre 0 et 1, la courbe d'une fonction continue à valeurs entre 0 et 1 (bleu) et la droite d d'équation y = x (orange pointillé). La courbe est au-dessus de la droite pour x = 0, en dessous pour x = 1, et la rencontre au point de coordonnées (c ; c).
      ```

2.
   a. Si $0\leqslant x<\dfrac{1}{2}$, alors $\dfrac{1}{2}\leqslant f(x)<1$. Si $\dfrac{1}{2}\leqslant x\leqslant1$, alors $0\leqslant f(x)\leqslant\dfrac{1}{2}$. Les valeurs de ~f~ sont bien dans $[0\,;1]$. De plus, ~f(x)-x~ vaut $\dfrac{1}{2}$ ou $-\dfrac{1}{2}$, jamais ~0~ : il n'y a pas de point fixe.

      Quand ~x~ tend vers $\dfrac{1}{2}$ par valeurs inférieures, ~f(x)~ tend vers ~1~, alors que $f\left(\dfrac{1}{2}\right)=0$. **La fonction n'est pas continue en $\dfrac{1}{2}$** : c'est l'hypothèse qui manque.

   b. Cette fonction est continue sur $]0\,;1[$ et à valeurs dans $]0\,;1[$. L'équation ~x^2=x~ s'écrit ~x(x-1)=0~ : ses solutions sont ~0~ et ~1~, qui ne sont pas dans $]0\,;1[$. Il n'y a pas de point fixe. **Il manque les bornes : l'intervalle n'est pas de la forme $[a\,;b]$.**
   c. Cette fonction est continue sur $\mathbb{R}$ et à valeurs dans $\mathbb{R}$. Pour tout réel ~x~, ~f(x)-x=1~, donc il n'y a pas de point fixe. **L'intervalle $\mathbb{R}$ n'est pas de la forme $[a\,;b]$** : il n'a pas de bornes où comparer ~f(x)~ et ~x~.

3. Soit ~x~ et ~y~ deux réels de $[0\,;1]$ tels que ~x<y~. Comme ~f~ est décroissante, $f(x)\geqslant f(y)$. De plus, ~-x>-y~. On additionne : ~f(x)-x>f(y)-y~, c'est-à-dire ~g(x)>g(y)~. **La fonction ~g~ est strictement décroissante sur $[0\,;1]$.**

   D'après la question 1) c), ~g~ s'annule au moins une fois. Comme elle est strictement monotone, elle s'annule au plus une fois. **~f~ a donc un unique point fixe.**

4.
   a. Quand ~x~ augmente de ~0~ à ~1~, le point du cercle trigonométrique associé à ~x~ part du point de coordonnées $(1\,;0)$ et tourne dans le sens direct. Comme $1<\dfrac{\pi}{2}$, il reste dans le premier quart de cercle : son abscisse $\cos(x)$ diminue et reste positive. **Donc, sur $[0\,;1]$, la fonction cosinus est décroissante, et $0\leqslant\cos(x)\leqslant1$.**
   b. La fonction cosinus est continue sur $[0\,;1]$, à valeurs dans $[0\,;1]$ et décroissante. D'après la question 3), elle a un unique point fixe : **l'équation $\cos(x)=x$ a une unique solution ~c~ dans $[0\,;1]$**.

      On calcule $\cos(0.73)-0.73\approx0.0152$ et $\cos(0.74)-0.74\approx-0.0015$. La fonction $x\mapsto\cos(x)-x$ est continue et change de signe entre ~0.73~ et ~0.74~. **Donc $0.73<c<0.74$.**

5.
   a. La calculatrice, en radians, donne :

      | $u_1$ | $u_2$ | $u_3$ | $u_4$ | $u_5$ |
      | --- | --- | --- | --- | --- |
      | $1$ | $0.5403$ | $0.8576$ | $0.6543$ | $0.7935$ |

   b. Pour tout entier naturel ~n~, on note $P(n)$ la propriété : « $0\leqslant u_n\leqslant1$ ».

      **Initialisation.** $u_0=0$, donc $P(0)$ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que $P(n)$ est vraie. Alors ~u_n~ est dans $[0\,;1]$. Or le cosinus d'un réel de $[0\,;1]$ est dans $[0\,;1]$, donc $0\leqslant\cos(u_n)\leqslant1$, c'est-à-dire $0\leqslant u_{n+1}\leqslant1$ : $P(n+1)$ est vraie.

      **Conclusion.** Par récurrence, **$0\leqslant u_n\leqslant1$ pour tout entier naturel ~n~**.

   c. On suppose que ~(u_n)~ converge vers un réel $\ell$. Comme $0\leqslant u_n\leqslant1$ pour tout entier naturel ~n~, on obtient à la limite $0\leqslant\ell\leqslant1$.

      La fonction cosinus est continue en $\ell$, donc la suite de terme général $\cos(u_n)$ converge vers $\cos(\ell)$. Or $\cos(u_n)=u_{n+1}$, et la suite de terme général ~u_{n+1}~ converge aussi vers $\ell$. Une suite n'a qu'une limite, donc $\cos(\ell)=\ell$.

      Ainsi, $\ell$ est une solution de l'équation $\cos(x)=x$ dans $[0\,;1]$. Cette équation n'en a qu'une : **$\ell=c$**.

   d. On calcule les termes un par un, tant que l'écart avec ~c~ est strictement supérieur à $10^{-6}$.

      ```python
      from math import cos

      c = 0.7390851332
      u = 0
      n = 0
      while abs(u-c) > 10**(-6):
          u = cos(u)
          n = n + 1
      print(n, u)
      ```

      Le programme affiche ~n=33~ et $u_{33}\approx0.7390860$. **Le premier entier qui convient est ~33~.**

      **On n'a pas démontré que la suite converge.** Le programme montre seulement qu'un terme est très proche de ~c~ : il ne dit rien des termes suivants. On observe la convergence, on ne la prouve pas.

6. La fonction ~f~ prend les valeurs ~0~ et ~1~ : il existe deux réels ~a~ et ~b~ de $[0\,;1]$ tels que ~f(a)=0~ et ~f(b)=1~. Ils sont différents, car $0\neq1$. Pour tout ~x~ de $[0\,;1]$, on pose encore ~g(x)=f(x)-x~.

   - ~g(a)=0-a=-a~ et $a\geqslant0$, donc $g(a)\leqslant0$.
   - ~g(b)=1-b~ et $b\leqslant1$, donc $g(b)\geqslant0$.

   La fonction ~g~ est continue sur $[0\,;1]$, comme différence de fonctions continues, donc elle l'est sur l'intervalle dont les bornes sont ~a~ et ~b~. De plus, ~0~ est compris entre ~g(a)~ et ~g(b)~. D'après le théorème des valeurs intermédiaires, ~g~ s'annule en un réel ~c~ de cet intervalle, et ~f(c)=c~.

   **~f~ a encore au moins un point fixe.**
