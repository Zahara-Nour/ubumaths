Le théorème de Pythagore donne la relation entre les côtés de deux carrés consécutifs : la suite des côtés est géométrique, celle des aires aussi, et la somme des périmètres se calcule.

1.
   a. Dans chaque coin du carré de côté ~10~ cm, on voit un triangle rectangle dont les deux côtés de l'angle droit mesurent ~5~ cm et dont l'hypoténuse est un côté du deuxième carré. D'après le théorème de Pythagore, ~c_1^2=5^2+5^2=50~. Comme ~c_1>0~, ~c_1=sqrt(50)=5sqrt(2)~.
   b. De même, les deux côtés de l'angle droit mesurent $\dfrac{c_n}{2}$ dans le carré numéro ~n~ :

      $$\begin{align*} c_{n+1}^2 &= \left(\dfrac{c_n}{2}\right)^2+\left(\dfrac{c_n}{2}\right)^2 \\ &= \dfrac{c_n^2}{4}+\dfrac{c_n^2}{4} \\ &= \dfrac{c_n^2}{2} \end{align*}$$

      Les longueurs sont positives, donc $c_{n+1}=\dfrac{c_n}{\sqrt{2}}$.

   c. La suite ~(c_n)~ est **géométrique de raison $\dfrac{1}{\sqrt{2}}$** et de premier terme ~c_0=10~ : $c_n=10\times\left(\dfrac{1}{\sqrt{2}}\right)^n$.

2.
   a. L'aire d'un carré est le carré de son côté. D'après le calcul de la question 1) b), $a_{n+1}=c_{n+1}^2=\dfrac{c_n^2}{2}=\dfrac{a_n}{2}$. La suite ~(a_n)~ est géométrique de raison ~1/2~ et ~a_0=10^2=100~, donc $a_n=100\times\left(\dfrac{1}{2}\right)^n=\dfrac{100}{2^n}$.
   b. $\dfrac{100}{2^n}<0.1$ revient à ~2^n>1000~. Or ~2^9=512~ et ~2^{10}=1024~. Le premier carré dont l'aire est inférieure à ~0.1~ $\text{cm}^2$ est **le carré numéro ~10~**. Comme on numérote à partir de ~0~, on a alors tracé **~11~ carrés**.

3.
   a. Le périmètre du carré numéro ~n~ est ~4c_n=40q^n~. Les ~n~ premiers carrés sont numérotés de ~0~ à ~n-1~, donc :

      $$\begin{align*} L_n &= 40+40q+\ldots+40q^{n-1} \\ &= 40(1+q+\ldots+q^{n-1}) \\ &= 40\times\dfrac{1-q^n}{1-q} \end{align*}$$

   b. On multiplie le numérateur et le dénominateur par ~sqrt(2)~, puis par ~sqrt(2)+1~ :

      $$\begin{align*} \dfrac{1}{1-\frac{1}{\sqrt{2}}} &= \dfrac{\sqrt{2}}{\sqrt{2}-1} \\ &= \dfrac{\sqrt{2}(\sqrt{2}+1)}{(\sqrt{2}-1)(\sqrt{2}+1)} \\ &= \dfrac{2+\sqrt{2}}{2-1} \\ &= 2+\sqrt{2} \end{align*}$$

   c. D'après les questions a) et b), ~L_n=40(2+sqrt(2))(1-q^n)~. Comme ~q>0~, on a ~q^n>0~, donc ~1-q^n<1~. En multipliant par le nombre positif ~40(2+sqrt(2))~, on obtient ~L_n<40(2+sqrt(2))~.

4. $40(2+\sqrt{2})\approx136.6$. La somme des périmètres reste donc toujours inférieure à ~137~ cm, c'est-à-dire à ~1.37~ m : **la ficelle de ~1.40~ m suffit**, quel que soit le nombre de carrés tracés.
