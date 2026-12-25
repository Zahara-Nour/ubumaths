Un message numérique est une suite de **bits** : chaque bit vaut ~0~ ou ~1~. Quand on l'envoie, une ligne de mauvaise qualité transforme parfois un ~0~ en ~1~, ou un ~1~ en ~0~ : on dit que le bit est **inversé**. Chaque bit envoyé est inversé avec la probabilité ~p~ (~0<p<1~), indépendamment des autres.

Pour se protéger, on envoie chaque bit du message ~r~ fois de suite, où ~r~ est un entier **impair**. Le récepteur garde la valeur la plus fréquente parmi les ~r~ copies reçues. Avec ~r=3~, par exemple, s'il reçoit ~1~, ~0~, ~1~, il garde ~1~.

On dit que le message est **intact** si le récepteur retrouve la bonne valeur de tous ses bits.

1. On prend ~r=3~. Exprimer en fonction de ~p~ la probabilité que le récepteur garde une valeur fausse pour un bit donné. Pour quelles valeurs de ~p~ vaut-il mieux tripler chaque bit que l'envoyer une seule fois ?
2. On envoie un message de $1\,000$ bits, avec ~p=0.01~. Calculer la probabilité qu'il soit intact si l'on envoie chaque bit une seule fois, puis si l'on triple chaque bit. À l'aide d'un programme en Python, déterminer le plus petit entier impair ~r~ pour lequel cette probabilité est d'au moins ~0.999~. Après `from math import comb`, l'instruction `comb(r, k)` donne le coefficient binomial $\binom{r}{k}$.
3. En 1950, Richard Hamming publie un code qui transforme chaque bloc de ~4~ bits du message en un bloc de ~7~ bits, envoyés une seule fois. On admet que le récepteur retrouve les ~4~ bits du message si au plus un des ~7~ bits est inversé. S'il y en a davantage, on compte le bloc comme faux. Pour le message de la question 2), comparer ce code et le triplement : nombre de bits envoyés, probabilité que le message soit intact.
