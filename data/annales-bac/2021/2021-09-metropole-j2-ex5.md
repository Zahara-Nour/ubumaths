**Partie I**

Le graphique ci-dessous donne la représentation graphique dans un repère orthonormé de la fonction $f$ définie sur l'intervalle $]0\,;\,+\infty[$ par :

$$f(x)=\dfrac{2\ln(x)-1}{x}.$$

```figure
fenetre: -0.6 ; 5 ; -2.2 ; 1
taille: grande
axes: oui
grille: non
graduations: oui
description: La courbe de f, tracée à droite de l'axe des ordonnées, monte de très bas, coupe l'axe des abscisses entre 1,5 et 2, puis monte de moins en moins vite et reste au-dessus de l'axe des abscisses, presque horizontale vers l'ordonnée 0,45.
---
pour k de 0 a 30:
    a = 0.7 + 0.0048 * k * k
    b = 0.7 + 0.0048 * (k + 1) * (k + 1)
    U = point(a, ((2 * ln(a) - 1) / a), visible=faux)
    V = point(b, ((2 * ln(b) - 1) / b), visible=faux)
    c = segment(U, V, couleur="rouge")
```

1. Déterminer par le calcul l'unique solution $\alpha$ de l'équation $f(x)=0$.

   On donnera la valeur exacte de $\alpha$ ainsi que la valeur arrondie au centième.
2. Préciser, par lecture graphique, le signe de $f(x)$ lorsque $x$ varie dans l'intervalle $]0\,;\,+\infty[$.

**Partie II**

On considère la fonction $g$ définie sur l'intervalle $]0\,;\,+\infty[$ par :

$$g(x)=\left[\ln(x)\right]^2-\ln(x).$$

1.
   1. Déterminer la limite de la fonction $g$ en $0.$
   2. Déterminer la limite de la fonction $g$ en $+\infty$.
2. On note $g'$ la fonction dérivée de la fonction $g$ sur l'intervalle $]0\,;\,+\infty[$.

   Démontrer que, pour tout nombre réel $x$ de $]0\,;\,+\infty[$, on a : $g'(x)=f(x)$, où $f$ désigne la fonction définie dans la partie I.
3. Dresser le tableau de variations de la fonction $g$ sur l'intervalle $]0\,;\,+\infty[$.

   On fera figurer dans ce tableau les limites de la fonction $g$ en $0$ et en $+\infty$, ainsi que la valeur du minimum de $g$ sur $]0\,;\,+\infty[$.
4. Démontrer que, pour tout nombre réel $m>-0{,}25$, l'équation $g(x)=m$ admet exactement deux solutions.
5. Déterminer par le calcul les deux solutions de l'équation $g(x)=0$.
