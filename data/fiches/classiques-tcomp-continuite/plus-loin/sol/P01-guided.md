On remplace la courbe par une droite, dont on sait calculer l'intersection avec l'axe des abscisses. En recommençant avec les deux derniers nombres obtenus, on s'approche très vite de la solution.

1.
   a. Pour tout réel ~x~ :

      $$f'(x)=3x^2+4x+10$$

      Le discriminant de ce trinôme est $\Delta=4^2-4\times3\times10=-104$. Il est strictement négatif, donc ~f'(x)~ a toujours le signe de ~3~ : ~f'(x)>0~ pour tout réel ~x~. **La fonction ~f~ est strictement croissante sur $\mathbb{R}$.**

   b. On a ~f(1)=1+2+10-20=-7~ et ~f(2)=8+8+20-20=16~.

      La fonction ~f~ est dérivable sur $[1\,;2]$, donc elle y est continue. Elle est strictement croissante sur $[1\,;2]$, et ~0~ est compris entre ~f(1)=-7~ et ~f(2)=16~. D'après le théorème des valeurs intermédiaires, l'équation ~f(x)=0~ a une unique solution $\alpha$ dans $[1\,;2]$. Comme ~f(1)~ et ~f(2)~ ne sont pas nuls, $1<\alpha<2$.

      De plus, ~f~ est strictement croissante sur $\mathbb{R}$ : si ~x<1~, alors ~f(x)< -7~, et si ~x>2~, alors ~f(x)>16~. Il n'y a pas d'autre solution. **L'équation a une unique solution $\alpha$ dans $\mathbb{R}$, et $1<\alpha<2$.**

   c. L'intervalle de départ a pour longueur ~1~, et chaque étape la divise par ~2~. Après ~n~ étapes, elle vaut $\dfrac{1}{2^n}$. On cherche donc le premier entier ~n~ tel que ~2^n>10^9~. À la calculatrice :

      $$2^{29}=536\,870\,912$$

      $$2^{30}=1\,073\,741\,824$$

      **Il faut 30 étapes.**

2.
   a. Le coefficient directeur de la droite $(AB)$ est :

      $$\dfrac{f(b)-f(a)}{b-a}$$

      Il n'est pas nul, car $f(a)\neq f(b)$ : la droite coupe bien l'axe des abscisses. Le point $C(c\,;0)$ est sur cette droite, qui passe par $B(b\,;f(b))$. Donc :

      $$0-f(b)=\dfrac{f(b)-f(a)}{b-a}\times(c-b)$$

      On multiplie par ~b-a~ et on divise par ~f(b)-f(a)~, qui n'est pas nul :

      $$c-b=-\dfrac{f(b)\times(b-a)}{f(b)-f(a)}$$

      On ajoute ~b~ aux deux membres :

      $$c=b-\dfrac{f(b)\times(b-a)}{f(b)-f(a)}$$

   b. Avec ~a=1~, ~b=2~, ~f(1)=-7~ et ~f(2)=16~ :

      $$\begin{align*} c &= 2-\dfrac{16\times1}{16-(-7)} \\ &= 2-\dfrac{16}{23} \\ &= \dfrac{30}{23} \end{align*}$$

      Donc **$c=\dfrac{30}{23}\approx1.304$**, et $f(c)\approx-1.335$.

      Comme $f(c)<0=f(\alpha)$ et que ~f~ est strictement croissante, **~c~ est plus petit que $\alpha$**.

3.
   a. Le nombre ~c~ se calcule avec la formule de la question 2) a). Ensuite, ~b~ devient l'avant-dernier terme et ~c~ le dernier.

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

      L'ordre compte : si on écrivait `b = c` avant `a = b`, on perdrait l'ancienne valeur de `b`.

   b. Le programme donne, en arrondissant à $10^{-10}$ :

      $$\begin{align*} x_2 &\approx 1.3043478261 \\ x_3 &\approx 1.3579123047 \\ x_4 &\approx 1.3690133260 \\ x_5 &\approx 1.3688074597 \\ x_6 &\approx 1.3688081078 \end{align*}$$

   c. On a ~v=1.3688081078~. Python donne :

      $$f(1.3688081068)\approx-2.2\times10^{-8}$$

      $$f(1.3688081088)\approx2.1\times10^{-8}$$

      La première image est strictement négative, la seconde strictement positive, et $f(\alpha)=0$. Comme ~f~ est strictement croissante :

      $$1.3688081068<\alpha<1.3688081088$$

      Donc **~v~ est une valeur approchée de $\alpha$ à $10^{-9}$ près**. La méthode de la sécante a demandé **5 calculs** de ~c~, au lieu de **30 étapes** de dichotomie.

