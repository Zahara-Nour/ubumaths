Le corollaire du théorème des valeurs intermédiaires garantit une unique solution ; la dichotomie la localise en coupant l'intervalle en deux à chaque étape et en gardant la moitié où ~f~ change de signe.

1. ~f'(x)=3x^2+1>0~ : ~f~ est strictement croissante sur $[0\,;1]$. De plus, ~f(0)=-1~ et ~f(1)=1~.

   ~f~ est continue et strictement croissante sur $[0\,;1]$, et ~0~ est compris entre ~f(0)=-1~ et ~f(1)=1~ : d'après le corollaire du théorème des valeurs intermédiaires, l'équation ~f(x)=0~ admet une unique solution ~\alpha~ dans $[0\,;1]$.

2. ~f(a)<0~ tout au long de l'algorithme : si ~f(m)>0~, on garde $[a\,;m]$, sinon $[m\,;b]$.

   | Étape | Intervalle $[a\,;b]$ | $m$ | $f(m)$ |
   | ----- | --------------- | --- | ------ |
   | 1 | $[0\,;1]$ | $0.5$ | $-0.375$ |
   | 2 | $[0.5\,;1]$ | $0.75$ | $\approx0.172$ |
   | 3 | $[0.5\,;0.75]$ | $0.625$ | $\approx-0.131$ |
   | 4 | $[0.625\,;0.75]$ | $0.6875$ | $\approx0.012$ |

   Après 4 étapes, l'amplitude vaut ~0.0625<0.1~ : ~0.625<\alpha<0.6875~.

3. On garde $[a\,;m]$ lorsque ~f(a)~ et ~f(m)~ sont de signes contraires ou que ~f(m)=0~ :

   ```python
   def f(x):
       return x**3 + x - 1

   def dichotomie(a, b, e):
       while b - a > e:
           m = (a + b) / 2
           if f(a) * f(m) <= 0:
               b = m
           else:
               a = m
       return a, b
   ```

   `dichotomie(0, 1, 0.1)` renvoie `(0.625, 0.6875)`, l'intervalle obtenu à la question 2).

4. Après ~n~ étapes, l'amplitude vaut ~1/2^n~. On cherche le plus petit entier ~n~ tel que ~1/2^n<=10^{-3}~, soit ~2^n>=1000~. Comme ~2^9=512~ et ~2^{10}=1024~, il faut **~10~ étapes**.
