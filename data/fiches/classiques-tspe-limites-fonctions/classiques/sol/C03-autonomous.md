Tout près de ~0~, la fonction ~f~ reprend sans cesse la valeur ~0~ et la valeur ~1~ : c'est ce qui l'empêche d'avoir une limite.

1. Le sinus de tout multiple entier de $\pi$ est nul. Donc, quand $\dfrac{1}{x}$ vaut $10\pi$, $100\pi$ ou $1000\pi$, **~f(x)=0~**. Plus généralement, pour tout entier $k\geqslant1$, on pose $a_k=\dfrac{1}{k\pi}$ : on a ~f(a_k)=0~.

   Le sinus vaut ~1~ en $\dfrac{\pi}{2}$, et il reprend cette valeur tous les $2\pi$. Pour tout entier $k\geqslant1$, on choisit donc ~b_k~ tel que $\dfrac{1}{b_k}=\dfrac{\pi}{2}+2k\pi$, c'est-à-dire $b_k=\dfrac{2}{(4k+1)\pi}$. Alors :

   $$f(b_k)=\sin\left(\dfrac{\pi}{2}+2k\pi\right)=1$$

   Quand ~k~ tend vers $+\infty$, les dénominateurs tendent vers $+\infty$, donc ~a_k~ et ~b_k~ tendent vers ~0~. **Aussi près de ~0~ que l'on veut, il y a des réels où ~f~ vaut ~0~ et d'autres où ~f~ vaut ~1~.**

   **Pas de limite finie.** On suppose que ~f~ a pour limite en ~0~ un nombre réel $\ell$. Par définition, l'intervalle ouvert $\left]\ell-\dfrac{1}{2}\,;\ell+\dfrac{1}{2}\right[$ contient ~f(x)~ pour tout réel ~x>0~ assez proche de ~0~. Pour ~k~ assez grand, il contient donc ~f(a_k)=0~ et ~f(b_k)=1~. Mais cet intervalle est ouvert et de longueur ~1~ : deux de ses nombres ont toujours un écart strictement inférieur à ~1~. C'est une contradiction, car l'écart entre ~0~ et ~1~ est ~1~.

   **Pas de limite infinie.** Pour tout ~x>0~, $-1\leqslant f(x)\leqslant1$. Donc ~f(x)~ ne dépasse jamais ~1~ et n'est jamais inférieur à ~-1~ : la limite ne peut être ni $+\infty$ ni $-\infty$.

   Donc **~f~ n'a aucune limite en ~0~**.

   ```courbe
   x: 0 ; 0.7
   y: -1.5 ; 1.5
   grille: 0.1 ; 0.5
   f(x) = sin(1/x) sur [1/(8*pi) ; 1/(4*pi)]   bleu
   g(x) = sin(1/x) sur [1/(4*pi) ; 1/pi]   bleu
   h(x) = sin(1/x) sur [1/pi ; 1]   bleu
   description: La courbe de f oscille entre -1 et 1, de plus en plus vite quand x s'approche de 0. Trois zéros sont marqués ; le tracé commence au premier, à x = 0.04 environ.
   ```

   Les points marqués sont trois des zéros de ~f~, d'abscisses $\dfrac{1}{8\pi}$, $\dfrac{1}{4\pi}$ et $\dfrac{1}{\pi}$. Le tracé commence au premier : plus près de ~0~, les oscillations sont trop serrées pour être dessinées.

2. Soit ~x>0~. On applique l'encadrement admis à $t=\dfrac{1}{x}$ :

   $$\dfrac{1}{x}-\dfrac{1}{6x^3}\leqslant f(x)\leqslant\dfrac{1}{x}$$

   Quand ~x~ tend vers $+\infty$, les deux membres extrêmes tendent vers ~0~. D'après le théorème des gendarmes, **la limite de ~f~ en $+\infty$ est ~0~**. L'axe des abscisses est asymptote horizontale à la courbe de ~f~ en $+\infty$.

   Pour ~g~, on a une forme indéterminée du type « $\infty\times0$ ». On multiplie l'encadrement par ~x~, qui est positif :

   $$1-\dfrac{1}{6x^2}\leqslant g(x)\leqslant1$$

   Quand ~x~ tend vers $+\infty$, $1-\dfrac{1}{6x^2}$ tend vers ~1~. D'après le théorème des gendarmes, **la limite de ~g~ en $+\infty$ est ~1~**. La droite d'équation ~y=1~ est asymptote horizontale à la courbe de ~g~ en $+\infty$.

3. Pour tout ~x>0~, on a $-1\leqslant\sin\left(\dfrac{1}{x}\right)\leqslant1$. On multiplie par ~x~, qui est positif :

   $$-x\leqslant g(x)\leqslant x$$

   Quand ~x~ tend vers ~0~, ~-x~ et ~x~ tendent vers ~0~. D'après le théorème des gendarmes :

   $$\lim\limits_{x \to 0,\ x>0} g(x)=0$$

   ```courbe
   x: 0 ; 0.4
   y: -0.4 ; 0.4
   grille: 0.1 ; 0.1
   f(x) = x*sin(1/x) sur [1/(16*pi) ; 1/(8*pi)]   bleu
   g(x) = x*sin(1/x) sur [1/(8*pi) ; 1/(4*pi)]   bleu
   h(x) = x*sin(1/x) sur [1/(4*pi) ; 1]   bleu
   u(x) = x   rouge pointillé
   v(x) = -x   rouge pointillé
   description: La courbe de g oscille entre les droites d'équations y = x et y = -x, et les oscillations s'écrasent près de l'origine. Le tracé commence à x = 0.02 environ.
   ```

   En bleu, la courbe de ~g~, tracée à partir de ~x=0.02~ environ (les points marqués sont des zéros de ~g~) ; en rouge pointillé, les droites d'équations ~y=x~ et ~y=-x~.

4. On étudie, pour ~x>0~, les taux de variation entre ~0~ et ~x~.

   **Pour ~g~ :**

   $$\dfrac{g(x)-g(0)}{x-0}=\dfrac{g(x)}{x}=\sin\left(\dfrac{1}{x}\right)$$

   C'est ~f(x)~, qui n'a pas de limite en ~0~ d'après la question 1). Donc **~g~ n'est pas dérivable en ~0~**.

   **Pour ~h~ :**

   $$\dfrac{h(x)-h(0)}{x-0}=\dfrac{h(x)}{x}=x\sin\left(\dfrac{1}{x}\right)$$

   C'est ~g(x)~, qui tend vers ~0~ d'après la question 3). Donc **~h~ est dérivable en ~0~ et ~h'(0)=0~**. La courbe de ~h~ a une tangente horizontale à l'origine, alors qu'elle oscille une infinité de fois près de ce point, entre les courbes de ~-x^2~ et de ~x^2~.
