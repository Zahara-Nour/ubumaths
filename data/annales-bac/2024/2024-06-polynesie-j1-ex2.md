Une entreprise fabrique des objets en plastique en injectant dans un moule de la matière fondue à $210~\text{°C}$. On cherche à modéliser le refroidissement du matériau à l'aide d'une fonction $f$ donnant la température du matériau injecté en fonction du temps $t$. Le temps est exprimé en seconde et la température est exprimée en degré Celsius.

On admet que la fonction $f$ cherchée est solution d'une équation différentielle de la forme suivante où $m$ est une constante réelle que l'on cherche à déterminer :

$$(E)\ :\quad y'+0{,}02y=m$$

**Partie A**

1. Justifier l'affichage suivant d'un logiciel de calcul formel :

   | Entrée : RésoudreEquationDifférentielle $(y'+0{,}02y=m)$ |
   | :--- |
   | Sortie : $\to\ y=k*\exp(-0\text{.}02*t)+50*m$ |
2. La température de l'atelier est de $30~\text{°C}$. On admet que la température $f(t)$ tend vers $30$ lorsque $t$ tend vers l'infini.

   Démontrer que $m=0{,}6$.
3. Déterminer l'expression de la fonction $f$ cherchée en tenant compte de la condition initiale $f(0)=210$.

**Partie B**

On admet ici que la température (exprimée en degré Celsius) du matériau injecté en fonction du temps (exprimé en seconde) est donnée par la fonction dont l'expression et une représentation graphique sont données ci-dessous :

$$f(t)=180\,\mathrm{e}^{-0{,}02t}+30$$

```courbe
x: 0 ; 220
y: 0 ; 240
grille: 20 ; 50
axes: x = temps (en s) ; y = température (en °C)
f(x) = 180*exp(-0.02*x)+30   bleu
description: Courbe décroissante de la température en fonction du temps. Elle part de 210 °C pour t = 0, passe un peu au-dessus de 150 °C pour t = 20 et se rapproche de 30 °C quand t augmente.
```

1. L'objet peut être démoulé lorsque sa température devient inférieure à $50~\text{°C}$.
   1. Par lecture graphique, donner une valeur approchée du nombre $T$ de secondes à attendre avant de démouler l'objet.
   2. Déterminer par le calcul la valeur exacte de ce temps $T$.
2. À l'aide d'une intégrale, calculer la valeur moyenne de la température sur les $100$ premières secondes.
