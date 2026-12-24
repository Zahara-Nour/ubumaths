*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse c) : 9 heures.**

   Diminuer de $15\,\%$ revient à multiplier par $0{,}85$. Au bout de $n$ heures, le volume d'eau, en litres, est donc $0{,}85^n$. À la calculatrice :

   $$0{,}85^8\approx0{,}272\quad\text{et}\quad0{,}85^9\approx0{,}232$$

   La suite $(0{,}85^n)$ est décroissante. Le volume devient donc inférieur à $0{,}25$ litre au bout de 9 heures.
2. **Réponse d) : la suite est constante.**

   On calcule $u_1=\dfrac{1}{2}\times6+3=6$. Quand un terme vaut $6$, le suivant vaut donc aussi $6$. Comme $u_0=6$, tous les termes de la suite sont égaux à $6$.
3. **Réponse b).**

   Pour tout réel $x>0$, on utilise la relation $\ln(ab)=\ln(a)+\ln(b)$ :

   $$\begin{array}{rcl}f(2x)&=&4\ln(2\times3x)\\
   &=&4\ln(2)+4\ln(3x)\\
   &=&\ln(2^4)+f(x)\\
   &=&f(x)+\ln(16).\end{array}$$
4. **Réponse c) : aucune asymptote verticale et une asymptote horizontale.**

   **En $+\infty$.** Pour tout $x>1$, on factorise le dénominateur par $x$ :

   $$g(x)=\dfrac{\ln(x)}{x}\times\dfrac{1}{1-\frac{1}{x}}$$

   Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln(x)}{x}=0$. Le second facteur tend vers $1$. Donc $\lim\limits_{x\to+\infty}g(x)=0$ : la droite d'équation $y=0$ est une asymptote horizontale.

   **En $1$.** Comme $\ln(1)=0$, on reconnaît un taux de variation de la fonction $\ln$ :

   $$g(x)=\dfrac{\ln(x)-\ln(1)}{x-1}$$

   Quand $x$ tend vers $1$, ce taux tend vers le nombre dérivé de $\ln$ en $1$, c'est-à-dire $\dfrac{1}{1}=1$. Cette limite est finie : il n'y a pas d'asymptote verticale en $1$.

   La fonction $g$ est continue sur $]1\,;\,+\infty[$, il n'y a donc pas d'autre asymptote verticale.
5. **Réponse b) : exactement 1 fois.**

   Pour tout $x$ de $]0\,;\,2]$, $x^2$ n'est pas nul. Donc :

   $$\begin{array}{rcl}h(x)=0&\iff&1+2\ln(x)=0\\
   &\iff&\ln(x)=-\tfrac{1}{2}\\
   &\iff&x=\mathrm{e}^{-1/2}\end{array}$$

   Comme $-1<-\dfrac{1}{2}<0$ et que la fonction exponentielle est strictement croissante, $\mathrm{e}^{-1}<\mathrm{e}^{-1/2}<1$. Cette unique solution appartient bien à l'intervalle.
6. **Réponse d).**

   La tangente au point d'abscisse $\sqrt{\mathrm{e}}$ a pour équation :

   $$y=h'(\sqrt{\mathrm{e}})\,(x-\sqrt{\mathrm{e}})+h(\sqrt{\mathrm{e}})$$

   Comme $\ln(\sqrt{\mathrm{e}})=\dfrac{1}{2}$, on obtient :

   – $h(\sqrt{\mathrm{e}})=\mathrm{e}\left(1+2\times\tfrac{1}{2}\right)=2\mathrm{e}$ ;

   – $h'(\sqrt{\mathrm{e}})=4\sqrt{\mathrm{e}}\left(1+\tfrac{1}{2}\right)=6\sqrt{\mathrm{e}}$.

   L'équation devient :

   $$\begin{array}{rcl}y&=&6\sqrt{\mathrm{e}}\,(x-\sqrt{\mathrm{e}})+2\mathrm{e}\\
   &=&6\sqrt{\mathrm{e}}\;x-6\mathrm{e}+2\mathrm{e}\\
   &=&6\sqrt{\mathrm{e}}\;x-4\mathrm{e}\end{array}$$

   Or $\sqrt{\mathrm{e}}=\mathrm{e}^{\frac{1}{2}}$ : c'est la réponse d).
7. **Réponse b) : 1 point d'inflexion.**

   On dérive le produit $h'(x)=4x\left(1+\ln(x)\right)$. Pour tout $x$ de $]0\,;\,2]$ :

   $$\begin{array}{rcl}h''(x)&=&4\left(1+\ln(x)\right)+4x\times\dfrac{1}{x}\\
   &=&8+4\ln(x)\end{array}$$

   Or $8+4\ln(x)>0$ équivaut à $\ln(x)>-2$, c'est-à-dire à $x>\mathrm{e}^{-2}$. La dérivée seconde est donc négative avant $\mathrm{e}^{-2}$ et positive après : elle s'annule en changeant de signe une seule fois, en $\mathrm{e}^{-2}\approx0{,}14$, qui est dans l'intervalle $]0\,;\,2]$.

   La courbe $\mathcal{C}_h$ a exactement un point d'inflexion.
