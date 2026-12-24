*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse c).**

   La fonction $f$ est le quotient de $u$ par $v$, avec $u(x)=\mathrm{e}^{2x}$ et $v(x)=x$. On a $u'(x)=2\mathrm{e}^{2x}$ et $v'(x)=1$. La dérivée d'un quotient est donnée par la formule :

   $$\left(\dfrac{u}{v}\right)'=\dfrac{u'v-uv'}{v^2}$$

   Donc, pour tout $x>0$ :

   $$f'(x)=\dfrac{2\mathrm{e}^{2x}\times x-\mathrm{e}^{2x}\times1}{x^2}$$

   On met $\mathrm{e}^{2x}$ en facteur :

   $$f'(x)=\dfrac{\mathrm{e}^{2x}(2x-1)}{x^2}.$$
2. **Réponse c) : un minimum en $\dfrac{1}{2}$.**

   Pour tout $x>0$, $\mathrm{e}^{2x}>0$ et $x^2>0$. Donc $f'(x)$ a le signe de $2x-1$ : il est négatif sur $\left]0\,;\,\tfrac{1}{2}\right]$ et positif sur $\left[\tfrac{1}{2}\,;\,+\infty\right[$.

   La fonction $f$ est décroissante, puis croissante : elle admet un minimum en $\dfrac{1}{2}$. Elle n'est donc pas monotone sur $]0\,;\,+\infty[$.
3. **Réponse a) : $+\infty$.**

   Pour tout $x>0$, on fait apparaître $2x$ au dénominateur :

   $$f(x)=2\times\dfrac{\mathrm{e}^{2x}}{2x}$$

   Par croissances comparées, le quotient $\dfrac{\mathrm{e}^X}{X}$ tend vers $+\infty$ quand $X$ tend vers $+\infty$. On prend $X=2x$, qui tend vers $+\infty$ quand $x$ tend vers $+\infty$ :

   $$\lim\limits_{x\to+\infty}\dfrac{\mathrm{e}^{2x}}{2x}=+\infty$$

   On multiplie par $2$, qui est positif :

   $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$

   La réponse d) est impossible : une limite ne dépend pas de $x$.
4. **Réponse b) : convexe sur $]0\,;\,+\infty[$.**

   On utilise l'expression donnée de $f''(x)$. Pour tout $x>0$, $2\mathrm{e}^{2x}>0$ et $x^3>0$. Donc $f''(x)$ a le signe du trinôme $2x^2-2x+1$.

   Son discriminant est $\Delta=(-2)^2-4\times2\times1=-4$. Il est négatif, donc le trinôme garde le signe de son coefficient $2$ : il est strictement positif.

   Ainsi $f''(x)>0$ pour tout $x>0$ : la fonction $f$ est convexe sur $]0\,;\,+\infty[$. Comme $f''$ ne change pas de signe, la courbe n'a pas de point d'inflexion.
