**Partie A**

1. Les tomates viennent de A à $60\,\%$, donc $P(B)=1-0{,}6=0{,}4$. Parmi celles de A, $95\,\%$ sont commercialisables, donc $P_A\left(\overline{C}\right)=1-0{,}95=0{,}05$.

   ```probtree
   A:0.6
     C:0.95
     \overline{C}:0.05
   B:0.4
     C:\;
     \overline{C}:\;
   ```
2.
   1. On cherche la probabilité de $A\,\cap\,C\;:$

      $$\begin{array}{rcl}P(A\,\cap\,C)&=&P(A)\times P_A(C)\\
      &=&0{,}6\times0{,}95\\
      &=&0{,}57.\end{array}$$
   2. Les évènements $A$ et $B$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$P(C)=P(A\,\cap\,C)+P(B\,\cap\,C)$$

      Or $P(C)=0{,}91$, car $91\,\%$ du stock est commercialisable. Donc :

      $$P(B\,\cap\,C)=0{,}91-0{,}57=0{,}34$$

      On en déduit :

      $$P_B(C)=\dfrac{P(B\,\cap\,C)}{P(B)}=\dfrac{0{,}34}{0{,}4}=0{,}85.$$
   3. On compare les probabilités de $A$ et de $B$ sachant que la tomate n'est pas commercialisable. On a $P\left(\overline{C}\right)=1-0{,}91=0{,}09$.

      Pour le fournisseur A, $P\left(A\,\cap\;\overline{C}\right)=0{,}6\times0{,}05=0{,}03$, donc :

      $$P_{\overline{C}}(A)=\dfrac{0{,}03}{0{,}09}=\dfrac{1}{3}$$

      Une tomate qui ne vient pas de A vient de B, donc :

      $$P_{\overline{C}}(B)=1-\dfrac{1}{3}=\dfrac{2}{3}$$

      La première probabilité est la moitié de la seconde : **le responsable a raison**.

**Partie B**

1.
   1. L'échantillon compte 15 tomates, chacune non commercialisable avec la probabilité $0{,}09$ : $X$ suit la loi binomiale de paramètres $n=15$ et $p=0{,}09$.
   2. On cherche $P(X=2)$ :

      $$P(X=2)=\dbinom{15}{2}\times0{,}09^2\times0{,}91^{13}$$

      À la calculatrice, $P(X=2)\approx0{,}250$.
   3. « Au plus deux » se traduit par $X\leqslant2$. À la calculatrice, $P(X\leqslant2)\approx0{,}853$.
2.
   1. $X_n$ suit la loi binomiale de paramètres $n$ et $0{,}09$, donc $E(X_n)=0{,}09\,n$ et $V(X_n)=n\times0{,}09\times0{,}91=0{,}0819\,n$.

      Par linéarité de l'espérance :

      $$E(F_n)=\dfrac{1}{n}E(X_n)=\dfrac{0{,}09\,n}{n}=0{,}09.$$

      Pour la variance, on utilise $V(aX)=a^2\,V(X)$ avec $a=\dfrac{1}{n}\;:$

      $$V(F_n)=\dfrac{1}{n^2}V(X_n)=\dfrac{0{,}0819\,n}{n^2}=\dfrac{0{,}0819}{n}.$$
   2. L'intervalle $]0{,}04\,;\,0{,}14[$ est centré en $0{,}09,$ qui est l'espérance de $F_n$. Dire que $0{,}04<F_n<0{,}14$ revient donc à dire que $|F_n-0{,}09|<0{,}05$.

      On applique l'inégalité de Bienaymé-Tchebychev à $F_n$, avec $\delta=0{,}05$ :

      $$P\left(|F_n-0{,}09|\geqslant0{,}05\right)\leqslant\dfrac{V(F_n)}{0{,}05^2}$$

      Ici, $\dfrac{V(F_n)}{0{,}05^2}=\dfrac{0{,}0819}{0{,}0025\,n}=\dfrac{32{,}76}{n}.$

      On passe à l'évènement contraire :

      $$P(0{,}04<F_n<0{,}14)\geqslant1-\dfrac{32{,}76}{n}.$$
   3. Pour $n=500$, l'inégalité précédente donne :

      $$P(0{,}04<F_{500}<0{,}14)\geqslant1-\dfrac{32{,}76}{500}$$

      Or $1-\dfrac{32{,}76}{500}=0{,}934\,48$. La fréquence de tomates non commercialisables est donc comprise entre $0{,}04$ et $0{,}14$ avec une probabilité d'au moins $93\,\%$.

      La fréquence observée est $\dfrac{55}{500}=0{,}11$, qui est bien entre $0{,}04$ et $0{,}14$ : **ce résultat est conforme à ce que le responsable pouvait attendre**.
