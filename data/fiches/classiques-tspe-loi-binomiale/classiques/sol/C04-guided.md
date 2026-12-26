Deux jurés de plus ne changent la décision que si elle tenait à une seule voix : c'est ce cas qu'il faut étudier.

1.
   a. On répète ~3~ fois la même épreuve, « un juré donne sa réponse », de façon indépendante. Chaque épreuve a deux issues : la bonne réponse (succès, de probabilité ~0.6~) ou la mauvaise. $X_3$ compte les succès, donc **$X_3$ suit la loi $\mathcal{B}(3\,;0.6)$**.
   b. Un juré seul trouve la bonne réponse avec la probabilité ~0.6~, donc $M_1=0.6$. À trois, il faut au moins ~2~ bonnes réponses :

      $$\begin{align*} M_3 &= P(X_3\geqslant 2) \\ &= 3\times0.6^2\times0.4+0.6^3 \\ &= 0.648 \end{align*}$$

      De même, $X_5$ suit la loi $\mathcal{B}(5\,;0.6)$, et il faut au moins ~3~ bonnes réponses :

      $$\begin{align*} M_5 &= P(X_5\geqslant 3) \\ &= 10\times0.6^3\times0.4^2+5\times0.6^4\times0.4 \\ &+0.6^5 \\ &= 0.68256 \end{align*}$$

      **$M_1=0.6$, $M_3=0.648$ et $M_5=0.68256$. On conjecture que $M_n$ augmente avec le nombre de jurés.**

2.
   a. La décision est mauvaise avant leur arrivée quand $X_{2m+1}\leqslant m$. Pour qu'elle devienne bonne, il faut au moins ~m+2~ bonnes réponses en tout. Or les deux nouveaux en apportent au plus ~2~ : il en faut donc déjà au moins ~m~, c'est-à-dire **exactement ~m~, et les deux nouveaux doivent trouver la bonne réponse**. Réciproquement, dans ce cas, il y a ~m+2~ bonnes réponses, et la décision est bonne.
   b. La décision est bonne avant leur arrivée quand $X_{2m+1}\geqslant m+1$. Elle devient mauvaise s'il y a au plus ~m+1~ bonnes réponses en tout. **C'est le cas exactement quand $X_{2m+1}=m+1$ et que les deux nouveaux se trompent.**
   c. Comme à la question 1) a), $X_{2m+1}$ suit la loi $\mathcal{B}(2m+1\,;p)$. Les nouveaux jurés sont indépendants des anciens. La décision passe de mauvaise à bonne avec la probabilité :

      $$\begin{align*} &\binom{2m+1}{m}p^mq^{m+1}\times p^2 \\ &= \binom{2m+1}{m}p^{m+2}q^{m+1} \end{align*}$$

      Elle passe de bonne à mauvaise avec la probabilité :

      $$\begin{align*} &\binom{2m+1}{m+1}p^{m+1}q^m\times q^2 \\ &= \binom{2m+1}{m+1}p^{m+1}q^{m+2} \end{align*}$$

      Par symétrie des coefficients binomiaux, $\binom{2m+1}{m+1}=\binom{2m+1}{m}$. Quand les deux jurés arrivent, la probabilité d'une bonne décision gagne la première probabilité et perd la seconde :

      $$\begin{align*} &M_{2m+3}-M_{2m+1} \\ &= \binom{2m+1}{m}p^{m+1}q^{m+1}(p-q) \end{align*}$$

      Enfin, $p-q=p-(1-p)=2p-1$. **On obtient la relation demandée.**

