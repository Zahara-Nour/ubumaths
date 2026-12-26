On enferme la solution dans des intervalles deux fois plus courts à chaque étape. Leurs bornes convergent vers un même réel, et la continuité oblige la fonction à s'annuler en ce réel.

1.
   a. On a ~g(1)=1-2=-1~ et ~g(2)=8-2=6~. Au milieu :

      $$g\left(\dfrac{3}{2}\right)=\dfrac{27}{8}-2=\dfrac{11}{8}$$

      Cette image est strictement positive, donc on garde la moitié gauche : $\left[1\,;\dfrac{3}{2}\right]$.

   b. **Deuxième étape.** Le milieu est $\dfrac{5}{4}$ :

      $$g\left(\dfrac{5}{4}\right)=\dfrac{125}{64}-2=-\dfrac{3}{64}$$

      L'image est négative, donc on garde la moitié droite : $\left[\dfrac{5}{4}\,;\dfrac{3}{2}\right]$.

      **Troisième étape.** Le milieu est $\dfrac{11}{8}$, et $g\left(\dfrac{11}{8}\right)\approx0.600$. L'image est strictement positive, donc on garde la moitié gauche : $\left[\dfrac{5}{4}\,;\dfrac{11}{8}\right]$.

      **Quatrième étape.** Le milieu est $\dfrac{21}{16}$, et $g\left(\dfrac{21}{16}\right)\approx0.261$. L'image est strictement positive, donc on garde la moitié gauche : $\left[\dfrac{5}{4}\,;\dfrac{21}{16}\right]$.

   c. La longueur de cet intervalle est :

      $$\dfrac{21}{16}-\dfrac{20}{16}=\dfrac{1}{16}$$

      L'intervalle de départ avait pour longueur ~1~, et on l'a divisée quatre fois par ~2~.

2.
   a. Pour tout entier naturel ~n~, on note ~P(n)~ la propriété « $a\leqslant a_n\leqslant b_n\leqslant b$ et $f(a_n)\leqslant0\leqslant f(b_n)$ ».

      **Initialisation.** On a ~a_0=a~ et ~b_0=b~, avec ~a<b~ et, par hypothèse, $f(a)\leqslant0\leqslant f(b)$ : ~P(0)~ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que ~P(n)~ est vraie. Le nombre ~m_n~ est le milieu de $[a_n\,;b_n]$, donc $a_n\leqslant m_n\leqslant b_n$.

      - Si $f(m_n)\leqslant0$, alors ~a_{n+1}=m_n~ et ~b_{n+1}=b_n~. On a $a\leqslant a_n\leqslant m_n\leqslant b_n\leqslant b$, donc $a\leqslant a_{n+1}\leqslant b_{n+1}\leqslant b$. De plus, $f(a_{n+1})=f(m_n)\leqslant0$ et $f(b_{n+1})=f(b_n)\geqslant0$.
      - Sinon, ~f(m_n)>0~, et ~a_{n+1}=a_n~, ~b_{n+1}=m_n~. On a encore $a\leqslant a_{n+1}\leqslant b_{n+1}\leqslant b$. De plus, $f(a_{n+1})=f(a_n)\leqslant0$ et $f(b_{n+1})=f(m_n)>0$.

      Dans les deux cas, ~P(n+1)~ est vraie.

      **Conclusion.** La propriété est vraie au rang ~0~ et héréditaire : **elle est vraie pour tout entier naturel ~n~**.

   b. À chaque étape, on garde une moitié de l'intervalle. Dans le premier cas :

      $$\begin{align*} b_{n+1}-a_{n+1} &= b_n-\dfrac{a_n+b_n}{2} \\ &= \dfrac{b_n-a_n}{2} \end{align*}$$

      Dans le second cas :

      $$\begin{align*} b_{n+1}-a_{n+1} &= \dfrac{a_n+b_n}{2}-a_n \\ &= \dfrac{b_n-a_n}{2} \end{align*}$$

      La suite de terme général ~b_n-a_n~ est donc géométrique, de raison $\dfrac{1}{2}$ et de premier terme ~b_0-a_0=b-a~. Pour tout entier naturel ~n~ :

      $$b_n-a_n=\dfrac{b-a}{2^n}$$

3.
   a. Soit ~n~ un entier naturel. Le nombre ~a_{n+1}~ est égal à ~a_n~ ou à ~m_n~, et $m_n\geqslant a_n$. Dans les deux cas, $a_{n+1}\geqslant a_n$ : la suite ~(a_n)~ est **croissante**.

      D'après la question 2) a), elle est majorée par ~b~. Toute suite croissante et majorée converge : **~(a_n)~ converge vers un réel ~c~**.

      Pour tout entier naturel ~n~, $a\leqslant a_n\leqslant b$. En passant à la limite dans ces inégalités larges, $a\leqslant c\leqslant b$ : le réel ~c~ appartient à $[a\,;b]$.

   b. D'après la question 2) b), pour tout entier naturel ~n~ :

      $$b_n=a_n+\dfrac{b-a}{2^n}$$

      Or $\lim\limits_{n \to +\infty} \dfrac{b-a}{2^n}=0$, car $\lim\limits_{n \to +\infty} 2^n=+\infty$. Par somme, $\lim\limits_{n \to +\infty} b_n=c+0=c$ : **la suite ~(b_n)~ converge aussi vers ~c~**.

