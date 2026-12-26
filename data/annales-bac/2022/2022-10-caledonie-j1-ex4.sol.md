*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

On complète d'abord l'arbre. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

```probtree
E_0:0.4
  R_0:0.99
  R_1:0.01
E_1:0.6
  R_0:0.02
  R_1:0.98
```

1. **Réponse b) : $0{,}396$.**

   On cherche la probabilité de $E_0\cap R_0$ :

   $$\begin{array}{rcl}P(E_0\cap R_0)&=&P(E_0)\times P_{E_0}(R_0)\\
   &=&0{,}4\times0{,}99\\
   &=&0{,}396\end{array}$$
2. **Réponse c) : $0{,}408$.**

   Les évènements $E_0$ et $E_1$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(R_0)&=&P(E_0\cap R_0)+P(E_1\cap R_0)\\
   &=&0{,}396+0{,}6\times0{,}02\\
   &=&0{,}396+0{,}012\\
   &=&0{,}408\end{array}$$
3. **Réponse c) : $0{,}007$.**

   L'évènement $R_1$ est le contraire de $R_0$, donc $P(R_1)=1-0{,}408=0{,}592$. De plus, $P(E_0\cap R_1)=0{,}4\times0{,}01=0{,}004$. Donc :

   $$P_{R_1}(E_0)=\dfrac{P(E_0\cap R_1)}{P(R_1)}=\dfrac{0{,}004}{0{,}592}\approx0{,}007$$
4. **Réponse b) : $0{,}016$.**

   Il y a une erreur quand un $0$ est reçu comme un $1$, ou quand un $1$ est reçu comme un $0$. Ces deux évènements sont incompatibles, donc la probabilité cherchée est :

   $$\begin{array}{rcl}P(E_0\cap R_1)+P(E_1\cap R_0)&=&0{,}004+0{,}012\\
   &=&0{,}016\end{array}$$
5. **Réponse d) : $0{,}085$.**

   On répète $10$ fois, de façon indépendante, la même épreuve : transmettre un octet. Le succès est « l'octet est transmis sans erreur », de probabilité $0{,}88$. Le nombre $X$ d'octets transmis sans erreur suit donc la loi binomiale de paramètres $n=10$ et $p=0{,}88$, et :

   $$P(X=7)=\dbinom{10}{7}\times0{,}88^7\times0{,}12^3$$

   À la calculatrice, $P(X=7)\approx0{,}085$.
6. **Réponse a) : $1-0{,}12^{10}$.**

   L'évènement contraire de « au moins un octet est transmis sans erreur » est « les $10$ octets ont tous une erreur ». Un octet a une erreur avec la probabilité $1-0{,}88=0{,}12.$ Les transmissions sont indépendantes, donc :

   $$P(X\geqslant1)=1-P(X=0)=1-0{,}12^{10}$$
7. **Réponse b) : $N_0=18$.**

   Les transmissions sont indépendantes : la probabilité que les $N$ octets soient tous transmis sans erreur est $0{,}88^N$. On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}0{,}88^N\geqslant0{,}1&\iff&N\ln(0{,}88)\geqslant\ln(0{,}1)\\
   &\iff&N\leqslant\dfrac{\ln(0{,}1)}{\ln(0{,}88)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}88)$, qui est négatif.

   Or $\dfrac{\ln(0{,}1)}{\ln(0{,}88)}\approx18{,}01$. La plus grande valeur de l'entier $N$ est donc $18$.

   *Vérification :* $0{,}88^{18}\approx0{,}1002$ et $0{,}88^{19}\approx0{,}0881$.
