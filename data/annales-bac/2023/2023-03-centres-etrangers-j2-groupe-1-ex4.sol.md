**Modélisation**

On note $X$ le nombre de candidats qualifiés pour la deuxième phase. Pour chacun des $4$ candidats, on répète la même épreuve : il se qualifie, avec la probabilité $0{,}6$, ou non. La qualification ne dépend que du hasard, donc on considère que ces épreuves sont indépendantes.

$X$ suit alors la loi binomiale de paramètres $n=4$ et $p=0{,}6$. Pour tout entier $k$ compris entre $0$ et $4$ :

$$P(X=k)=\dbinom{4}{k}\times0{,}6^k\times0{,}4^{4-k}$$

On obtient la loi de $X$ :

| $k$ | $P(X=k)$ |
| --- | --- |
| $0$ | $0{,}4^4=0{,}0256$ |
| $1$ | $4\times0{,}6\times0{,}4^3=0{,}1536$ |
| $2$ | $6\times0{,}6^2\times0{,}4^2=0{,}3456$ |
| $3$ | $4\times0{,}6^3\times0{,}4=0{,}3456$ |
| $4$ | $0{,}6^4=0{,}1296$ |

**Condition n° 1**

La deuxième phase a lieu lorsque deux candidats au moins sont qualifiés, c'est-à-dire lorsque $X\geqslant2$. On passe par l'évènement contraire :

$$\begin{array}{rcl}P(X\geqslant2)&=&1-P(X=0)-P(X=1)\\
&=&1-0{,}0256-0{,}1536\\
&=&0{,}8208\end{array}$$

La deuxième phase a lieu dans environ $82\,\%$ des cas, ce qui dépasse $80\,\%$. La condition n° 1 est vérifiée.

**Condition n° 2**

On note $D$ la durée, en minutes, de la deuxième phase. D'après le tableau de l'énoncé, $D$ prend les valeurs $0$, $5$, $9$ et $11$ :

- $D=0$ lorsque $X\leqslant1$, avec la probabilité $0{,}0256+0{,}1536=0{,}1792$ ;
- $D=5$ lorsque $X=2$, avec la probabilité $0{,}3456$ ;
- $D=9$ lorsque $X=3$, avec la probabilité $0{,}3456$ ;
- $D=11$ lorsque $X=4$, avec la probabilité $0{,}1296$.

La durée moyenne est l'espérance de $D$ :

$$\begin{array}{rcl}E(D)&=&0\times0{,}1792+5\times0{,}3456\\
&&+\;9\times0{,}3456+11\times0{,}1296\\
&=&1{,}728+3{,}1104+1{,}4256\\
&=&6{,}264\end{array}$$

La durée moyenne de la deuxième phase est d'environ $6{,}26$ minutes : elle dépasse $6$ minutes. La condition n° 2 n'est pas vérifiée.

**Conclusion**

Les deux conditions doivent être vérifiées en même temps, et la seconde ne l'est pas : **le jeu ne peut pas être retenu**.
