On remplace la courbe par une droite, dont on sait calculer l'intersection avec l'axe des abscisses. En recommençant avec les deux derniers nombres obtenus, on s'approche très vite de la solution.

1.
   a. Pour tout réel ~x~, ~f'(x)=3x^2+4x+10~. Le discriminant de ce trinôme est $\Delta=4^2-4\times3\times10=-104$. Il est strictement négatif, donc ~f'(x)~ a toujours le signe de ~3~ : ~f'(x)>0~, et ~f~ est strictement croissante sur $\mathbb{R}$.

      La fonction ~f~ est dérivable sur $[1\,;2]$, donc elle y est continue. Elle y est strictement croissante, et ~0~ est compris entre ~f(1)=-7~ et ~f(2)=16~. D'après le théorème des valeurs intermédiaires, l'équation ~f(x)=0~ a une unique solution $\alpha$ dans $[1\,;2]$. Comme ~f(1)~ et ~f(2)~ ne sont pas nuls, $1<\alpha<2$.

      Si ~x<1~, alors ~f(x)< -7~, et si ~x>2~, alors ~f(x)>16~ : il n'y a pas d'autre solution. **L'équation a une unique solution $\alpha$ dans $\mathbb{R}$, et $1<\alpha<2$.**

      Après ~n~ étapes de dichotomie, la longueur de l'intervalle est $\dfrac{1}{2^n}$. On cherche le premier entier ~n~ tel que ~2^n>10^9~. À la calculatrice :

      $$2^{29}=536\,870\,912$$

      $$2^{30}=1\,073\,741\,824$$

      **Il faut 30 étapes.**

   b. Le coefficient directeur de la droite $(AB)$ est $\dfrac{f(b)-f(a)}{b-a}$. Il n'est pas nul, car $f(a)\neq f(b)$. Le point $C(c\,;0)$ est sur cette droite, qui passe par $B(b\,;f(b))$. Donc :

      $$0-f(b)=\dfrac{f(b)-f(a)}{b-a}\times(c-b)$$

      On multiplie par ~b-a~, on divise par ~f(b)-f(a)~, puis on ajoute ~b~ :

      $$c=b-\dfrac{f(b)\times(b-a)}{f(b)-f(a)}$$

   c. Le programme garde dans `a` et `b` les deux derniers termes. L'appel `secante(n)` affiche les ~n~ termes ~x_2~, ~x_3~, …, $x_{n+1}$.

      ```python
      def f(x):
          return x**3+2*x**2+10*x-20

      def secante(n):
          a = 1
          b = 2
          for k in range(n):
              d = f(b) - f(a)
              c = b - f(b)*(b-a)/d
              a = b
              b = c
              print(c)
      ```

      L'appel `secante(5)` donne, en arrondissant à $10^{-10}$ :

      $$\begin{align*} x_2 &\approx 1.3043478261 \\ x_3 &\approx 1.3579123047 \\ x_4 &\approx 1.3690133260 \\ x_5 &\approx 1.3688074597 \\ x_6 &\approx 1.3688081078 \end{align*}$$

   d. On calcule avec Python les images de deux nombres situés à $10^{-9}$ de part et d'autre de ~1.3688081078~ :

      $$f(1.3688081068)\approx-2.2\times10^{-8}$$

      $$f(1.3688081088)\approx2.1\times10^{-8}$$

      La première image est strictement négative, la seconde strictement positive, et $f(\alpha)=0$. Comme ~f~ est strictement croissante :

      $$1.3688081068<\alpha<1.3688081088$$

      Donc **~1.3688081078~ est une valeur approchée de $\alpha$ à $10^{-9}$ près**. Il a fallu **5 calculs** de ~c~, au lieu de **30 étapes** de dichotomie.

