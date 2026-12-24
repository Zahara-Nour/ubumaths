**Partie A**

1. Un contrôle est total une fois sur dix : $P(T)=0{,}1$, donc $P(\overline{T})=0{,}9$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   T:0.1
     E:0.3
     \overline{E}:0.7
   \overline{T}:0.9
     E:0.15
     \overline{E}:0.85
   ```

   On multiplie les probabilités le long du chemin :

   $$\begin{array}{rcl}P(\overline{T}\cap E)&=&P(\overline{T})\times P_{\overline{T}}(E)\\
   &=&0{,}9\times0{,}15\\
   &=&0{,}135.\end{array}$$
2. Les évènements $T$ et $\overline{T}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(E)&=&P(T\cap E)+P(\overline{T}\cap E)\\
   &=&0{,}1\times0{,}3+0{,}135\\
   &=&0{,}165.\end{array}$$
3. On cherche la probabilité de $T$ sachant $E$ :

   $$P_E(T)=\dfrac{P(T\cap E)}{P(E)}=\dfrac{0{,}03}{0{,}165}\approx0{,}18.$$

**Partie B**

1. La caisse déclenche 15 contrôles indépendants, et chacun met en évidence une erreur avec la probabilité $0{,}165$. $X$ suit donc la loi binomiale de paramètres $n=15$ et $p=0{,}165$.
2. On applique la formule de la loi binomiale :

   $$P(X=5)=\binom{15}{5}\times0{,}165^5\times0{,}835^{10}$$

   À la calculatrice, $P(X=5)\approx0{,}06$.
3. L'évènement contraire de « au moins une erreur est détectée » est « aucune erreur n'est détectée », c'est-à-dire $X=0$. Donc :

   $$P(X\geqslant1)=1-P(X=0)=1-0{,}835^{15}$$

   À la calculatrice, $P(X\geqslant1)\approx0{,}93$.
4. On note $n$ le nombre de contrôles déclenchés dans la journée. Comme à la question précédente, la probabilité qu'au moins une erreur soit détectée est $1-0{,}835^n$. On veut $1-0{,}835^n>0{,}99$, c'est-à-dire $0{,}835^n<0{,}01$. On résout cette inéquation, en utilisant la stricte croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}0{,}835^n<0{,}01&\iff&n\ln(0{,}835)<\ln(0{,}01)\\
   &\iff&n>\dfrac{\ln(0{,}01)}{\ln(0{,}835)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}835)$, qui est négatif.

   Or $\dfrac{\ln(0{,}01)}{\ln(0{,}835)}\approx25{,}5$. La caisse doit donc déclencher **au moins 26 contrôles** par jour.

**Partie C**

1. $X_1$ suit la loi binomiale de paramètres $n=20$ et $p=0{,}165$. Donc :

   $$E(X_1)=np=20\times0{,}165=3{,}3$$

   $$\begin{array}{rcl}V(X_1)&=&np(1-p)\\
   &=&3{,}3\times0{,}835\\
   &=&2{,}7555.\end{array}$$
2. Les variables $X_1$, $X_2$ et $X_3$ suivent la même loi : elles ont la même espérance et la même variance.

   Par linéarité de l'espérance :

   $$\begin{array}{rcl}E(S)&=&E(X_1)+E(X_2)+E(X_3)\\
   &=&3\times3{,}3\\
   &=&9{,}9.\end{array}$$

   De plus, $X_1$, $X_2$ et $X_3$ sont indépendantes, donc leurs variances s'ajoutent :

   $$\begin{array}{rcl}V(S)&=&V(X_1)+V(X_2)+V(X_3)\\
   &=&3\times2{,}7555\\
   &=&8{,}2665.\end{array}$$
3. Le nombre total d'erreurs est $S$. On traduit la condition par un écart à $10$ :

   $$\begin{array}{rcl}6<S<14&\iff&-4<S-10<4\\
   &\iff&|S-10|<4\end{array}$$

   On applique l'inégalité de Bienaymé-Tchebychev à $S$, avec $E(S)=10$ et $\delta=4$ :

   $$P\left(|S-10|\geqslant4\right)\leqslant\dfrac{V(S)}{4^2}=\dfrac{8{,}2665}{16}$$

   Or $\dfrac{8{,}2665}{16}\approx0{,}5167$, donc $P\left(|S-10|\geqslant4\right)\leqslant0{,}52$.

   On passe à l'évènement contraire :

   $$\begin{array}{rcl}P(6<S<14)&=&1-P\left(|S-10|\geqslant4\right)\\
   &\geqslant&1-\dfrac{8{,}2665}{16}\end{array}$$

   Comme $1-\dfrac{8{,}2665}{16}\approx0{,}483$, la probabilité cherchée est bien supérieure à $0{,}48$.
