L'idée est d'écrire chaque fraction comme une différence de deux fractions plus simples. Quand on additionne, presque tout se simplifie.

1.
   a. On ajoute une fraction à chaque étape :

      - $S_1=\dfrac{1}{2}$ ;
      - $S_2=\dfrac{1}{2}+\dfrac{1}{6}=\dfrac{4}{6}=\dfrac{2}{3}$ ;
      - $S_3=\dfrac{2}{3}+\dfrac{1}{12}=\dfrac{9}{12}=\dfrac{3}{4}$ ;
      - $S_4=\dfrac{3}{4}+\dfrac{1}{20}=\dfrac{16}{20}=\dfrac{4}{5}$.

   b. On conjecture que $S_n=\dfrac{n}{n+1}$.

2.
   a. On met les deux fractions au même dénominateur, ~k(k+1)~ :

      $$\begin{align*} \dfrac{1}{k}-\dfrac{1}{k+1} &= \dfrac{k+1}{k(k+1)}-\dfrac{k}{k(k+1)} \\ &= \dfrac{1}{k(k+1)} \end{align*}$$

   b. On utilise cette égalité pour ~k=1~, ~k=2~, ~k=3~ et ~k=4~ :

      $$\begin{align*} S_4 &= \left(1-\dfrac{1}{2}\right)+\left(\dfrac{1}{2}-\dfrac{1}{3}\right) \\ &\ \ \ +\left(\dfrac{1}{3}-\dfrac{1}{4}\right)+\left(\dfrac{1}{4}-\dfrac{1}{5}\right) \\ &= 1-\dfrac{1}{5} \\ &= \dfrac{4}{5} \end{align*}$$

      Les fractions $\dfrac{1}{2}$, $\dfrac{1}{3}$ et $\dfrac{1}{4}$ sont retirées une fois et ajoutées une fois : elles disparaissent.

   c. On fait de même avec ~n~ différences, de ~k=1~ à ~k=n~ :

      $$\begin{align*} S_n &= \left(1-\dfrac{1}{2}\right)+\left(\dfrac{1}{2}-\dfrac{1}{3}\right) \\ &\ \ \ +\ldots+\left(\dfrac{1}{n}-\dfrac{1}{n+1}\right) \end{align*}$$

      Chaque fraction de $\dfrac{1}{2}$ à $\dfrac{1}{n}$ est retirée une fois et ajoutée une fois. Il ne reste que la première et la dernière :

      $$\begin{align*} S_n &= 1-\dfrac{1}{n+1} \\ &= \dfrac{n+1-1}{n+1} \\ &= \dfrac{n}{n+1} \end{align*}$$

      **La conjecture est démontrée.** En particulier, $S_{99}=\dfrac{99}{100}=0.99$. On parle de somme télescopique : elle se replie comme une longue-vue.

3.
   a. On a $S_n=1-\dfrac{1}{n+1}$, et $\dfrac{1}{n+1}>0$. Donc $S_n<1$.
   b. $S_{999}=\dfrac{999}{1\,000}=0.999$, exactement.

      Pour avoir $S_n>0.999$, il faut $1-\dfrac{1}{n+1}>1-\dfrac{1}{1\,000}$, donc $\dfrac{1}{n+1}<\dfrac{1}{1\,000}$. Les deux dénominateurs sont positifs, donc cela équivaut à $n+1>1\,000$. Le plus petit entier est $n=1\,000$.

   c. À chaque tour, on ajoute la fraction $\dfrac{1}{k(k+1)}$.

      ```python
      def somme(n):
          s = 0
          for k in range(1, n + 1):
              s = s + 1 / (k * (k + 1))
          return s
      ```

      `somme(99)` donne un nombre égal à ~0.99~, ou très proche. Python calcule avec des valeurs approchées : les dernières décimales peuvent être fausses. Le programme permet de vérifier, le calcul littéral démontre.

4.
   a. On met les deux fractions au même dénominateur :

      $$\begin{align*} &\dfrac{1}{2k-1}-\dfrac{1}{2k+1} \\ &= \dfrac{(2k+1)-(2k-1)}{(2k-1)(2k+1)} \\ &= \dfrac{2}{(2k-1)(2k+1)} \end{align*}$$

   b. On note $U$ cette somme. D'après la question 4) a), le double de chaque fraction est une différence. Pour ~k~ allant de ~1~ à ~50~ :

      $$\begin{align*} 2U &= \left(1-\dfrac{1}{3}\right)+\left(\dfrac{1}{3}-\dfrac{1}{5}\right) \\ &\ \ \ +\ldots+\left(\dfrac{1}{99}-\dfrac{1}{101}\right) \\ &= 1-\dfrac{1}{101} \\ &= \dfrac{100}{101} \end{align*}$$

      On divise par ~2~ : la somme est $\dfrac{50}{101}$.

   c. L'inverse du nombre triangulaire numéro ~k~ est $\dfrac{2}{k(k+1)}$ : c'est le double d'une fraction de $S_n$. La somme des ~n~ premiers inverses est donc :

      $$2S_n=\dfrac{2n}{n+1}$$

      Comme $S_n<1$, cette somme est toujours inférieure à ~2~. Pour ~n=4~, on vérifie : $1+\dfrac{1}{3}+\dfrac{1}{6}+\dfrac{1}{10}=\dfrac{8}{5}$.

5.
   a. C'est de la forme ~(a-b)(a+b)=a^2-b^2~ :

      $$\begin{align*} &(\sqrt{k+1}-\sqrt{k})(\sqrt{k+1}+\sqrt{k}) \\ &= (k+1)-k \\ &= 1 \end{align*}$$

      Le nombre $\sqrt{k+1}+\sqrt{k}$ est strictement positif. On divise les deux membres par ce nombre :

      $$\sqrt{k+1}-\sqrt{k}=\dfrac{1}{\sqrt{k}+\sqrt{k+1}}$$

   b. On remplace chaque fraction par une différence, pour ~k~ allant de ~1~ à ~99~ :

      $$\begin{align*} &(\sqrt{2}-\sqrt{1})+(\sqrt{3}-\sqrt{2}) \\ &\ \ \ +\ldots+(\sqrt{100}-\sqrt{99}) \\ &= \sqrt{100}-\sqrt{1} \\ &= 10-1 \\ &= 9 \end{align*}$$

      La somme vaut ~9~, un nombre entier.

6.
   a. Comme $k\geqslant2$, on a ~0<k-1<k~. On multiplie par ~k~, qui est positif : ~0<(k-1)k<k^2~. De deux fractions positives de numérateur ~1~, la plus petite est celle qui a le plus grand dénominateur. Donc :

      $$\dfrac{1}{k^2}<\dfrac{1}{(k-1)k}$$

   b. On applique cette inégalité à chaque fraction de $T$, sauf au premier terme ~1~ :

      $$T<1+\dfrac{1}{1\times2}+\dfrac{1}{2\times3}+\ldots+\dfrac{1}{99\times100}$$

      On reconnait $S_{99}$ à droite. Donc $T<1+S_{99}=1.99$, et $T<2$. Une calculatrice donne $T\approx1.635$ : on a trouvé un majorant sans calculer la somme.
