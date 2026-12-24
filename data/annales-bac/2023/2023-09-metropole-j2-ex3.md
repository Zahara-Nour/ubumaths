On considère la suite $(u_n)$ définie par :

$$\begin{cases}u_1=\tfrac{1}{\mathrm{e}}\\
u_{n+1}=\tfrac{1}{\mathrm{e}}\left(1+\tfrac{1}{n}\right)u_n\ \text{pour tout entier }n\geqslant1.\end{cases}$$

1. Calculer les valeurs exactes de $u_2$ et $u_3$. On détaillera les calculs.
2. On considère une fonction écrite en langage Python qui, pour un entier naturel $n$ donné, affiche le terme $u_n$. Compléter les lignes $L_2$ et $L_4$ de ce programme.

   ```python
   def suite(n):              # L1
       ............           # L2
       for i in range(1, n):  # L3
           u = ............   # L4
       return u               # L5
   ```
3. On admet que tous les termes de la suite $(u_n)$ sont strictement positifs.
   1. Montrer que pour tout entier naturel $n$ non nul, on a : $1+\dfrac{1}{n}\leqslant\mathrm{e}$.
   2. En déduire que la suite $(u_n)$ est décroissante.
   3. La suite $(u_n)$ est-elle convergente ? Justifier votre réponse.
4.
   1. Montrer par récurrence que pour tout entier naturel $n$ non nul, on a : $u_n=\dfrac{n}{\mathrm{e}^{n}}$.
   2. En déduire, si elle existe, la limite de la suite $(u_n)$.
