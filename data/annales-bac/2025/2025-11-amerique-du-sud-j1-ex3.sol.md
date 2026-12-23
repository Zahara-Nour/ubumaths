**Partie A**

1. La concentration est maximale au point le plus haut de la courbe, d'abscisse $1$ : il s'écoule environ **1 heure**.
2. On cherche les abscisses des points de la courbe situés à la hauteur $1$ ou au-dessus. L'ensemble des solutions est environ $[0{,}3\,;\,2{,}5]$.
3. La fonction $f$ semble **concave** sur $[0\,;\,2]$ et **convexe** sur $[2\,;\,8]$.

**Partie B**

1. L'équation $(E')$ s'écrit $y'=-y$. Ses solutions sont les fonctions $t\mapsto C\,\mathrm{e}^{-t}$, où $C$ est un réel.
2. La fonction $u$ est dérivable sur $[0\,;\,+\infty[$ comme produit de fonctions dérivables. Pour tout $t\geqslant0$ :

   $$u'(t)=a\,\mathrm{e}^{-t}-at\,\mathrm{e}^{-t}=a\,\mathrm{e}^{-t}-u(t)$$

   Donc $u'(t)+u(t)=a\,\mathrm{e}^{-t}$. La fonction $u$ est solution de $(E)$ si, et seulement si, $a\,\mathrm{e}^{-t}=5\,\mathrm{e}^{-t}$ pour tout $t\geqslant0$. Comme $\mathrm{e}^{-t}$ n'est jamais nul, cela équivaut à $a=5$.
3. Les solutions de $(E)$ s'obtiennent en ajoutant la solution particulière $t\mapsto5t\,\mathrm{e}^{-t}$ aux solutions de $(E')$. Ce sont les fonctions :

   $$t\mapsto(5t+C)\,\mathrm{e}^{-t},\quad\text{où }C\in\mathbb{R}.$$
4. La fonction $f$ est une solution de $(E)$, donc $f(t)=(5t+C)\,\mathrm{e}^{-t}$ avec $C$ réel. Or $f(0)=0$ et $f(0)=C\,\mathrm{e}^0=C$, donc $C=0$. Pour tout $t\geqslant0$ :

   $$f(t)=5t\,\mathrm{e}^{-t}.$$

**Partie C**

1. Pour tout $t\geqslant0$, $f(t)=5\times t\,\mathrm{e}^{-t}$. Par croissances comparées, $t\,\mathrm{e}^{-t}$ tend vers $0$ quand $t$ tend vers $+\infty$. Donc :

   $$\lim\limits_{t\to+\infty}f(t)=0.$$

   **Interprétation :** à long terme, la concentration du médicament dans le sang devient aussi proche de $0$ que l'on veut. Le médicament finit par être éliminé.
2. La fonction $f$ est dérivable sur $[0\,;\,+\infty[$ comme produit de fonctions dérivables. Pour tout $t\geqslant0$ :

   $$f'(t)=5\,\mathrm{e}^{-t}-5t\,\mathrm{e}^{-t}=5(1-t)\,\mathrm{e}^{-t}$$

   Comme $5\,\mathrm{e}^{-t}>0$, $f'(t)$ a le signe de $1-t$ : positif avant $1$, négatif après. De plus, $f(0)=0$ et $f(1)=5\,\mathrm{e}^{-1}=\dfrac{5}{\mathrm{e}}$.

   ```variation
   variable: t
   domain: 0, 1, +inf

   sign: f'(t)
     0,1: +
     1: z
     1,+inf: -

   variation: f(t)
     0: 0, bottom
     1: \dfrac{5}{\mathrm{e}}, top
     +inf: 0, bottom
   ```

   La fonction $f$ est strictement croissante sur $[0\,;\,1]$ et strictement décroissante sur $[1\,;\,+\infty[$.
3. On étudie l'équation $f(t)=1$ sur chacun des deux intervalles. On remarque que $\dfrac{5}{\mathrm{e}}\approx1{,}84$.

   **Sur $[0\,;\,1]$.** La fonction $f$ est continue, car dérivable, et strictement croissante. De plus, $f(0)=0$ et $f(1)=\dfrac{5}{\mathrm{e}}$, et $1$ est compris entre ces deux valeurs. D'après le corollaire du théorème des valeurs intermédiaires, il existe un unique réel $t_1$ dans $[0\,;\,1]$ tel que $f(t_1)=1$.

   **Sur $[1\,;\,+\infty[$.** La fonction $f$ est continue et strictement décroissante. De plus, $f(1)=\dfrac{5}{\mathrm{e}}$ et $\lim\limits_{t\to+\infty}f(t)=0$, et $1$ est compris entre $0$ et $\dfrac{5}{\mathrm{e}}$. D'après le même corollaire, il existe un unique réel $t_2$ dans $[1\,;\,+\infty[$ tel que $f(t_2)=1$.

   **Valeurs approchées.** À la calculatrice, $t_1\approx0{,}26$ et $t_2\approx2{,}54$.
4. D'après les variations de $f$, on a $f(t)\geqslant1$ exactement lorsque $t$ appartient à $[t_1\,;\,t_2]$. Le risque de somnolence dure donc $t_2-t_1$ heures :

   $$t_2-t_1\approx2{,}54-0{,}26=2{,}28$$

   Or $0{,}28\times60=16{,}8$. Le risque de somnolence dure environ **2 heures et 17 minutes**.

**Partie D**

On calcule l'intégrale par parties. On pose, pour $t\in[0\,;\,1]$ :

- $v(t)=5t$, donc $v'(t)=5$ ;
- $w'(t)=\mathrm{e}^{-t}$, et on choisit $w(t)=-\mathrm{e}^{-t}$.

Les fonctions $v$ et $w$ sont dérivables et leurs dérivées sont continues sur $[0\,;\,1]$, donc :

$$T_m=\Big[v(t)\,w(t)\Big]_0^1\,-\,\displaystyle\int_0^1v'(t)\,w(t)\,\mathrm{d}t$$

Le premier terme est égal à $-5\,\mathrm{e}^{-1}-0=-5\,\mathrm{e}^{-1}$. L'intégrale restante est :

$$\displaystyle\int_0^1-5\,\mathrm{e}^{-t}\,\mathrm{d}t=\Big[\,5\,\mathrm{e}^{-t}\Big]_0^1\,=5\,\mathrm{e}^{-1}-5$$

Donc :

$$\begin{array}{rcl}T_m&=&-5\,\mathrm{e}^{-1}-\left(5\,\mathrm{e}^{-1}-5\right)\\
&=&5-10\,\mathrm{e}^{-1}\end{array}$$

La concentration moyenne durant la première heure est $5-\dfrac{10}{\mathrm{e}}$ grammes par litre, soit environ $1{,}32~\text{g/L}$.
