*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse c) : $y=-2$.**

   On met $x^2$ en facteur au numérateur et au dénominateur. Pour tout réel $x$ non nul :

   $$f(x)=\dfrac{-2+\tfrac{3}{x}-\tfrac{1}{x^2}}{1+\tfrac{1}{x^2}}$$

   Quand $x$ tend vers $+\infty$, le numérateur tend vers $-2$ et le dénominateur vers $1$. Donc $\lim\limits_{x\to+\infty}f(x)=-2$ : la droite d'équation $y=-2$ est asymptote à la courbe.

   La fonction $f$ est continue sur $\mathbb{R}$ : sa courbe n'a pas d'asymptote verticale, ce qui élimine la réponse a). En $-\infty$, la limite est aussi $-2$.
2. **Réponse d) : $F(x)=\dfrac{1}{2}\,\mathrm{e}^{x^2}+\dfrac{1}{2}$.**

   On écrit $f(x)=\dfrac{1}{2}\times2x\,\mathrm{e}^{x^2}$. On reconnaît la forme $u'\,\mathrm{e}^u$, avec $u(x)=x^2$. Les primitives de $f$ sont donc de la forme :

   $$F(x)=\dfrac{1}{2}\,\mathrm{e}^{x^2}+C,\quad\text{où }C\in\mathbb{R}$$

   La condition $F(0)=1$ donne $\dfrac{1}{2}+C=1$, donc $C=\dfrac{1}{2}$.
3. **Réponse c) : convexe sur $[0\,;\,2]$.**

   Une fonction dérivable est convexe sur un intervalle lorsque sa dérivée est croissante sur cet intervalle. Or la courbe donnée est celle de $f'$ : elle monte entre $0$ et $2$. Donc $f$ est convexe sur $[0\,;\,2]$.

   La courbe de $f'$ monte encore un peu après $2$, puis redescend. La fonction $f'$ n'est donc monotone ni sur $]0\,;\,+\infty[$, ni sur $[2\,;\,+\infty[$ : les autres réponses sont fausses.
4. **Réponse a) : elles sont toutes croissantes.**

   Soit $F$ une primitive de $f$ : $F'=f$. Une exponentielle est strictement positive, donc $f(x)=3\,\mathrm{e}^{-x^2}+2>0$ pour tout réel $x$. La dérivée de $F$ est strictement positive sur $\mathbb{R},$ donc $F$ est croissante sur $\mathbb{R}$. C'est vrai pour toutes les primitives de $f$.
5. **Réponse d) : $0$.**

   On met $x^2$ en facteur au dénominateur. Pour tout $x>0$ :

   $$f(x)=\dfrac{\ln x}{x^2}\times\dfrac{2}{3+\tfrac{1}{x^2}}$$

   Par croissances comparées, $\lim\limits_{x\to+\infty}\dfrac{\ln x}{x^2}=0$. Le second facteur tend vers $\dfrac{2}{3}$. Par produit, $\lim\limits_{x\to+\infty}f(x)=0$.
6. **Réponse c) : une seule solution.**

   Comme $\mathrm{e}^{2x}=\left(\mathrm{e}^x\right)^2$, on pose $X=\mathrm{e}^x$. L'équation devient :

   $$X^2+X-12=0$$

   Son discriminant est $\Delta=1^2-4\times1\times(-12)=49$. Ses solutions sont $X_1=\dfrac{-1-7}{2}=-4$ et $X_2=\dfrac{-1+7}{2}=3$.

   L'équation $\mathrm{e}^x=-4$ n'a pas de solution, car une exponentielle est strictement positive. L'équation $\mathrm{e}^x=3$ a une unique solution : $x=\ln3$.
