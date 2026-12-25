Dans une moyenne d'un très grand nombre de termes, les premiers termes ne comptent presque plus : ce sont les termes suivants, proches de la limite, qui imposent leur valeur.

1.
   a. $$\begin{align*} c_1 &= 1 \\ c_2 &= \dfrac{1}{2}\left(1+\dfrac{1}{2}\right)=\dfrac{3}{4} \\ c_3 &= \dfrac{1}{3}\left(\dfrac{3}{2}+\dfrac{1}{3}\right)=\dfrac{11}{18} \\ c_4 &= \dfrac{1}{4}\left(\dfrac{11}{6}+\dfrac{1}{4}\right)=\dfrac{25}{48} \end{align*}$$

   b. Les termes de la suite ~(u_n)~ sont ~-1~, ~1~, ~-1~, ~1~… Donc ~c_1=-1~, ~c_2=0~, $c_3=-\dfrac{1}{3}$ et ~c_4=0~.

      **Si ~n~ est pair**, les termes se regroupent par deux, et chaque groupe a pour somme ~-1+1=0~. La somme est nulle, donc ~c_n=0~.

      **Si ~n~ est impair**, la somme des ~n-1~ premiers termes est nulle, et il reste le dernier terme, égal à ~-1~. Donc $c_n=-\dfrac{1}{n}$.

      Dans les deux cas :

      $$-\dfrac{1}{n}\leqslant c_n\leqslant0$$

      Or $\lim\limits_{n \to +\infty} \left(-\dfrac{1}{n}\right)=0$. D'après le théorème des gendarmes, **la suite ~(c_n)~ converge vers ~0~**.

   c. **Non.** La suite de terme général ~(-1)^n~ prend tour à tour les valeurs ~-1~ et ~1~ : elle n'a pas de limite. Pourtant, la suite de ses moyennes converge vers ~0~.

2.
   a. On a $\dfrac{1}{n}<0.01$ si et seulement si ~n>100~ : la première inégalité est vraie **à partir du rang ~101~**. Comme $\dfrac{\epsilon}{2}=0.005$ et $\dfrac{1}{n}<0.005$ si et seulement si ~n>200~, la seconde est vraie **à partir du rang ~201~**. En demandant une précision deux fois plus grande, on attend plus longtemps, mais on y arrive.

   b. D'une part, $|3+(-5)+1|=|-1|=1$. D'autre part, $|3|+|-5|+|1|=9$. On a bien $1\leqslant9$.

3.
   a. Le nombre $\dfrac{\epsilon}{2}$ est strictement positif et ~(u_n)~ a pour limite ~0~. D'après la définition de la limite, $|u_n|<\dfrac{\epsilon}{2}$ à partir d'un certain rang. On note ~N~ ce rang, avec ~N>=1~ : l'inégalité est vraie en particulier pour tout entier ~n>N~.

   b. Soit ~n>N~. On applique l'inégalité triangulaire à la somme des ~n~ premiers termes, puis on divise par ~n>0~ :

      $$|c_n|\leqslant\dfrac{|u_1|+|u_2|+\ldots+|u_n|}{n}$$

      Au numérateur, les ~N~ premiers termes ont pour somme ~A~. Les ~n-N~ termes suivants, de $|u_{N+1}|$ à $|u_n|$, sont tous inférieurs à $\dfrac{\epsilon}{2}$. Leur somme est donc inférieure à $(n-N)\times\dfrac{\epsilon}{2}$. Ainsi :

      $$|c_n|\leqslant\dfrac{A}{n}+\dfrac{n-N}{n}\times\dfrac{\epsilon}{2}$$

      Comme $0<n-N\leqslant n$, on a $\dfrac{n-N}{n}\leqslant1$, donc :

      $$|c_n|\leqslant\dfrac{A}{n}+\dfrac{\epsilon}{2}$$

   c. Le nombre ~A~ est fixé, donc $\lim\limits_{n \to +\infty} \dfrac{A}{n}=0$. Comme $\dfrac{\epsilon}{2}>0$, on a $\dfrac{A}{n}<\dfrac{\epsilon}{2}$ à partir d'un certain rang ~M~.

      Pour tout entier ~n~ supérieur à la fois à ~N~ et à ~M~ :

      $$|c_n|<\dfrac{\epsilon}{2}+\dfrac{\epsilon}{2}=\epsilon$$

      On a donc $|c_n|<\epsilon$ à partir d'un certain rang. Le nombre $\epsilon>0$ était quelconque : **la suite ~(c_n)~ a pour limite ~0~**.

4. La suite ~(u_n)~ converge vers $\ell$, donc la suite de terme général $u_n-\ell$ a pour limite ~0~. D'après la question 3), la suite de ses moyennes a aussi pour limite ~0~. Or cette moyenne vaut :

   $$\begin{align*} & \dfrac{(u_1-\ell)+\ldots+(u_n-\ell)}{n} \\ &= \dfrac{(u_1+\ldots+u_n)-n\ell}{n} \\ &= c_n-\ell \end{align*}$$

   Donc $\lim\limits_{n \to +\infty} (c_n-\ell)=0$, puis, en ajoutant $\ell$, **$\lim\limits_{n \to +\infty} c_n=\ell$**.

