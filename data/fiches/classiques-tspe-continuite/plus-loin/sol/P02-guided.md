La relation (E) impose de proche en proche les images des entiers, puis celles des fractions. La continuité impose ensuite celles de tous les autres réels.

1.
   a. Pour tous réels ~x~ et ~y~ :

      $$\begin{align*} f(x+y) &= a(x+y) \\ &= ax+ay \\ &= f(x)+f(y) \end{align*}$$

      La fonction linéaire ~f~ vérifie donc la relation (E).

   b. On prend ~x=0~ et ~y=0~ dans (E) : ~f(0)=f(0)+f(0)~. En soustrayant ~f(0)~ aux deux membres, on obtient **~f(0)=0~**.

   c. Soit ~x~ un réel. On remplace ~y~ par ~-x~ dans (E) :

      $$f(x+(-x))=f(x)+f(-x)$$

      Le membre de gauche est ~f(0)=0~. Donc ~f(x)+f(-x)=0~, c'est-à-dire **~f(-x)=-f(x)~**.

2.
   a. Le réel ~x~ est fixé. Pour tout entier naturel ~n~, on note ~P(n)~ la propriété « $f(n\times x)=n\times f(x)$ ».

      **Initialisation.** On a $f(0\times x)=f(0)=0$ et $0\times f(x)=0$ : ~P(0)~ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que ~P(n)~ est vraie. On applique (E) aux réels $n\times x$ et ~x~, puis ~P(n)~ :

      $$\begin{align*} f((n+1)\times x) &= f(n\times x+x) \\ &= f(n\times x)+f(x) \\ &= n\times f(x)+f(x) \\ &= (n+1)\times f(x) \end{align*}$$

      ~P(n+1)~ est vraie.

      **Conclusion.** La propriété est vraie au rang ~0~ et héréditaire : **elle est vraie pour tout entier naturel ~n~**. Le réel ~x~ était quelconque, donc elle est vraie pour tout réel ~x~.

   b. On prend ~x=1~ dans la question 2) a). Pour tout entier naturel ~n~ :

      $$f(n)=n\times f(1)=an$$

      Soit ~p~ un entier relatif. Si $p\geqslant0$, c'est l'égalité précédente. Si ~p<0~, alors ~-p~ est un entier naturel, donc ~f(-p)=-ap~. D'après la question 1) c), ~f(p)=-f(-p)=ap~. Dans les deux cas, **~f(p)=ap~**.

   c. D'une part, $q\times\dfrac{p}{q}=p$, donc, d'après la question 2) b) :

      $$f\left(q\times\dfrac{p}{q}\right)=f(p)=ap$$

      D'autre part, ~q~ est un entier naturel. D'après la question 2) a), avec $x=\dfrac{p}{q}$ :

      $$f\left(q\times\dfrac{p}{q}\right)=q\times f\left(\dfrac{p}{q}\right)$$

      Donc $q\times f\left(\dfrac{p}{q}\right)=ap$. En divisant par ~q~, qui n'est pas nul :

      $$f\left(\dfrac{p}{q}\right)=a\times\dfrac{p}{q}$$

3.
   a. On calcule la partie entière de $10^n\times\sqrt{2}$, puis on divise par ~10^n~.

      - $⌊\sqrt{2}⌋=1$, donc **~d_0=1~**.
      - $10\sqrt{2}\approx14.1$, donc **~d_1=1.4~**.
      - $100\sqrt{2}\approx141.4$, donc **~d_2=1.41~**.
      - $1000\sqrt{2}\approx1414.2$, donc **~d_3=1.414~**.

   b. Le nombre ~d_n~ est le quotient de l'entier relatif $⌊10^n\times x⌋$ par l'entier ~10^n~, qui est supérieur ou égal à ~1~ : **~d_n~ est rationnel**.

      On applique l'encadrement de la partie entière à $y=10^n\times x$ :

      $$⌊10^n\times x⌋\leqslant 10^n\times x$$

      $$10^n\times x-1<⌊10^n\times x⌋$$

      On divise par ~10^n~, qui est strictement positif :

      $$x-\dfrac{1}{10^n}<d_n\leqslant x$$

      Or $\lim\limits_{n \to +\infty} \dfrac{1}{10^n}=0$, donc :

      $$\lim\limits_{n \to +\infty} \left(x-\dfrac{1}{10^n}\right)=x$$

      D'après le théorème des gendarmes, **la suite ~(d_n)~ converge vers ~x~**.

   c. Le nombre ~d_n~ est rationnel, donc, d'après la question 2) c), $f(d_n)=a\times d_n$ pour tout entier naturel ~n~. On calcule de deux façons la limite de la suite ~(f(d_n))~.

      D'une part, ~(d_n)~ converge vers ~x~, donc $a\times d_n$ tend vers ~ax~.

      D'autre part, ~f~ est continue en ~x~ et ~(d_n)~ converge vers ~x~, donc ~f(d_n)~ tend vers ~f(x)~.

      Par unicité de la limite, **~f(x)=ax~**, et cela pour tout réel ~x~.

      Une fonction continue qui vérifie (E) est donc linéaire. Réciproquement, toute fonction linéaire est continue sur $\mathbb{R}$ et vérifie (E), d'après la question 1) a). **Les fonctions continues sur $\mathbb{R}$ qui vérifient (E) sont exactement les fonctions linéaires, de la forme $x\mapsto ax$.**

