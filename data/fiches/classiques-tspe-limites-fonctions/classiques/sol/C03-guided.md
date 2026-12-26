Tout près de ~0~, la fonction ~f~ reprend sans cesse la valeur ~0~ et la valeur ~1~ : c'est ce qui l'empêche d'avoir une limite.

1.
   a. L'inverse de $\dfrac{1}{10\pi}$ est $10\pi$, et le sinus de tout multiple entier de $\pi$ est nul. Donc :

      $$f\left(\dfrac{1}{10\pi}\right)=\sin(10\pi)=0$$

      De même, $f\left(\dfrac{1}{100\pi}\right)=0$ et $f\left(\dfrac{1}{1000\pi}\right)=0$. Ces trois valeurs **font imaginer que la limite est ~0~**. On va voir que c'est faux.
   b. Pour tout entier naturel ~k~, $\dfrac{1}{b_k}=\dfrac{4k\pi+\pi}{2}=\dfrac{\pi}{2}+2k\pi$. Donc :

      $$f(b_k)=\sin\left(\dfrac{\pi}{2}+2k\pi\right)=\sin\left(\dfrac{\pi}{2}\right)=1$$

      Quand ~k~ tend vers $+\infty$, le dénominateur $(4k+1)\pi$ tend vers $+\infty$, donc **~b_k~ tend vers ~0~**. Il y a donc aussi, tout près de ~0~, des réels où ~f~ vaut ~1~.

2.
   a. Soit ~x>0~. Le sinus d'un réel est nul si et seulement si ce réel est un multiple entier de $\pi$. Donc ~f(x)=0~ équivaut à $\dfrac{1}{x}=k\pi$, avec ~k~ entier. Comme $\dfrac{1}{x}>0$, il faut $k\geqslant1$. **Les solutions sont les nombres $\dfrac{1}{k\pi}$, où ~k~ est un entier supérieur ou égal à ~1~.**
   b. Pour tout entier $k\geqslant1$, on a $k\pi>1$, donc $\dfrac{1}{k\pi}<1$. De plus :

      $$\dfrac{1}{k\pi}\geqslant0.001\iff k\pi\leqslant1000\iff k\leqslant\dfrac{1000}{\pi}$$

      Or $\dfrac{1000}{\pi}\approx318.3$. Les entiers qui conviennent vont de ~1~ à ~318~ : **il y a ~318~ solutions dans $[0.001\,;1]$**.

      Tous les entiers $k\geqslant319$ donnent une solution dans $]0\,;0.001[$ : **il y en a une infinité**.

3.
   a. L'intervalle ~J~ est un intervalle ouvert qui contient $\ell$. Par définition de la limite, **~J~ contient ~f(x)~ pour tout réel ~x>0~ assez proche de ~0~**. Autrement dit, il existe un réel ~r>0~ tel que, si ~0<x<r~, alors ~f(x)~ est dans ~J~.
   b. Quand ~k~ tend vers $+\infty$, les nombres $\dfrac{1}{k\pi}$ et ~b_k~ tendent vers ~0~. On peut donc choisir un entier $k\geqslant1$ tel que ces deux nombres soient dans $]0\,;r[$. Leurs images par ~f~ sont dans ~J~. Or ces images sont ~0~ et ~1~ : ~0~ et ~1~ sont tous les deux dans ~J~.

      Mais ~J~ est un intervalle ouvert de longueur ~1~ : deux nombres de ~J~ ont toujours un écart strictement inférieur à ~1~. Or l'écart entre ~0~ et ~1~ est égal à ~1~. C'est une contradiction. **La fonction ~f~ n'a pas de limite finie en ~0~.**
   c. **Non.** Pour tout ~x>0~, $-1\leqslant f(x)\leqslant1$. Si ~f~ avait pour limite $+\infty$ en ~0~, on aurait ~f(x)>1~ pour tout ~x~ assez proche de ~0~, ce qui est impossible. De même, la limite ne peut pas être $-\infty$, car ~f(x)~ n'est jamais inférieur à ~-1~.

      Finalement, **~f~ n'a aucune limite en ~0~**. Quelques valeurs bien choisies ne prouvent rien.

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

4.
   a. Soit ~x>0~. On applique l'encadrement admis à $t=\dfrac{1}{x}$ :

      $$\dfrac{1}{x}-\dfrac{1}{6x^3}\leqslant f(x)\leqslant\dfrac{1}{x}$$

      Quand ~x~ tend vers $+\infty$, les deux membres extrêmes tendent vers ~0~. D'après le théorème des gendarmes :

      $$\lim\limits_{x \to +\infty} f(x)=0$$

      **L'axe des abscisses est asymptote horizontale à la courbe de ~f~ en $+\infty$.**
   b. En $+\infty$, le produit $x\sin\left(\dfrac{1}{x}\right)$ est une forme indéterminée du type « $\infty\times0$ ». On multiplie l'encadrement précédent par ~x~, qui est positif :

      $$1-\dfrac{1}{6x^2}\leqslant g(x)\leqslant1$$

      Quand ~x~ tend vers $+\infty$, $1-\dfrac{1}{6x^2}$ tend vers ~1~. D'après le théorème des gendarmes :

      $$\lim\limits_{x \to +\infty} g(x)=1$$

      La droite d'équation ~y=1~ est asymptote horizontale à la courbe de ~g~ en $+\infty$.

5.
   a. Pour tout ~x>0~, on a $-1\leqslant\sin\left(\dfrac{1}{x}\right)\leqslant1$. On multiplie par ~x~, qui est positif : $-x\leqslant g(x)\leqslant x$.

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

   b. Pour ~x>0~, le taux de variation de ~g~ entre ~0~ et ~x~ est :

      $$\dfrac{g(x)-g(0)}{x-0}=\dfrac{g(x)}{x}=\sin\left(\dfrac{1}{x}\right)$$

      C'est ~f(x)~. D'après la question 3), il n'a pas de limite quand ~x~ tend vers ~0~. Donc **~g~ n'est pas dérivable en ~0~**. Sur le graphique, la droite qui joint l'origine à un point de la courbe balance sans fin entre les droites d'équations ~y=-x~ et ~y=x~.
   c. Pour ~x>0~, le taux de variation de ~h~ entre ~0~ et ~x~ est :

      $$\dfrac{h(x)-h(0)}{x-0}=\dfrac{h(x)}{x}=x\sin\left(\dfrac{1}{x}\right)$$

      C'est ~g(x)~. D'après la question 5) a), il tend vers ~0~. Donc **~h~ est dérivable en ~0~ et ~h'(0)=0~**.

      La courbe de ~h~ oscille elle aussi une infinité de fois près de ~0~, entre celles de ~-x^2~ et de ~x^2~. Mais ces deux courbes sont tangentes à l'axe des abscisses à l'origine : les oscillations sont assez écrasées pour que la courbe de ~h~ ait elle aussi une tangente horizontale.
