Soit $(u_n)$ la suite définie par $u_0=-1$ et, pour tout entier naturel $n$ :

$$u_{n+1}=0{,}9u_n-0{,}3.$$

1.
   1. Démontrer par récurrence que, pour tout $n\in\mathbb{N}$, $u_n=2\times0{,}9^n-3$.
   2. En déduire que pour tout $n\in\mathbb{N}$, $-3<u_n\leqslant-1$.
   3. Démontrer que la suite $(u_n)$ est strictement décroissante.
   4. Démontrer que la suite $(u_n)$ converge et préciser sa limite.
2. On se propose d'étudier la fonction $g$ définie sur $]{-}3\,;\,-1]$ par :

   $$g(x)=\ln(0{,}5x+1{,}5)-x.$$

   1. Justifier toutes les informations données par le tableau de variations de la fonction $g$ (limites, variations, image de $-1$).

      ```variation
      variable: x
      domain: ]-3, -2, -1

      variation: g(x)
        -3: ||, right, -inf, bottom
        -2: g(-2), top
        -1: 1, bottom
      ```
   2. En déduire que l'équation $g(x)=0$ a exactement une solution que l'on notera $\alpha$ et dont on donnera un encadrement d'amplitude $10^{-3}$.
3. Dans la suite de l'exercice, on considère la suite $(v_n)$ définie pour tout $n\in\mathbb{N}$, par :

   $$v_n=\ln(0{,}5u_n+1{,}5).$$

   1. En utilisant la formule donnée à la question **1.a)**, démontrer que la suite $(v_n)$ est arithmétique de raison $\ln(0{,}9)$.
   2. Soit $n$ un entier naturel.

      Démontrer que $u_n=v_n$ si, et seulement si, $g(u_n)=0$.
   3. Démontrer qu'il n'existe aucun rang $k\in\mathbb{N}$ pour lequel $u_k=\alpha$.
   4. En déduire qu'il n'existe aucun rang $k\in\mathbb{N}$ pour lequel $v_k=u_k$.
