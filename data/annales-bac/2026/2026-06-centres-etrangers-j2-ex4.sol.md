**Partie A**

La fonction $f$ est représentée par $\mathcal{C}_1$, sa dérivée $f'$ par $\mathcal{C}_3$ et sa dérivée seconde $f''$ par $\mathcal{C}_2$.

*Vérification :* $\mathcal{C}_1$ monte entre les abscisses $1{,}4$ et $3{,}6$ environ, et descend ailleurs ; c'est bien entre ces abscisses que $\mathcal{C}_3$ est au-dessus de l'axe des abscisses. De même, $\mathcal{C}_3$ monte jusqu'à l'abscisse $2$, puis descend jusqu'à l'abscisse $5$ ; $\mathcal{C}_2$ est bien au-dessus de l'axe avant $2$, et en dessous entre $2$ et $5$.

**Partie B**

1. La fonction $g$ est dérivable sur $\mathbb{R}$ comme produit de fonctions dérivables. Pour tout réel $x$ :

   $$\begin{array}{rcl}g'(x)&=&(2x-3)\,\mathrm{e}^{-x}-\left(x^2-3x\right)\mathrm{e}^{-x}\\
   &=&(2x-3)\,\mathrm{e}^{-x}-g(x)\end{array}$$

   Donc $g'(x)+g(x)=(2x-3)\,\mathrm{e}^{-x}$ : la fonction $g$ est une solution particulière de $(E)$.
2. L'équation s'écrit $y'=-y$. Ses solutions sont les fonctions $x\mapsto k\,\mathrm{e}^{-x}$, où $k$ est un réel.
3. Les solutions de $(E)$ s'obtiennent en ajoutant la solution particulière $g$ aux solutions de l'équation $y'+y=0$. Ce sont les fonctions :

   $$x\mapsto\left(x^2-3x+k\right)\mathrm{e}^{-x},\quad\text{où }k\in\mathbb{R}.$$
4. La fonction $f$ est une solution de $(E)$, donc $f(x)=\left(x^2-3x+k\right)\mathrm{e}^{-x}$ avec $k$ réel. Or $f(0)=k\,\mathrm{e}^0=k$, donc $k=2$ et :

   $$f(x)=\left(x^2-3x+2\right)\mathrm{e}^{-x}.$$

**Partie C**

1. Comme $\mathrm{e}^{-x}>0$ pour tout réel $x$, $f(x)$ a le signe de $x^2-3x+2$. Le discriminant de ce trinôme est $\Delta=(-3)^2-4\times1\times2=1$. Ses racines sont :

   $$\dfrac{3-1}{2}=1\quad\text{et}\quad\dfrac{3+1}{2}=2$$

   Le coefficient de $x^2$ est positif : le trinôme est négatif entre ses racines, positif à l'extérieur.

   ```variation
   variable: x
   domain: -inf, 1, 2, +inf

   sign: f(x)
     -inf,1: +
     1: z
     1,2: -
     2: z
     2,+inf: +
   ```
2.
   1. Pour $x\neq0$, on factorise le trinôme par $x^2$ :

      $$x^2-3x+2=x^2\left(1-\dfrac{3}{x}+\dfrac{2}{x^2}\right)$$

      La parenthèse a pour limite $1$ en $-\infty$, donc $\lim\limits_{x\to-\infty}\left(x^2-3x+2\right)=+\infty$. De plus, $\lim\limits_{x\to-\infty}\mathrm{e}^{-x}=+\infty$. Par produit :

      $$\lim\limits_{x\to-\infty}f(x)=+\infty.$$
   2. Pour tout réel $x$ :

      $$f(x)=x^2\,\mathrm{e}^{-x}-3x\,\mathrm{e}^{-x}+2\,\mathrm{e}^{-x}$$

      Par croissances comparées, $\lim\limits_{x\to+\infty}x^2\,\mathrm{e}^{-x}=0$ et $\lim\limits_{x\to+\infty}x\,\mathrm{e}^{-x}=0$. De plus, $\lim\limits_{x\to+\infty}\mathrm{e}^{-x}=0$. Par somme :

      $$\lim\limits_{x\to+\infty}f(x)=0.$$
