1. On calcule les probabilités à partir des effectifs.

   Parmi les 300 personnes, 75 ont suivi la conduite accompagnée : $P(A)=\dfrac{75}{300}=\dfrac{1}{4}$, et $P\left(\overline{A}\right)=\dfrac{3}{4}$.

   Parmi ces 75 personnes, 50 ont réussi à la première présentation et 25 à la deuxième :

   $$P_A(R_1)=\dfrac{50}{75}=\dfrac{2}{3}\quad\text{et}\quad P_A(R_2)=\dfrac{25}{75}=\dfrac{1}{3}$$

   Parmi les 225 autres personnes, 100 ont réussi à la première présentation, 75 à la deuxième et 50 à la troisième :

   $$P_{\overline{A}}(R_1)=\dfrac{100}{225}=\dfrac{4}{9}$$

   De même :

   $$P_{\overline{A}}(R_2)=\dfrac{75}{225}=\dfrac{1}{3}$$

   et

   $$P_{\overline{A}}(R_3)=\dfrac{50}{225}=\dfrac{2}{9}$$

   ```probtree
   A:1/4
     R_1:2/3
     R_2:1/3
   \overline{A}:3/4
     R_1:4/9
     R_2:1/3
     R_3:2/9
   ```
2.
   1. On cherche la probabilité de $A\cap R_2$ :

      $$P(A\cap R_2)=P(A)\times P_A(R_2)$$

      Donc $P(A\cap R_2)=\dfrac{1}{4}\times\dfrac{1}{3}=\dfrac{1}{12}$.
   2. Les évènements $A$ et $\overline{A}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$P(R_2)=P(A\cap R_2)+P\left(\overline{A}\,\cap\,R_2\right)$$

      Or $P\left(\overline{A}\,\cap\,R_2\right)=\dfrac{3}{4}\times\dfrac{1}{3}=\dfrac{1}{4}$, donc :

      $$P(R_2)=\dfrac{1}{12}+\dfrac{1}{4}=\dfrac{4}{12}=\dfrac{1}{3}.$$
   3. On cherche la probabilité de $A$ sachant $R_2$ :

      $$P_{R_2}(A)=\dfrac{P(A\cap R_2)}{P(R_2)}=\dfrac{1}{12}\times3=\dfrac{1}{4}.$$
3.
   1. La variable aléatoire $X$ prend les valeurs $1$, $2$ et $3$.

      Dans le groupe, $50+100=150$ personnes ont réussi à la première présentation, donc $P(X=1)=\dfrac{150}{300}=\dfrac{1}{2}$.

      D'après la question 2, $P(X=2)=P(R_2)=\dfrac{1}{3}$.

      Enfin, 50 personnes ont réussi à la troisième présentation, donc $P(X=3)=\dfrac{50}{300}=\dfrac{1}{6}$.

      | $k$ | $1$ | $2$ | $3$ |
      | :---: | :---: | :---: | :---: |
      | $P(X=k)$ | $\dfrac{1}{2}$ | $\dfrac{1}{3}$ | $\dfrac{1}{6}$ |

      *Vérification :* $\dfrac{1}{2}+\dfrac{1}{3}+\dfrac{1}{6}=1$.
   2. On calcule :

      $$\begin{array}{rcl}E(X)&=&1\times\tfrac{1}{2}+2\times\tfrac{1}{3}+3\times\tfrac{1}{6}\\
      &=&\tfrac{1}{2}+\tfrac{2}{3}+\tfrac{1}{2}=\tfrac{5}{3}\end{array}$$

      et $\dfrac{5}{3}\approx1{,}67$.

      **Interprétation :** en moyenne, une personne de ce groupe s'est présentée environ $1{,}67$ fois à l'examen jusqu'à sa réussite.
4.
   1. Pour chaque personne choisie, la probabilité de ne pas avoir réussi à la troisième présentation est $1-\dfrac{1}{6}=\dfrac{5}{6}$. Les $n$ choix sont indépendants, donc $\left(\dfrac{5}{6}\right)^n$ est la probabilité qu'aucune des $n$ personnes n'ait réussi à la troisième présentation.

      Le nombre $1-\left(\dfrac{5}{6}\right)^n$ est donc la probabilité de l'évènement contraire : « au moins une des $n$ personnes choisies a réussi l'examen à la troisième présentation ».
   2. La boucle s'arrête dès que $1-\left(\dfrac{5}{6}\right)^n>0{,}9$. La fonction renvoie donc le plus petit entier $n\geqslant1$ qui vérifie cette inégalité. La fonction $\ln$ est strictement croissante :

      $$\begin{array}{l}1-\left(\tfrac{5}{6}\right)^n>0{,}9\\
      \;\\
      \iff\left(\tfrac{5}{6}\right)^n<0{,}1\\
      \;\\
      \iff n\ln\left(\tfrac{5}{6}\right)<\ln(0{,}1)\end{array}$$

      On divise par $\ln\left(\tfrac{5}{6}\right)$, qui est négatif : le sens de l'inégalité change.

      $$n>\dfrac{\ln(0{,}1)}{\ln\left(\tfrac{5}{6}\right)}$$

      À la calculatrice, ce quotient vaut environ $12{,}6$. La commande `seuil(0.9)` renvoie donc $13$.

      **Interprétation :** il faut choisir au moins 13 personnes pour que la probabilité que l'une d'elles au moins ait réussi l'examen à la troisième présentation dépasse $0{,}9$.