3.
   a. On prend ~m=1~ dans la relation, avec ~p=0.6~, ~q=0.4~ et ~pq=0.24~ :

      $$\begin{align*} M_5 &= M_3+\binom{3}{1}\times0.24^2\times0.2 \\ &= 0.648+0.03456 \\ &= 0.68256 \end{align*}$$

      On retrouve bien $M_5$. On prend ensuite ~m=2~ :

      $$\begin{align*} M_7 &= M_5+\binom{5}{2}\times0.24^3\times0.2 \\ &= 0.68256+0.027648 \\ &= 0.710208 \end{align*}$$

      **Donc $M_7=0.710208$.**
   b. Le nombre $\binom{2m+1}{m}p^{m+1}q^{m+1}$ est strictement positif. La différence $M_{2m+3}-M_{2m+1}$ a donc le signe de ~2p-1~.

      **Si $p>\dfrac{1}{2}$, ajouter deux jurés rend toujours la décision plus sûre. Si $p<\dfrac{1}{2}$, cela la rend toujours moins sûre. Si $p=\dfrac{1}{2}$, cela ne change rien : $M_n=\dfrac{1}{2}$ quel que soit ~n~.**
   c. Avec ~p=0.4~, on a ~pq=0.24~ et ~2p-1=-0.2~ :

      $$\begin{align*} M_3 &= 0.4+1\times0.24\times(-0.2)=0.352 \\ M_5 &= 0.352+3\times0.24^2\times(-0.2) \\ &= 0.31744 \end{align*}$$

      Pour ~51~ jurés, la calculatrice donne $M_{51}=P(X_{51}\geqslant 26)\approx 0.0735$, où $X_{51}$ suit la loi $\mathcal{B}(51\,;0.4)$. **Quand chaque juré se trompe plus d'une fois sur deux, un grand jury se trompe presque toujours** : il vaudrait mieux interroger un seul juré.

4.
   a. La relation de la question 2) c) donne $d_m$, et $d_{m+1}$ en remplaçant ~m~ par ~m+1~. Comme $p>\dfrac{1}{2}$, $d_m$ n'est pas nul, et on peut calculer le quotient :

      $$\dfrac{d_{m+1}}{d_m}=\dfrac{\binom{2m+3}{m+1}}{\binom{2m+1}{m}}\times pq$$

      On écrit les coefficients avec des factorielles :

      $$\begin{align*} \binom{2m+3}{m+1} &= \dfrac{(2m+3)!}{(m+1)!\,(m+2)!} \\ \binom{2m+1}{m} &= \dfrac{(2m+1)!}{m!\,(m+1)!} \end{align*}$$

      Leur quotient est :

      $$\dfrac{(2m+3)(2m+2)}{(m+1)(m+2)}=\dfrac{2(2m+3)}{m+2}$$

      **Donc $d_{m+1}=\dfrac{2(2m+3)}{m+2}\times pq\times d_m$.**
   b. Au départ, ~m=0~ : le jury a un seul juré, $M_1=p$ et $d_0=pq(2p-1)$. À chaque tour, on ajoute deux jurés, puis on prépare la différence suivante. À la fin, le jury compte ~2m+1~ jurés :

      ```python
      def jury(p, objectif):
          q = 1 - p
          m = 0
          M = p
          d = p * q * (2*p - 1)
          while M < objectif:
              M = M + d
              d = d*p*q * 2*(2*m + 3) / (m + 2)
              m = m + 1
          return 2*m + 1
      ```

      Comme $p>\dfrac{1}{2}$, la limite de $M_n$ est ~1~ : la boucle finit par s'arrêter si `objectif` est strictement inférieur à ~1~.
   c. On appelle la fonction pour les deux valeurs de ~p~ :

      ```python
      print(jury(0.6, 0.95), jury(0.51, 0.95))
      ```

      Le programme affiche `67 6763`. **Il faut ~67~ jurés si ~p=0.6~, et $6\,763$ jurés si ~p=0.51~.** Pour ~p=0.6~, $M_{65}\approx 0.9490$ et $M_{67}\approx 0.9515$. Quand chacun fait à peine mieux que le hasard, il faut une foule pour décider presque à coup sûr.

5.
   a. La majorité trouve la bonne réponse dans deux cas : l'experte a raison et les deux autres ne se trompent pas toutes les deux, ou l'experte se trompe et les deux autres ont raison. Les réponses sont indépendantes :

      $$\begin{align*} &0.9\times(1-0.4^2)+0.1\times0.6^2 \\ &= 0.756+0.036 \\ &= 0.792 \end{align*}$$

      Or ~0.792<0.9~. **Il vaut mieux suivre l'experte seule.** Le résultat de la question 3) b) suppose que tous ont la même probabilité de trouver la bonne réponse.
   b. La décision est bonne exactement quand le premier juré a raison : **$M_n=p$ quel que soit ~n~**. Les réponses ne sont plus **indépendantes** : un jury où tout le monde copie ne vaut pas mieux qu'un seul juré.
