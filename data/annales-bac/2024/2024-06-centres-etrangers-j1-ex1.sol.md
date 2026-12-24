**Partie A**

1. Si $x\in[0\,;\,1]$, alors $0{,}93x+0{,}03\geqslant0{,}03>0$ : le dénominateur ne s'annule pas. La fonction $f$ est donc dérivable sur $[0\,;\,1]$ comme quotient de fonctions dérivables.

   On pose $u(x)=0{,}96x$ et $v(x)=0{,}93x+0{,}03$. Alors $u'(x)=0{,}96$ et $v'(x)=0{,}93$. Le numérateur de $f'(x)$ est $u'(x)v(x)-u(x)v'(x)$ :

   $$\begin{array}{cl}&0{,}96(0{,}93x+0{,}03)-0{,}96x\times0{,}93\\
   =&0{,}96\times0{,}93x+0{,}0288-0{,}96\times0{,}93x\\
   =&0{,}0288\end{array}$$

   Donc, pour tout $x$ de $[0\,;\,1]$ :

   $$f'(x)=\dfrac{0{,}0288}{(0{,}93x+0{,}03)^2}.$$
2. Pour tout $x$ de $[0\,;\,1]$, le numérateur $0{,}0288$ est strictement positif, et le dénominateur aussi, car c'est le carré d'un nombre non nul. Donc $f'(x)>0$ : la fonction $f$ est **strictement croissante** sur $[0\,;\,1]$.

**Partie B**

1. L'énoncé donne $P_D(T)=0{,}96$ et $P_{\overline{D}}(T)=0{,}03$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   D:x
     T:0.96
     \overline{T}:0.04
   \overline{D}:1-x
     T:0.03
     \overline{T}:0.97
   ```
2. On cherche la probabilité de $D\cap T$ :

   $$P(D\cap T)=P(D)\times P_D(T)=0{,}96x.$$
3. Les évènements $D$ et $\overline{D}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(T)&=&P(D\cap T)+P\left(\overline{D}\,\cap\,T\right)\\
   &=&0{,}96x+(1-x)\times0{,}03\\
   &=&0{,}96x+0{,}03-0{,}03x\\
   &=&0{,}93x+0{,}03.\end{array}$$
4. On cherche la probabilité de $D$ sachant $T$ :

   $$P_T(D)=\dfrac{P(D\cap T)}{P(T)}=\dfrac{0{,}96x}{0{,}93x+0{,}03}=f(x)$$

   Ici, la proportion de sportifs dopés est $x=\dfrac{50}{1\,000}=0{,}05$. La probabilité cherchée est donc bien $f(0{,}05)$ :

   $$f(0{,}05)=\dfrac{0{,}96\times0{,}05}{0{,}93\times0{,}05+0{,}03}=\dfrac{0{,}048}{0{,}0765}$$

   Donc $P_T(D)\approx0{,}63$.
5.
   1. La valeur prédictive positive du test est $P_T(D)$, c'est-à-dire $f(x)$ d'après le calcul de la question 4. On résout $f(x)\geqslant0{,}9$ sur $[0\,;\,1]$.

      Le dénominateur $0{,}93x+0{,}03$ est strictement positif. On peut multiplier par ce nombre sans changer le sens de l'inégalité :

      $$\begin{array}{cl}&f(x)\geqslant0{,}9\\
      \iff&0{,}96x\geqslant0{,}9(0{,}93x+0{,}03)\\
      \iff&0{,}96x\geqslant0{,}837x+0{,}027\\
      \iff&0{,}123x\geqslant0{,}027\\
      \iff&x\geqslant\dfrac{0{,}027}{0{,}123}\end{array}$$

      Or $\dfrac{0{,}027}{0{,}123}=\dfrac{9}{41}\approx0{,}22$. La valeur prédictive positive est supérieure ou égale à $0{,}9$ à partir de $x\approx0{,}22$, c'est-à-dire lorsqu'au moins $22\,\%$ environ des sportifs testés sont dopés.
   2. Parmi les sportifs ciblés, la proportion $x$ de sportifs dopés est supposée plus grande que parmi l'ensemble des sportifs. Or la valeur prédictive positive est égale à $f(x)$, et la fonction $f$ est strictement croissante sur $[0\,;\,1]$ d'après la partie A.

      Cette décision **augmente donc la valeur prédictive positive** du test : un sportif dont le test est positif a une plus grande probabilité d'être réellement dopé.
