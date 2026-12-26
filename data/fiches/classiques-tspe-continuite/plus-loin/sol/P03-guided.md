Aussi près qu'on veut de n'importe quel réel, on trouve des rationnels et des irrationnels. La fonction ~D~ y saute donc sans cesse de ~1~ à ~0~, et on le prouve avec des suites bien choisies.

1.
   a. Le nombre $\dfrac{1}{3}$ est rationnel, donc **$D\left(\dfrac{1}{3}\right)=1$**. On a $0.75=\dfrac{3}{4}$, donc **~D(0.75)=1~**. Le nombre $\sqrt{2}$ est irrationnel, donc **$D(\sqrt{2})=0$**.

   b. Supposons que $1+\sqrt{2}$ est rationnel. En lui soustrayant le rationnel ~1~, on obtient un rationnel. Or $(1+\sqrt{2})-1=\sqrt{2}$, qui est irrationnel : c'est une contradiction. Donc $1+\sqrt{2}$ est irrationnel, et **$D(1+\sqrt{2})=0$**.

2.
   a. On a $\lim\limits_{n \to +\infty} \dfrac{\sqrt{2}}{n}=0$. Par somme, **la suite ~(u_n)~ converge vers ~r~**.

   b. On a $u_n-r=\dfrac{\sqrt{2}}{n}$, donc, en multipliant par ~n~ :

      $$\sqrt{2}=n\times(u_n-r)$$

      Supposons que ~u_n~ est rationnel. Comme ~r~ est rationnel, la différence ~u_n-r~ est rationnelle. Son produit par l'entier ~n~ aussi. Donc $\sqrt{2}$ serait rationnel, ce qui est faux. Ainsi **~u_n~ est irrationnel**, pour tout entier ~n>=1~.

   c. Pour tout entier ~n>=1~, ~u_n~ est irrationnel, donc ~D(u_n)=0~ : la suite ~(D(u_n))~ converge vers ~0~. Or ~r~ est rationnel, donc ~D(r)=1~. La suite ~(u_n)~ converge vers ~r~, mais ~(D(u_n))~ ne converge pas vers ~D(r)~ : **~D~ n'est pas continue en ~r~**.

3.
   a. Le nombre ~d_n~ est le quotient de l'entier relatif $⌊10^n\times x⌋$ par l'entier ~10^n~, qui est supérieur ou égal à ~1~ : **~d_n~ est rationnel**.

      On applique l'encadrement de la partie entière à $y=10^n\times x$ :

      $$⌊10^n\times x⌋\leqslant 10^n\times x$$

      $$10^n\times x-1<⌊10^n\times x⌋$$

      On divise par ~10^n~, qui est strictement positif :

      $$x-\dfrac{1}{10^n}<d_n\leqslant x$$

      Or $\lim\limits_{n \to +\infty} \dfrac{1}{10^n}=0$, donc :

      $$\lim\limits_{n \to +\infty} \left(x-\dfrac{1}{10^n}\right)=x$$

      D'après le théorème des gendarmes, **la suite ~(d_n)~ converge vers ~x~**.

   b. Pour tout entier naturel ~n~, ~d_n~ est rationnel, donc ~D(d_n)=1~ : la suite ~(D(d_n))~ converge vers ~1~. Or ~x~ est irrationnel, donc ~D(x)=0~. La suite ~(d_n)~ converge vers ~x~, mais ~(D(d_n))~ ne converge pas vers ~D(x)~ : **~D~ n'est pas continue en ~x~**.

   c. Un réel est soit rationnel, soit irrationnel. D'après les questions 2) c) et 3) b), **la fonction ~D~ n'est continue en aucun réel**.

      Tous les points de sa courbe sont sur les droites d'équations ~y=0~ et ~y=1~. Aussi près qu'on veut de chaque réel, ~D~ prend les deux valeurs. À l'œil, on verrait donc deux droites pleines, alors que chacune a une infinité de trous, et qu'à chaque abscisse il n'y a qu'un seul point. **Aucun dessin ne peut montrer cette courbe.**

