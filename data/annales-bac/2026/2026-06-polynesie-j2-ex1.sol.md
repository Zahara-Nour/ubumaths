**Partie A**

1. L'énoncé donne $P(F)=0{,}4$, $P_F(I)=0{,}3375$ et $P_{\overline{F}}(I)=0{,}5425$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   F:0.4
     I:0.3375
     \overline{I}:0.6625
   \overline{F}:0.6
     I:0.5425
     \overline{I}:0.4575
   ```
2. On cherche la probabilité de $F\,\cap\,I$ :

   $$P(F\,\cap\,I)=P(F)\times P_F(I)=0{,}4\times0{,}3375$$

   Donc $P(F\,\cap\,I)=0{,}135$.
3. Les évènements $F$ et $\overline{F}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(I)&=&P(F\,\cap\,I)+P\left(\overline{F}\,\cap\,I\right)\\
   &=&0{,}135+0{,}6\times0{,}5425\\
   &=&0{,}135+0{,}3255\\
   &=&0{,}4605.\end{array}$$
4. On cherche la probabilité de $F$ sachant $I$ :

   $$P_I(F)=\dfrac{P(F\,\cap\,I)}{P(I)}=\dfrac{0{,}135}{0{,}4605}\approx0{,}293.$$

**Partie B**

1.
   1. On interroge $n$ filles. Pour chacune, il y a deux issues : elle souhaite devenir ingénieure (succès), avec la probabilité $0{,}15$, ou non. Le prélèvement est assimilé à des tirages avec remise : les $n$ épreuves sont identiques et indépendantes.

      La variable aléatoire $X$ compte le nombre de succès. Elle suit donc la loi binomiale de paramètres $n$ et $0{,}15$.
   2. L'espérance d'une loi binomiale de paramètres $n$ et $p$ est $np$. Donc $E(X)=0{,}15\,n$.
2. L'évènement contraire de « au moins une fille souhaite devenir ingénieure » est « aucune fille ne souhaite devenir ingénieure », c'est-à-dire $X=0$. Donc :

   $$P(X\geqslant1)=1-P(X=0)=1-0{,}85^n$$

   On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}1-0{,}85^n\geqslant0{,}99&\iff&0{,}85^n\leqslant0{,}01\\
   &\iff&n\ln(0{,}85)\leqslant\ln(0{,}01)\\
   &\iff&n\geqslant\dfrac{\ln(0{,}01)}{\ln(0{,}85)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}85)$, qui est négatif.

   Or $\dfrac{\ln(0{,}01)}{\ln(0{,}85)}\approx28{,}3$. Il faut donc interroger au moins $29$ lycéennes.
3. Ici, $X$ suit la loi binomiale de paramètres $29$ et $0{,}15$. Le quart de $29$ est $7{,}25$. Comme $X$ prend des valeurs entières, « au moins le quart des filles » se traduit par $X\geqslant8$.

   À la calculatrice :

   $$P(X\geqslant8)=1-P(X\leqslant7)\approx0{,}059.$$

**Partie C**

1. La variable aléatoire $S$ est la somme des dix nombres obtenus dans les dix académies. Elle représente donc le nombre total de filles qui envisagent de devenir ingénieures parmi les $15\,000$ lycéennes interrogées.
2. Par linéarité de l'espérance :

   $$\begin{array}{rcl}E(S)&=&E(X_1)+\cdots+E(X_{10})\\
   &=&10\times225\\
   &=&2\,250.\end{array}$$

   Les variables aléatoires $X_1,$ $\ldots,$ $X_{10}$ sont indépendantes, donc la variance de leur somme est la somme de leurs variances :

   $$\begin{array}{rcl}V(S)&=&V(X_1)+\cdots+V(X_{10})\\
   &=&10\times191{,}25\\
   &=&1\,912{,}5.\end{array}$$
3. L'intervalle $]2\,000\,;\,2\,500[$ est centré en $E(S)=2\,250$, et ses bornes sont à la distance $250$ du centre. L'évènement $2\,000<S<2\,500$ s'écrit donc :

   $$\left|S-2\,250\right|<250$$

   On applique l'inégalité de Bienaymé-Tchebychev à $S$, avec $\delta=250$ :

   $$P\left(\left|S-E(S)\right|\geqslant\delta\right)\leqslant\dfrac{V(S)}{\delta^2}$$

   Ici, $\dfrac{V(S)}{\delta^2}=\dfrac{1\,912{,}5}{250^2}=0{,}0306$. Donc :

   $$P\left(\left|S-2\,250\right|\geqslant250\right)\leqslant0{,}0306$$

   On passe à l'évènement contraire :

   $$P(2\,000<S<2\,500)\geqslant1-0{,}0306=0{,}9694$$

   Or $0{,}9694>0{,}95$ : **l'affirmation est vraie**.