2.
   a. On a ~g(b)-g(a)=b^2-a^2=(b-a)(b+a)~. Ce nombre n'est pas nul, car $a\neq b$ et ~a+b>0~. La formule de la question 1) b), appliquée à ~g~, donne :

      $$\begin{align*} c &= b-\dfrac{(b^2-5)(b-a)}{(b-a)(b+a)} \\ &= b-\dfrac{b^2-5}{a+b} \\ &= \dfrac{ab+b^2-b^2+5}{a+b} \\ &= \dfrac{ab+5}{a+b} \end{align*}$$

      Comme ~r^2=5~ :

      $$\begin{align*} c-r &= \dfrac{ab+r^2-r(a+b)}{a+b} \\ &= \dfrac{ab-ar-br+r^2}{a+b} \\ &= \dfrac{(a-r)(b-r)}{a+b} \end{align*}$$

   b. On réduit au même dénominateur :

      $$\begin{align*} c-2 &= \dfrac{ab+5-2a-2b}{a+b} \\ &= \dfrac{(ab-2a-2b+4)+1}{a+b} \\ &= \dfrac{(a-2)(b-2)+1}{a+b} \end{align*}$$

      Comme ~a>=2~ et ~b>=2~, le produit ~(a-2)(b-2)~ est positif ou nul. Le numérateur est donc supérieur ou égal à ~1~, et ~a+b>0~. Donc ~c-2>0~, c'est-à-dire **~c>2~**.

   c. Les deux premiers termes, ~2~ et ~3~, sont supérieurs ou égaux à ~2~. D'après la question 2) b), le terme suivant est alors supérieur à ~2~. On recommence avec les deux derniers termes : de proche en proche, tous les termes sont supérieurs ou égaux à ~2~.

      On note ~a~ et ~b~ deux termes consécutifs, et ~c~ le suivant. On a ~a+b>=4~ donc, d'après la question 2) a) :

      $$|c-r|=\dfrac{|a-r|\times|b-r|}{a+b}\leqslant\dfrac{|a-r|\times|b-r|}{4}$$

      Si $|a-r|<10^{-p}$ et $|b-r|<10^{-m}$, alors :

      $$|c-r|<\dfrac{10^{-p}\times10^{-m}}{4}<10^{-(p+m)}$$

      Si deux termes consécutifs donnent $\sqrt{5}$ avec une précision de ~p~ et de ~m~ décimales, le suivant le donne avec une précision de ~p+m~ décimales : **les nombres de décimales s'ajoutent**. Ajouter les deux nombres précédents pour obtenir le suivant, c'est la règle de la suite ~1~, ~1~, ~2~, ~3~, ~5~, ~8~, … qui porte le nom de Fibonacci !

      On a admis que deux termes consécutifs ne sont jamais égaux. Voici pourquoi : ~c=b~ donne ~ab+5=ab+b^2~, soit ~b^2=5~. Or tous les termes sont des quotients d'entiers, et on sait que $\sqrt{5}$ n'en est pas un.

   d. La formule $c=\dfrac{ab+5}{a+b}$ donne $u_2=\dfrac{11}{5}$, $u_3=\dfrac{29}{13}$, $u_4=\dfrac{161}{72}$ et $u_5=\dfrac{9349}{4181}$. Les écarts à $\sqrt{5}$ sont :

      $$\begin{align*} |u_2-r| &\approx 3.6\times10^{-2} \\ |u_3-r| &\approx 5.3\times10^{-3} \\ |u_4-r| &\approx 4.3\times10^{-5} \\ |u_5-r| &\approx 5.1\times10^{-8} \end{align*}$$

      Les écarts de ~u_2~ et ~u_3~ sont inférieurs à $10^{-1}$ et $10^{-2}$, et celui de ~u_4~ est bien inférieur à $10^{-3}$. Les écarts de ~u_3~ et ~u_4~ sont inférieurs à $10^{-2}$ et $10^{-4}$, et celui de ~u_5~ est bien inférieur à $10^{-6}$.

      Pour l'équation de Fibonacci, on prend ~x_6~ comme valeur de $\alpha$ :

      $$\begin{align*} |x_3-\alpha| &\approx 1.1\times10^{-2} \\ |x_4-\alpha| &\approx 2.1\times10^{-4} \\ |x_5-\alpha| &\approx 6.5\times10^{-7} \end{align*}$$

      Les écarts de ~x_3~ et ~x_4~ sont inférieurs à $10^{-1}$ et $10^{-3}$, et celui de ~x_5~ est bien inférieur à $10^{-4}$. Les écarts de ~x_4~ et ~x_5~ sont inférieurs à $10^{-3}$ et $10^{-6}$, et celui de ~x_6~ est bien inférieur à $10^{-9}$, d'après la question 1) d).

      **La règle semble vraie aussi, mais ce n'est pas démontré** : on l'a seulement observée sur quelques termes. La démonstration utilise une formule qui n'est vraie que pour l'équation ~x^2=5~.

