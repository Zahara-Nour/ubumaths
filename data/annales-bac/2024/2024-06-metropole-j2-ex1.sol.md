1. $91{,}7\,\%$ des étudiants interrogés ont répondu « oui », donc $P(Q)=0{,}917$.

   Parmi les étudiants ayant échoué, $65\,\%$ ont répondu « non », donc $P_{\overline{R}}\left(\overline{Q}\right)=0{,}65$.
2.
   1. L'énoncé donne aussi $P_R(Q)=0{,}98$. À partir de chaque nœud, la somme des probabilités des branches vaut $1$.

      ```probtree
      R:x
        Q:0.98
        \overline{Q}:0.02
      \overline{R}:1-x
        Q:0.35
        \overline{Q}:0.65
      ```
   2. Les évènements $R$ et $\overline{R}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}P(Q)&=&P(R\cap Q)+P\left(\overline{R}\,\cap\,Q\right)\\
      &=&0{,}98x+0{,}35(1-x)\\
      &=&0{,}63x+0{,}35\end{array}$$

      Or $P(Q)=0{,}917$, donc $0{,}63x=0{,}917-0{,}35=0{,}567$. Donc :

      $$x=\dfrac{0{,}567}{0{,}63}=0{,}9.$$
3. On cherche la probabilité de $R$ sachant $Q$ :

   $$P_Q(R)=\dfrac{P(R\cap Q)}{P(Q)}=\dfrac{0{,}9\times0{,}98}{0{,}917}\approx0{,}962$$

   La probabilité qu'un étudiant ayant répondu « oui » ait réussi l'examen est environ $0{,}962$.
4. On cherche l'entier $k$ tel que la probabilité $P(N\geqslant k)$ soit égale à $0{,}65$ environ. Cette probabilité diminue quand $k$ augmente.

   Comme $N$ prend des valeurs entières, $P(N\geqslant k)=1-P(N\leqslant k-1)$. À la calculatrice, avec la loi binomiale de paramètres $20$ et $0{,}615$ :

   | $k$ | $P(N\geqslant k)$ |
   | :-: | :-: |
   | $11$ | $0{,}797$ |
   | $12$ | $0{,}649$ |
   | $13$ | $0{,}471$ |

   La valeur la plus proche de $0{,}65$ est obtenue pour $k=12$. La directrice doit donc récompenser les étudiants à partir de la note **12** : environ $65\,\%$ des étudiants seront récompensés.
5. Chaque variable $N_i$ suit la loi binomiale de paramètres $20$ et $0{,}615$. Donc :

   $$E(N_i)=20\times0{,}615=12{,}3$$

   et

   $$V(N_i)=20\times0{,}615\times0{,}385=4{,}7355$$

   Par linéarité de l'espérance :

   $$E(S)=10\times12{,}3=123.$$

   Les dix variables sont indépendantes, donc la variance de leur somme est la somme de leurs variances :

   $$V(S)=10\times4{,}7355=47{,}355.$$
6.
   1. La variable $S$ est la somme des dix notes. Donc $M$ modélise la moyenne des notes obtenues à l'examen par les dix étudiants interrogés.
   2. Par linéarité de l'espérance :

      $$E(M)=\dfrac{1}{10}E(S)=\dfrac{123}{10}=12{,}3.$$

      Pour la variance, on utilise $V(aX)=a^2V(X)$ :

      $$V(M)=\dfrac{1}{10^2}V(S)=\dfrac{47{,}355}{100}=0{,}473\,55.$$
   3. On remarque que $10{,}3=12{,}3-2$ et $14{,}3=12{,}3+2$. L'évènement $10{,}3<M<14{,}3$ s'écrit donc $|M-12{,}3|<2$. Son évènement contraire est $|M-12{,}3|\geqslant2$.

      On applique l'inégalité de Bienaymé-Tchebychev à $M$, avec $\delta=2$ :

      $$P(|M-12{,}3|\geqslant2)\leqslant\dfrac{V(M)}{2^2}$$

      Or $\dfrac{V(M)}{2^2}=\dfrac{0{,}473\,55}{4}\approx0{,}118$, nombre inférieur à $0{,}12$. Donc :

      $$P(10{,}3<M<14{,}3)\geqslant1-0{,}12=0{,}88$$

      Cette probabilité est supérieure à $0{,}88$, donc à $0{,}80$ : l'affirmation est justifiée.
