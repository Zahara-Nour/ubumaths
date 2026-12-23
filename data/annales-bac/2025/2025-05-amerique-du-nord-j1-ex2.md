On considère la suite numérique $(u_n)$ définie par son premier terme $u_0=2$ et pour tout entier naturel $n$, par :

$$u_{n+1}=\dfrac{2u_n+1}{u_n+2}$$

On admet que la suite $(u_n)$ est bien définie.

1. Calculer le terme $u_1$.
2. On définit la suite $(a_n)$ pour tout entier naturel $n$, par :

   $$a_n=\dfrac{u_n}{u_n-1}$$

   On admet que la suite $(a_n)$ est bien définie.

   1. Calculer $a_0$ et $a_1$.
   2. Démontrer que, pour tout entier naturel $n$, $a_{n+1}=3a_n-1$.
   3. Démontrer par récurrence que, pour tout entier naturel $n$ supérieur ou égal à 1,

      $$a_n\geqslant3n-1$$
   4. En déduire la limite de la suite $(a_n)$.
3. On souhaite étudier la limite de la suite $(u_n)$.
   1. Démontrer que pour tout entier naturel $n$, $u_n=\dfrac{a_n}{a_n-1}$.
   2. En déduire la limite de la suite $(u_n)$.
4. On admet que la suite $(u_n)$ est décroissante.

   On considère le programme suivant écrit en langage Python :

   ```python
   def algo(p):
       u = 2
       n = 0
       while u - 1 > p:
           u = (2*u + 1)/(u + 2)
           n = n + 1
       return (n, u)
   ```

   1. Interpréter les valeurs `n` et `u` renvoyées par l'appel de la fonction `algo(p)` dans le contexte de l'exercice.
   2. Donner, sans justifier, la valeur de $n$ pour $p=0{,}001$.
