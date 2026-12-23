**Partie A**

1. Il y a 60 choix pour $a$. Le tirage est sans remise, donc il reste 59 choix pour $c$. D'après le principe multiplicatif, on peut obtenir $60\times59=3\,540$ couples différents.
2. L'entier $a$ n'est pas nul, donc l'équation $ax^2+2x+c=0$ est du second degré. Son discriminant est :

   $$\Delta=2^2-4ac=4(1-ac)$$

   L'équation possède deux solutions réelles distinctes si, et seulement si, $\Delta>0$, c'est-à-dire $1-ac>0$, soit $ac<1$.
3. L'évènement $\overline{M}$ est réalisé lorsque $ac\geqslant1$. Or $a$ et $c$ sont des entiers non nuls, donc $ac$ est un entier non nul : la condition $ac\geqslant1$ signifie que $ac$ est positif, c'est-à-dire que $a$ et $c$ sont de même signe.

   - **$a$ et $c$ positifs :** 30 choix pour $a$, puis 29 pour $c$, soit $30\times29=870$ couples.
   - **$a$ et $c$ négatifs :** de même, 870 couples.

   L'évènement $\overline{M}$ comporte donc $870+870=1\,740$ issues.
4. Les $3\,540$ couples sont équiprobables. On passe par l'évènement contraire :

   $$P(M)=1-P\left(\overline{M}\right)=1-\dfrac{1\,740}{3\,540}\approx0{,}51.$$

**Partie B**

1. L'équation s'écrit $y'=-10y$. Ses solutions sont les fonctions $x\mapsto C\,\mathrm{e}^{-10x}$, où $C$ est un réel.
2. On dérive un produit. Pour tout réel $x$ :

   $$\begin{array}{rcl}f'(x)&=&(12x+2)\,\mathrm{e}^{-5x+1}\\
   &&-\,5\left(6x^2+2x-2\right)\mathrm{e}^{-5x+1}\\
   &=&\left(-30x^2+2x+12\right)\mathrm{e}^{-5x+1}\end{array}$$

   D'autre part, $10f(x)=\left(60x^2+20x-20\right)\mathrm{e}^{-5x+1}$. La somme est donc :

   $$f'(x)+10f(x)=\left(30x^2+22x-8\right)\mathrm{e}^{-5x+1}$$

   Donc $f$ est une solution particulière de $(E)$.
3. Les solutions de $(E)$ s'obtiennent en ajoutant la solution particulière $f$ aux solutions de l'équation $y'+10y=0$. Ce sont les fonctions :

   $$x\mapsto\left(6x^2+2x-2\right)\mathrm{e}^{-5x+1}+C\,\mathrm{e}^{-10x}$$

   où $C$ est un réel.

**Partie C**

1. Pour tout réel $x$ non nul, on factorise par le terme de plus haut degré :

   $$6x^2+2x-2=x^2\left(6+\dfrac{2}{x}-\dfrac{2}{x^2}\right)$$

   La parenthèse tend vers $6$ et $x^2$ tend vers $+\infty$ quand $x$ tend vers $-\infty$. Donc $\lim\limits_{x\to-\infty}\left(6x^2+2x-2\right)=+\infty$.

   De plus, $\lim\limits_{x\to-\infty}(-5x+1)=+\infty$, donc $\lim\limits_{x\to-\infty}\mathrm{e}^{-5x+1}=+\infty$ par composition. Par produit :

   $$\lim\limits_{x\to-\infty}f(x)=+\infty.$$
2. Les abscisses des points d'intersection de $\mathcal{C}_f$ et de l'axe des abscisses sont les solutions de l'équation $f(x)=0$. Comme $\mathrm{e}^{-5x+1}$ n'est jamais nul, elle équivaut à :

   $$6x^2+2x-2=0$$

   C'est une équation de la forme $ax^2+2x+c=0$, avec $a=6$ et $c=-2$. Ici $ac=-12$, donc $ac<1$. D'après la question 2 de la partie A, l'équation possède deux solutions réelles distinctes : $\mathcal{C}_f$ coupe l'axe des abscisses en deux points.
3. La courbe $\mathcal{C}_f$ a une tangente horizontale au point d'abscisse $x$ lorsque $f'(x)=0$. D'après la partie B, $f'(x)=\left(-30x^2+2x+12\right)\mathrm{e}^{-5x+1}$. Comme $\mathrm{e}^{-5x+1}$ n'est jamais nul, l'équation $f'(x)=0$ équivaut à :

   $$-30x^2+2x+12=0$$

   Elle est de la forme $ax^2+2x+c=0$, avec $a=-30$ et $c=12$. Ici $ac=-360$, donc $ac<1$ : l'équation possède deux solutions réelles distinctes. La courbe $\mathcal{C}_f$ possède donc deux tangentes horizontales.
