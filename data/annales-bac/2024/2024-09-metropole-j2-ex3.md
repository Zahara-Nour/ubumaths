**Partie A**

On considère la fonction $f$ définie sur $\mathbb{R}$ par :

$$f(x)=\dfrac{6}{1+5\,\mathrm{e}^{-x}}.$$

On a représenté sur le schéma ci-dessous la courbe représentative $\mathcal{C}_f$ de la fonction $f$.

```courbe
x: -4.7 ; 8.2
y: -1.2 ; 7.6
grille: 1 ; 1
f(x) = 6/(1+5*exp(-x))   noir   nom=\mathcal{C}_f
points: A(ln(5) ; 3)
description: La courbe de f, croissante, en forme de S. Très proche de l'axe des abscisses à gauche, elle coupe l'axe des ordonnées en 1, passe par le point A d'abscisse 1,6 environ et d'ordonnée 3, puis s'approche de la hauteur 6 à droite.
```

1. Montrer que le point $A$ de coordonnées $(\ln5\,;\,3)$ appartient à la courbe $\mathcal{C}_f$.
2. Montrer que la droite d'équation $y=6$ est une asymptote à la courbe $\mathcal{C}_f$.
3.
   1. On admet que $f$ est dérivable sur $\mathbb{R}$ et on note $f'$ sa fonction dérivée. Montrer que pour tout réel $x$, on a :

      $$f'(x)=\dfrac{30\,\mathrm{e}^{-x}}{\left(1+5\,\mathrm{e}^{-x}\right)^2}.$$
   2. En déduire le tableau de variation complet de $f$ sur $\mathbb{R}$.
4. On admet que :

   – $f$ est deux fois dérivable sur $\mathbb{R}$, on note $f''$ sa dérivée seconde ;

   – pour tout réel $x$,

   $$f''(x)=\dfrac{30\,\mathrm{e}^{-x}\left(5\,\mathrm{e}^{-x}-1\right)}{\left(1+5\,\mathrm{e}^{-x}\right)^3}.$$

   1. Étudier la convexité de $f$ sur $\mathbb{R}$. On montrera en particulier que la courbe $\mathcal{C}_f$ admet un point d'inflexion.
   2. Justifier que pour tout réel $x$ appartenant à $]{-}\infty\,;\,\ln5]$, on a : $f(x)\geqslant\dfrac{5}{6}x+1$.
5. On considère une fonction $F_k$ définie sur $\mathbb{R}$ par $F_k(x)=k\ln\left(\mathrm{e}^{x}+5\right)$, où $k$ est une constante réelle.
   1. Déterminer la valeur du réel $k$ de sorte que $F_k$ soit une primitive de $f$ sur $\mathbb{R}$.
   2. En déduire que l'aire, en unité d'aire, du domaine délimité par la courbe $\mathcal{C}_f$, l'axe des abscisses, l'axe des ordonnées et la droite d'équation $x=\ln5$ est égale à $6\ln\left(\dfrac{5}{3}\right)$.

**Partie B**

L'objectif de cette partie est d'étudier l'équation différentielle suivante :

$$(E)\ :\ y'=y-\dfrac{1}{6}y^2.$$

On rappelle qu'une solution de l'équation $(E)$ est une fonction $u$ définie et dérivable sur $\mathbb{R}$ telle que pour tout $x$ réel, on a :

$$u'(x)=u(x)-\dfrac{1}{6}u(x)^2.$$

1. Montrer que la fonction $f$ définie dans la **partie A** est une solution de l'équation différentielle $(E)$.
2. Résoudre l'équation différentielle $y'=-y+\dfrac{1}{6}$.
3. On désigne par $g$ une fonction dérivable sur $\mathbb{R}$ qui ne s'annule pas. On note $h$ la fonction définie sur $\mathbb{R}$ par $h(x)=\dfrac{1}{g(x)}$. On admet que $h$ est dérivable sur $\mathbb{R}$. On note $g'$ et $h'$ les fonctions dérivées de $g$ et $h$.
   1. Montrer que si $h$ est solution de l'équation différentielle $y'=-y+\dfrac{1}{6}$, alors $g$ est solution de l'équation différentielle $y'=y-\dfrac{1}{6}y^2$.
   2. Pour tout réel positif $m$, on considère les fonctions $g_m$ définies sur $\mathbb{R}$ par :

      $$g_m(x)=\dfrac{6}{1+6m\,\mathrm{e}^{-x}}.$$

      Montrer que pour tout réel positif $m$, la fonction $g_m$ est solution de l'équation différentielle $(E)$ : $y'=y-\dfrac{1}{6}y^2$.
