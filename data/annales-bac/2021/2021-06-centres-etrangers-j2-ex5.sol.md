**Partie A**

1. La courbe $\mathcal{C}$ coupe l'axe des ordonnées au point de coordonnées $(0\,;\,3)$, donc $f(0)=3$.

   Le nombre $f'(0)$ est le coefficient directeur de la tangente $(T)$. Cette droite passe par les points de coordonnées $(0\,;\,3)$ et $(1\,;\,1)$, donc :

   $$f'(0)=\dfrac{1-3}{1-0}=-2.$$
2. On remplace $x$ par $0$ dans l'expression de $f(x)$ :

   $$f(0)=\mathrm{e}^0+a\times0+b\,\mathrm{e}^0=1+b$$

   Or $f(0)=3$, donc $1+b=3$ et $b=2$.
3.
   1. La dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$. Donc, pour tout réel $x$ :

      $$f'(x)=\mathrm{e}^x+a-b\,\mathrm{e}^{-x}$$

      Avec $b=2$, on obtient $f'(x)=\mathrm{e}^x+a-2\mathrm{e}^{-x}$.
   2. On remplace $x$ par $0$ :

      $$f'(0)=1+a-2=a-1.$$
   3. Or $f'(0)=-2$, donc $a-1=-2$ et $a=-1$. Avec $b=2$, on obtient, pour tout réel $x$ :

      $$f(x)=\mathrm{e}^x-x+2\mathrm{e}^{-x}.$$
4.
   1. La fonction $g$ est dérivable sur $\mathbb{R}$ comme somme de fonctions dérivables. Pour tout réel $x$ :

      $$g'(x)=\mathrm{e}^x-1-2\mathrm{e}^{-x}$$

      On ajoute $g(x)=\mathrm{e}^x-x+2\mathrm{e}^{-x}$. Les termes en $\mathrm{e}^{-x}$ s'annulent :

      $$g'(x)+g(x)=2\mathrm{e}^x-x-1$$

      Donc $g$ est solution de l'équation $(E)$.
   2. L'équation $y'+y=0$ s'écrit $y'=-y$. Ses solutions sont les fonctions $x\mapsto C\,\mathrm{e}^{-x}$, où $C$ est un réel.
   3. Les solutions de $(E)$ s'obtiennent en ajoutant la solution particulière $g$ aux solutions de l'équation $y'+y=0$. Ce sont les fonctions définies sur $\mathbb{R}$ par :

      $$x\mapsto\mathrm{e}^x-x+2\mathrm{e}^{-x}+C\,\mathrm{e}^{-x}$$

      c'est-à-dire $x\mapsto\mathrm{e}^x-x+(2+C)\,\mathrm{e}^{-x}$, où $C$ est un réel.

**Partie B**

1. Soit $x$ un réel. On développe le membre de droite, en utilisant $\mathrm{e}^x\times\mathrm{e}^x=\mathrm{e}^{2x}$ :

   $$\begin{array}{l}\left(\mathrm{e}^x-2\right)\left(\mathrm{e}^x+1\right)\\
   \quad=\mathrm{e}^{2x}+\mathrm{e}^x-2\mathrm{e}^x-2\\
   \quad=\mathrm{e}^{2x}-\mathrm{e}^x-2.\end{array}$$
2. Pour tout réel $x$, $g'(x)=\mathrm{e}^x-1-2\mathrm{e}^{-x}$. On met $\mathrm{e}^{-x}$ en facteur, en remarquant que $\mathrm{e}^{-x}\times\mathrm{e}^{2x}=\mathrm{e}^x$ et $\mathrm{e}^{-x}\times\mathrm{e}^x=1$ :

   $$g'(x)=\mathrm{e}^{-x}\left(\mathrm{e}^{2x}-\mathrm{e}^x-2\right)$$

   D'après la question précédente :

   $$g'(x)=\mathrm{e}^{-x}\left(\mathrm{e}^x-2\right)\left(\mathrm{e}^x+1\right).$$
3. Soit $x\in[1\,;\,+\infty[$. On étudie le signe de chaque facteur de $g'(x)$. Une exponentielle est strictement positive, donc $\mathrm{e}^{-x}>0$ et $\mathrm{e}^x+1>0$. De plus, on a admis que $\mathrm{e}^x-2>0$.

   Par produit, $g'(x)>0$ pour tout $x\in[1\,;\,+\infty[$. La fonction $g$ est donc strictement croissante sur $[1\,;\,+\infty[$.