4.
   a. D'après (E), ~f(x+h)=f(x)+f(h)~, donc **~f(x+h)-f(x)=f(h)~**.

   b. La fonction ~f~ est continue en ~0~ et ~f(0)=0~, donc $\lim\limits_{h \to 0} f(h)=0$. Soit ~x~ un réel. Pour tout réel ~h~, ~f(x+h)=f(x)+f(h)~, donc, par somme :

      $$\lim\limits_{h \to 0} f(x+h)=f(x)+0=f(x)$$

      La fonction ~f~ est continue en ~x~. Le réel ~x~ était quelconque, donc **~f~ est continue sur $\mathbb{R}$**. D'après la question 3), **~f~ est encore une fonction linéaire** : la continuité en un seul point suffit.

5.
   a. Pour tous réels ~x~ et ~y~ :

      $$\begin{align*} v\left(\dfrac{x+y}{2}\right) &= \dfrac{u(x)+u(y)}{2}-b \\ &= \dfrac{(u(x)-b)+(u(y)-b)}{2} \\ &= \dfrac{v(x)+v(y)}{2} \end{align*}$$

      **La fonction ~v~ vérifie (M).** De plus, ~v(0)=u(0)-b=0~.

   b. On prend ~y=0~ dans la relation (M) pour ~v~. Comme ~v(0)=0~ :

      $$v\left(\dfrac{x}{2}\right)=\dfrac{v(x)+v(0)}{2}=\dfrac{v(x)}{2}$$

      Soit ~x~ et ~y~ deux réels. On calcule de deux façons l'image par ~v~ de $\dfrac{x+y}{2}$. L'égalité précédente, appliquée au réel ~x+y~, donne $\dfrac{v(x+y)}{2}$. La relation (M) donne $\dfrac{v(x)+v(y)}{2}$. Donc :

      $$\dfrac{v(x+y)}{2}=\dfrac{v(x)+v(y)}{2}$$

      En multipliant par ~2~, ~v(x+y)=v(x)+v(y)~ : **la fonction ~v~ vérifie (E)**.

   c. La fonction ~v~ est continue sur $\mathbb{R}$, comme différence de fonctions continues, et elle vérifie (E). D'après la question 3), il existe un réel ~a~ tel que ~v(x)=ax~ pour tout réel ~x~. Donc ~u(x)=ax+b~ : ~u~ est une fonction affine.

      Réciproquement, soit ~a~ et ~b~ deux réels et ~u~ la fonction affine définie par ~u(x)=ax+b~. Elle est continue sur $\mathbb{R}$ et, pour tous réels ~x~ et ~y~ :

      $$\begin{align*} \dfrac{u(x)+u(y)}{2} &= \dfrac{ax+ay+2b}{2} \\ &= a\times\dfrac{x+y}{2}+b \\ &= u\left(\dfrac{x+y}{2}\right) \end{align*}$$

      **Les fonctions continues sur $\mathbb{R}$ qui conservent les milieux sont exactement les fonctions affines, de la forme $x\mapsto ax+b$.**

Sans aucune hypothèse de continuité, la relation (E) a d'autres solutions, très irrégulières (on l'admet) : c'est bien la continuité qui les élimine.
