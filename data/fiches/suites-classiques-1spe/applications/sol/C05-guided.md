On écrit une même égalité pour tous les entiers de ~1~ à ~n~ et on additionne : presque tous les termes de gauche se simplifient, et la somme cherchée apparaît à droite.

1.
   a. On développe :

      $$\begin{align*} (k+1)^3 &= (k+1)(k^2+2k+1) \\ &= k^3+2k^2+k+k^2+2k+1 \\ &= k^3+3k^2+3k+1 \end{align*}$$

      Donc ~(k+1)^3-k^3=3k^2+3k+1~.

   b. On obtient :

      $$\begin{align*} 2^3-1^3 &= 3\times1^2+3\times1+1 \\ 3^3-2^3 &= 3\times2^2+3\times2+1 \\ 4^3-3^3 &= 3\times3^2+3\times3+1 \end{align*}$$

      En additionnant, ~2^3~ et ~-2^3~ se simplifient, ~3^3~ et ~-3^3~ aussi. Le membre de gauche devient ~4^3-1^3~.

   c. On écrit l'égalité pour ~k~ allant de ~1~ à ~n~ et on additionne.

      À gauche, les termes se simplifient de proche en proche : il reste ~(n+1)^3-1^3~.

      À droite, on regroupe : les ~3k^2~ donnent ~3S_n~, les ~3k~ donnent ~3T_n~ et les ~n~ nombres ~1~ donnent ~n~.

      Donc ~(n+1)^3-1=3S_n+3T_n+n~.

2.
   a. $T_n=\dfrac{n(n+1)}{2}$.
   b. On isole ~3S_n~, puis on multiplie par ~2~ pour éviter les fractions :

      $$\begin{align*} 3S_n &= (n+1)^3-1-n-\dfrac{3n(n+1)}{2} \\ 6S_n &= 2(n+1)^3-2(n+1)-3n(n+1) \end{align*}$$

      On factorise par ~n+1~ :

      $$\begin{align*} 6S_n &= (n+1)\left(2(n+1)^2-2-3n\right) \\ &= (n+1)(2n^2+4n+2-2-3n) \\ &= (n+1)(2n^2+n) \\ &= n(n+1)(2n+1) \end{align*}$$

      Donc $S_n=\dfrac{n(n+1)(2n+1)}{6}$.

   c. ~S_3=1+4+9=14~, et la formule donne $\dfrac{3\times4\times7}{6}=\dfrac{84}{6}=14$. C'est cohérent.

3. L'étage numéro ~k~, compté à partir du haut, contient ~k^2~ oranges. Pour ~20~ étages, il en faut :

   $$S_{20}=\dfrac{20\times21\times41}{6}=2870$$

   Il faut **~2870~ oranges**.

4.
   a. On développe le carré de ~k^2+2k+1~ :

      $$\begin{align*} (k+1)^4 &= (k^2+2k+1)(k^2+2k+1) \\ &= k^4+2k^3+k^2 \\ &\ \ \ +2k^3+4k^2+2k \\ &\ \ \ +k^2+2k+1 \\ &= k^4+4k^3+6k^2+4k+1 \end{align*}$$

      Donc ~(k+1)^4-k^4=4k^3+6k^2+4k+1~.

   b. On additionne ces égalités pour ~k~ allant de ~1~ à ~n~. À gauche, les termes se simplifient de proche en proche : il reste ~(n+1)^4-1~. À droite, on obtient ~4C_n+6S_n+4T_n+n~. D'où l'égalité.

   c. On sait que ~6S_n=n(n+1)(2n+1)~ et ~4T_n=2n(n+1)~. Donc :

      $$\begin{align*} 4C_n &= (n+1)^4-1-n-6S_n-4T_n \\ &= (n+1)^4-(n+1) \\ &\ \ \ -n(n+1)(2n+1)-2n(n+1) \end{align*}$$

      On factorise par ~n+1~, avec ~(n+1)^3=n^3+3n^2+3n+1~ :

      $$\begin{align*} 4C_n &= (n+1)\left((n+1)^3-1-n(2n+1)-2n\right) \\ &= (n+1)(n^3+3n^2+3n-2n^2-n-2n) \\ &= (n+1)(n^3+n^2) \\ &= n^2(n+1)^2 \end{align*}$$

      Donc $C_n=\dfrac{n^2(n+1)^2}{4}=\left(\dfrac{n(n+1)}{2}\right)^2$.

5. Comme $T_n=\dfrac{n(n+1)}{2}$, on a **~C_n=T_n^2~** : la somme des ~n~ premiers cubes est le carré de la somme des ~n~ premiers entiers. Pour ~n=4~ : ~1+8+27+64=100~ et ~(1+2+3+4)^2=10^2=100~.
