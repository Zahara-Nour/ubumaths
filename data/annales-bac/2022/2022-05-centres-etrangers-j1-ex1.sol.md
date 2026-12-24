*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse c) : exactement deux solutions.**

   On passe à l'exponentielle :

   $$\begin{array}{rcl}f(x)=2022&\iff&1+x^2=\mathrm{e}^{2022}\\
   &\iff&x^2=\mathrm{e}^{2022}-1\end{array}$$

   Le nombre $\mathrm{e}^{2022}-1$ est strictement positif. L'équation a donc deux solutions, qui sont $\sqrt{\mathrm{e}^{2022}-1}$ et son opposé.
2. **Réponse c) : exactement un point d'inflexion.**

   On dérive deux fois. Pour tout $x>0$ :

   $$g'(x)=\ln(x)+x\times\dfrac{1}{x}-2x=\ln(x)+1-2x$$

   puis :

   $$g''(x)=\dfrac{1}{x}-2=\dfrac{1-2x}{x}$$

   Comme $x>0$, $g''(x)$ a le signe de $1-2x$ : positif si $x<\dfrac{1}{2}$, nul en $\dfrac{1}{2}$, négatif si $x>\dfrac{1}{2}.$

   La dérivée seconde change de signe une seule fois. La courbe a donc un seul point d'inflexion, d'abscisse $\dfrac{1}{2}.$
3. **Réponse a) : $g(x)=-\dfrac{1}{2}\ln\left(1-x^2\right)$.**

   On pose $u(x)=1-x^2$. Sur $]{-}1\,;\,1[$, $u(x)>0$ et $u'(x)=-2x$. Donc :

   $$f(x)=\dfrac{x}{1-x^2}=-\dfrac{1}{2}\times\dfrac{u'(x)}{u(x)}$$

   Une primitive de $\dfrac{u'}{u}$ est $\ln(u)$, car $u$ est strictement positive. Une primitive de $f$ est donc $-\dfrac{1}{2}\ln(u).$
4. **Réponse a) : $]{-}3\,;\,2[$.**

   Le logarithme n'est défini que pour un nombre strictement positif. On résout donc $-x^2-x+6>0.$

   Le discriminant du trinôme est $\Delta=(-1)^2-4\times(-1)\times6=25$. Ses racines sont :

   $$\dfrac{1-5}{-2}=2\quad\text{et}\quad\dfrac{1+5}{-2}=-3$$

   Le coefficient de $x^2$ est négatif : le trinôme est strictement positif entre ses racines, donc sur $]{-}3\,;\,2[.$
5. **Réponse a) : $y=4x-7$.**

   La tangente au point d'abscisse $1$ a pour équation $y=f'(1)(x-1)+f(1).$

   D'une part, $f(1)=1-4+3\ln(1)=-3$. D'autre part, pour tout $x>0{,}5$ :

   $$f'(x)=2x-4+3\times\dfrac{2}{2x-1}$$

   Donc $f'(1)=2-4+6=4$. L'équation est $y=4(x-1)-3$, c'est-à-dire $y=4x-7.$
6. **Réponse b) : $\mathcal{S}=\,]1\,;\,+\infty[$.**

   Les deux logarithmes existent si $x+3>0$ et $x+1>0$, c'est-à-dire si $x>-1.$

   Pour $x>-1$, on a $2\ln(x+1)=\ln\left((x+1)^2\right)$. La fonction $\ln$ est strictement croissante, donc l'inéquation équivaut à :

   $$x+3<(x+1)^2$$

   c'est-à-dire, après développement :

   $$x^2+x-2>0$$

   Le trinôme $x^2+x-2=(x-1)(x+2)$ est strictement positif pour $x<-2$ ou $x>1$. Avec la condition $x>-1$, il reste $x>1.$
