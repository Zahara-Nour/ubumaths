Le corollaire du théorème des valeurs intermédiaires garantit une unique solution ; la dichotomie la localise en coupant l'intervalle en deux à chaque étape et en gardant la moitié où ~f~ change de signe.

1.
   a. ~f'(x)=3x^2+1~. Comme ~3x^2>=0~, on a ~f'(x)>=1>0~ : ~f~ est strictement croissante sur $[0\,;1]$.
   b. ~f(0)=-1~ et ~f(1)=1+1-1=1~.

      - ~f~ est continue sur $[0\,;1]$ ;
      - ~f~ est strictement croissante sur $[0\,;1]$ ;
      - ~0~ est compris entre ~f(0)=-1~ et ~f(1)=1~.

      D'après le corollaire du théorème des valeurs intermédiaires, l'équation ~f(x)=0~ admet une unique solution ~\alpha~ dans $[0\,;1]$.

2.
   a. À chaque étape, on calcule ~f(m)~. Comme ~f(a)<0~ tout au long de l'algorithme : si ~f(m)>0~, on garde $[a\,;m]$ ; si ~f(m)<0~, on garde $[m\,;b]$.

      | Étape | Intervalle $[a\,;b]$ | $m$ | $f(m)$ |
      | ----- | --------------- | --- | ------ |
      | 1 | $[0\,;1]$ | $0.5$ | $-0.375$ |
      | 2 | $[0.5\,;1]$ | $0.75$ | $\approx0.172$ |
      | 3 | $[0.5\,;0.75]$ | $0.625$ | $\approx-0.131$ |
      | 4 | $[0.625\,;0.75]$ | $0.6875$ | $\approx0.012$ |

      Après l'étape 3, l'amplitude vaut ~0.125~, encore supérieure à ~0.1~. À l'étape 4, ~f(0.6875)>0~ : on garde $[0.625\,;0.6875]$, d'amplitude ~0.0625~, inférieure à ~0.1~ : on s'arrête.

   b. ~0.625<\alpha<0.6875~.

3.
   a. On garde $[a\,;m]$ lorsque ~f(a)~ et ~f(m)~ sont de signes contraires ou que ~f(m)=0~, c'est-à-dire lorsque leur produit est négatif ou nul :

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

   b. La boucle refait les étapes du tableau de la question 2) : `dichotomie(0, 1, 0.1)` renvoie `(0.625, 0.6875)`.

4.
   a. L'intervalle de départ $[0\,;1]$ a pour amplitude ~1~ ; chaque étape la divise par ~2~. Après ~n~ étapes, l'amplitude vaut ~1/2^n~.
   b. On cherche le plus petit entier ~n~ tel que ~1/2^n<=10^{-3}~, c'est-à-dire ~2^n>=1000~. Or ~2^9=512~ et ~2^{10}=1024~ : il faut **~10~ étapes**.
