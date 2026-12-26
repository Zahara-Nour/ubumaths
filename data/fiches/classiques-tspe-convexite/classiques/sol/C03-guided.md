On calcule les premières dérivées pour deviner une formule, puis on la démontre par récurrence : passer du rang ~n~ au rang ~n+1~, c'est dériver une fois de plus.

1.
   a. On dérive le produit ~x e^x~ : ~f'(x)=1*e^x+x e^x=(x+1)e^x~. On recommence avec ~(x+1)e^x~ : ~f''(x)=1*e^x+(x+1)e^x=(x+2)e^x~. De même, $f^{(3)}(x)=e^x+(x+2)e^x=(x+3)e^x$. Donc **~f'(x)=(x+1)e^x~, ~f''(x)=(x+2)e^x~ et $f^{(3)}(x)=(x+3)e^x$**.
   b. À chaque dérivation, le nombre ajouté à ~x~ augmente de ~1~. **On conjecture que, pour tout entier naturel ~n~, $f^{(n)}(x)=(x+n)e^x$.**
   c. Pour tout entier naturel ~n~, on note $P(n)$ la propriété : « pour tout réel ~x~, $f^{(n)}(x)=(x+n)e^x$ ».

      **Initialisation.** $f^{(0)}(x)=f(x)=xe^x$ et ~(x+0)e^x=x e^x~. Donc $P(0)$ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que $P(n)$ est vraie. La fonction $f^{(n+1)}$ est la dérivée de $f^{(n)}$, donc de $x\mapsto(x+n)e^x$. On dérive ce produit :

      $$f^{(n+1)}(x)=1\times e^x+(x+n)e^x=(x+n+1)e^x$$

      Donc $P(n+1)$ est vraie.

      **Conclusion.** Par récurrence, **pour tout entier naturel ~n~ et tout réel ~x~, $f^{(n)}(x)=(x+n)e^x$**.

