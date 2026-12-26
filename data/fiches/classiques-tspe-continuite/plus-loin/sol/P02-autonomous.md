La relation (E) impose de proche en proche les images des entiers, puis celles des fractions. La continuité impose ensuite celles de tous les autres réels.

1. **Les fonctions linéaires conviennent.** Soit ~a~ un réel et ~f~ la fonction définie par ~f(x)=ax~. Elle est continue sur $\mathbb{R}$ et, pour tous réels ~x~ et ~y~, ~f(x+y)=a(x+y)=ax+ay~, c'est-à-dire ~f(x)+f(y)~.

   Réciproquement, soit ~f~ une fonction continue sur $\mathbb{R}$ qui vérifie (E). On pose ~a=f(1)~.

   **Zéro et les opposés.** Avec ~x=y=0~ dans (E), ~f(0)=2f(0)~, donc ~f(0)=0~. Avec ~y=-x~, on obtient ~f(0)=f(x)+f(-x)~, donc ~f(-x)=-f(x)~ pour tout réel ~x~.

   **Les multiples entiers.** Soit ~x~ un réel. Pour tout entier naturel ~n~, on note ~P(n)~ la propriété « $f(n\times x)=n\times f(x)$ ».

   **Initialisation.** On a $f(0\times x)=f(0)=0$ et $0\times f(x)=0$ : ~P(0)~ est vraie.

   **Hérédité.** Soit ~n~ un entier naturel tel que ~P(n)~ est vraie. On applique (E) aux réels $n\times x$ et ~x~, puis ~P(n)~ :

   $$\begin{align*} f((n+1)\times x) &= f(n\times x)+f(x) \\ &= n\times f(x)+f(x) \\ &= (n+1)\times f(x) \end{align*}$$

   ~P(n+1)~ est vraie.

   **Conclusion.** La propriété est vraie au rang ~0~ et héréditaire : elle est vraie pour tout entier naturel ~n~, et cela pour tout réel ~x~.

   **Les entiers.** Avec ~x=1~, on obtient ~f(n)=an~ pour tout entier naturel ~n~. Si ~p~ est un entier strictement négatif, ~-p~ est un entier naturel, donc ~f(-p)=-ap~, puis ~f(p)=-f(-p)=ap~. Ainsi ~f(p)=ap~ pour tout entier relatif ~p~.

   **Les rationnels.** Soit ~p~ un entier relatif et ~q~ un entier supérieur ou égal à ~1~. On applique la propriété des multiples entiers à l'entier ~q~ et au réel $\dfrac{p}{q}$ :

   $$\begin{align*} q\times f\left(\dfrac{p}{q}\right) &= f\left(q\times\dfrac{p}{q}\right) \\ &= f(p) \\ &= ap \end{align*}$$

   En divisant par ~q~, qui n'est pas nul :

   $$f\left(\dfrac{p}{q}\right)=a\times\dfrac{p}{q}$$

   **Les réels.** Soit ~x~ un réel. Le nombre ~d_n~ est le quotient d'un entier relatif par l'entier ~10^n~, qui est supérieur ou égal à ~1~ : il est rationnel. L'encadrement de la partie entière, appliqué à $y=10^n\times x$, donne :

   $$⌊10^n\times x⌋\leqslant 10^n\times x$$

   $$10^n\times x-1<⌊10^n\times x⌋$$

   On divise par ~10^n~, qui est strictement positif :

   $$x-\dfrac{1}{10^n}<d_n\leqslant x$$

   Or $\lim\limits_{n \to +\infty} \left(x-\dfrac{1}{10^n}\right)=x$. D'après le théorème des gendarmes, la suite ~(d_n)~ converge vers ~x~.

   Pour tout entier naturel ~n~, ~d_n~ est rationnel, donc $f(d_n)=a\times d_n$. D'une part, cette suite converge vers ~ax~. D'autre part, ~f~ est continue en ~x~, donc ~(f(d_n))~ converge vers ~f(x)~. Par unicité de la limite, ~f(x)=ax~, et cela pour tout réel ~x~.

   **Les fonctions continues sur $\mathbb{R}$ qui vérifient (E) sont exactement les fonctions linéaires, de la forme $x\mapsto ax$.**

