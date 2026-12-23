On désigne par $f$ la fonction définie sur l'intervalle $[0\,;\,\pi]$ par

$$f(x)=\mathrm{e}^{x}\sin(x).$$

On note $\mathcal{C}_f$ la courbe représentative de $f$ dans un repère.

**Partie A**

1.
   1. Démontrer que pour tout réel $x$ de l'intervalle $[0\,;\,\pi]$,

      $$f'(x)=\mathrm{e}^{x}\left[\sin(x)+\cos(x)\right].$$
   2. Justifier que la fonction $f$ est strictement croissante sur l'intervalle $\left[0\,;\,\dfrac{\pi}{2}\right]$.
2.
   1. Déterminer une équation de la tangente $T$ à la courbe $\mathcal{C}_f$ au point d'abscisse $0$.
   2. Démontrer que la fonction $f$ est convexe sur l'intervalle $\left[0\,;\,\dfrac{\pi}{2}\right]$.
   3. En déduire que pour tout réel $x$ de l'intervalle $\left[0\,;\,\dfrac{\pi}{2}\right]$, $\mathrm{e}^{x}\sin(x)\geqslant x$.
3. Justifier que le point d'abscisse $\dfrac{\pi}{2}$ de la courbe représentative de la fonction $f$ est un point d'inflexion.

**Partie B**

On note

$$I=\displaystyle\int_0^{\frac{\pi}{2}}\mathrm{e}^{x}\sin(x)\,\mathrm{d}x$$

et

$$J=\displaystyle\int_0^{\frac{\pi}{2}}\mathrm{e}^{x}\cos(x)\,\mathrm{d}x.$$

1. En intégrant par parties l'intégrale $I$ de deux manières différentes, établir les deux relations suivantes :

   $$I=1+J\quad\text{et}\quad I=\mathrm{e}^{\frac{\pi}{2}}-J.$$
2. En déduire que $I=\dfrac{1+\mathrm{e}^{\frac{\pi}{2}}}{2}$.
3. On note $g$ la fonction définie sur $\mathbb{R}$ par $g(x)=x$.

   Les courbes représentatives des fonctions $f$ et $g$ sont tracées dans le repère orthogonal ci-dessous sur l'intervalle $[0\,;\,\pi]$.

   Calculer la valeur exacte de l'aire du domaine hachuré situé entre les courbes $\mathcal{C}_f$ et $\mathcal{C}_g$ et les droites d'équation $x=0$ et $x=\dfrac{\pi}{2}$.

   ```courbe
   x: 0 ; 4
   y: 0 ; 9
   grille: 1 ; 2
   f(x) = exp(x)*sin(x)   bleu   nom=\mathcal{C}_f
   g(x) = x+0*sqrt((x-0)*(3.1416-x)) sur [0 ; 3.29868]   noir
   b(x) = 1.5708+1619.8*(x-1.5698)+0*sqrt((x-1.5698)*(1.5718-x)) sur [1.5697 ; 1.5719]   noir
   p(x) = 785.4*(x-1.5698)+0*sqrt((x-1.5698)*(1.5718-x)) sur [1.5697 ; 1.5719]   noir pointillé
   h2(x) = 2.2-2*x+0*sqrt((x-0.594)*(0.733-x)) sur [0.58705 ; 0.73995]   noir
   h3(x) = 3.3-2*x+0*sqrt((x-0.82)*(1.1-x)) sur [0.806 ; 1.114]   noir
   h4(x) = 4.4-2*x+0*sqrt((x-1.019)*(1.467-x)) sur [0.9966 ; 1.4894]   noir
   h5(x) = 5.5-2*x+0*sqrt((x-1.201)*(1.5708-x)) sur [1.18251 ; 1.58929]   noir
   h6(x) = 6.6-2*x+0*sqrt((x-1.371)*(1.5708-x)) sur [1.36101 ; 1.58079]   noir
   c(x) = 0.5+0*sqrt((x-1.5695)*(1.572-x)) sur [1.569 ; 1.5725]   noir   nom=\mathcal{C}_g
   description: La courbe de f part de l'origine, monte jusqu'à environ 7,5 puis redescend à 0 pour x = π. La droite d'équation y = x la coupe à l'origine et un peu avant 3. Le domaine hachuré est entre la droite, en dessous, et la courbe de f, au-dessus, de x = 0 à x = π/2.
   ```
