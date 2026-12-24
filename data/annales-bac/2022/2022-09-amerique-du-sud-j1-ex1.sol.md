**Partie A**

1. L'énoncé donne $P(D)=0{,}01$ et $P_D(A)=0{,}97$. On en déduit $P\left(\overline{D}\right)=0{,}99$ et $P_D\left(\overline{A}\right)=0{,}03$. Les deux dernières probabilités ne sont pas encore connues.

   ```probtree
   D:0.01
     A:0.97
     \overline{A}:0.03
   \overline{D}:0.99
     A:...
     \overline{A}:...
   ```
2.
   1. On cherche la probabilité de $D\cap A$ :

      $$\begin{array}{rcl}P(D\cap A)&=&P(D)\times P_D(A)\\
      &=&0{,}01\times0{,}97\\
      &=&0{,}0097.\end{array}$$
   2. On cherche maintenant $P_A(D)$, la probabilité de $D$ sachant $A$. Par définition :

      $$P_A(D)=\dfrac{P(D\cap A)}{P(A)}=\dfrac{0{,}0097}{0{,}014\,65}\approx0{,}662.$$
3. Les évènements $D$ et $\overline{D}$ forment une partition de l'univers. D'après la formule des probabilités totales, $P(A)=P(D\cap A)+P\left(\overline{D}\,\cap\,A\right)$, donc :

   $$P\left(\overline{D}\,\cap\,A\right)=0{,}014\,65-0{,}0097=0{,}004\,95$$

   On en déduit la probabilité cherchée :

   $$P_{\overline{D}}(A)=\dfrac{P\left(\overline{D}\,\cap\,A\right)}{P\left(\overline{D}\right)}=\dfrac{0{,}004\,95}{0{,}99}=0{,}005.$$

   Comme $1-0{,}005=0{,}995$, on peut compléter l'arbre :

   ```probtree
   D:0.01
     A:0.97
     \overline{A}:0.03
   \overline{D}:0.99
     A:0.005
     \overline{A}:0.995
   ```
4. L'alarme ne fonctionne pas normalement lorsque l'un des évènements $D\,\cap\,\overline{A}$ ou $\overline{D}\,\cap\,A$ se réalise. Ces deux évènements sont incompatibles : on additionne leurs probabilités.

   D'une part, $P\left(D\,\cap\,\overline{A}\right)=0{,}01\times0{,}03=0{,}0003$. D'autre part, $P\left(\overline{D}\,\cap\,A\right)=0{,}004\,95$ d'après la question 3. Au total :

   $$0{,}0003+0{,}004\,95=0{,}005\,25.$$

   Elle est bien inférieure à $0{,}01$.

**Partie B**

1. On répète $5$ fois, de façon identique et indépendante (tirage avec remise), une épreuve de Bernoulli dont le succès est « l'alarme ne fonctionne pas normalement », de probabilité $0{,}005\,25$. La variable aléatoire $X$ compte les succès : elle suit la loi binomiale de paramètres $n=5$ et $p=0{,}005\,25$.
2. On a $1-p=0{,}994\,75$. Le coefficient binomial « 1 parmi 5 » vaut $5$, donc :

   $$\begin{array}{rcl}P(X=1)&=&5\times0{,}005\,25\times0{,}994\,75^4\\
   &\approx&0{,}0257.\end{array}$$
3. « Au moins un système ne fonctionne pas normalement » se traduit par $X\geqslant1$. On passe par l'évènement contraire :

   $$\begin{array}{rcl}P(X\geqslant1)&=&1-P(X=0)\\
   &=&1-0{,}994\,75^5\\
   &\approx&0{,}0260.\end{array}$$

**Partie C**

Soit $Y$ la variable aléatoire qui donne le nombre de systèmes ne fonctionnant pas normalement parmi les $n$ systèmes prélevés. Comme dans la partie B, $Y$ suit une loi binomiale, de paramètres $n$ et $0{,}005\,25$. Donc :

$$P(Y\geqslant1)=1-P(Y=0)=1-0{,}994\,75^n$$

On résout l'inéquation, en utilisant la stricte croissance de la fonction $\ln$ :

$$\begin{array}{l}1-0{,}994\,75^n>0{,}07\\
\iff0{,}994\,75^n<0{,}93\\
\iff n\ln(0{,}994\,75)<\ln(0{,}93)\\
\iff n>\dfrac{\ln(0{,}93)}{\ln(0{,}994\,75)}\end{array}$$

Le sens change à la dernière ligne, car on divise par $\ln(0{,}994\,75)$, qui est négatif.

Or $\dfrac{\ln(0{,}93)}{\ln(0{,}994\,75)}\approx13{,}8$. Le plus petit entier $n$ qui convient est donc $14$.
