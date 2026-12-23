1. D'après l'énoncé, $P(C)=0{,}02$, $P(V)=0{,}9$ et $P_C(V)=0{,}62$.
2.
   1. On multiplie les probabilités :

      $$\begin{array}{rcl}P(C\cap V)&=&P(C)\times P_C(V)\\
      &=&0{,}02\times0{,}62\\
      &=&0{,}0124.\end{array}$$
   2. Les évènements $C$ et $\overline{C}$ forment une partition de l'univers. D'après la formule des probabilités totales, $P(V)=P(C\cap V)+P\left(\overline{C}\cap V\right)$. Donc :

      $$P\left(\overline{C}\cap V\right)=0{,}9-0{,}0124=0{,}8876.$$
3. On calcule les probabilités qui manquent :
   - $P\left(\overline{C}\right)=1-0{,}02=0{,}98$ ;
   - $P_C\left(\overline{V}\right)=1-0{,}62=0{,}38$ ;
   - $P_{\overline{C}}(V)=\dfrac{P\left(\overline{C}\cap V\right)}{P\left(\overline{C}\right)}=\dfrac{0{,}8876}{0{,}98}\approx0{,}9057$ ;
   - $P_{\overline{C}}\left(\overline{V}\right)\approx1-0{,}9057$, soit $0{,}0943$ environ.

   ```probtree
   C:0.02
     V:0.62
     \overline{V}:0.38
   \overline{C}:0.98
     V:0.9057
     \overline{V}:0.0943
   ```
4. Par définition d'une probabilité conditionnelle :

   $$P_V(C)=\dfrac{P(C\cap V)}{P(V)}=\dfrac{0{,}0124}{0{,}9}\approx0{,}0138.$$

   **Interprétation :** environ 1,38 % des personnes vaccinées ont été contaminées.
5.
   1. **Affirmation fausse.** On compare $P\left(\overline{C}\cap V\right)$ et $P\left(\overline{C}\cap\overline{V}\right)$. On connaît $P\left(\overline{C}\cap V\right)=0{,}8876$, et :

      $$\begin{array}{rcl}P\left(\overline{C}\cap\overline{V}\right)&=&P\left(\overline{C}\right)-P\left(\overline{C}\cap V\right)\\
      &=&0{,}98-0{,}8876\\
      &=&0{,}0924\end{array}$$

      Or $10\times0{,}0924=0{,}924$, et $0{,}8876\neq0{,}924$. Parmi les personnes non contaminées, il y a environ 9,6 fois plus de personnes vaccinées que de personnes non vaccinées, et non dix fois plus.
   2. **Affirmation vraie.** On cherche la probabilité de $\overline{C}$ sachant $V$ :

      $$P_V\left(\overline{C}\right)=1-P_V(C)\approx1-0{,}0138$$

      On obtient $P_V\left(\overline{C}\right)\approx0{,}9862$. Environ 98,62 % de la population vaccinée n'a pas été contaminée, ce qui est plus que 98 %.
6.
   1. On répète 20 fois, de façon identique et indépendante (tirages avec remise), une épreuve à deux issues : la personne est contaminée, avec la probabilité $0{,}02$, ou elle ne l'est pas. C'est un schéma de Bernoulli, et $X$ compte le nombre de succès.

      Donc $X$ suit la loi binomiale de paramètres $n=20$ et $p=0{,}02$.
   2. Pour tout entier $k$ compris entre $0$ et $n$ :

      $$P(X=k)=\dbinom{n}{k}\,p^k\,(1-p)^{n-k}$$

      Ici $n=20$, $p=0{,}02$ et $k=4$ :

      $$P(X=4)=\dbinom{20}{4}\times0{,}02^4\times0{,}98^{16}$$

      À la calculatrice, $P(X=4)\approx0{,}0006$.