4.
   a. Les suites ~(a_n)~ et ~(b_n)~ sont à valeurs dans $[a\,;b]$ et convergent vers ~c~, qui appartient à $[a\,;b]$. La fonction ~f~ est continue sur $[a\,;b]$, donc en ~c~. L'image d'une suite convergente par une fonction continue donne :

      $$\lim\limits_{n \to +\infty} f(a_n)=f(c)$$

      $$\lim\limits_{n \to +\infty} f(b_n)=f(c)$$

   b. Pour tout entier naturel ~n~, $f(a_n)\leqslant0$. En passant à la limite, $f(c)\leqslant0$. De même, $f(b_n)\geqslant0$ pour tout ~n~, donc $f(c)\geqslant0$.

      Le seul nombre à la fois négatif ou nul et positif ou nul est ~0~. Donc **~f(c)=0~**, avec ~c~ dans $[a\,;b]$ : l'existence est démontrée.

5.
   a. La fonction ~h~ est continue sur $[a\,;b]$, comme différence de fonctions continues. De plus, $h(a)=f(a)-k\leqslant0$ et $h(b)=f(b)-k\geqslant0$. D'après la question 4) b), appliquée à ~h~, il existe un réel ~c~ de $[a\,;b]$ tel que ~h(c)=0~, c'est-à-dire **~f(c)=k~**.

   b. On choisit la fonction ~h~ définie par **~h(x)=k-f(x)~**. Elle est continue sur $[a\,;b]$, avec $h(a)=k-f(a)\leqslant0$ et $h(b)=k-f(b)\geqslant0$. Il existe donc un réel ~c~ de $[a\,;b]$ tel que ~h(c)=0~, c'est-à-dire **~f(c)=k~**.

      Le théorème des valeurs intermédiaires est entièrement démontré : une fonction continue sur $[a\,;b]$ prend toutes les valeurs comprises entre ~f(a)~ et ~f(b)~.

6.
   a. On a ~u(0)=-1~ et ~u(1)=1~, donc $u(0)\leqslant0\leqslant u(1)$ : la construction est possible. Les questions 2) et 3) n'utilisent pas la continuité, donc leurs résultats restent vrais pour ~u~.

      Pour tout entier naturel ~n~, $u(a_n)\leqslant0$. Or ~u~ ne prend que les valeurs ~-1~ et ~1~, donc ~u(a_n)=-1~, ce qui signifie que $a_n<\dfrac{1}{3}$. De même, $u(b_n)\geqslant0$, donc ~u(b_n)=1~ et $b_n\geqslant\dfrac{1}{3}$.

      Les deux suites convergent vers un même réel ~c~. En passant à la limite dans ces inégalités, $c\leqslant\dfrac{1}{3}$ et $c\geqslant\dfrac{1}{3}$. Donc **$c=\dfrac{1}{3}$**.

      Pour tout ~n~, ~u(a_n)=-1~, donc la suite ~(u(a_n))~ converge vers ~-1~. Pourtant, $u\left(\dfrac{1}{3}\right)=1$. **C'est la question 4) a) qui n'est plus vraie** : la limite de ~(u(a_n))~ n'est pas ~u(c)~, car ~u~ n'est pas continue en $\dfrac{1}{3}$. La conclusion est fausse aussi : la fonction ~u~ ne s'annule jamais.

   b. Pour tout entier naturel ~n~, on note ~Q(n)~ la propriété « ~a_n~ et ~b_n~ sont rationnels ».

      **Initialisation.** ~a_0=1~ et ~b_0=2~ sont rationnels : ~Q(0)~ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que ~Q(n)~ est vraie. La somme de deux rationnels est un rationnel, et sa moitié aussi : ~m_n~ est rationnel. Or ~a_{n+1}~ et ~b_{n+1}~ sont choisis parmi ~a_n~, ~b_n~ et ~m_n~, donc ils sont rationnels : ~Q(n+1)~ est vraie.

      **Conclusion.** La propriété est vraie au rang ~0~ et héréditaire : **tous les nombres ~a_n~ et ~b_n~ sont rationnels**.

      La fonction ~v~ est continue sur $[1\,;2]$, car c'est un polynôme, et ~v(1)=-1~, ~v(2)=2~. D'après les questions 3) et 4), les deux suites convergent vers un réel ~c~ de $[1\,;2]$ tel que ~v(c)=0~, c'est-à-dire ~c^2=2~. Comme ~c>0~, **leur limite est $\sqrt{2}$**, qui n'est pas rationnel.

   c. Les seuls réels dont le carré est ~2~ sont $\sqrt{2}$ et $-\sqrt{2}$. Entre ~1~ et ~2~, l'équation ~v(x)=0~ n'a donc que la solution $\sqrt{2}$, qui n'est pas rationnelle. Pour quelqu'un qui ne connaît que les rationnels, **elle n'a aucune solution**, alors que ~v~ change de signe.

      Dans son monde, la suite ~(a_n)~ est croissante et majorée par ~2~, mais elle n'a pas de limite, puisque $\sqrt{2}$ n'existe pas pour lui. Le théorème qui devient faux est donc : **« toute suite croissante et majorée converge »**. C'est là que la preuve a besoin de tous les nombres réels.