5.
   a. Dans la somme, tous les termes intermédiaires s'annulent deux à deux :

      $$\begin{align*} & u_1+u_2+\ldots+u_n \\ &= (x_1-x_0)+(x_2-x_1)+\ldots+(x_n-x_{n-1}) \\ &= x_n-x_0 \end{align*}$$

   b. La suite de terme général ~x_{n+1}-x_n~ a pour limite $\ell$. La suite ~(u_n)~ contient les mêmes termes, décalés d'un rang : elle a aussi pour limite $\ell$. D'après le théorème de Cesàro, la suite de ses moyennes converge vers $\ell$ :

      $$\lim\limits_{n \to +\infty} \dfrac{x_n-x_0}{n}=\ell$$

      Or, pour tout entier ~n>=1~ :

      $$\dfrac{x_n}{n}=\dfrac{x_n-x_0}{n}+\dfrac{x_0}{n}$$

      Le nombre ~x_0~ est fixé, donc $\dfrac{x_0}{n}$ a pour limite ~0~. Par somme, **$\lim\limits_{n \to +\infty} \dfrac{x_n}{n}=\ell$**.

6.
   a. Pour tout entier naturel ~n~, on note ~P(n)~ la propriété « ~y_n>0~ ».

      **Initialisation.** ~y_0=1>0~ : ~P(0)~ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que ~P(n)~ est vraie, c'est-à-dire ~y_n>0~. Alors ~1+y_n+y_n^2>0~. Le nombre ~y_{n+1}~ est le quotient de deux nombres strictement positifs, donc ~y_{n+1}>0~ : ~P(n+1)~ est vraie.

      **Conclusion.** La propriété est vraie au rang ~0~ et héréditaire : **~y_n>0~ pour tout entier naturel ~n~**.

      Comme ~y_n>0~, on a ~1+y_n+y_n^2>1~. En divisant le nombre strictement positif ~y_n~ par un nombre supérieur à ~1~, on obtient un nombre plus petit : ~y_{n+1}<y_n~. La suite ~(y_n)~ est **décroissante**.

   b. La suite ~(y_n)~ est décroissante et minorée par ~0~, donc **elle converge** vers un réel ~L~. En passant à la limite dans ~y_n>0~, on obtient ~L>=0~.

      La relation de récurrence s'écrit :

      $$y_{n+1}(1+y_n+y_n^2)=y_n$$

      Les suites ~(y_n)~ et ~(y_{n+1})~ ont la même limite ~L~. Par somme et produit de limites, le membre de gauche tend vers ~L(1+L+L^2)~ ; le membre de droite tend vers ~L~. Par unicité de la limite :

      $$\begin{align*} L(1+L+L^2) &= L \\ L+L^2+L^3 &= L \\ L^2(1+L) &= 0 \end{align*}$$

      Comme ~L>=0~, on a ~1+L>0~. Donc ~L^2=0~, c'est-à-dire **~L=0~**.

   c. Tous les termes sont non nuls, donc on peut prendre les inverses :

      $$\begin{align*} \dfrac{1}{y_{n+1}} &= \dfrac{1+y_n+y_n^2}{y_n} \\ &= \dfrac{1}{y_n}+1+y_n \end{align*}$$

      On a bien $\dfrac{1}{y_{n+1}}-\dfrac{1}{y_n}=1+y_n$.

   d. On pose $x_n=\dfrac{1}{y_n}$. D'après la question 6) c), ~x_{n+1}-x_n=1+y_n~. Or ~(y_n)~ a pour limite ~0~, donc :

      $$\lim\limits_{n \to +\infty} (x_{n+1}-x_n)=1$$

      D'après la question 5) b), avec $\ell=1$, la suite de terme général $\dfrac{x_n}{n}=\dfrac{1}{n\times y_n}$ a pour limite ~1~. Cette limite n'est pas nulle : en prenant l'inverse, **$\lim\limits_{n \to +\infty} n\times y_n=1$**.

   e. On remplace ~y~ par le terme suivant, ~n~ fois :

      ```python
      def produit(n):
          y = 1
          for k in range(n):
              y = y / (1 + y + y ** 2)
          return n * y
      ```

      On obtient environ ~0.746~ pour ~n=10~, ~0.948~ pour ~n=100~ et ~0.992~ pour ~n=1000~. Ces valeurs se rapprochent de ~1~, comme prévu. Pour ~n~ grand, ~y_n~ est donc proche de $\dfrac{1}{n}$ : le théorème de Cesàro donne la vitesse à laquelle la suite tend vers ~0~, alors qu'on n'a pas de formule simple pour ~y_n~.