3. On a ~h(0)=1~, ~h(1)=1-4+1=-2~ et ~h(2)=8-8+1=1~. La fonction ~h~ est dérivable, donc continue sur $[0\,;2]$. Le nombre ~0~ est compris entre ~h(0)~ et ~h(1)~ : d'après le théorème des valeurs intermédiaires, l'équation ~h(x)=0~ a au moins une solution entre ~0~ et ~1~. De même, ~0~ est compris entre ~h(1)~ et ~h(2)~ : elle a au moins une solution entre ~1~ et ~2~. Comme $h(1)\neq0$, ces solutions sont différentes. **L'équation a au moins deux solutions dans $[0\,;2]$.**

   Pourtant, ~h(0)=h(2)~ : la sécante est **horizontale** et ne coupe pas l'axe des abscisses. Dans la formule, on devrait **diviser par zéro**. La méthode s'arrête dès la première étape.

4.
   a. Le point $C(c\,;0)$ est sur la droite $(AB)$, qui passe par $A(a\,;f(a))$. Donc :

      $$0-f(a)=\dfrac{f(b)-f(a)}{b-a}\times(c-a)$$

      On multiplie par ~b-a~, on divise par ~f(b)-f(a)~, puis on ajoute ~a~ :

      $$c=a+(b-a)\times\dfrac{-f(a)}{f(b)-f(a)}$$

      Comme ~f(a)<0<f(b)~, on a ~-f(a)>0~ et ~-f(a)<f(b)-f(a)~. Le quotient est donc strictement compris entre ~0~ et ~1~. En multipliant par ~b-a~, qui est strictement positif, on obtient ~0<c-a<b-a~, c'est-à-dire **~a<c<b~**.

      À chaque étape, ~f~ est strictement négative en ~a~ et strictement positive en ~b~ (si ~f(c)=0~, la solution est trouvée et on s'arrête). Donc ~f(b)-f(a)>0~ : **on ne divise jamais par zéro**. De plus, la solution reste toujours entre ~a~ et ~b~.

   b. On écrit ce programme sous la fonction `f` :

      ```python
      def fausse_position(n):
          a = 1
          b = 2
          for k in range(n):
              d = f(b) - f(a)
              c = b - f(b)*(b-a)/d
              if f(c) < 0:
                  a = c
              else:
                  b = c
              print(k+1, a, b)
      ```

      L'appel `fausse_position(12)` affiche d'abord ces valeurs de ~a~, arrondies à $10^{-5}$ : $1.30435$, puis $1.35791$, puis $1.36698$, puis $1.36850$.

      **La borne ~b=2~ ne change jamais** pendant ces 12 étapes : c'est toujours ~a~ qui est remplacée.

   c. L'appel `secante(6)` donne ~x_7~, environ égal à ~1.368808107821~. On compare avec les valeurs de ~a~ :

      - après 11 calculs, l'écart est environ $1.1\times10^{-9}$ ;
      - après 12 calculs, l'écart est environ $1.9\times10^{-10}$.

      **Il faut 12 calculs** avec la fausse position. Pour la même précision, il en faut **5** avec la sécante et **30** avec la dichotomie. Sur cette équation, la fausse position est donc plus lente que la sécante, mais elle est plus sûre : elle ne divise jamais par zéro et garde toujours la solution entre ses deux bornes.