3.
   1. **Première intégration par parties.** On pose, pour $x$ dans $[0\,;\,1]$ :

      $$u(x)=x^2-3x+2\quad\text{et}\quad v'(x)=\mathrm{e}^{-x}$$

      ce qui donne $u'(x)=2x-3$ et $v(x)=-\mathrm{e}^{-x}$. Ces fonctions sont dérivables, et leurs dérivées sont continues sur $[0\,;\,1]$. Donc :

      $$\begin{array}{l}I=\,\Big[-\left(x^2-3x+2\right)\mathrm{e}^{-x}\Big]_0^1\\
      \;\\
      \quad+\displaystyle\int_0^1(2x-3)\,\mathrm{e}^{-x}\,\mathrm{d}x\end{array}$$

      Le crochet vaut $0-(-2)=2$. On note $J$ la dernière intégrale : $I=2+J$.

      **Seconde intégration par parties.** Pour calculer $J$, on pose :

      $$u(x)=2x-3\quad\text{et}\quad v'(x)=\mathrm{e}^{-x}$$

      ce qui donne $u'(x)=2$ et $v(x)=-\mathrm{e}^{-x}$. Les hypothèses sont encore vérifiées, donc :

      $$\begin{array}{l}J=\,\Big[-(2x-3)\,\mathrm{e}^{-x}\Big]_0^1\\
      \;\\
      \quad+\displaystyle\int_0^12\,\mathrm{e}^{-x}\,\mathrm{d}x\end{array}$$

      Le crochet vaut $\mathrm{e}^{-1}-3$. Une primitive de $x\mapsto2\,\mathrm{e}^{-x}$ est $x\mapsto-2\,\mathrm{e}^{-x}$, donc la dernière intégrale vaut $-2\,\mathrm{e}^{-1}+2$. On obtient :

      $$J=\mathrm{e}^{-1}-3-2\,\mathrm{e}^{-1}+2=-1-\mathrm{e}^{-1}$$

      **Conclusion.** On remplace $J$ dans $I=2+J$ :

      $$I=2-1-\mathrm{e}^{-1}=1-\dfrac{1}{\mathrm{e}}.$$
   2. D'après la question 1, la fonction $f$ est positive sur $[0\,;\,1]$, et elle est continue. L'intégrale $I$ est donc une aire.

      Le domaine délimité par la courbe $\mathcal{C}_f$, l'axe des abscisses et les droites d'équations $x=0$ et $x=1$ a pour aire $1-\dfrac{1}{\mathrm{e}}$ unité d'aire, soit environ $0{,}63$.

**Partie D**

1. La fonction $f$ est solution de $(E)$, donc $f'(x)=(2x-3)\,\mathrm{e}^{-x}-f(x)$. Pour tout réel $x$ :

   $$\begin{array}{rcl}f'(x)&=&\left(2x-3-x^2+3x-2\right)\mathrm{e}^{-x}\\
   &=&\left(-x^2+5x-5\right)\mathrm{e}^{-x}\end{array}$$

   La tangente $(T_a)$ a pour équation $y=f'(a)(x-a)+f(a)$. Son point d'intersection avec l'axe des ordonnées a pour abscisse $0$, donc pour ordonnée $f(a)-a\,f'(a)$ :

   $$\begin{array}{l}f(a)-a\,f'(a)\\
   =\left(a^2-3a+2\right)\mathrm{e}^{-a}\\
   \quad-\;a\left(-a^2+5a-5\right)\mathrm{e}^{-a}\\
   =\left(a^2-3a+2+a^3-5a^2+5a\right)\mathrm{e}^{-a}\\
   =\left(a^3-4a^2+2a+2\right)\mathrm{e}^{-a}.\end{array}$$
2. **Étape 1 : traduire le problème par une équation.** La tangente $(T_a)$ passe par l'origine si et seulement si elle coupe l'axe des ordonnées au point d'ordonnée $0$. Comme $\mathrm{e}^{-a}$ n'est jamais nul, cela équivaut à :

   $$a^3-4a^2+2a+2=0$$

   **Étape 2 : étudier une fonction.** Soit $p$ la fonction définie sur $\mathbb{R}$ par $p(a)=a^3-4a^2+2a+2$. Elle est dérivable et $p'(a)=3a^2-8a+2$. Le discriminant de ce trinôme est $\Delta=(-8)^2-4\times3\times2=40$. Comme $\sqrt{40}=2\sqrt{10}$, ses racines sont :

   $$a_1=\dfrac{4-\sqrt{10}}{3}\quad\text{et}\quad a_2=\dfrac{4+\sqrt{10}}{3}$$

   avec $a_1\approx0{,}28$ et $a_2\approx2{,}39$. Le coefficient de $a^2$ est positif : $p'(a)$ est négatif entre les racines, positif à l'extérieur.

   Pour $a\neq0$, on écrit :

   $$p(a)=a^3\left(1-\dfrac{4}{a}+\dfrac{2}{a^2}+\dfrac{2}{a^3}\right)$$

   La parenthèse a pour limite $1$ en $-\infty$ et en $+\infty$ : $p$ a donc les mêmes limites que $a\mapsto a^3$.

   ```variation
   variable: a
   domain: -inf, a_1, a_2, +inf

   sign: p'(a)
     -inf,a_1: +
     a_1: z
     a_1,a_2: -
     a_2: z
     a_2,+inf: +

   variation: p(a)
     -inf: -inf, bottom
     a_1: p(a_1), top
     a_2: p(a_2), bottom
     +inf: +inf, top
   ```

   À la calculatrice, $p(a_1)\approx2{,}27$ et $p(a_2)\approx-2{,}42$.

   **Étape 3 : compter les solutions.** La fonction $p$ est continue. Elle est strictement croissante sur $]{-}\infty\,;\,a_1]$, strictement décroissante sur $[a_1\,;\,a_2]$ et strictement croissante sur $[a_2\,;\,+\infty[$. Sur chacun de ces trois intervalles, elle change de signe. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $p(a)=0$ a exactement une solution dans chacun d'eux.

   Elle a donc trois solutions, distinctes car $p(a_1)$ et $p(a_2)$ ne sont pas nuls. À la calculatrice, elles valent environ $-0{,}48$, $1{,}31$ et $3{,}17$.

   **Étape 4 : conclure.** Deux points de contact différents pourraient donner la même droite. Ce n'est pas le cas ici : les coefficients directeurs $f'(a)$ correspondants valent environ $-12{,}36$, $-0{,}04$ et $0{,}03$. Ils sont différents, donc les trois tangentes aussi.

   Il y a exactement **trois** tangentes à la courbe $\mathcal{C}_f$ passant par l'origine du repère.
