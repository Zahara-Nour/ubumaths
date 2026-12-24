**Partie A**

1. L'énoncé donne $P(V)=0{,}6$, $P_V(L)=0{,}2$ et $P(L)=0{,}42$. Sur chaque nœud, la somme des probabilités des branches vaut $1$. On ne connaît pas encore $P_{\overline{V}}(L)$ :

   ```probtree
   V:0.6
     L:0.2
     \overline{L}:0.8
   \overline{V}:0.4
     L:...
     \overline{L}:...
   ```
2. On cherche la probabilité de $V\cap\,\overline{L}$ :

   $$\begin{array}{rcl}P\left(V\cap\,\overline{L}\right)&=&P(V)\times P_V\left(\overline{L}\right)\\
   &=&0{,}6\times0{,}8\\
   &=&0{,}48.\end{array}$$
3. Les évènements $V$ et $\overline{V}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$P(L)=P(V\cap L)+P\left(\overline{V}\,\cap\,L\right)$$

   Or $P(V\cap L)=P(V)\times P_V(L)=0{,}6\times0{,}2=0{,}12$. Donc :

   $$P\left(\overline{V}\,\cap\,L\right)=0{,}42-0{,}12=0{,}30.$$
4. Par définition d'une probabilité conditionnelle :

   $$P_{\overline{V}}(L)=\dfrac{P\left(\overline{V}\,\cap\,L\right)}{P\left(\overline{V}\right)}=\dfrac{0{,}30}{0{,}4}=0{,}75.$$

   On peut maintenant compléter l'arbre :

   ```probtree
   V:0.6
     L:0.2
     \overline{L}:0.8
   \overline{V}:0.4
     L:0.75
     \overline{L}:0.25
   ```
5. On cherche la probabilité de $V$ sachant $L$ :

   $$P_L(V)=\dfrac{P(V\cap L)}{P(L)}=\dfrac{0{,}12}{0{,}42}\approx0{,}29.$$

**Partie B**

1. L'énoncé donne $P_{\overline{L}}(A)=0{,}12$ et $P_L(A)=0{,}005$. De plus, $P\left(\overline{L}\right)=1-0{,}42=0{,}58$. Donc :

   $$\begin{array}{rcl}P(L\cap A)&=&P(L)\times P_L(A)\\
   &=&0{,}42\times0{,}005\\
   &=&0{,}0021\end{array}$$

   et

   $$\begin{array}{rcl}P\left(\overline{L}\,\cap\,A\right)&=&P\left(\overline{L}\right)\times P_{\overline{L}}(A)\\
   &=&0{,}58\times0{,}12\\
   &=&0{,}0696.\end{array}$$
2. Les évènements $L$ et $\overline{L}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$P(A)=0{,}0021+0{,}0696=0{,}0717$$

   Pour $1\,000$ bateaux loués, le nombre moyen d'avaries est $1\,000\times0{,}0717=71{,}7$. L'entreprise peut s'attendre à environ $72$ avaries.

**Partie C**

1. $X$ suit la loi binomiale de paramètres $n=40$ et $p=0{,}42$.
2. L'évènement contraire de « au moins $15$ clients » est « au plus $14$ clients ». À la calculatrice, $P(X\leqslant14)\approx0{,}232$, et :

   $$P(X\geqslant15)=1-P(X\leqslant14)\approx0{,}768.$$
