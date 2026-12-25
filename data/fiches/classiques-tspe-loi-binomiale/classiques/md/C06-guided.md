Un message numérique est une suite de **bits** : chaque bit vaut ~0~ ou ~1~. Quand on l'envoie, une ligne de mauvaise qualité transforme parfois un ~0~ en ~1~, ou un ~1~ en ~0~ : on dit que le bit est **inversé**. Chaque bit envoyé est inversé avec la probabilité ~p~ (~0<p<1~), indépendamment des autres.

Pour se protéger, on envoie chaque bit du message ~r~ fois de suite, où ~r~ est un entier **impair**. Le récepteur garde la valeur la plus fréquente parmi les ~r~ copies reçues. Avec ~r=3~, par exemple, s'il reçoit ~1~, ~0~, ~1~, il garde ~1~.

1. Tripler chaque bit : ~r=3~. On note ~X~ le nombre de copies inversées parmi les ~3~ copies d'un bit.
   a. Justifier que ~X~ suit une loi binomiale et donner ses paramètres.
   b. On note ~f(p)~ la probabilité que le récepteur garde une valeur fausse. Montrer que ~f(p)=3p^2-2p^3~.
   c. Calculer ~f(0.1)~. Commenter.
2. Est-ce toujours utile ?
   a. Montrer que $f(p)-p=-p(1-p)(1-2p)$.
   b. Pour quelles valeurs de ~p~ vaut-il mieux tripler chaque bit que l'envoyer une seule fois ?
   c. Pourquoi ne pas envoyer seulement ~2~ copies ? Calculer la probabilité que les deux copies reçues soient différentes, puis la probabilité qu'elles soient toutes les deux inversées. Que peut faire le récepteur dans chaque cas ?
3. Un message de $1\,000$ bits, avec ~p=0.01~. On dit que le message est **intact** si le récepteur garde la bonne valeur pour chacun de ses $1\,000$ bits.
   a. Quelle est la probabilité que le message soit intact si l'on envoie chaque bit une seule fois ?
   b. Et si l'on triple chaque bit ?
4. Combien de copies ? On garde ~p=0.01~ et $1\,000$ bits. Écrire un programme en Python qui donne le plus petit entier impair ~r~ pour lequel le message est intact avec une probabilité d'au moins ~0.999~. Combien de bits envoie-t-on alors ? Après `from math import comb`, l'instruction `comb(r, k)` donne le coefficient binomial $\binom{r}{k}$.
5. Mieux que répéter. En 1950, Richard Hamming publie un code qui transforme chaque bloc de ~4~ bits du message en un bloc de ~7~ bits, envoyés une seule fois. On admet que le récepteur retrouve les ~4~ bits du message si au plus un des ~7~ bits est inversé. S'il y en a davantage, on compte le bloc comme faux. On garde ~p=0.01~.
   a. Calculer la probabilité qu'un bloc soit juste.
   b. Quelle est la probabilité que le message de $1\,000$ bits soit intact ? Combien de bits envoie-t-on ?
   c. Présenter dans un tableau, pour chaque méthode (une seule copie, code de Hamming, ~3~, ~5~ et ~7~ copies), le nombre de bits envoyés et la probabilité que le message soit intact. Commenter.
