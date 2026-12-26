On considère la fonction ~f~ définie sur $[0\,;1]$ par ~f(x)=x^3+x-1~. On admet que ~f~ est continue et dérivable sur $[0\,;1]$.

1. Existence et unicité d'une solution.
   a. Calculer ~f'(x)~ et en déduire que ~f~ est strictement croissante sur $[0\,;1]$.
   b. Calculer ~f(0)~ et ~f(1)~, puis montrer que l'équation ~f(x)=0~ admet une unique solution ~\alpha~ dans $[0\,;1]$.
2. La méthode de dichotomie consiste à couper l'intervalle $[a\,;b]$ qui contient ~\alpha~ en son milieu ~m=(a+b)/2~ :

   - si ~f(a)~ et ~f(m)~ sont de signes contraires (ou si ~f(m)=0~), alors ~\alpha~ appartient à $[a\,;m]$ ;
   - sinon, ~\alpha~ appartient à $[m\,;b]$.

   On recommence avec le nouvel intervalle, dont l'amplitude est deux fois plus petite.

   a. En partant de $[0\,;1]$, compléter le tableau jusqu'à obtenir un intervalle d'amplitude inférieure à ~0.1~.

      | Étape | Intervalle $[a\,;b]$ | $m$ | $f(m)$ |
      | ----- | --------------- | --- | ------ |
      | 1 | $[0\,;1]$ | $0.5$ | $-0.375$ |
      | 2 | … | … | … |
      | 3 | … | … | … |
      | 4 | … | … | … |

   b. En déduire un encadrement de ~\alpha~.
3. On programme la méthode en Python. La fonction `dichotomie(a, b, e)` renvoie un encadrement de ~\alpha~ d'amplitude inférieure ou égale à `e`.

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

   a. Compléter les pointillés.
   b. Que renvoie l'appel `dichotomie(0, 1, 0.1)` ?
4. À chaque étape, l'amplitude de l'intervalle est divisée par ~2~.
   a. Exprimer, en fonction de ~n~, l'amplitude de l'intervalle obtenu après ~n~ étapes en partant de $[0\,;1]$.
   b. Combien d'étapes faut-il pour obtenir un encadrement de ~\alpha~ d'amplitude inférieure ou égale à ~10^{-3}~ ?
