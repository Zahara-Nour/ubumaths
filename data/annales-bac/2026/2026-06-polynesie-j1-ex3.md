On considère la fonction $f$ définie sur $[0\,;\,+\infty[$ par :

$$f(x)=\ln\left(3x^2+1\right).$$

On admet que la fonction $f$ est croissante sur $[0\,;\,+\infty[$.

**Partie A**

On considère la suite $(u_n)$ définie par $u_0=2$ et, pour tout entier $n\geqslant0$ :

$$u_{n+1}=\ln\left(3u_n^2+1\right).$$

1. Calculer $u_1$.
2. La suite $(u_n)$ est représentée ci-dessous. Émettre des conjectures sur le sens de variation et la convergence de la suite $(u_n)$.

   ```courbe
   x: -0.8 ; 13.8
   y: -0.4 ; 4.2
   grille: 2 ; 1
   u(0) = 2 ; u(n+1) = ln(3*u(n)^2+1) pour n de 0 à 13   noir
   description: Nuage de points de la suite, de n = 0 à n = 13. Le premier point est à la hauteur 2. Les points montent, de moins en moins vite, puis restent presque à la même hauteur, un peu en dessous de 4.
   ```
3. Démontrer par récurrence que pour tout entier naturel $n$ :

   $$2\leqslant u_n\leqslant u_{n+1}\leqslant4.$$
4. En déduire que la suite $(u_n)$ est convergente.

**Partie B**

On note $\ell$ la limite de la suite $(u_n)$.

Le but de cette partie est de trouver une valeur approchée de la limite $\ell$.

On considère la fonction $g$ définie et dérivable sur $[0\,;\,+\infty[$ par :

$$g(x)=\ln\left(3x^2+1\right)-x.$$

1. On note $g'$ la fonction dérivée de la fonction $g$.

   Démontrer que pour tout réel $x\in[0\,;\,+\infty[$,

   $$g'(x)=\dfrac{-3x^2+6x-1}{3x^2+1}.$$
2. Démontrer que la fonction $g$ est strictement décroissante sur $[2\,;\,4]$.
3. Démontrer que l'équation $g(x)=0$ admet une unique solution $\alpha$ sur $[2\,;\,4]$ et en donner une valeur approchée à $10^{-2}$ près.
4. Justifier que $\ell=\alpha$.
