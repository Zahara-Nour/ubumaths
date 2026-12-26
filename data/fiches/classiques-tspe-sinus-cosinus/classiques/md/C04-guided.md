Régler une calculatrice en radians. Taper un nombre, puis appuyer sans arrêt sur la touche cos : à chaque appui, la calculatrice remplace le nombre affiché par son cosinus. L'affichage finit par se fixer à ~0.739085~…, quel que soit le nombre de départ. Pourquoi ? Et au bout de combien d'appuis ?

1. Le nombre qui ne bouge plus. Pour tout réel ~x~, on pose $g(x)=\cos x-x$.
   a. Montrer que l'équation $\cos x=x$ a une unique solution dans $[0\,;1]$. On la note $\alpha$. Donner un encadrement de $\alpha$ d'amplitude ~0.001~.
   b. Montrer que l'équation $\cos x=x$ n'a pas d'autre solution dans $\mathbb{R}$. On pourra distinguer ~x< -1~, $-1\leqslant x<0$ et ~x>1~.
2. Deux cosinus sont plus proches que les nombres de départ. On pose $k=\sin 1$.
   a. Justifier que, pour tout ~x~ de $[0\,;1]$, $0\leqslant\sin x\leqslant k<1$.
   b. Montrer que la fonction $h$ définie par $h(x)=\cos x+kx$ est croissante sur $[0\,;1]$.
   c. Soit ~a~ et ~b~ deux réels de $[0\,;1]$ tels que $a\leqslant b$. Montrer que $0\leqslant\cos a-\cos b\leqslant k(b-a)$. En déduire que, pour tous réels ~a~ et ~b~ de $[0\,;1]$, $\left|\cos a-\cos b\right|\leqslant k\left|a-b\right|$.
3. La convergence. On part d'un nombre $u_0$ de $[0\,;1]$. Pour tout entier naturel ~n~, on pose $u_{n+1}=\cos(u_n)$.
   a. Montrer par récurrence que $0\leqslant u_n\leqslant1$ pour tout entier naturel ~n~.
   b. Montrer par récurrence que $\left|u_n-\alpha\right|\leqslant k^n$ pour tout entier naturel ~n~.
   c. En déduire la limite de la suite $(u_n)$.
4. Combien d'appuis ?
   a. Déterminer le plus petit entier ~n~ tel que $k^n\leqslant10^{-6}$. Interpréter.
   b. On part de $u_0=1$. Compléter ce programme pour qu'il affiche le premier entier ~n~ tel que $\left|u_n-\alpha\right|\leqslant10^{-6}$. L'exécuter.

      ```python
      from math import cos

      alpha = 0.7390851332
      u = 1
      n = 0
      while abs(u-alpha) > 10**(-6):
          u = ...
          n = ...
      print(n)
      ```

   c. Déterminer la limite de $\dfrac{\cos x-\cos\alpha}{x-\alpha}$ quand ~x~ tend vers $\alpha$. Expliquer pourquoi il faut moins d'appuis que prévu.
5. On part maintenant d'un réel ~t~ quelconque. Montrer qu'après deux appuis, le nombre affiché est dans $[0\,;1]$. Conclure.
6. En degrés, la touche cos remplace ~x~ par $c(x)=\cos\left(\dfrac{\pi x}{180}\right)$. On admet que l'équation $c(x)=x$ a une unique solution $\beta$ dans $[0\,;1]$.
   a. Régler la calculatrice en degrés, taper ~1~, puis appuyer trois fois sur la touche cos. Qu'observe-t-on ?
   b. Calculer $c'(x)$. Montrer que $-\dfrac{\pi}{180}\leqslant c'(x)\leqslant0$ pour tout ~x~ de $[0\,;1]$.
   c. Quel nombre remplace ~k~ dans l'inégalité de la question 2) c) ? Expliquer l'observation.