2. On démontre que ~f~ est continue sur $\mathbb{R}$ tout entier. L'égalité ~f(0)=0~ vient de (E) seule, sans continuité. Comme ~f~ est continue en ~0~, $\lim\limits_{h \to 0} f(h)=f(0)=0$.

   Soit ~x~ un réel. Pour tout réel ~h~, ~f(x+h)=f(x)+f(h)~. Par somme :

   $$\lim\limits_{h \to 0} f(x+h)=f(x)+0=f(x)$$

   La fonction ~f~ est donc continue en ~x~, et cela pour tout réel ~x~. D'après la question 1), **~f~ est une fonction linéaire**.

3. Soit ~u~ une fonction continue sur $\mathbb{R}$ qui vérifie la relation. On pose ~b=u(0)~ et ~v(x)=u(x)-b~.

   **La fonction ~v~ vérifie la même relation**, avec ~v(0)=0~ :

   $$\begin{align*} v\left(\dfrac{x+y}{2}\right) &= \dfrac{u(x)+u(y)}{2}-b \\ &= \dfrac{(u(x)-b)+(u(y)-b)}{2} \\ &= \dfrac{v(x)+v(y)}{2} \end{align*}$$

   **Elle vérifie aussi (E).** Avec ~y=0~, on obtient $v\left(\dfrac{x}{2}\right)=\dfrac{v(x)}{2}$ pour tout réel ~x~. On applique cette égalité au réel ~x+y~ :

   $$\dfrac{v(x+y)}{2}=v\left(\dfrac{x+y}{2}\right)=\dfrac{v(x)+v(y)}{2}$$

   En multipliant par ~2~, ~v(x+y)=v(x)+v(y)~.

   La fonction ~v~ est continue sur $\mathbb{R}$, comme différence de fonctions continues. D'après la question 1), il existe un réel ~a~ tel que ~v(x)=ax~ pour tout réel ~x~. Donc ~u(x)=ax+b~.

   **Réciproquement**, si ~u(x)=ax+b~, alors ~u~ est continue sur $\mathbb{R}$ et, pour tous réels ~x~ et ~y~ :

   $$\begin{align*} \dfrac{u(x)+u(y)}{2} &= \dfrac{ax+ay+2b}{2} \\ &= a\times\dfrac{x+y}{2}+b \\ &= u\left(\dfrac{x+y}{2}\right) \end{align*}$$

   **Les fonctions cherchées sont exactement les fonctions affines, de la forme $x\mapsto ax+b$.**

4. L'égalité ~(x+y)^2=x^2+y^2+2xy~ montre que la fonction carré vérifie la relation. On retire donc un carré à ~w~ : soit ~w~ une fonction continue sur $\mathbb{R}$ qui vérifie la relation, et ~g~ la fonction définie par ~g(x)=w(x)-x^2~. Pour tous réels ~x~ et ~y~ :

   $$\begin{align*} g(x+y) &= w(x+y)-(x+y)^2 \\ &= w(x)+w(y)-x^2-y^2 \\ &= g(x)+g(y) \end{align*}$$

   Les termes ~2xy~ se sont simplifiés. La fonction ~g~ est continue sur $\mathbb{R}$, comme différence de fonctions continues, et elle vérifie (E). D'après la question 1), il existe un réel ~a~ tel que ~g(x)=ax~ pour tout réel ~x~. Donc ~w(x)=x^2+ax~.

   **Réciproquement**, si ~w(x)=x^2+ax~, alors ~w~ est continue sur $\mathbb{R}$ et, pour tous réels ~x~ et ~y~ :

   $$\begin{align*} w(x+y) &= (x+y)^2+a(x+y) \\ &= x^2+ax+y^2+ay+2xy \\ &= w(x)+w(y)+2xy \end{align*}$$

   **Les fonctions cherchées sont exactement les fonctions ~w~ de la forme ~w(x)=x^2+ax~, où ~a~ est un réel.**

Sans aucune hypothèse de continuité, la relation (E) a d'autres solutions, très irrégulières (on l'admet) : c'est bien la continuité qui les élimine.
