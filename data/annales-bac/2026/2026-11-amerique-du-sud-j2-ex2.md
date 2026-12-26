Le but de cet exercice est d'étudier la suite $(u_n)$ définie par son premier terme $u_0=0$ et pour tout entier naturel $n$, par :

$$u_{n+1}=\ln\left(3+\mathrm{e}^{u_n}\right)-a$$

où $a$ est un entier.

Dans la partie A on étudiera le cas $a=0$ et dans la partie B le cas $a=1$.

On admet que la suite $(u_n)$ ainsi construite est bien définie.

**Partie A :** cas $a=0$

Dans cette partie, la suite $(u_n)$ est définie par $u_0=0$ et pour tout entier naturel $n$, par :

$$u_{n+1}=\ln\left(3+\mathrm{e}^{u_n}\right)$$

1. Soit $(v_n)$ la suite définie pour tout entier naturel $n$, par : $v_n=\mathrm{e}^{u_n}$.
   1. Déterminer la valeur de $v_0$.
   2. Montrer que la suite $(v_n)$ est une suite arithmétique de raison $3$.
   3. En déduire l'expression de $v_n$ en fonction de $n$, pour tout entier naturel $n$.
2.
   1. Montrer que, pour tout entier naturel $n$, on a :

      $$u_n=\ln(1+3n)$$
   2. Déterminer la limite de la suite $(u_n)$.

**Partie B :** cas $a=1$

La suite $(u_n)$ est ici définie par $u_0=0$ et pour tout entier naturel $n$, par :

$$u_{n+1}=\ln\left(3+\mathrm{e}^{u_n}\right)-1$$

1. Calculer $u_1$ et montrer que $u_2=\ln\left(3+\dfrac{4}{\mathrm{e}}\right)-1$.

On considère la fonction $f$ définie et dérivable sur l'intervalle $[0\,;\,1]$ par :

$$f(x)=\ln\left(3+\mathrm{e}^x\right)-1.$$

On admet que la fonction $f$ est strictement croissante sur l'intervalle $[0\,;\,1]$.

*Dans la suite de l'exercice on remarquera que pour tout entier naturel* $n$ *on a :* $u_{n+1}=f(u_n)$.

2. Montrer par récurrence que pour tout entier naturel $n$ on a :

   $$0\leqslant u_n\leqslant u_{n+1}\leqslant1.$$
3. Justifier que la suite $(u_n)$ est convergente.
4. On note $\ell$ la limite de la suite $(u_n)$ et on admet que $\ell$ vérifie l'égalité $f(\ell)=\ell$.

   Montrer que $\ell=\ln\left(\dfrac{3}{\mathrm{e}-1}\right)$.
5. Le script en langage Python ci-dessous est le script d'une fonction `seuil` qui prend en entrée un nombre réel $d$ strictement positif et qui renvoie en sortie le premier indice $n$ tel que :

   $$u_n\geqslant\ell-d$$

   ```python
   from math import *          # L1
   def seuil(d):               # L2
       N = 0                   # L3
       U = 0                   # L4
       L = log(3/(exp(1)-1))   # L5
       ..............          # L6
           U = log(3+exp(U))-1 # L7
           N = N+1             # L8
       return N                # L9
   ```

   *On rappelle que depuis la bibliothèque math en langage Python la fonction ln est notée log.*

   Parmi les quatre propositions ci-dessous, dire, sans justification, laquelle doit être choisie à la ligne 6 du script afin que la fonction `seuil` retourne le résultat attendu.

   - Proposition 1 : `while U <= L + d :`
   - Proposition 2 : `while U > L + d :`
   - Proposition 3 : `while U < L - d :`
   - Proposition 4 : `while U >= L - d :`
