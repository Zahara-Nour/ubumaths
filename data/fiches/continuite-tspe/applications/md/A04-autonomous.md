On considère la fonction ~f~ définie sur $[0\,;1]$ par ~f(x)=x^3+x-1~. On admet que ~f~ est continue et dérivable sur $[0\,;1]$.

La méthode de dichotomie consiste à couper l'intervalle $[a\,;b]$ qui contient la solution en son milieu ~m~, puis à garder la moitié dans laquelle ~f~ change de signe, et à recommencer.

1. Montrer que l'équation ~f(x)=0~ admet une unique solution ~\alpha~ dans $[0\,;1]$.
2. En partant de $[0\,;1]$, appliquer la méthode de dichotomie à la main jusqu'à obtenir un encadrement de ~\alpha~ d'amplitude inférieure à ~0.1~. Présenter les étapes dans un tableau.
3. Compléter la fonction Python suivante pour qu'elle renvoie un encadrement de ~\alpha~ d'amplitude inférieure ou égale à `e`, puis donner ce que renvoie `dichotomie(0, 1, 0.1)`.

   ```python
   def f(x):
       return x**3 + x - 1

   def dichotomie(a, b, e):
       while b - a > e:
           m = (a + b) / 2
           if ............ :
               b = ......
           else:
               a = ......
       return a, b
   ```

4. Combien d'étapes faut-il, en partant de $[0\,;1]$, pour obtenir un encadrement de ~\alpha~ d'amplitude inférieure ou égale à ~10^{-3}~ ?