4.
   a. On applique la formule à ~g~. On a :

      $$g(b)-g(a)=b^2-a^2=(b-a)(b+a)$$

      Ce nombre n'est pas nul, car $a\neq b$ et ~a+b>0~. On simplifie par ~b-a~ :

      $$\begin{align*} c &= b-\dfrac{(b^2-5)(b-a)}{(b-a)(b+a)} \\ &= b-\dfrac{b^2-5}{a+b} \\ &= \dfrac{ab+b^2-b^2+5}{a+b} \\ &= \dfrac{ab+5}{a+b} \end{align*}$$

      Comme ~r^2=5~ :

      $$\begin{align*} c-r &= \dfrac{ab+r^2-r(a+b)}{a+b} \\ &= \dfrac{ab-ar-br+r^2}{a+b} \\ &= \dfrac{(a-r)(b-r)}{a+b} \end{align*}$$

   b. On réduit au même dénominateur :

      $$\begin{align*} c-2 &= \dfrac{ab+5-2a-2b}{a+b} \\ &= \dfrac{(ab-2a-2b+4)+1}{a+b} \\ &= \dfrac{(a-2)(b-2)+1}{a+b} \end{align*}$$

      Comme ~a>=2~ et ~b>=2~, le produit ~(a-2)(b-2)~ est positif ou nul. Le numérateur est donc supérieur ou égal à ~1~, et ~a+b>0~. Donc ~c-2>0~, c'est-à-dire **~c>2~**.

      Pour l'écart, on utilise la question 4) a) :

      $$|c-r|=\dfrac{|a-r|\times|b-r|}{a+b}$$

      Or ~a+b>=4~. Diviser par ~a+b~ donne donc un résultat inférieur ou égal à celui qu'on obtient en divisant par ~4~ :

      $$|c-r|\leqslant\dfrac{|a-r|\times|b-r|}{4}$$

   c. On utilise la formule $c=\dfrac{ab+5}{a+b}$ avec les deux derniers termes :

      $$u_2=\dfrac{2\times3+5}{2+3}=\dfrac{11}{5}$$

      $$u_3=\dfrac{3\times\dfrac{11}{5}+5}{3+\dfrac{11}{5}}=\dfrac{58}{26}=\dfrac{29}{13}$$

      De la même façon, $u_4=\dfrac{161}{72}$ et $u_5=\dfrac{9349}{4181}$. Les écarts à $\sqrt{5}$ sont :

      $$\begin{align*} |u_2-r| &\approx 3.6\times10^{-2} \\ |u_3-r| &\approx 5.3\times10^{-3} \\ |u_4-r| &\approx 4.3\times10^{-5} \\ |u_5-r| &\approx 5.1\times10^{-8} \end{align*}$$

      Les deux premiers termes, ~2~ et ~3~, sont supérieurs ou égaux à ~2~. D'après la question 4) b), le terme suivant est alors supérieur à ~2~. On recommence avec les deux derniers termes : de proche en proche, **tous les termes sont supérieurs ou égaux à ~2~**.

      On a admis que deux termes consécutifs ne sont jamais égaux. Voici pourquoi : ~c=b~ donne ~ab+5=ab+b^2~, soit ~b^2=5~. Or tous les termes sont des quotients d'entiers, et on sait que $\sqrt{5}$ n'en est pas un.

   d. On note ~a~ et ~b~ les deux termes consécutifs, et ~c~ le suivant. Tous sont supérieurs ou égaux à ~2~, donc la question 4) b) s'applique :

      $$|c-r|\leqslant\dfrac{|a-r|\times|b-r|}{4}<\dfrac{10^{-p}\times10^{-m}}{4}$$

      Or $10^{-p}\times10^{-m}=10^{-(p+m)}$. Donc **$|c-r|<10^{-(p+m)}$**.

      Autrement dit, si deux termes consécutifs donnent $\sqrt{5}$ avec une précision de ~p~ et de ~m~ décimales, le suivant le donne avec une précision de ~p+m~ décimales : **les nombres de décimales s'ajoutent**. Par exemple, les écarts de ~u_3~ et ~u_4~ sont inférieurs à $10^{-2}$ et $10^{-4}$, donc celui de ~u_5~ est inférieur à $10^{-6}$, sans aucun calcul.

      Ajouter les deux nombres précédents pour obtenir le suivant, c'est la règle de la suite ~1~, ~1~, ~2~, ~3~, ~5~, ~8~, … qui porte le nom de Fibonacci !

   e. En prenant ~x_6~ comme valeur de $\alpha$ :

      $$\begin{align*} |x_3-\alpha| &\approx 1.1\times10^{-2} \\ |x_4-\alpha| &\approx 2.1\times10^{-4} \\ |x_5-\alpha| &\approx 6.5\times10^{-7} \end{align*}$$

      Les écarts de ~x_3~ et ~x_4~ sont inférieurs à $10^{-1}$ et $10^{-3}$. La règle annonce pour ~x_5~ un écart inférieur à $10^{-4}$, et c'est vrai. Les écarts de ~x_4~ et ~x_5~ sont inférieurs à $10^{-3}$ et $10^{-6}$. La règle annonce pour ~x_6~ un écart inférieur à $10^{-9}$, ce qui est conforme à la question 3) c).

      **On retrouve la même règle, mais ce n'est pas une preuve** : on l'a seulement observée sur quelques termes. La démonstration de la question 4) d) utilise une formule qui n'est vraie que pour l'équation ~x^2=5~.

