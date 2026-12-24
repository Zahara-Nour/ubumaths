On additionne une même égalité écrite pour tous les entiers de ~1~ à ~n~ : à gauche, presque tout se simplifie. On note $T_n=1+2+\ldots+n=\dfrac{n(n+1)}{2}$.

1. On développe : ~(k+1)^3=k^3+3k^2+3k+1~, donc ~(k+1)^3-k^3=3k^2+3k+1~.

   On additionne ces égalités pour ~k~ allant de ~1~ à ~n~. À gauche, les termes se simplifient de proche en proche et il reste ~(n+1)^3-1~ :

   $$(n+1)^3-1=3S_n+3T_n+n$$

   On isole ~3S_n~, on multiplie par ~2~, puis on factorise par ~n+1~ :

   $$\begin{align*} 6S_n &= 2(n+1)^3-2(n+1)-3n(n+1) \\ &= (n+1)\left(2(n+1)^2-2-3n\right) \\ &= (n+1)(2n^2+n) \\ &= n(n+1)(2n+1) \end{align*}$$

   Donc $S_n=\dfrac{n(n+1)(2n+1)}{6}$.

2. L'étage numéro ~k~, compté à partir du haut, contient ~k^2~ oranges. Pour ~20~ étages :

   $$S_{20}=\dfrac{20\times21\times41}{6}=2870$$

   Il faut **~2870~ oranges**.

3. On développe :

   $$\begin{align*} (k+1)^4 &= (k^2+2k+1)^2 \\ &= k^4+4k^3+6k^2+4k+1 \end{align*}$$

   Donc ~(k+1)^4-k^4=4k^3+6k^2+4k+1~.

   On additionne pour ~k~ allant de ~1~ à ~n~. À gauche, il reste ~(n+1)^4-1~ :

   $$(n+1)^4-1=4C_n+6S_n+4T_n+n$$

   Avec ~6S_n=n(n+1)(2n+1)~ et ~4T_n=2n(n+1)~, on isole ~4C_n~ et on factorise par ~n+1~ :

   $$\begin{align*} 4C_n &= (n+1)\left((n+1)^3-1-n(2n+1)-2n\right) \\ &= (n+1)(n^3+3n^2+3n-2n^2-n-2n) \\ &= (n+1)(n^3+n^2) \\ &= n^2(n+1)^2 \end{align*}$$

   Donc :

   $$C_n=\left(\dfrac{n(n+1)}{2}\right)^2=T_n^2$$

   **La somme des ~n~ premiers cubes est bien le carré de la somme des ~n~ premiers entiers.**
