Chaque duel se calcule avec un arbre à deux épreuves : le premier dé, puis le second.

1.
   a. Les numéros du dé A sont ~3~ et ~6~, ceux du dé B ~2~ et ~5~, ceux du dé C ~1~ et ~4~. Deux dés différents n'ont **aucun numéro en commun**.
   b. Le dé A donne ~3~ avec la probabilité $\dfrac{5}{6}$ et ~6~ avec la probabilité $\dfrac{1}{6}$. Le dé B donne ~2~ ou ~5~, avec la probabilité $\dfrac{1}{2}$ chacun. Sur l'arbre, on écrit le numéro du dé A, puis celui du dé B.

      ```probtree
      3:5/6
        2:1/2
        5:1/2
      6:1/6
        2:1/2
        5:1/2
      ```

      A gagne s'il donne ~6~, ou s'il donne ~3~ et que B donne ~2~ :

      $$\begin{align*} P(N_A>N_B) &= \dfrac{1}{6}+\dfrac{5}{6}\times\dfrac{1}{2} \\ &= \dfrac{2}{12}+\dfrac{5}{12} \\ &= \dfrac{7}{12} \end{align*}$$

   c. B gagne contre C s'il donne ~5~, ou s'il donne ~2~ et que C donne ~1~ :

      $$\begin{align*} P(N_B>N_C) &= \dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{1}{6} \\ &= \dfrac{7}{12} \end{align*}$$

      C gagne contre A seulement s'il donne ~4~ et que A donne ~3~ :

      $$P(N_C>N_A)=\dfrac{5}{6}\times\dfrac{5}{6}=\dfrac{25}{36}$$

   d. Ces trois probabilités dépassent $\dfrac{1}{2}$ : le plus souvent, A bat B, B bat C et... C bat A. **Aucun dé n'est meilleur que les deux autres** : ils se battent en rond, comme à pierre-feuille-ciseaux.

2.
   a. On obtient la même espérance pour les trois dés :

      $$\begin{align*} E(N_A) &= 3\times\dfrac{5}{6}+6\times\dfrac{1}{6}=3.5 \\ E(N_B) &= 2\times\dfrac{1}{2}+5\times\dfrac{1}{2}=3.5 \\ E(N_C) &= 1\times\dfrac{1}{6}+4\times\dfrac{5}{6}=3.5 \end{align*}$$

   b. On utilise $V(X)=E(X^2)-E(X)^2$, avec $3.5^2=12.25$.

      $$\begin{align*} E(N_A^2) &= 9\times\dfrac{5}{6}+36\times\dfrac{1}{6}=13.5 \\ E(N_B^2) &= 4\times\dfrac{1}{2}+25\times\dfrac{1}{2}=14.5 \\ E(N_C^2) &= 1\times\dfrac{1}{6}+16\times\dfrac{5}{6}=13.5 \end{align*}$$

      Donc $V(N_A)=\dfrac{5}{4}$, $V(N_B)=\dfrac{9}{4}$ et $V(N_C)=\dfrac{5}{4}$.

   c. **Non.** Les trois espérances sont égales, et pourtant chaque duel a un favori. A et C ont même la même espérance et la même variance, alors que C bat A avec la probabilité $\dfrac{25}{36}$. L'espérance donne le numéro moyen, pas le nombre de duels gagnés.

3.
   a. D'après la question 1), il faut choisir **C contre A, A contre B, B contre C**.
   b. Si ~p~ est la probabilité de gagner le duel, ~G~ vaut ~1~ avec la probabilité ~p~ et ~-1~ avec la probabilité ~1-p~. Donc $E(G)=p-(1-p)=2p-1$.

      Contre A : $E(G)=2\times\dfrac{25}{36}-1=\dfrac{7}{18}$.

      Contre B ou contre C : $E(G)=2\times\dfrac{7}{12}-1=\dfrac{1}{6}$.

      L'espérance n'est jamais nulle : **le jeu n'est pas équitable**. Celui qui choisit en second gagne en moyenne au moins $\dfrac{1}{6}$ d'euro par partie. Laisser l'autre choisir en premier semble poli, mais c'est un avantage !

4.
   a. Les deux lancers d'un même dé sont indépendants. $S_A$ vaut ~6~ si le dé donne ~3~ puis ~3~, ~12~ s'il donne ~6~ puis ~6~, et ~9~ dans les deux autres cas.

      | $s$ | $6$ | $9$ | $12$ |
      | --- | --- | --- | --- |
      | $P(S_A=s)$ | $\dfrac{25}{36}$ | $\dfrac{10}{36}$ | $\dfrac{1}{36}$ |

      De même, $S_B$ vaut ~4~, ~7~ ou ~10~.

      | $s$ | $4$ | $7$ | $10$ |
      | --- | --- | --- | --- |
      | $P(S_B=s)$ | $\dfrac{1}{4}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ |

   b. La somme ~6~ bat seulement ~4~, la somme ~9~ bat ~4~ et ~7~, la somme ~12~ bat toutes les autres.

      $$\begin{align*} P(S_A>S_B) &= \dfrac{25}{36}\times\dfrac{1}{4}+\dfrac{10}{36}\times\dfrac{3}{4}+\dfrac{1}{36} \\ &= \dfrac{25+30+4}{144} \\ &= \dfrac{59}{144} \end{align*}$$

      Or $\dfrac{59}{144}<\dfrac{1}{2}$, et il n'y a pas d'égalité possible. **C'est maintenant B qui bat A le plus souvent**, alors que A battait B avec un seul lancer.

   c. $S_C$ vaut ~2~, ~5~ ou ~8~.

      | $s$ | $2$ | $5$ | $8$ |
      | --- | --- | --- | --- |
      | $P(S_C=s)$ | $\dfrac{1}{36}$ | $\dfrac{10}{36}$ | $\dfrac{25}{36}$ |

      Pour $S_B$ contre $S_C$ : ~4~ bat seulement ~2~, ~7~ bat ~2~ et ~5~, ~10~ bat toutes les autres.

      $$\begin{align*} P(S_B>S_C) &= \dfrac{1}{4}\times\dfrac{1}{36}+\dfrac{1}{2}\times\dfrac{11}{36}+\dfrac{1}{4} \\ &= \dfrac{1+22+36}{144} \\ &= \dfrac{59}{144} \end{align*}$$

      Pour $S_C$ contre $S_A$ : seule la somme ~8~ peut gagner, et seulement contre ~6~.

      $$P(S_C>S_A)=\dfrac{25}{36}\times\dfrac{25}{36}=\dfrac{625}{1296}$$

   d. Les trois probabilités sont maintenant inférieures à $\dfrac{1}{2}$ : B bat A, C bat B et A bat C le plus souvent. Il faut choisir **B contre A, C contre B, A contre C**. En lançant les dés deux fois, **le cercle tourne en entier dans l'autre sens** !
