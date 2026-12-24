**Partie A**

1. Avec $u_0=5$ :

   $$u_1=\dfrac{1}{2}\left(5+\dfrac{11}{5}\right)=\dfrac{1}{2}\times\dfrac{36}{5}=\dfrac{18}{5}$$

   Comme $\dfrac{11}{u_1}=\dfrac{55}{18}$, on obtient ensuite :

   $$u_2=\dfrac{1}{2}\left(\dfrac{18}{5}+\dfrac{55}{18}\right)=\dfrac{1}{2}\times\dfrac{599}{90}=\dfrac{599}{180}$$

   Le nombre $599$ n'est divisible ni par $2$, ni par $3$, ni par $5$, les seuls facteurs premiers de $180$ : la fraction est irréductible.
2. La fonction $f$ est dérivable sur $]0\,;\,+\infty[$ comme somme de fonctions dérivables. Pour tout réel $x>0$ :

   $$f'(x)=\dfrac{1}{2}\left(1-\dfrac{11}{x^2}\right)=\dfrac{x^2-11}{2x^2}$$

   Si $x\geqslant\sqrt{11}$, alors $x^2\geqslant11$, donc $f'(x)\geqslant0$. La fonction $f$ est croissante sur $\left[\sqrt{11}\,;\,+\infty\right[$.
3. On note $\mathcal{P}(n)$ la propriété : $u_n\geqslant u_{n+1}\geqslant\sqrt{11}.$
   - **Initialisation.** $u_0=5$ et $u_1=\dfrac{18}{5}=3{,}6$, donc $u_0\geqslant u_1$. De plus $3{,}6^2=12{,}96\geqslant11$, donc $u_1\geqslant\sqrt{11}$. $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n\geqslant u_{n+1}\geqslant\sqrt{11}$. La fonction $f$ est croissante sur $\left[\sqrt{11}\,;\,+\infty\right[$, donc :

     $$f(u_n)\geqslant f(u_{n+1})\geqslant f\left(\sqrt{11}\right)$$

     Or $f(u_n)=u_{n+1}$ et $f(u_{n+1})=u_{n+2}$. De plus, comme $\dfrac{11}{\sqrt{11}}=\sqrt{11}$ :

     $$f\left(\sqrt{11}\right)=\dfrac{1}{2}\left(\sqrt{11}+\sqrt{11}\right)=\sqrt{11}$$

     Donc $u_{n+1}\geqslant u_{n+2}\geqslant\sqrt{11}$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $u_n\geqslant u_{n+1}\geqslant\sqrt{11}$.
4. D'après la question précédente, la suite $(u_n)$ est décroissante et minorée par $\sqrt{11}$. Or toute suite décroissante et minorée converge : $(u_n)$ converge vers une limite réelle $a$.
5. Pour tout entier naturel $n$, $u_n\geqslant\sqrt{11}$, donc $a\geqslant\sqrt{11}$. La fonction $f$ est continue sur $]0\,;\,+\infty[$, donc en $a$, et $u_{n+1}=f(u_n)$ : la limite $a$ est solution de l'équation $f(x)=x$. Pour $x>0$ :

   $$\begin{array}{rcl}f(x)=x&\iff&x+\tfrac{11}{x}=2x\\
   &\iff&\tfrac{11}{x}=x\\
   &\iff&x^2=11\end{array}$$

   Comme $a$ est positif, $a=\sqrt{11}$.

**Partie B**

1.
   1. Le rectangle $R_0$ a pour aire $11$ et pour longueur $L_0=5$. Donc $5\times\ell_0=11$ et $\ell_0=\dfrac{11}{5}=2{,}2$.
   2. Soit $n$ un entier naturel. L'aire du rectangle $R_n$ est $L_n\times\ell_n=11$. La longueur $L_n$ n'est pas nulle, donc :

      $$\ell_n=\dfrac{11}{L_n}.$$
2. On remplace $\ell_n$ par $\dfrac{11}{L_n}$ dans la relation de l'énoncé. Pour tout entier naturel $n$ :

   $$L_{n+1}=\dfrac{1}{2}\left(L_n+\dfrac{11}{L_n}\right)$$

   Les suites $(L_n)$ et $(u_n)$ ont la même relation de récurrence et le même premier terme, $L_0=u_0=5$ : elles sont égales.
3. Soit $n$ un entier naturel. D'après la partie A, $u_n\geqslant\sqrt{11}$, donc $L_n\geqslant\sqrt{11}$.

   La fonction inverse est décroissante sur $]0\,;\,+\infty[$, donc $\dfrac{1}{L_n}\leqslant\dfrac{1}{\sqrt{11}}$. On multiplie par $11$, qui est positif :

   $$\ell_n=\dfrac{11}{L_n}\leqslant\dfrac{11}{\sqrt{11}}=\sqrt{11}$$

   Donc $\ell_n\leqslant\sqrt{11}\leqslant L_n$.
4. La largeur et la longueur du rectangle $R_n$ se rapprochent toutes les deux de $\sqrt{11}$, et son aire reste égale à $11$. Quand $n$ devient grand, le rectangle $R_n$ ressemble donc de plus en plus à un **carré d'aire $11$**, de côté $\sqrt{11}$.
5.
   1. L'appel `heron(3)` calcule $L_3$ et $\ell_3$, puis les arrondit à $10^{-6}$ près. On sait que $L_2=u_2=\dfrac{599}{180}$. À la calculatrice, $L_3\approx3{,}316\,643$ et $\ell_3=\dfrac{11}{L_3}\approx3{,}316\,606$.

      L'utilisateur obtient `(3.316606, 3.316643)`, c'est-à-dire $\ell\approx3{,}316\,606$ et $L\approx3{,}316\,643$.
   2. Ce sont la largeur et la longueur du rectangle $R_3$, arrondies au millionième. D'après la question **3**, elles encadrent $\sqrt{11}$ :

      $$3{,}316\,606\leqslant\sqrt{11}\leqslant3{,}316\,643$$

      Le rectangle $R_3$ est presque un carré, et on connaît $\sqrt{11}$ à $4\times10^{-5}$ près.
