On considère la suite $(u_n)$ définie par $u_0=8$ et, pour tout entier naturel $n$,

$$u_{n+1}=\dfrac{6u_n+2}{u_n+5}.$$

1. Calculer $u_1$.
2. Soit $f$ la fonction définie sur l'intervalle $[0\,;\,+\infty[$ par :

   $$f(x)=\dfrac{6x+2}{x+5}.$$

   Ainsi, pour tout entier naturel $n$, on a : $u_{n+1}=f(u_n)$.

   1. Démontrer que la fonction $f$ est strictement croissante sur l'intervalle $[0\,;\,+\infty[$.

      En déduire que pour tout réel $x>2$, on a $f(x)>2$.
   2. Démontrer par récurrence que, pour tout entier naturel $n$, on a $u_n>2$.
3. On admet que, pour tout entier naturel $n$, on a :

   $$u_{n+1}-u_n=\dfrac{(2-u_n)(u_n+1)}{u_n+5}.$$

   1. Démontrer que la suite $(u_n)$ est décroissante.
   2. En déduire que la suite $(u_n)$ est convergente.
4. On définit la suite $(v_n)$ pour tout entier naturel $n$ par :

   $$v_n=\dfrac{u_n-2}{u_n+1}.$$

   1. Calculer $v_0$.
   2. Démontrer que $(v_n)$ est une suite géométrique de raison $\dfrac{4}{7}$.
   3. Déterminer, en justifiant, la limite de $(v_n)$.

      En déduire la limite de $(u_n)$.
5. On considère la fonction Python `seuil` ci-dessous, où `A` est un nombre réel strictement plus grand que $2$.

   ```python
   def seuil(A):
       n = 0
       u = 8
       while u > A:
           u = (6*u + 2)/(u + 5)
           n = n + 1
       return n
   ```

   Donner, sans justification, la valeur renvoyée par la commande `seuil(2.001)` puis interpréter cette valeur dans le contexte de l'exercice.
