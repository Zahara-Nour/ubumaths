*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse b) : $y=2.$**

   En $+\infty,$ le numérateur et le dénominateur tendent vers $+\infty$ : c'est une forme indéterminée. On divise les deux par $\mathrm{e}^x,$ qui n'est pas nul :

   $$g(x)=\dfrac{2}{1+\mathrm{e}^{-x}}$$

   Comme $\lim\limits_{x\to+\infty}\mathrm{e}^{-x}=0,$ on obtient $\lim\limits_{x\to+\infty}g(x)=2.$ La droite d'équation $y=2$ est donc asymptote à la courbe en $+\infty.$
2. **Réponse c) : $f$ est convexe sur $]{-}\infty\,;\,-1]$ et sur $[2\,;\,+\infty[.$**

   La fonction $f$ est convexe sur les intervalles où $f''$ est positive, c'est-à-dire où $\mathcal{C}''$ est au-dessus de l'axe des abscisses. On le lit avant $-1$ et après $2.$

   *Pour les autres réponses :* $f''$ est négative entre $-1$ et $2,$ donc $f$ est concave sur $[-1\,;\,2]$ : b) et d) sont fausses. De plus, $f''$ s'annule en changeant de signe en $-1$ et en $2$ : $\mathcal{C}$ a deux points d'inflexion, donc a) est fausse.
3. **Réponse d) : géométrique de raison $\dfrac{1}{2}.$**

   Pour tout entier naturel $n$ :

   $$\begin{array}{rcl}v_{n+1}&=&u_{n+1}-2\\
   &=&\tfrac{1}{2}u_n+1-2\\
   &=&\tfrac{1}{2}(u_n-2)\end{array}$$

   Donc $v_{n+1}=\dfrac{1}{2}v_n$ : la suite $(v_n)$ est géométrique de raison $\dfrac{1}{2}.$
4. **Réponse b) : converge vers $1.$**

   On calcule la limite de chaque membre de l'encadrement.

   **À gauche.** Comme $-1<\dfrac{1}{4}<1,$ on a $\lim\limits_{n\to+\infty}\left(\dfrac{1}{4}\right)^n=0.$ Le membre de gauche tend vers $1.$

   **À droite.** Pour tout entier $n\geqslant1,$ on divise par $n$ :

   $$\dfrac{n}{n+1}=\dfrac{1}{1+\tfrac{1}{n}}$$

   Ce quotient tend vers $1,$ donc le membre de droite tend vers $2-1=1.$

   D'après le théorème des gendarmes, la suite $(u_n)$ converge vers $1.$
5. **Réponse a) : $F(x)=\tfrac{1}{3}x^3\left(\ln x-\tfrac{1}{3}\right).$**

   On dérive ce produit. Pour tout $x>0$ :

   $$\begin{array}{rcl}F'(x)&=&x^2\left(\ln x-\tfrac{1}{3}\right)+\tfrac{1}{3}x^3\times\tfrac{1}{x}\\
   &=&x^2\ln x-\tfrac{1}{3}x^2+\tfrac{1}{3}x^2\\
   &=&x^2\ln x\end{array}$$

   Donc $F'=f$ : $F$ est bien une primitive de $f.$

   *Autre méthode :* une intégration par parties, en dérivant $\ln x$ et en prenant une primitive de $x^2,$ permet de trouver cette expression.
6. **Réponse a) : $\dfrac{5-3\,\mathrm{e}^x}{1+\mathrm{e}^x}.$**

   On réduit au même dénominateur. Le numérateur devient :

   $$2\left(\mathrm{e}^{-x}+1\right)+3\,\mathrm{e}^{-x}-5=5\,\mathrm{e}^{-x}-3$$

   L'expression est donc égale à $\dfrac{5\,\mathrm{e}^{-x}-3}{\mathrm{e}^{-x}+1}.$

   On multiplie le numérateur et le dénominateur par $\mathrm{e}^x,$ qui n'est pas nul. Comme $\mathrm{e}^{-x}\times\mathrm{e}^x=1,$ on obtient :

   $$\dfrac{5-3\,\mathrm{e}^x}{1+\mathrm{e}^x}.$$
