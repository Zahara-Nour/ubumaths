Deux dés différents n'ont aucun numéro en commun : il n'y a jamais d'égalité, et chaque duel a un gagnant. On calcule chaque probabilité avec un arbre à deux épreuves.

1. **A contre B.** Sur l'arbre, on écrit le numéro du dé A, puis celui du dé B.

   ```probtree
   3:5/6
     2:1/2
     5:1/2
   6:1/6
     2:1/2
     5:1/2
   ```

   A gagne s'il donne ~6~, ou s'il donne ~3~ et que B donne ~2~. La probabilité est :

   $$\dfrac{1}{6}+\dfrac{5}{6}\times\dfrac{1}{2}=\dfrac{7}{12}$$

   B gagne donc avec la probabilité $\dfrac{5}{12}$.

   **B contre C.** B gagne s'il donne ~5~, ou s'il donne ~2~ et que C donne ~1~. La probabilité est :

   $$\dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{1}{6}=\dfrac{7}{12}$$

   C gagne donc avec la probabilité $\dfrac{5}{12}$.

   **C contre A.** C gagne seulement s'il donne ~4~ et que A donne ~3~. La probabilité est :

   $$\dfrac{5}{6}\times\dfrac{5}{6}=\dfrac{25}{36}$$

   A gagne donc avec la probabilité $\dfrac{11}{36}$.

   Le plus souvent, A bat B, B bat C et C bat A : **aucun dé n'est meilleur que les deux autres**.

2. Les espérances sont :

   - dé A : $3\times\dfrac{5}{6}+6\times\dfrac{1}{6}=3.5$ ;
   - dé B : $2\times\dfrac{1}{2}+5\times\dfrac{1}{2}=3.5$ ;
   - dé C : $1\times\dfrac{1}{6}+4\times\dfrac{5}{6}=3.5$.

   Elles sont égales, et pourtant chaque duel a un favori : **l'espérance ne permet pas de savoir quel dé gagne le plus souvent**.

3. Il faut choisir **C contre A, A contre B, B contre C**. Soit ~p~ la probabilité de gagner le duel et ~G~ le gain net, en euros : ~G~ vaut ~1~ avec la probabilité ~p~ et ~-1~ avec la probabilité ~1-p~. Donc $E(G)=p-(1-p)=2p-1$.

   - Contre A : $E(G)=2\times\dfrac{25}{36}-1=\dfrac{7}{18}$.
   - Contre B ou contre C : $E(G)=2\times\dfrac{7}{12}-1=\dfrac{1}{6}$.

   Comme $\dfrac{7}{18}>\dfrac{1}{6}$, **l'espérance est d'au moins $\dfrac{1}{6}$ d'euro dans tous les cas**.

4. Les deux lancers d'un même dé sont indépendants. On note $S_A$ et $S_B$ les sommes obtenues.

   | $s$ | $6$ | $9$ | $12$ |
   | --- | --- | --- | --- |
   | $P(S_A=s)$ | $\dfrac{25}{36}$ | $\dfrac{10}{36}$ | $\dfrac{1}{36}$ |

   | $s$ | $4$ | $7$ | $10$ |
   | --- | --- | --- | --- |
   | $P(S_B=s)$ | $\dfrac{1}{4}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ |

   La somme ~6~ bat seulement ~4~, la somme ~9~ bat ~4~ et ~7~, la somme ~12~ bat toutes les autres.

   $$\begin{align*} P(S_A>S_B) &= \dfrac{25}{36}\times\dfrac{1}{4}+\dfrac{10}{36}\times\dfrac{3}{4}+\dfrac{1}{36} \\ &= \dfrac{25+30+4}{144} \\ &= \dfrac{59}{144} \end{align*}$$

   Il n'y a toujours pas d'égalité possible, donc B gagne avec la probabilité $1-\dfrac{59}{144}=\dfrac{85}{144}$. **Il vaut mieux avoir le dé B** : en lançant les dés deux fois au lieu d'une, le favori change !
