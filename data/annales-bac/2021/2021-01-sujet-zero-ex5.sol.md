1.
   1. À la sortie du four, la baguette est à $225~\text{°C}$, donc $f(0)=225$.
   2. L'équation s'écrit $y'=-6y+150$. Elle est de la forme $y'=ay+b$, avec $a=-6$ et $b=150$.

      On cherche une solution constante, égale à un réel $k$. Sa dérivée est nulle, donc $6k=150$, d'où $k=25$.

      Les solutions de $y'=-6y$ sont les fonctions $t\mapsto C\,\mathrm{e}^{-6t}$, où $C$ est un réel. Les solutions de $y'+6y=150$ sont donc les fonctions :

      $$t\mapsto C\,\mathrm{e}^{-6t}+25,\quad\text{où }C\in\mathbb{R}.$$
   3. La fonction $f$ est une solution de l'équation, donc $f(t)=C\,\mathrm{e}^{-6t}+25$ avec $C$ réel. Or $f(0)=225$ et $f(0)=C\,\mathrm{e}^0+25=C+25$. Donc $C=200$ et, pour tout réel $t\geqslant0$ :

      $$f(t)=200\,\mathrm{e}^{-6t}+25.$$
2. **La température décroît.** Pour tout $t\geqslant0$, $f'(t)=200\times(-6)\,\mathrm{e}^{-6t}=-1\,200\,\mathrm{e}^{-6t}$. Une exponentielle est strictement positive, donc $f'(t)<0$ : la fonction $f$ est strictement décroissante sur $[0\,;\,+\infty[$.

   **Elle se stabilise à la température ambiante.** Quand $t$ tend vers $+\infty,$ $-6t$ tend vers $-\infty,$ donc $\mathrm{e}^{-6t}$ tend vers $0$. On en déduit :

   $$\lim\limits_{t\to+\infty}f(t)=25$$

   C'est la température de la boulangerie, $25~\text{°C}$.

   **Conclusion.** La fonction $f$ fournit un modèle en accord avec les deux observations.
3. La fonction $f$ est continue, car dérivable, et strictement décroissante sur $[0\,;\,+\infty[$. De plus, $f(0)=225$ et $\lim\limits_{t\to+\infty}f(t)=25$.

   Or $40$ appartient à l'intervalle $]25\,;\,225]$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(t)=40$ admet une unique solution dans $[0\,;\,+\infty[$.
4. La fonction $f$ est décroissante, donc $\mathcal{T}_0$ est l'abscisse du point de la courbe d'ordonnée $40$. On lit environ $0{,}43$ heure.

   Or $0{,}43\times60=25{,}8$. Le temps d'attente $\mathcal{T}_0$ est d'environ $26$ minutes.

   *Vérification :* $f(t)=40$ donne $\mathrm{e}^{-6t}=0{,}075$, donc $t=-\dfrac{\ln(0{,}075)}{6}\approx0{,}432$ heure, soit environ $25{,}9$ minutes.
5.
   1. D'après la définition :

      $$\begin{array}{rcl}\mathcal{D}_0&=&f(0)-f\left(\tfrac{1}{60}\right)\\
      &=&225-\left(200\,\mathrm{e}^{-0{,}1}+25\right)\\
      &=&200-200\,\mathrm{e}^{-0{,}1}\end{array}$$

      À la calculatrice, $\mathcal{D}_0\approx19{,}03$. L'écart avec $19$ est inférieur à $0{,}1$ : $19$ est bien une valeur approchée de $\mathcal{D}_0$ à $0{,}1$ près.

      **Interprétation :** pendant la première minute après la sortie du four, la température de la baguette baisse d'environ $19~\text{°C}$.
   2. Soit $n$ un entier naturel. On a $6\times\dfrac{n}{60}=0{,}1n$, donc :

      $$f\left(\dfrac{n}{60}\right)=200\,\mathrm{e}^{-0{,}1n}+25$$

      De même :

      $$f\left(\dfrac{n+1}{60}\right)=200\,\mathrm{e}^{-0{,}1(n+1)}+25$$

      Or $\mathrm{e}^{-0{,}1(n+1)}=\mathrm{e}^{-0{,}1n}\times\mathrm{e}^{-0{,}1}$. Par soustraction, les deux nombres $25$ s'éliminent :

      $$\begin{array}{rcl}\mathcal{D}_n&=&200\,\mathrm{e}^{-0{,}1n}-200\,\mathrm{e}^{-0{,}1n}\,\mathrm{e}^{-0{,}1}\\
      &=&200\,\mathrm{e}^{-0{,}1n}\left(1-\mathrm{e}^{-0{,}1}\right).\end{array}$$

      **Sens de variation.** On a $\mathrm{e}^{-0{,}1n}=\left(\mathrm{e}^{-0{,}1}\right)^n$. La suite $(\mathcal{D}_n)$ est donc géométrique, de raison $q=\mathrm{e}^{-0{,}1}$ et de premier terme $\mathcal{D}_0=200\left(1-\mathrm{e}^{-0{,}1}\right)$. Comme $-0{,}1<0$, on a $0<q<1$, et donc $\mathcal{D}_0>0$. La suite $(\mathcal{D}_n)$ est décroissante.

      **Limite.** Comme $0<q<1$, $\lim\limits_{n\to+\infty}q^n=0$, donc :

      $$\lim\limits_{n\to+\infty}\mathcal{D}_n=0.$$

      **Dans le contexte.** Ce résultat était prévisible : la température de la baguette se stabilise à $25~\text{°C}$, donc elle baisse de moins en moins d'une minute à la suivante, et cette baisse finit par devenir presque nulle.