4. Comme $\mathrm{e}^{-5x+1}>0$, $f'(x)$ a le signe du trinôme $-30x^2+2x+12$. Son discriminant est $\Delta=2^2-4\times(-30)\times12=1\,444=38^2$. Ses racines sont $\dfrac{-2+38}{-60}=-\dfrac{3}{5}$ et $\dfrac{-2-38}{-60}=\dfrac{2}{3}$.

   Le coefficient de $x^2$ est négatif : le trinôme est positif entre ses racines, négatif à l'extérieur.

   ```variation
   variable: x
   domain: -inf, -\dfrac{3}{5}, \dfrac{2}{3}, +inf

   sign: f'(x)
     -inf,-\dfrac{3}{5}: -
     -\dfrac{3}{5}: z
     -\dfrac{3}{5},\dfrac{2}{3}: +
     \dfrac{2}{3}: z
     \dfrac{2}{3},+inf: -

   variation: f(x)
     -inf: +inf, top
     -\dfrac{3}{5}: y_1, bottom
     \dfrac{2}{3}: y_2, top
     +inf: 0, bottom
   ```

   On a noté $y_1$ et $y_2$ les valeurs de $f$ en $-\dfrac{3}{5}$ et en $\dfrac{2}{3}$ :

   - $y_1=\left(\dfrac{54}{25}-\dfrac{6}{5}-2\right)\mathrm{e}^{4}=-\dfrac{26}{25}\,\mathrm{e}^{4}\approx-56{,}8$ ;
   - $y_2=\left(\dfrac{8}{3}+\dfrac{4}{3}-2\right)\mathrm{e}^{-\frac{7}{3}}=2\,\mathrm{e}^{-\frac{7}{3}}\approx0{,}19$.
5. On étudie l'équation $f(x)=1$ sur deux intervalles.

   **Sur $\left]-\infty\,;\,-\dfrac{3}{5}\right]$.** La fonction $f$ est continue, car dérivable, et strictement décroissante. De plus, $\lim\limits_{x\to-\infty}f(x)=+\infty$ et $f\left(-\dfrac{3}{5}\right)\approx-56{,}8$, et $1$ est supérieur à cette valeur. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=1$ a une unique solution sur cet intervalle.

   **Sur $\left[-\dfrac{3}{5}\,;\,+\infty\right[$.** D'après le tableau, le maximum de $f$ sur cet intervalle est $f\left(\dfrac{2}{3}\right)\approx0{,}19$, inférieur à $1$. L'équation n'a pas de solution sur cet intervalle.

   L'équation $f(x)=1$ a donc **une seule solution** dans $\mathbb{R}$.
6.
   1. La fonction $F$ est dérivable sur $\mathbb{R}$. On dérive un produit. Pour tout réel $x$, $F'(x)$ est le produit de $\mathrm{e}^{-5x+1}$ par :

      $$-\dfrac{12}{5}x-\dfrac{22}{25}-5\left(-\dfrac{6}{5}x^2-\dfrac{22}{25}x+\dfrac{28}{125}\right)$$

      On développe :

      $$6x^2+\left(-\dfrac{12}{5}+\dfrac{22}{5}\right)x-\dfrac{22}{25}-\dfrac{28}{25}$$

      Cette expression est égale à $6x^2+2x-2.$ Donc $F'(x)=f(x)$ : $F$ est une primitive de $f$ sur $\mathbb{R}$.
   2. Soit $m>0{,}2$. Comme $F$ est une primitive de $f$, $I_m=F(m)-F(0{,}2)$. Or :

      $$-\dfrac{6}{5}\times0{,}2^2-\dfrac{22}{25}\times0{,}2+\dfrac{28}{125}=0$$

      car $-0{,}048-0{,}176+0{,}224=0$. Donc $F(0{,}2)=0$ et $I_m=F(m)$.

      L'exponentielle n'est jamais nulle, donc $I_m=0$ équivaut à :

      $$-\dfrac{6}{5}m^2-\dfrac{22}{25}m+\dfrac{28}{125}=0$$

      On multiplie par $-\dfrac{125}{2}$ :

      $$75m^2+55m-14=0$$

      Le discriminant est $\Delta=55^2+4\times75\times14=7\,225=85^2$. Les solutions sont $\dfrac{-55+85}{150}=0{,}2$ et $\dfrac{-55-85}{150}=-\dfrac{14}{15}$. Aucune n'est strictement supérieure à $0{,}2$.

      **Il n'existe donc aucune valeur de $m$ pour laquelle $I_m=0$.**

      **Interprétation graphique.** On note $\beta\approx0{,}43$ la solution positive de $f(x)=0$. À partir de $0{,}2$, la courbe $\mathcal{C}_f$ est d'abord sous l'axe des abscisses, jusqu'à $\beta$, puis au-dessus. L'intégrale $I_m$ est la différence entre l'aire située au-dessus de l'axe et l'aire située en dessous, entre les droites d'équation $x=0{,}2$ et $x=m$. Dire que $I_m$ n'est jamais nulle signifie que ces deux aires ne sont jamais égales : l'aire du dessus ne compense jamais celle du dessous.
