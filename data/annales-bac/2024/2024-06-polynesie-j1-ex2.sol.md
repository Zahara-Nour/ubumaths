**Partie A**

1. L'équation $(E)$ s'écrit $y'=-0{,}02y+m$. Elle est de la forme $y'=ay+b$ avec $a=-0{,}02$ et $b=m$.

   On cherche d'abord une solution constante $y=c$. Sa dérivée est nulle, donc $0{,}02c=m$, d'où :

   $$c=\dfrac{m}{0{,}02}=50m$$

   Les solutions de l'équation $y'=-0{,}02y$ sont les fonctions $t\mapsto k\,\mathrm{e}^{-0{,}02t}$, où $k$ est un réel. Les solutions de $(E)$ s'obtiennent en leur ajoutant la solution constante. Ce sont les fonctions :

   $$t\mapsto k\,\mathrm{e}^{-0{,}02t}+50m,\quad\text{où }k\in\mathbb{R}.$$

   C'est bien ce qu'affiche le logiciel.
2. La fonction $f$ est une solution de $(E)$, donc il existe un réel $k$ tel que $f(t)=k\,\mathrm{e}^{-0{,}02t}+50m$.

   Comme $\lim\limits_{t\to+\infty}(-0{,}02t)=-\infty$ et $\lim\limits_{X\to-\infty}\mathrm{e}^X=0$, on a $\lim\limits_{t\to+\infty}\mathrm{e}^{-0{,}02t}=0$. Par produit et somme :

   $$\lim\limits_{t\to+\infty}f(t)=50m$$

   Or cette limite est égale à $30$. Donc $50m=30$, d'où $m=\dfrac{30}{50}=0{,}6$.
3. D'après la question précédente, $f(t)=k\,\mathrm{e}^{-0{,}02t}+30$. La condition initiale donne :

   $$f(0)=k\,\mathrm{e}^0+30=k+30=210$$

   Donc $k=180$. Pour tout réel $t\geqslant0$ :

   $$f(t)=180\,\mathrm{e}^{-0{,}02t}+30.$$

**Partie B**

1.
   1. On cherche l'abscisse du point de la courbe d'ordonnée $50$. On lit $T\approx110$ secondes.
   2. On résout l'inéquation $f(t)<50$, en utilisant la croissance de la fonction $\ln$ :

      $$\begin{array}{rcl}f(t)<50&\iff&180\,\mathrm{e}^{-0{,}02t}<20\\
      &\iff&\mathrm{e}^{-0{,}02t}<\tfrac{1}{9}\\
      &\iff&-0{,}02t<-\ln(9)\\
      &\iff&t>50\ln(9)\end{array}$$

      Le sens change à la dernière ligne, car on divise par $-0{,}02$, qui est négatif.

      La température devient inférieure à $50~\text{°C}$ juste après l'instant :

      $$T=50\ln(9)=100\ln(3)$$

      À la calculatrice, $T\approx109{,}9$ secondes, ce qui confirme la lecture graphique.
2. La valeur moyenne de $f$ sur l'intervalle $[0\,;\,100]$ est le nombre :

   $$V=\dfrac{1}{100}\displaystyle\int_0^{100}f(t)\,\mathrm{d}t$$

   Une primitive de $t\mapsto\mathrm{e}^{-0{,}02t}$ est $t\mapsto-50\,\mathrm{e}^{-0{,}02t}$, car $\dfrac{1}{-0{,}02}=-50$. Une primitive de $f$ est donc la fonction $F$ définie par :

   $$F(t)=-9\,000\,\mathrm{e}^{-0{,}02t}+30t$$

   On calcule $F(100)=-9\,000\,\mathrm{e}^{-2}+3\,000$ et $F(0)=-9\,000$. Donc :

   $$\begin{array}{rcl}\displaystyle\int_0^{100}f(t)\,\mathrm{d}t&=&F(100)-F(0)\\
   &=&12\,000-9\,000\,\mathrm{e}^{-2}\end{array}$$

   On divise par $100$ :

   $$V=120-90\,\mathrm{e}^{-2}\approx107{,}8$$

   Sur les $100$ premières secondes, la température moyenne du matériau est d'environ $107{,}8~\text{°C}$.
