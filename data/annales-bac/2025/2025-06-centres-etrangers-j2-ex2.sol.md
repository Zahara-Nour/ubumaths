**Partie A**

1. L'année 1970 correspond à $t=10$. Sur le graphique, le point de $\mathcal{C}_f$ d'abscisse $10$ a une ordonnée proche de $0{,}88$. Le taux d'équipement en 1970 est donc d'environ 88 %.
2. À long terme, le taux d'équipement se rapproche de $1$, c'est-à-dire de 100 % : presque toute la population finit par posséder au moins un réfrigérateur.
3. Comme $b>0$, on a $\lim\limits_{t\to+\infty}\mathrm{e}^{-bt}=0$. Le dénominateur $a+\mathrm{e}^{-bt}$ tend vers $a$, qui n'est pas nul. Par quotient :

   $$\lim\limits_{t\to+\infty}f(t)=\dfrac{1}{a}$$

   Or cette limite vaut $1$, donc $\dfrac{1}{a}=1$ et $a=1$.
4. Avec $A(0\,;\,0{,}5)$ et $B(10\,;\,1)$ :

   $$\dfrac{y_B-y_A}{x_B-x_A}=\dfrac{1-0{,}5}{10-0}=0{,}05$$

   Le coefficient directeur de la droite $(AB)$ est $0{,}05$.
5.
   1. Comme $a=1$, on a $f=\dfrac{1}{u}$ avec $u(t)=1+\mathrm{e}^{-bt}$. La dérivée de $u$ est $u'(t)=-b\,\mathrm{e}^{-bt}$. Or $f'=-\dfrac{u'}{u^2}$, donc :

      $$f'(t)=\dfrac{b\,\mathrm{e}^{-bt}}{\left(1+\mathrm{e}^{-bt}\right)^2}.$$
   2. La droite $(AB)$ est tangente à $\mathcal{C}_f$ au point $A$ d'abscisse $0$ : son coefficient directeur est $f'(0)$. Donc $f'(0)=0{,}05$.

      D'autre part, comme $\mathrm{e}^0=1$ :

      $$f'(0)=\dfrac{b}{(1+1)^2}=\dfrac{b}{4}$$

      On en déduit $\dfrac{b}{4}=0{,}05$, donc $b=0{,}2$.

**Partie B**

1. Comme $-0{,}2<0$, on a $\lim\limits_{t\to+\infty}\mathrm{e}^{-0{,}2t}=0$. Le dénominateur $1+\mathrm{e}^{-0{,}2t}$ tend vers $1$. Par quotient :

   $$\lim\limits_{t\to+\infty}f(t)=1.$$
2. On utilise l'expression de $f'$ trouvée dans la partie A, avec $b=0{,}2$. Pour tout $t\geqslant0$ :

   $$f'(t)=\dfrac{0{,}2\,\mathrm{e}^{-0{,}2t}}{\left(1+\mathrm{e}^{-0{,}2t}\right)^2}$$

   Une exponentielle est strictement positive, et un carré non nul aussi. Donc $f'(t)>0$ : la fonction $f$ est strictement croissante sur $[0\,;\,+\infty[$.

   De plus, $f(0)=\dfrac{1}{1+1}=\dfrac{1}{2}$.

   ```variation
   variable: t
   domain: 0, +inf

   sign: f'(t)
     0,+inf: +

   variation: f(t)
     0: 1/2, bottom
     +inf: 1, top
   ```
3. La fonction $f$ est dérivable, donc continue, et strictement croissante sur $[0\,;\,+\infty[$. De plus, $f(0)=0{,}5$ et $\lim\limits_{t\to+\infty}f(t)=1$.

   Or $0{,}97$ est compris entre $0{,}5$ et $1$. D'après le corollaire du théorème des valeurs intermédiaires, il existe un unique réel $\alpha$ positif tel que $f(\alpha)=0{,}97$.
4. À la calculatrice, $f(17)\approx0{,}968$ et $f(18)\approx0{,}973$. Donc $f(17)<f(\alpha)<f(18)$ et, comme $f$ est strictement croissante :

   $$17<\alpha<18.$$

   **Interprétation :** $1960+17=1977$. Le taux d'équipement en réfrigérateurs a atteint 97 % entre 17 et 18 ans après 1960, c'est-à-dire entre 1977 et 1978.

**Partie C**

1. Soit $t\geqslant0$. On multiplie le numérateur et le dénominateur de $f(t)$ par $\mathrm{e}^{0{,}2t}$, qui n'est pas nul :

   $$f(t)=\dfrac{\mathrm{e}^{0{,}2t}}{\mathrm{e}^{0{,}2t}+\mathrm{e}^{0{,}2t}\times\mathrm{e}^{-0{,}2t}}$$

   Or $\mathrm{e}^{0{,}2t}\times\mathrm{e}^{-0{,}2t}=\mathrm{e}^0=1$, donc :

   $$f(t)=\dfrac{\mathrm{e}^{0{,}2t}}{1+\mathrm{e}^{0{,}2t}}.$$
2. On pose $v(t)=1+\mathrm{e}^{0{,}2t}$. Alors $v'(t)=0{,}2\,\mathrm{e}^{0{,}2t}$, donc $\mathrm{e}^{0{,}2t}=5\,v'(t)$ et :

   $$f(t)=5\times\dfrac{v'(t)}{v(t)}$$

   Comme $v$ est strictement positive, une primitive de $\dfrac{v'}{v}$ est $\ln(v)$. Une primitive de $f$ sur $[0\,;\,+\infty[$ est donc la fonction $F$ définie par :

   $$F(t)=5\ln\left(1+\mathrm{e}^{0{,}2t}\right).$$
3. On utilise la primitive $F$. Comme $0{,}2\times40=8$ :

   $$\begin{array}{rcl}I&=&\dfrac{1}{40}\left(F(40)-F(0)\right)\\[2ex]
   &=&\dfrac{1}{40}\left(5\ln\left(1+\mathrm{e}^{8}\right)-5\ln2\right)\end{array}$$

   On met $5$ en facteur, puis on utilise $\ln a-\ln b=\ln\dfrac{a}{b}$ :

   $$I=\dfrac{1}{8}\ln\left(\dfrac{1+\mathrm{e}^{8}}{2}\right)$$

   À la calculatrice, $I\approx0{,}913$. Entre 1960 et 2000, le taux d'équipement moyen est d'environ 91,3 %.
