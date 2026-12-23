**Partie A**

1. La fonction $u$ est dérivable sur $\mathbb{R}$ comme produit de fonctions dérivables. Pour tout réel $t$ :

   $$u'(t)=\mathrm{e}^{-0{,}4t}-0{,}4t\,\mathrm{e}^{-0{,}4t}=\mathrm{e}^{-0{,}4t}-0{,}4\,u(t)$$

   Donc $u'(t)+0{,}4\,u(t)=\mathrm{e}^{-0{,}4t}$ : $u$ est solution de $(E)$.
2.
   1. On suppose que $g$ est solution de $(H)$ : $g'(t)+0{,}4\,g(t)=0$ pour tout réel $t$.

      Comme $g=f-u$, on a $f=g+u$ et $f'=g'+u'$. Pour tout réel $t$ :

      $$\begin{array}{rcl}f'(t)+0{,}4f(t)&=&g'(t)+0{,}4\,g(t)\\
      &&+\,u'(t)+0{,}4\,u(t)\\
      &=&0+\mathrm{e}^{-0{,}4t}\\
      &=&\mathrm{e}^{-0{,}4t}\end{array}$$

      La fonction $f$ est donc solution de $(E)$.
   2. L'équation $(H)$ s'écrit $y'=-0{,}4y$. Ses solutions sont les fonctions $t\mapsto C\,\mathrm{e}^{-0{,}4t}$, où $C$ est un réel.
   3. D'après la question a) et sa réciproque, $f$ est solution de $(E)$ si et seulement si $f-u$ est solution de $(H)$, c'est-à-dire si et seulement si $f(t)-u(t)=C\,\mathrm{e}^{-0{,}4t}$ avec $C$ réel.

      Les solutions de $(E)$ sont donc les fonctions :

      $$t\mapsto(t+C)\,\mathrm{e}^{-0{,}4t},\quad\text{où }C\in\mathbb{R}.$$
   4. On a $f(t)=(t+C)\,\mathrm{e}^{-0{,}4t}$, donc $f(0)=C\,\mathrm{e}^0=C$. La condition $f(0)=1$ donne $C=1$ :

      $$f(t)=(t+1)\,\mathrm{e}^{-0{,}4t}.$$

**Partie B**

1.
   1. La fonction $f$ est dérivable sur $[0\,;\,6]$ comme produit de fonctions dérivables. Pour tout $t\in[0\,;\,6]$ :

      $$\begin{array}{rcl}f'(t)&=&\mathrm{e}^{-0{,}4t}-0{,}4(t+1)\,\mathrm{e}^{-0{,}4t}\\
      &=&(1-0{,}4t-0{,}4)\,\mathrm{e}^{-0{,}4t}\\
      &=&(-0{,}4t+0{,}6)\,\mathrm{e}^{-0{,}4t}.\end{array}$$
   2. Comme $\mathrm{e}^{-0{,}4t}>0$, $f'(t)$ a le signe de $-0{,}4t+0{,}6$. Or :

      $$-0{,}4t+0{,}6\geqslant0\iff t\leqslant\dfrac{0{,}6}{0{,}4}\iff t\leqslant1{,}5$$

      ```variation
      variable: t
      domain: 0, 1.5, 6

      sign: f'(t)
        0,1.5: +
        1.5: z
        1.5,6: -

      variation: f(t)
        0: 1, bottom
        1.5: f(1.5), top
        6: f(6), bottom
      ```

      La fonction $f$ est croissante sur $[0\,;\,1{,}5]$ et décroissante sur $[1{,}5\,;\,6]$, avec :
      - $f(0)=1$ ;
      - $f(1{,}5)=2{,}5\,\mathrm{e}^{-0{,}6}\approx1{,}37$ ;
      - $f(6)=7\,\mathrm{e}^{-2{,}4}\approx0{,}64$.
