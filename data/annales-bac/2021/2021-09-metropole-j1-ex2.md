Soit $f$ la fonction définie sur l'intervalle $\left]{-}\dfrac{1}{3}\,;\,+\infty\right[$ par :

$$f(x)=\dfrac{4x}{1+3x}$$

On considère la suite $(u_n)$ définie par : $u_0=\dfrac{1}{2}$ et, pour tout entier naturel $n$, $u_{n+1}=f(u_n)$.

1. Calculer $u_1$.
2. On admet que la fonction $f$ est croissante sur l'intervalle $\left]{-}\dfrac{1}{3}\,;\,+\infty\right[$.
   1. Montrer par récurrence que, pour tout entier naturel $n$, on a : $\dfrac{1}{2}\leqslant u_n\leqslant u_{n+1}\leqslant2$.
   2. En déduire que la suite $(u_n)$ est convergente.
   3. On appelle $\ell$ la limite de la suite $(u_n)$. Déterminer la valeur de $\ell$.
3.
   1. Recopier et compléter la fonction Python ci-dessous qui, pour tout réel positif $E$, détermine la plus petite valeur $P$ telle que : $1-u_P<E$.

      ```python
      def seuil(E):
          u = 0.5
          n = 0
          while ..........:
              u = ..........
              n = n + 1
          return n
      ```
   2. Donner la valeur renvoyée par ce programme dans le cas où $E=10^{-4}$.
4. On considère la suite $(v_n)$ définie, pour tout entier naturel $n$, par :

   $$v_n=\dfrac{u_n}{1-u_n}$$

   1. Montrer que la suite $(v_n)$ est géométrique de raison $4$.

      En déduire, pour tout entier naturel $n$, l'expression de $v_n$ en fonction de $n$.
   2. Démontrer que, pour tout entier naturel $n$, on a : $u_n=\dfrac{v_n}{v_n+1}$.
   3. Montrer alors que, pour tout entier naturel $n$, on a :

      $$u_n=\dfrac{1}{1+0{,}25^n}.$$

      Retrouver par le calcul la limite de la suite $(u_n)$.
