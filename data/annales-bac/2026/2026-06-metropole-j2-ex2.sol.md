**Partie A**

1. On utilise la relation de récurrence :

   $$V_1=0{,}995\times0+6=6$$

   puis

   $$V_2=0{,}995\times6+6=11{,}97.$$
2. La variable `v` part de $V_0=0$. À chaque tour de boucle, elle prend la valeur du terme suivant. Après $n$ tours, elle contient $V_n$.

   ```python
   def volume(n):
       v = 0
       for k in range(n):
           v = 0.995*v + 6
       return v
   ```
3. On note $\mathcal{P}(n)$ la propriété : $V_n\leqslant V_{n+1}\leqslant1\,200$.
   - **Initialisation.** $V_0=0$ et $V_1=6$. Comme $0\leqslant6\leqslant1\,200$, $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $V_n\leqslant V_{n+1}\leqslant1\,200$. On multiplie par $0{,}995$, qui est positif, puis on ajoute $6$. L'ordre ne change pas, et on obtient d'une part :

     $$0{,}995\,V_n+6\leqslant0{,}995\,V_{n+1}+6$$

     c'est-à-dire $V_{n+1}\leqslant V_{n+2}$, et d'autre part :

     $$0{,}995\,V_{n+1}+6\leqslant0{,}995\times1\,200+6$$

     c'est-à-dire $V_{n+2}\leqslant1\,200$, car $0{,}995\times1\,200+6=1\,194+6=1\,200$. Donc $V_{n+1}\leqslant V_{n+2}\leqslant1\,200$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $V_n\leqslant V_{n+1}\leqslant1\,200$.
4. D'après la question précédente, la suite $(V_n)$ est croissante et majorée par $1\,200$. D'après le théorème de convergence des suites monotones, elle converge vers un réel $\ell$.

   La suite $(V_{n+1})$ converge aussi vers $\ell$, et $(0{,}995\,V_n+6)$ converge vers $0{,}995\,\ell+6$. Par unicité de la limite :

   $$\begin{array}{rcl}\ell=0{,}995\,\ell+6&\iff&0{,}005\,\ell=6\\
   &\iff&\ell=1\,200\end{array}$$

   La suite $(V_n)$ converge vers $1\,200$.

**Partie B**

1.
   1. L'équation $(E)$ est de la forme $y'=ay+b$, avec $a=-0{,}005$ et $b=6$.

      On cherche la solution constante : $0=-0{,}005\,y+6$ donne $y=\dfrac{6}{0{,}005}=1\,200$.

      Les solutions de $(E)$ sont donc les fonctions $t\mapsto C\,\mathrm{e}^{-0{,}005\,t}+1\,200$, où $C$ est un réel.
   2. La fonction $v$ est une solution de $(E)$ : il existe un réel $C$ tel que $v(t)=C\,\mathrm{e}^{-0{,}005\,t}+1\,200$ pour tout $t\geqslant0$.

      Or $v(0)=0$ et $v(0)=C+1\,200$. Donc $C=-1\,200$ et, pour tout $t\geqslant0$ :

      $$\begin{array}{rcl}v(t)&=&-1\,200\,\mathrm{e}^{-0{,}005\,t}+1\,200\\
      &=&1\,200\left(1-\mathrm{e}^{-0{,}005\,t}\right)\end{array}$$
   3. Comme $\lim\limits_{t\to+\infty}(-0{,}005\,t)=-\infty$, on a $\lim\limits_{t\to+\infty}\mathrm{e}^{-0{,}005\,t}=0$. Par opérations sur les limites :

      $$\lim\limits_{t\to+\infty}v(t)=1\,200.$$
   4. Pour tout $t\geqslant0$ :

      $$v'(t)=1\,200\times0{,}005\,\mathrm{e}^{-0{,}005\,t}=6\,\mathrm{e}^{-0{,}005\,t}$$

      Une exponentielle est strictement positive, donc $v'(t)>0$ : la fonction $v$ est strictement croissante sur $[0\,;\,+\infty[$.
2. On calcule 5 % du volume du bassin :

   $$0{,}05\times30\,000=1\,500$$

   Pour tout $t\geqslant0$, $\mathrm{e}^{-0{,}005\,t}>0$, donc $1-\mathrm{e}^{-0{,}005\,t}<1$ et $v(t)<1\,200$.

   Selon ce modèle, le volume de la substance polluante reste inférieur à $1\,200$ litres. Il n'atteint jamais $1\,500$ litres : le propriétaire n'aura pas à procéder à ce nettoyage.
3. On cherche les instants $t$ pour lesquels $v(t)>50$. On isole d'abord l'exponentielle :

   $$\begin{array}{rcl}v(t)>50&\iff&1-\mathrm{e}^{-0{,}005\,t}>\tfrac{50}{1\,200}\\
   &\iff&\mathrm{e}^{-0{,}005\,t}<\tfrac{23}{24}\end{array}$$

   car $\dfrac{50}{1\,200}=\dfrac{1}{24}$. La fonction $\ln$ est strictement croissante, donc cette inégalité équivaut à :

   $$-0{,}005\,t<\ln\left(\dfrac{23}{24}\right)$$

   On divise par $-0{,}005$, qui est négatif : le sens change. Comme $\dfrac{1}{0{,}005}=200$, on obtient :

   $$t>-200\ln\left(\dfrac{23}{24}\right)$$

   La valeur exacte de l'instant cherché est $-200\ln\left(\dfrac{23}{24}\right)$ heures, c'est-à-dire $200\ln\left(\dfrac{24}{23}\right)$ heures.

   À la calculatrice, cet instant vaut environ $8{,}512$ heures. Or $0{,}512\times60\approx30{,}7$. Le volume dépasse donc 50 litres au bout d'environ 8 heures et 31 minutes.
