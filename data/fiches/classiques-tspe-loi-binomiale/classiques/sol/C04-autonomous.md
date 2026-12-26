Deux jurés de plus ne changent la décision que si elle tenait à une seule voix : c'est ce cas qu'il faut étudier.

1. On note ~X~ le nombre de jurés qui trouvent la bonne réponse parmi les ~2m+1~ premiers. On répète ~2m+1~ fois la même épreuve, « un juré donne sa réponse », de façon indépendante, avec deux issues : la bonne réponse (succès, de probabilité ~p~) ou la mauvaise. ~X~ compte les succès, donc ~X~ suit la loi $\mathcal{B}(2m+1\,;p)$.

   La décision est bonne si $X\geqslant m+1$. Avec les deux nouveaux jurés, il faut au moins ~m+2~ bonnes réponses en tout.

   **De mauvaise à bonne.** Avant, $X\leqslant m$. Les deux nouveaux apportent au plus ~2~ bonnes réponses, et il en faut ~m+2~ : cela arrive exactement quand ~X=m~ et que les deux nouveaux ont raison. Ils sont indépendants des autres, donc la probabilité est :

   $$\begin{align*} &\binom{2m+1}{m}p^mq^{m+1}\times p^2 \\ &= \binom{2m+1}{m}p^{m+2}q^{m+1} \end{align*}$$

   **De bonne à mauvaise.** Avant, $X\geqslant m+1$. Après, il y a au plus ~m+1~ bonnes réponses : cela arrive exactement quand ~X=m+1~ et que les deux nouveaux se trompent. La probabilité est :

   $$\begin{align*} &\binom{2m+1}{m+1}p^{m+1}q^m\times q^2 \\ &= \binom{2m+1}{m+1}p^{m+1}q^{m+2} \end{align*}$$

   Par symétrie des coefficients binomiaux, $\binom{2m+1}{m+1}=\binom{2m+1}{m}$. La probabilité d'une bonne décision gagne la première probabilité et perd la seconde :

   $$\begin{align*} &M_{2m+3}-M_{2m+1} \\ &= \binom{2m+1}{m}p^{m+1}q^{m+1}(p-q) \end{align*}$$

   Enfin, $p-q=p-(1-p)=2p-1$. **On obtient la relation demandée.**

2. Le nombre $\binom{2m+1}{m}p^{m+1}q^{m+1}$ est strictement positif, donc la différence a le signe de ~2p-1~.

   **Si $p>\dfrac{1}{2}$, chaque ajout de deux jurés rend la décision plus sûre. Si $p<\dfrac{1}{2}$, il la rend moins sûre. Si $p=\dfrac{1}{2}$, il ne change rien : $M_n=\dfrac{1}{2}$ quel que soit ~n~.**

   On a $M_1=p$. La relation avec ~m=0~, puis avec ~m=1~, donne les valeurs suivantes. Dans les deux cas, ~pq=0.24~.

   Pour ~p=0.6~ :

   $$\begin{align*} M_1 &= 0.6 \\ M_3 &= 0.6+1\times0.24\times0.2=0.648 \\ M_5 &= 0.648+3\times0.24^2\times0.2 \\ &= 0.68256 \end{align*}$$

   Pour ~p=0.4~ :

   $$\begin{align*} M_1 &= 0.4 \\ M_3 &= 0.4+1\times0.24\times(-0.2)=0.352 \\ M_5 &= 0.352+3\times0.24^2\times(-0.2) \\ &= 0.31744 \end{align*}$$

3. La majorité trouve la bonne réponse dans deux cas : l'experte a raison et les deux autres ne se trompent pas toutes les deux, ou l'experte se trompe et les deux autres ont raison. Les réponses sont indépendantes :

   $$\begin{align*} &0.9\times(1-0.4^2)+0.1\times0.6^2 \\ &= 0.756+0.036 \\ &= 0.792 \end{align*}$$

   Or ~0.792<0.9~. **Il vaut mieux suivre l'experte seule.** Ce n'est pas une contradiction : la question 2) suppose que tous ont la **même** probabilité de trouver la bonne réponse, ce qui n'est pas le cas ici.

4. La décision est bonne exactement quand le premier juré a raison : **$M_n=p$ quel que soit ~n~**. Les réponses ne sont plus **indépendantes** : un jury où tout le monde copie ne vaut pas mieux qu'un seul juré.
