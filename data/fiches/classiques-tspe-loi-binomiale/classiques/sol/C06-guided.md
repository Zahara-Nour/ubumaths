Le récepteur se trompe sur un bit quand plus de la moitié des copies sont inversées : on compte les copies inversées avec une loi binomiale.

1.
   a. On répète ~3~ fois la même épreuve, « envoyer une copie du bit », de façon indépendante. Chaque épreuve a deux issues : la copie est inversée (on l'appelle « succès », de probabilité ~p~) ou non. ~X~ compte les copies inversées, donc **~X~ suit la loi $\mathcal{B}(3\,;p)$**.
   b. Le récepteur garde une valeur fausse exactement quand au moins ~2~ copies sur ~3~ sont inversées :

      $$\begin{align*} f(p) &= P(X=2)+P(X=3) \\ &= 3p^2(1-p)+p^3 \\ &= 3p^2-2p^3 \end{align*}$$

   c. On calcule $f(0.1)=3\times0.01-2\times0.001=0.028$. **Avec ~3~ copies, un bit est faux dans ~2.8~ % des cas, au lieu de ~10~ %.** En échange, on envoie trois fois plus de bits.

2.
   a. On met ~-p~ en facteur, puis on développe l'autre produit :

      $$\begin{align*} f(p)-p &= -2p^3+3p^2-p \\ &= -p(2p^2-3p+1) \end{align*}$$

      Or $(1-p)(1-2p)=1-3p+2p^2$. **Donc $f(p)-p=-p(1-p)(1-2p)$.**
   b. Il vaut mieux tripler si ~f(p)<p~. Comme ~0<p<1~, ~p(1-p)~ est strictement positif : ~f(p)-p~ est strictement négatif exactement quand ~1-2p>0~. **Tripler est utile si et seulement si $p<\dfrac{1}{2}$.** Si $p=\dfrac{1}{2}$, cela ne change rien ; si $p>\dfrac{1}{2}$, c'est pire.
   c. Les deux copies sont différentes si une seule est inversée, la première ou la seconde. La probabilité est $p(1-p)+(1-p)p=2p(1-p)$. Le récepteur voit alors qu'il y a une erreur, mais **il ne sait pas laquelle des deux copies est la bonne** : il ne peut pas corriger.

      Les deux copies sont inversées avec la probabilité ~p^2~. Elles sont alors égales : **le récepteur ne remarque rien** et garde une valeur fausse.

      Avec ~2~ copies, on peut détecter une erreur, mais jamais la corriger. Il en faut au moins ~3~.

3.
   a. Le message est intact si aucun des $1\,000$ bits n'est inversé. Les bits sont indépendants, et chacun est juste avec la probabilité ~0.99~ :

      $$0.99^{1\,000}\approx 0.00004$$

      **Le message n'arrive presque jamais intact.**
   b. Chaque bit est faux avec la probabilité :

      $$f(0.01)=3\times0.0001-2\times0.000001=0.000298$$

      Les bits du message sont indépendants, car leurs copies sont toutes différentes. La probabilité que les $1\,000$ bits soient justes est :

      $$(1-0.000298)^{1\,000}\approx 0.7423$$

      **En triplant chaque bit, le message est intact près de trois fois sur quatre.**

4. Pour un entier impair ~r~, le nombre de copies inversées parmi les ~r~ copies d'un bit suit la loi $\mathcal{B}(r\,;p)$, pour les mêmes raisons qu'à la question 1) a). Le bit est faux si au moins $\dfrac{r+1}{2}$ copies sont inversées. On calcule cette probabilité, puis celle d'un message intact, et on essaie ~r=1~, ~r=3~, ~r=5~, et ainsi de suite :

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
   for r in [1, 3, 5, 7]:
       print(r, bit_faux(r, 0.01))
       print(intact(r, 0.01))
   ```

   Le programme affiche d'abord `7`, puis des valeurs que l'on arrondit :

   | $r$ | bit faux | message intact |
   | --- | --- | --- |
   | $1$ | $0.01$ | $0.00004$ |
   | $3$ | $0.000298$ | $0.7423$ |
   | $5$ | $9.85\times10^{-6}$ | $0.9902$ |
   | $7$ | $3.42\times10^{-7}$ | $0.9997$ |

   **Il faut ~7~ copies de chaque bit, donc on envoie $7\,000$ bits.**

5.
   a. On note ~Y~ le nombre de bits inversés dans un bloc de ~7~ bits. On répète ~7~ fois la même épreuve, « envoyer un bit », de façon indépendante, et ~Y~ compte les bits inversés : ~Y~ suit la loi $\mathcal{B}(7\,;0.01)$. Le bloc est juste si $Y\leqslant 1$ :

      $$\begin{align*} P(Y\leqslant 1) &= 0.99^7+7\times0.01\times0.99^6 \\ &\approx 0.99797 \end{align*}$$

      **Un bloc est juste avec une probabilité d'environ ~0.99797~.**
   b. Le message contient $\dfrac{1\,000}{4}=250$ blocs, et les blocs sont indépendants. On élève la probabilité précédente, non arrondie, à la puissance ~250~ : on trouve environ ~0.6015~. **Le message est intact avec une probabilité d'environ ~0.6015~, et on envoie $250\times7=1\,750$ bits.**
   c. On rassemble les résultats, du moins coûteux au plus coûteux :

      | méthode | bits envoyés | message intact |
      | --- | --- | --- |
      | une copie | $1\,000$ | $0.00004$ |
      | Hamming | $1\,750$ | $0.6015$ |
      | $3$ copies | $3\,000$ | $0.7423$ |
      | $5$ copies | $5\,000$ | $0.9902$ |
      | $7$ copies | $7\,000$ | $0.9997$ |

      **Plus on veut un message sûr, plus il faut envoyer de bits.** Mais le code de Hamming est très économe : avec seulement ~750~ bits de plus que le message, il fait passer la probabilité de presque ~0~ à environ ~0.6~. Tripler fait un peu mieux, mais demande $2\,000$ bits de plus que le message. Bien choisir les bits que l'on ajoute est plus efficace que tout répéter.
