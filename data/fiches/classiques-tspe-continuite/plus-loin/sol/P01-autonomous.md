On enferme la solution dans des intervalles deux fois plus courts à chaque étape. Leurs bornes convergent vers un même réel, et la continuité oblige la fonction à s'annuler en ce réel.

1. On calcule l'image du milieu à chaque étape.

   - $m_0=\dfrac{3}{2}$ et $f\left(\dfrac{3}{2}\right)=\dfrac{11}{8}>0$, donc $[a_1\,;b_1]=\left[1\,;\dfrac{3}{2}\right]$.
   - $m_1=\dfrac{5}{4}$ et $f\left(\dfrac{5}{4}\right)=-\dfrac{3}{64}<0$, donc $[a_2\,;b_2]=\left[\dfrac{5}{4}\,;\dfrac{3}{2}\right]$.
   - $m_2=\dfrac{11}{8}$ et $f\left(\dfrac{11}{8}\right)\approx0.600$, positif, donc $[a_3\,;b_3]=\left[\dfrac{5}{4}\,;\dfrac{11}{8}\right]$.
   - $m_3=\dfrac{21}{16}$ et $f\left(\dfrac{21}{16}\right)\approx0.261$, positif, donc $[a_4\,;b_4]=\left[\dfrac{5}{4}\,;\dfrac{21}{16}\right]$.

2. **Première étape : les bornes restent bien placées.** Pour tout entier naturel ~n~, on note ~P(n)~ la propriété « $a\leqslant a_n\leqslant b_n\leqslant b$ et $f(a_n)\leqslant0\leqslant f(b_n)$ ».

   **Initialisation.** On a ~a_0=a~ et ~b_0=b~, avec ~a<b~ et, par hypothèse, $f(a)\leqslant0\leqslant f(b)$ : ~P(0)~ est vraie.

   **Hérédité.** Soit ~n~ un entier naturel tel que ~P(n)~ est vraie. Le nombre ~m_n~ est le milieu de $[a_n\,;b_n]$, donc $a\leqslant a_n\leqslant m_n\leqslant b_n\leqslant b$.

   - Si $f(m_n)\leqslant0$, alors ~a_{n+1}=m_n~ et ~b_{n+1}=b_n~. Donc $a\leqslant a_{n+1}\leqslant b_{n+1}\leqslant b$, $f(a_{n+1})\leqslant0$ et $f(b_{n+1})\geqslant0$.
   - Sinon, ~f(m_n)>0~, et ~a_{n+1}=a_n~, ~b_{n+1}=m_n~. Donc $a\leqslant a_{n+1}\leqslant b_{n+1}\leqslant b$, $f(a_{n+1})\leqslant0$ et $f(b_{n+1})>0$.

   Dans les deux cas, ~P(n+1)~ est vraie.

   **Conclusion.** La propriété est vraie au rang ~0~ et héréditaire : elle est vraie pour tout entier naturel ~n~.

   **Deuxième étape : l'écart tend vers ~0~.** Selon le cas, ~b_{n+1}-a_{n+1}~ est égal à ~b_n-m_n~ ou à ~m_n-a_n~. Comme ~m_n~ est le milieu, ces deux nombres sont égaux à $\dfrac{b_n-a_n}{2}$. La suite de terme général ~b_n-a_n~ est donc géométrique, de raison $\dfrac{1}{2}$ et de premier terme ~b-a~. Pour tout entier naturel ~n~ :

   $$b_n-a_n=\dfrac{b-a}{2^n}$$

   **Troisième étape : une limite commune.** Le nombre ~a_{n+1}~ est égal à ~a_n~ ou à ~m_n~, et $m_n\geqslant a_n$ : la suite ~(a_n)~ est croissante. Elle est majorée par ~b~, donc elle converge vers un réel ~c~. En passant à la limite dans $a\leqslant a_n\leqslant b$, on obtient $a\leqslant c\leqslant b$. De plus :

   $$b_n=a_n+\dfrac{b-a}{2^n}$$

   Or $\lim\limits_{n \to +\infty} \dfrac{b-a}{2^n}=0$, donc, par somme, la suite ~(b_n)~ converge aussi vers ~c~.

   **Quatrième étape : la continuité.** La fonction ~f~ est continue en ~c~, et les suites ~(a_n)~ et ~(b_n)~ convergent vers ~c~. L'image d'une suite convergente par une fonction continue donne :

   $$\lim\limits_{n \to +\infty} f(a_n)=f(c)$$

   $$\lim\limits_{n \to +\infty} f(b_n)=f(c)$$

   Pour tout ~n~, $f(a_n)\leqslant0$, donc, en passant à la limite, $f(c)\leqslant0$. De même, $f(b_n)\geqslant0$, donc $f(c)\geqslant0$. Ainsi **~f(c)=0~**, avec ~c~ dans $[a\,;b]$.

