On considère la fonction $f$ définie sur $\mathbb{R}$ par

$$f(x)=\ln\left(1+\mathrm{e}^{x}\right).$$

On note $\mathcal{C}$ la courbe représentative de la fonction $f$ dans un repère orthonormé.

1.
   1. Déterminer la limite de la fonction $f$ en $+\infty$.
   2. Déterminer la limite de la fonction $f$ en $-\infty$.

      Interpréter graphiquement le résultat.
2. On admet que la fonction $f$ est dérivable sur $\mathbb{R}$ et on note $f'$ sa fonction dérivée.
   1. Montrer que, pour tout réel $x$, on a

      $$f'(x)=\dfrac{\mathrm{e}^{x}}{\mathrm{e}^{x}+1}$$
   2. Étudier le sens de variation de la fonction $f$ sur $\mathbb{R}$.
3. Déterminer les coordonnées des éventuels points d'intersection de la courbe $\mathcal{C}$ avec les axes du repère.
4. On admet que la fonction $f$ est deux fois dérivable sur $\mathbb{R}$ et on note $f''$ sa fonction dérivée seconde. On admet que, pour tout réel $x$, on a

   $$f''(x)=\dfrac{\mathrm{e}^{x}}{\left(\mathrm{e}^{x}+1\right)^2}$$

   Étudier la convexité de la fonction $f$ sur $\mathbb{R}$.
5. Existe-t-il deux points distincts de la courbe $\mathcal{C}$ ayant des tangentes parallèles ?
6. On considère le programme ci-dessous écrit en langage Python.

   ```python
   from math import exp
   from math import log
   def seuil():
       x = 0
       y = log(2)
       while y >= 0.01:
           x = x - 0.1
           y = log(1 + exp(x))
       return x
   ```

   On rappelle qu'en langage Python `log` désigne la fonction logarithme népérien et `exp` désigne la fonction exponentielle.

   Donner la valeur renvoyée par l'instruction `seuil()` et interpréter le résultat.