4.
   a. Si ~x~ est rationnel, alors ~x+T~ est rationnel, comme somme de deux rationnels. Réciproquement, si ~x+T~ est rationnel, alors ~x=(x+T)-T~ est rationnel, comme différence de deux rationnels. Donc **~x+T~ est rationnel si et seulement si ~x~ est rationnel**.

      Soit ~x~ un réel. S'il est rationnel, ~x+T~ l'est aussi, et ~D(x+T)=1=D(x)~. S'il est irrationnel, ~x+T~ l'est aussi, et ~D(x+T)=0=D(x)~. Dans tous les cas, ~D(x+T)=D(x)~ : **~T~ est une période de ~D~**.

   b. **Non.** Soit ~T~ une période strictement positive quelconque. Comme $\lim\limits_{n \to +\infty} \dfrac{1}{n}=0$, il existe un entier ~n>=1~ tel que $\dfrac{1}{n}<T$. Le nombre $\dfrac{1}{n}$ est un rationnel strictement positif : d'après la question 4) a), c'est une période de ~D~, plus petite que ~T~. Aucune période strictement positive n'est donc la plus petite.

5.
   a. Soit ~x~ un réel. Si ~x~ est rationnel, ~f(x)=x~, donc $|f(x)|=|x|$. Si ~x~ est irrationnel, ~f(x)=0~, donc $|f(x)|=0\leqslant|x|$. Dans les deux cas, **$|f(x)|\leqslant|x|$**, c'est-à-dire :

      $$-|x|\leqslant f(x)\leqslant|x|$$

      Or $\lim\limits_{x \to 0} |x|=0$ et $\lim\limits_{x \to 0} (-|x|)=0$. D'après le théorème des gendarmes, $\lim\limits_{x \to 0} f(x)=0$. Comme $f(0)=0\times D(0)=0$, **la fonction ~f~ est continue en ~0~**.

   b. **En un rationnel ~r~ non nul.** La suite ~(u_n)~ de la question 2) converge vers ~r~ et ses termes sont irrationnels. Donc ~f(u_n)=0~, et la suite ~(f(u_n))~ converge vers ~0~. Or ~f(r)=r~, qui n'est pas nul : ~f~ n'est pas continue en ~r~.

      **En un irrationnel ~x~.** Le réel ~x~ n'est pas nul, car ~0~ est rationnel. La suite ~(d_n)~ de la question 3) converge vers ~x~ et ses termes sont rationnels. Donc ~f(d_n)=d_n~, et la suite ~(f(d_n))~ converge vers ~x~. Or ~f(x)=0~, et ~x~ n'est pas nul : ~f~ n'est pas continue en ~x~.

      **La fonction ~f~ est donc continue en ~0~, et seulement en ~0~.**

6.
   a. On a $g(0)=0^2\times D(0)=0$. Pour tout réel ~h~ non nul :

      $$\begin{align*} \dfrac{g(h)-g(0)}{h} &= \dfrac{h^2\times D(h)}{h} \\ &= h\times D(h) \\ &= f(h) \end{align*}$$

      D'après la question 5) a), $\lim\limits_{h \to 0} f(h)=0$. Le taux de variation de ~g~ en ~0~ a donc une limite finie, égale à ~0~ : **~g~ est dérivable en ~0~, et ~g'(0)=0~**.

   b. Une fonction dérivable en un réel est continue en ce réel. Il suffit donc de démontrer que ~g~ n'est continue en aucun réel non nul.

      **En un rationnel ~r~ non nul.** Les termes de la suite ~(u_n)~ sont irrationnels, donc ~g(u_n)=0~, et la suite ~(g(u_n))~ converge vers ~0~. Or ~g(r)=r^2~, qui n'est pas nul : ~g~ n'est pas continue en ~r~.

      **En un irrationnel ~x~.** Les termes de la suite ~(d_n)~ sont rationnels, donc ~g(d_n)=d_n^2~. Par produit de limites, la suite ~(g(d_n))~ converge vers ~x^2~, qui n'est pas nul. Or ~g(x)=0~ : ~g~ n'est pas continue en ~x~.

      **La fonction ~g~ est donc dérivable en ~0~, et seulement en ~0~.**

Avec de telles fonctions, l'image du « tracé sans lever le crayon » ne sert plus à rien : il faut définir la continuité par les limites. C'est ce qui permet de dire qu'une fonction est continue en un point, et en ce point seulement.