2.
   1. **Sur $[0\,;\,1{,}5]$ :** la fonction $f$ est croissante et $f(0)=1$, donc $f(t)\geqslant1$. L'équation $f(t)=0{,}7$ n'a pas de solution dans cet intervalle.

      **Sur $[1{,}5\,;\,6]$ :** la fonction $f$ est continue, car dérivable, et strictement décroissante. De plus $f(1{,}5)\approx1{,}37$ et $f(6)\approx0{,}64$, donc $0{,}7$ est compris entre $f(6)$ et $f(1{,}5)$. D'après le théorème des valeurs intermédiaires, cas des fonctions strictement monotones, l'équation $f(t)=0{,}7$ a une unique solution dans cet intervalle.

      L'équation $f(t)=0{,}7$ a donc une unique solution $\alpha$ sur $[0\,;\,6]$.
   2. D'après les variations de $f$, $f(t)\geqslant0{,}7$ avant $\alpha$ et $f(t)<0{,}7$ après $\alpha$. La personne est en hypoglycémie à partir du temps $\alpha$.

      À la calculatrice, $\alpha\approx5{,}615$. Or $0{,}615\times60\approx36{,}9$.

      La personne est en hypoglycémie environ **5 h 37 min** après la fin du repas.
3.
   1. On pose, pour tout $t\in[0\,;\,6]$ :

      $$\begin{array}{ll}v(t)=t+1&v'(t)=1\\
      w'(t)=\mathrm{e}^{-0{,}4t}&w(t)=-2{,}5\,\mathrm{e}^{-0{,}4t}\end{array}$$

      En effet, $\dfrac{1}{-0{,}4}=-2{,}5$. Les fonctions $v$ et $w$ sont dérivables et leurs dérivées sont continues sur $[0\,;\,6]$. Par intégration par parties :

      $$\begin{array}{rcl}\displaystyle\int_0^6f(t)\,\mathrm{d}t&=&\Big[{-}2{,}5(t+1)\,\mathrm{e}^{-0{,}4t}\Big]_0^6\\
      &&+\,2{,}5\displaystyle\int_0^6\mathrm{e}^{-0{,}4t}\,\mathrm{d}t\end{array}$$

      On calcule séparément les deux termes. Le crochet vaut :

      $$-2{,}5\times7\,\mathrm{e}^{-2{,}4}+2{,}5=-17{,}5\,\mathrm{e}^{-2{,}4}+2{,}5$$

      et le second terme :

      $$\begin{array}{rcl}2{,}5\Big[{-}2{,}5\,\mathrm{e}^{-0{,}4t}\Big]_0^6&=&2{,}5\left(-2{,}5\,\mathrm{e}^{-2{,}4}+2{,}5\right)\\
      &=&-6{,}25\,\mathrm{e}^{-2{,}4}+6{,}25\end{array}$$

      On additionne :

      $$\displaystyle\int_0^6f(t)\,\mathrm{d}t=-23{,}75\,\mathrm{e}^{-2{,}4}+8{,}75.$$
   2. La glycémie moyenne est la valeur moyenne de $f$ sur $[0\,;\,6]$ :

      $$\dfrac{1}{6-0}\displaystyle\int_0^6f(t)\,\mathrm{d}t=\dfrac{-23{,}75\,\mathrm{e}^{-2{,}4}+8{,}75}{6}$$

      À la calculatrice, ce nombre vaut environ $1{,}10$. La glycémie moyenne est d'environ $1{,}10~\text{g.L}^{-1}$.
   3. La fonction $f$ est solution de $(E)$, donc $0{,}4f(t)=\mathrm{e}^{-0{,}4t}-f'(t)$. On divise par $0{,}4$ :

      $$f(t)=2{,}5\,\mathrm{e}^{-0{,}4t}-2{,}5f'(t)$$

      Une primitive de $t\mapsto2{,}5\,\mathrm{e}^{-0{,}4t}$ est $t\mapsto-6{,}25\,\mathrm{e}^{-0{,}4t}$, et une primitive de $f'$ est $f$. La fonction $f$ a donc pour primitive la fonction $F$ définie par :

      $$F(t)=-6{,}25\,\mathrm{e}^{-0{,}4t}-2{,}5f(t)$$

      On obtient alors l'intégrale sans intégration par parties :

      $$\begin{array}{rcl}F(6)&=&-6{,}25\,\mathrm{e}^{-2{,}4}-2{,}5\times7\,\mathrm{e}^{-2{,}4}\\
      &=&-23{,}75\,\mathrm{e}^{-2{,}4}\\
      F(0)&=&-6{,}25-2{,}5\times1\\
      &=&-8{,}75\end{array}$$

      Donc $F(6)-F(0)=-23{,}75\,\mathrm{e}^{-2{,}4}+8{,}75$. En divisant par $6$, on retrouve la glycémie moyenne.
