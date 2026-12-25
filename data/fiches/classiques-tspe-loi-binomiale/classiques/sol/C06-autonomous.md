Le récepteur se trompe sur un bit quand plus de la moitié des copies sont inversées : on compte les copies inversées avec une loi binomiale.

1. On note ~X~ le nombre de copies inversées parmi les ~3~ copies d'un bit. On répète ~3~ fois la même épreuve, « envoyer une copie du bit », de façon indépendante, avec deux issues : la copie est inversée (on l'appelle « succès », de probabilité ~p~) ou non. ~X~ compte les copies inversées, donc ~X~ suit la loi $\mathcal{B}(3\,;p)$. Le récepteur garde une valeur fausse exactement quand $X\geqslant 2$. On note ~f(p)~ cette probabilité :

   $$\begin{align*} f(p) &= P(X=2)+P(X=3) \\ &= 3p^2(1-p)+p^3 \\ &= 3p^2-2p^3 \end{align*}$$

   Il vaut mieux tripler si ~f(p)<p~. On étudie le signe de la différence :

   $$\begin{align*} f(p)-p &= -p(2p^2-3p+1) \\ &= -p(1-p)(1-2p) \end{align*}$$

   Comme ~0<p<1~, ~p(1-p)~ est strictement positif : la différence est strictement négative exactement quand ~1-2p>0~.

   **Un bit est faux avec la probabilité ~3p^2-2p^3~, et il vaut mieux tripler si et seulement si $p<\dfrac{1}{2}$.**

2. **Une seule copie.** Le message est intact si aucun de ses $1\,000$ bits n'est inversé. Les bits sont indépendants :

   $$0.99^{1\,000}\approx 0.00004$$

   **Trois copies.** Chaque bit est faux avec la probabilité $f(0.01)=0.0003-0.000002=0.000298$. Les bits du message sont indépendants, car leurs copies sont toutes différentes :

   $$(1-0.000298)^{1\,000}\approx 0.7423$$

   **Avec ~r~ copies.** Le nombre de copies inversées suit la loi $\mathcal{B}(r\,;p)$, pour les mêmes raisons. Le bit est faux si au moins $\dfrac{r+1}{2}$ copies sont inversées. On essaie les entiers impairs l'un après l'autre :

   ```python
   from math import comb

   def bit_faux(r, p):
       q = 1 - p
       s = 0
       for k in range((r + 1) // 2, r + 1):
           s = s + comb(r, k) * p**k * q**(r-k)
       return s

   def intact(r, p):
       return (1 - bit_faux(r, p))**1000

   def copies(p, objectif):
       r = 1
       while intact(r, p) < objectif:
           r = r + 2
       return r

   print(copies(0.01, 0.999))
   print(intact(5, 0.01), intact(7, 0.01))
   ```

   Le programme affiche d'abord `7`, puis les probabilités pour ~5~ et ~7~ copies : environ ~0.9902~ et ~0.9997~. **Il faut ~7~ copies de chaque bit**, soit $7\,000$ bits envoyés.

3. On note ~Y~ le nombre de bits inversés dans un bloc de ~7~ bits. On répète ~7~ fois la même épreuve, « envoyer un bit », de façon indépendante, et ~Y~ compte les bits inversés : ~Y~ suit la loi $\mathcal{B}(7\,;0.01)$. Le bloc est juste si $Y\leqslant 1$ :

   $$\begin{align*} P(Y\leqslant 1) &= 0.99^7+7\times0.01\times0.99^6 \\ &\approx 0.99797 \end{align*}$$

   Le message contient $\dfrac{1\,000}{4}=250$ blocs indépendants. On élève cette probabilité, non arrondie, à la puissance ~250~ : on trouve environ ~0.6015~. On envoie $250\times7=1\,750$ bits.

   | méthode | bits envoyés | message intact |
   | --- | --- | --- |
   | une copie | $1\,000$ | $0.00004$ |
   | Hamming | $1\,750$ | $0.6015$ |
   | $3$ copies | $3\,000$ | $0.7423$ |

   **Tripler est un peu plus sûr, mais le code de Hamming est bien plus économe** : il ajoute ~750~ bits au message, au lieu de $2\,000$. Bien choisir les bits que l'on ajoute est plus efficace que tout répéter.