3. On se ramène à la valeur ~0~ avec une fonction ~h~.

   **Si $f(a)\leqslant k\leqslant f(b)$**, on pose ~h(x)=f(x)-k~. La fonction ~h~ est continue sur $[a\,;b]$, comme différence de fonctions continues, avec $h(a)\leqslant0$ et $h(b)\geqslant0$.

   **Si $f(b)\leqslant k\leqslant f(a)$**, on pose ~h(x)=k-f(x)~. La fonction ~h~ est encore continue sur $[a\,;b]$, avec $h(a)=k-f(a)\leqslant0$ et $h(b)=k-f(b)\geqslant0$.

   Dans les deux cas, la question 2), appliquée à ~h~, donne un réel ~c~ de $[a\,;b]$ tel que ~h(c)=0~, c'est-à-dire **~f(c)=k~**. Le théorème des valeurs intermédiaires est démontré.

4.
   a. On a ~u(0)=-1~ et ~u(1)=1~ : la construction est possible. Les trois premières étapes de la preuve n'utilisent pas la continuité, donc ~(a_n)~ et ~(b_n)~ convergent vers un même réel ~c~.

      Pour tout entier naturel ~n~, $u(a_n)\leqslant0$. Or ~u~ ne prend que les valeurs ~-1~ et ~1~, donc ~u(a_n)=-1~ et $a_n<\dfrac{1}{3}$. De même, ~u(b_n)=1~ et $b_n\geqslant\dfrac{1}{3}$. En passant à la limite, $c\leqslant\dfrac{1}{3}$ et $c\geqslant\dfrac{1}{3}$. Donc **$c=\dfrac{1}{3}$**.

      La suite ~(u(a_n))~, constante, converge vers ~-1~, alors que $u\left(\dfrac{1}{3}\right)=1$. **C'est la quatrième étape qui n'est plus vraie** : la limite de ~(u(a_n))~ n'est pas ~u(c)~, car ~u~ n'est pas continue en $\dfrac{1}{3}$. La conclusion est fausse aussi : la fonction ~u~ ne s'annule jamais.

   b. La fonction ~v~ est continue sur $[1\,;2]$, car c'est un polynôme, avec ~v(1)=-1~ et ~v(2)=2~. D'après la question 2), les deux suites convergent vers un réel ~c~ de $[1\,;2]$ tel que ~c^2=2~. Comme ~c>0~, **leur limite est $\sqrt{2}$**.

      Pourtant, tous les nombres ~a_n~ et ~b_n~ sont rationnels. En effet, ~a_0=1~ et ~b_0=2~ le sont. Et si ~a_n~ et ~b_n~ sont rationnels, alors leur milieu ~m_n~ l'est aussi, donc ~a_{n+1}~ et ~b_{n+1}~, choisis parmi ces trois nombres, le sont également : la propriété est vraie pour tout ~n~, par récurrence.

      Quelqu'un qui ne connaît que les rationnels peut donc calculer tous les termes. Mais, dans son monde, la suite ~(a_n)~, croissante et majorée par ~2~, n'a pas de limite, puisque $\sqrt{2}$ n'est pas rationnel. **C'est la troisième étape qui n'est plus vraie** : elle s'appuie sur le théorème « toute suite croissante et majorée converge », qui demande tous les nombres réels. Pour lui, l'équation ~v(x)=0~ n'a d'ailleurs aucune solution entre ~1~ et ~2~, alors que ~v~ change de signe.
