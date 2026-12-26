L'idée est d'écrire chaque fraction comme une différence de deux nombres plus simples. Quand on additionne, presque tout se simplifie.

1.
   a. On trouve $S_1=\dfrac{1}{2}$, $S_2=\dfrac{1}{2}+\dfrac{1}{6}=\dfrac{2}{3}$, $S_3=\dfrac{2}{3}+\dfrac{1}{12}=\dfrac{3}{4}$ et $S_4=\dfrac{3}{4}+\dfrac{1}{20}=\dfrac{4}{5}$. On conjecture que $S_n=\dfrac{n}{n+1}$.
   b. On met les deux fractions au même dénominateur :

      $$\begin{align*} \dfrac{1}{k}-\dfrac{1}{k+1} &= \dfrac{k+1-k}{k(k+1)} \\ &= \dfrac{1}{k(k+1)} \end{align*}$$

      On remplace chaque fraction de $S_n$ par une différence, de ~k=1~ à ~k=n~ :

      $$\begin{align*} S_n &= \left(1-\dfrac{1}{2}\right)+\left(\dfrac{1}{2}-\dfrac{1}{3}\right) \\ &\ \ \ +\ldots+\left(\dfrac{1}{n}-\dfrac{1}{n+1}\right) \end{align*}$$

      Chaque fraction de $\dfrac{1}{2}$ à $\dfrac{1}{n}$ est retirée une fois et ajoutée une fois. Il ne reste que la première et la dernière :

      $$S_n=1-\dfrac{1}{n+1}=\dfrac{n}{n+1}$$

      La formule est démontrée pour tout entier $n\geqslant1$. On parle de somme télescopique : elle se replie comme une longue-vue.

   c. L'inverse du nombre triangulaire numéro ~k~ est $\dfrac{2}{k(k+1)}$. C'est le double d'une fraction de $S_n$. La somme des ~n~ premiers inverses est donc $2S_n=\dfrac{2n}{n+1}$.

      Comme $S_n=1-\dfrac{1}{n+1}$, on a $S_n<1$, donc $2S_n<2$. La somme ne dépasse jamais ~2~.

2. On utilise ~(a-b)(a+b)=a^2-b^2~ :

   $$\begin{align*} &(\sqrt{k+1}-\sqrt{k})(\sqrt{k+1}+\sqrt{k}) \\ &= (k+1)-k \\ &= 1 \end{align*}$$

   Le nombre $\sqrt{k+1}+\sqrt{k}$ est strictement positif. En divisant par ce nombre, on obtient $\dfrac{1}{\sqrt{k}+\sqrt{k+1}}=\sqrt{k+1}-\sqrt{k}$. La somme est donc :

   $$\begin{align*} &(\sqrt{2}-\sqrt{1})+(\sqrt{3}-\sqrt{2}) \\ &\ \ \ +\ldots+(\sqrt{100}-\sqrt{99}) \\ &= \sqrt{100}-\sqrt{1} \\ &= 9 \end{align*}$$

   La somme vaut ~9~, un nombre entier.

3.
   a. Le dénominateur commun est ~k(k+1)(k+2)~ :

      $$\begin{align*} &\dfrac{1}{k(k+1)}-\dfrac{1}{(k+1)(k+2)} \\ &= \dfrac{(k+2)-k}{k(k+1)(k+2)} \\ &= \dfrac{2}{k(k+1)(k+2)} \end{align*}$$

      C'est bien le double de $\dfrac{1}{k(k+1)(k+2)}$.

   b. On note $U$ cette somme. Pour ~k~ allant de ~1~ à ~8~ :

      $$\begin{align*} 2U &= \left(\dfrac{1}{1\times2}-\dfrac{1}{2\times3}\right) \\ &\ \ \ +\left(\dfrac{1}{2\times3}-\dfrac{1}{3\times4}\right) \\ &\ \ \ +\ldots+\left(\dfrac{1}{8\times9}-\dfrac{1}{9\times10}\right) \\ &= \dfrac{1}{2}-\dfrac{1}{90} \\ &= \dfrac{44}{90} \end{align*}$$

      On divise par ~2~ : $U=\dfrac{22}{90}$. La somme est $\dfrac{11}{45}$.

4. Comme $k\geqslant2$, on a ~0<k-1<k~. On multiplie par ~k~, qui est positif : ~0<(k-1)k<k^2~. La fraction qui a le plus grand dénominateur est la plus petite, donc $\dfrac{1}{k^2}<\dfrac{1}{(k-1)k}$.

   On applique cette inégalité à chaque fraction de $T$, sauf au premier terme ~1~ :

   $$T<1+\dfrac{1}{1\times2}+\dfrac{1}{2\times3}+\ldots+\dfrac{1}{99\times100}$$

   On reconnait $S_{99}=\dfrac{99}{100}$ à droite. Donc $T<1.99$, et $T<2$. Une calculatrice donne $T\approx1.635$.