2.
   a. La dérivée de $f^{(n)}$ est $f^{(n+1)}$, et $f^{(n+1)}(x)=(x+n+1)e^x$. Comme ~e^x>0~, elle a le signe de ~x+n+1~ : strictement négative si ~x< -(n+1)~, nulle en ~-(n+1)~, strictement positive si ~x> -(n+1)~.

      Donc **$f^{(n)}$ est strictement décroissante sur $]-\infty\,;-(n+1)]$ et strictement croissante sur $[-(n+1)\,;+\infty[$**. Elle a un minimum, atteint seulement en ~-(n+1)~. Ce minimum est :

      $$\begin{align*} f^{(n)}(-(n+1)) &= (-(n+1)+n)e^{-(n+1)} \\ &= -e^{-(n+1)} \end{align*}$$

      **L'unique point le plus bas de $C_n$ est $M_n\left(-(n+1)\,;-e^{-(n+1)}\right)$.**

   b. L'abscisse de $M_n$ est $x=-(n+1)$ et son ordonnée est $-e^{-(n+1)}$, c'est-à-dire $-e^x$. **Tous les points $M_n$ sont donc sur la courbe d'équation $y=-e^x$.**
   c. La dérivée seconde de $f^{(n)}$ est $f^{(n+2)}$, et $f^{(n+2)}(x)=(x+n+2)e^x$. Elle a le signe de ~x+n+2~ : négative avant ~-(n+2)~, positive après. **Donc $f^{(n)}$ est concave sur $]-\infty\,;-(n+2)]$ et convexe sur $[-(n+2)\,;+\infty[$.**

      La dérivée seconde s'annule en changeant de signe en ~-(n+2)~, et seulement là : $C_n$ a un unique point d'inflexion. Son ordonnée est :

      $$\begin{align*} f^{(n)}(-(n+2)) &= (-(n+2)+n)e^{-(n+2)} \\ &= -2e^{-(n+2)} \end{align*}$$

      Donc **$I_n\left(-(n+2)\,;-2e^{-(n+2)}\right)$**. L'ordonnée de $I_n$ est $-2e^x$, où ~x~ est son abscisse. **Tous les points $I_n$ sont sur la courbe d'équation $y=-2e^x$.**

      La figure montre $C_0$, $C_1$, $C_2$, leurs points les plus bas $M_0$, $M_1$, $M_2$, et la courbe ~E~ d'équation $y=-e^x$. Les deux axes n'ont pas la même échelle.

      ```courbe
      x: -5 ; 0.6
      y: -0.5 ; 0.4
      grille: 2 ; 0.1
      f(x) = x*exp(x)   bleu   nom=C_0
      g(x) = (x+1)*exp(x)   orange   nom=C_1
      h(x) = (x+2)*exp(x)   vert   nom=C_2
      k(x) = -exp(x)   gris pointillé   nom=E
      points: M0(-1 ; f(-1)), M1(-2 ; g(-2)), M2(-3 ; h(-3))
      taille: grande
      description: Les courbes C_0, C_1 et C_2 descendent, puis remontent. Leurs points les plus bas M0, M1 et M2, d'abscisses -1, -2 et -3, sont tous sur la courbe E d'équation y = -e^x, en gris pointillé.
      ```

3.
   a. On écrit les dérivées successives. L'inverse de $x^k$ a pour dérivée $-\dfrac{kx^{k-1}}{x^{2k}}=-\dfrac{k}{x^{k+1}}$ ; on utilise cette formule pour ~k=1~, ~k=2~ et ~k=3~ :

      $$g'(x)=-\dfrac{1}{x^2}$$

      $$g''(x)=-\left(-\dfrac{2}{x^3}\right)=\dfrac{2}{x^3}$$

      $$g^{(3)}(x)=2\times\left(-\dfrac{3}{x^4}\right)=-\dfrac{6}{x^4}$$

      Donc **$g'(x)=-\dfrac{1}{x^2}$, $g''(x)=\dfrac{2}{x^3}$ et $g^{(3)}(x)=-\dfrac{6}{x^4}$**.

   b. Le signe change à chaque fois, et ~1~, ~2~, ~6~ sont les factorielles de ~1~, ~2~, ~3~. **On conjecture que, pour tout entier naturel ~n~ et tout ~x>0~ :**

      $$g^{(n)}(x)=\dfrac{(-1)^n\,n!}{x^{n+1}}$$

   c. Pour tout entier naturel ~n~, on note $Q(n)$ la propriété : « $g^{(n)}(x)=\dfrac{(-1)^n\,n!}{x^{n+1}}$ pour tout ~x>0~ ».

      **Initialisation.** $\dfrac{(-1)^0\times0!}{x^1}=\dfrac{1}{x}=g(x)$, et $g^{(0)}=g$. Donc $Q(0)$ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que $Q(n)$ est vraie. On dérive $g^{(n)}$. Le nombre $(-1)^n\,n!$ ne dépend pas de ~x~ et, d'après la formule de la question 3) a) pour ~k=n+1~, l'inverse de $x^{n+1}$ a pour dérivée $-\dfrac{n+1}{x^{n+2}}$. Donc :

      $$\begin{align*} g^{(n+1)}(x) &= (-1)^n\,n!\times\left(-\dfrac{n+1}{x^{n+2}}\right) \\ &= \dfrac{(-1)^{n+1}\,(n+1)!}{x^{n+2}} \end{align*}$$

      car $(n+1)\times n!=(n+1)!$. Donc $Q(n+1)$ est vraie.

      **Conclusion.** Par récurrence, **pour tout entier naturel ~n~ et tout ~x>0~, $g^{(n)}(x)=\dfrac{(-1)^n\,n!}{x^{n+1}}$**.

4.
   a. Pour ~x>0~, on réduit au même dénominateur :

      $$\dfrac{1}{x}-\dfrac{1}{x+1}=\dfrac{x+1-x}{x(x+1)}=\dfrac{1}{x(x+1)}$$

      Donc **$h(x)=\dfrac{1}{x}-\dfrac{1}{x+1}$**.

   b. Si ~x>0~, alors ~x+1>0~ et $g(x+1)=\dfrac{1}{x+1}=w(x)$. Pour tout entier naturel ~n~, on note $R(n)$ la propriété : « pour tout ~x>0~, $w^{(n)}(x)=g^{(n)}(x+1)$ ».

      **Initialisation.** On vient de voir que ~w(x)=g(x+1)~ : $R(0)$ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que $R(n)$ est vraie. On dérive $x\mapsto g^{(n)}(x+1)$. C'est la composée de $x\mapsto x+1$, de dérivée ~1~, suivie de $g^{(n)}$. Sa dérivée est donc $1\times g^{(n+1)}(x+1)$. Ainsi $w^{(n+1)}(x)=g^{(n+1)}(x+1)$ : $R(n+1)$ est vraie.

      **Conclusion.** Par récurrence, **pour tout entier naturel ~n~ et tout ~x>0~, $w^{(n)}(x)=g^{(n)}(x+1)$**.

   c. On a ~h(x)=g(x)-w(x)~. La dérivée d'une différence est la différence des dérivées ; en dérivant ~n~ fois, on obtient $h^{(n)}(x)=g^{(n)}(x)-w^{(n)}(x)$. D'après les questions 3) c) et 4) b), **pour tout ~x>0~ :**

      $$h^{(n)}(x)=(-1)^n\,n!\left(\dfrac{1}{x^{n+1}}-\dfrac{1}{(x+1)^{n+1}}\right)$$

      Pour ~n=3~ et ~x=1~ :

      $$h^{(3)}(1)=-6\left(1-\dfrac{1}{2^4}\right)=-6\times\dfrac{15}{16}$$

      Donc **$h^{(3)}(1)=-\dfrac{45}{8}$**.

   d. Pour ~x>0~, on a ~0<x<x+1~, donc $0<x^{n+1}<(x+1)^{n+1}$, puis $\dfrac{1}{x^{n+1}}>\dfrac{1}{(x+1)^{n+1}}$. La parenthèse est strictement positive, et ~n!~ aussi. **Donc $h^{(n)}(x)$ a le signe de $(-1)^n$ : il est strictement positif si ~n~ est pair, strictement négatif si ~n~ est impair.**

      La dérivée seconde de $h^{(n)}$ est $h^{(n+2)}$. Comme ~n+2~ a la même parité que ~n~, elle est positive si ~n~ est pair et négative si ~n~ est impair. **Les fonctions ~h~, ~h''~, $h^{(4)}$, … (~n~ pair) sont convexes ; les fonctions ~h'~, $h^{(3)}$, … (~n~ impair) sont concaves.**