5.
   a. On a ~h(0)=1~ et ~h(2)=8-8+1=1~. Les deux images sont égales : la sécante est **horizontale** et ne coupe pas l'axe des abscisses. Dans la formule, ~h(2)-h(0)=0~ : on devrait **diviser par zéro**, et le programme s'arrêterait sur une erreur.

      Pourtant, ~h(1)=1-4+1=-2~. La fonction ~h~ est dérivable, donc continue sur $[0\,;2]$. Le nombre ~0~ est compris entre ~h(0)=1~ et ~h(1)=-2~ : d'après le théorème des valeurs intermédiaires, l'équation ~h(x)=0~ a au moins une solution entre ~0~ et ~1~. De même, ~0~ est compris entre ~h(1)=-2~ et ~h(2)=1~ : elle a au moins une solution entre ~1~ et ~2~. Comme $h(1)\neq0$, ces solutions sont différentes. **L'équation a au moins deux solutions dans $[0\,;2]$.**

   b. Le point $C(c\,;0)$ est sur la droite $(AB)$, qui passe par $A(a\,;f(a))$. Donc :

      $$0-f(a)=\dfrac{f(b)-f(a)}{b-a}\times(c-a)$$

      On multiplie par ~b-a~ et on divise par ~f(b)-f(a)~ :

      $$c-a=(b-a)\times\dfrac{-f(a)}{f(b)-f(a)}$$

      On ajoute ~a~ aux deux membres :

      $$c=a+(b-a)\times\dfrac{-f(a)}{f(b)-f(a)}$$

      Comme ~f(a)<0<f(b)~, on a ~-f(a)>0~ et ~-f(a)<f(b)-f(a)~. Le quotient est donc strictement compris entre ~0~ et ~1~. En multipliant par ~b-a~, qui est strictement positif, on obtient ~0<c-a<b-a~, c'est-à-dire **~a<c<b~**.

      À chaque étape, ~f~ est strictement négative en ~a~ et strictement positive en ~b~ (si ~f(c)=0~, la solution est trouvée et on s'arrête). Donc ~f(b)-f(a)>0~ : **on ne divise jamais par zéro**. De plus, la solution reste toujours entre ~a~ et ~b~.

   c. Le programme affiche d'abord ces valeurs de ~a~, arrondies à $10^{-5}$ : $1.30435$, puis $1.35791$, puis $1.36698$, puis $1.36850$.

      **La borne ~b=2~ ne change jamais** pendant ces 12 étapes : c'est toujours ~a~ qui est remplacée.

   d. La dernière valeur affichée par `secante(6)` est ~x_7~, environ égale à ~1.368808107821~. On compare avec les valeurs de ~a~ affichées par `fausse_position(12)` :

      - après 11 calculs, l'écart est environ $1.1\times10^{-9}$ ;
      - après 12 calculs, l'écart est environ $1.9\times10^{-10}$.

      **Il faut 12 calculs** avec la fausse position. Pour la même précision, il en faut **5** avec la sécante et **30** avec la dichotomie. Sur cette équation, la fausse position est donc plus lente que la sécante, mais elle est plus sûre : elle ne divise jamais par zéro et garde toujours la solution entre ses deux bornes.
