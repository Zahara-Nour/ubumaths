Soit $(u_n)$ la suite définie par $u_0=4$ et, pour tout entier naturel $n$, $u_{n+1}=\dfrac{1}{5}u_n^2$.

1.
   1. Calculer $u_1$ et $u_2$.
   2. Recopier et compléter la fonction ci-dessous écrite en langage Python. Cette fonction est nommée `suite_u` et prend pour paramètre l'entier naturel $p$. Elle renvoie la valeur du terme de rang $p$ de la suite $(u_n)$.

      ```python
      def suite_u(p):
          u = ...
          for i in range(1, ...):
              u = ...
          return u
      ```
2.
   1. Démontrer par récurrence que pour tout entier naturel $n$, $0<u_n\leqslant4$.
   2. Démontrer que la suite $(u_n)$ est décroissante.
   3. En déduire que la suite $(u_n)$ est convergente.
3.
   1. Justifier que la limite $\ell$ de la suite $(u_n)$ vérifie l'égalité $\ell=\dfrac{1}{5}\ell^2$.
   2. En déduire la valeur de $\ell$.
4. Pour tout entier naturel $n$, on pose $v_n=\ln(u_n)$ et $w_n=v_n-\ln(5)$.
   1. Montrer que, pour tout entier naturel $n$, $v_{n+1}=2v_n-\ln(5)$.
   2. Montrer que la suite $(w_n)$ est géométrique de raison $2$.
   3. Pour tout entier naturel $n$, donner l'expression de $w_n$ en fonction de $n$ et montrer que $v_n=\ln\left(\dfrac{4}{5}\right)\times2^n+\ln(5)$.
5. Calculer $\lim\limits_{n\to+\infty}v_n$ et retrouver $\lim\limits_{n\to+\infty}u_n$.
