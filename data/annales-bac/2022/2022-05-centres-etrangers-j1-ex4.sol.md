**Partie A**

1. L'énoncé donne $P(A)=0{,}1$, $P(B)=0{,}2$ et $P\left(\overline{A}\,\cap\,\overline{B}\right)=0{,}75$. On complète par différence, ligne par ligne et colonne par colonne.

   |  | $A$ | $\overline{A}$ | Total |
   | :-: | :-: | :-: | :-: |
   | $B$ | $0{,}05$ | $0{,}15$ | $0{,}2$ |
   | $\overline{B}$ | $0{,}05$ | $0{,}75$ | $0{,}8$ |
   | Total | $0{,}1$ | $0{,}9$ | $1$ |

   – Les totaux : $P\left(\overline{A}\right)=1-0{,}1=0{,}9$ et $P\left(\overline{B}\right)=1-0{,}2=0{,}8.$

   – Colonne $\overline{A}$ : $0{,}9-0{,}75=0{,}15.$

   – Colonne $A$ : $0{,}2-0{,}15=0{,}05$ sur la ligne $B$, et $0{,}8-0{,}75=0{,}05$ sur la ligne $\overline{B}.$
2.
   1. L'évènement contraire de « au moins un défaut » est « aucun défaut », de probabilité $0{,}75$. Donc :

      $$P(A\cup B)=1-0{,}75=0{,}25.$$
   2. On lit la réponse dans le tableau : $P(A\cap B)=0{,}05.$
   3. On compare $P(A\cap B)$ et $P(A)\times P(B)$ :

      $$P(A)\times P(B)=0{,}1\times0{,}2=0{,}02$$

      Or $P(A\cap B)=0{,}05$. Ces deux nombres sont différents : les évènements $A$ et $B$ ne sont pas indépendants.
3. « Un seul des deux défauts » est la réunion de deux évènements incompatibles : $A\,\cap\,\overline{B}$ (défaut pour T1 seulement) et $\overline{A}\,\cap\,B$ (défaut pour T2 seulement). On ajoute leurs probabilités, lues dans le tableau :

   $$0{,}05+0{,}15=0{,}2.$$

   La probabilité cherchée est $0{,}2.$
4. On cherche la probabilité de $B$ sachant $A$ :

   $$P_A(B)=\dfrac{P(A\cap B)}{P(A)}=\dfrac{0{,}05}{0{,}1}=0{,}5.$$

**Partie B**

1. Choisir une paire de verres est une épreuve à deux issues : la paire présente le défaut pour T1 (succès), avec la probabilité $P(A)=0{,}1$, ou elle ne le présente pas.

   Le prélèvement est assimilé à un tirage avec remise : on répète donc 50 fois cette épreuve, de façon identique et indépendante. La variable aléatoire $X$ compte le nombre de succès.

   Donc $X$ suit la loi binomiale de paramètres $n=50$ et $p=0{,}1.$
2. D'après l'expression de la loi binomiale :

   $$P(X=10)=\binom{50}{10}\times0{,}1^{10}\times0{,}9^{40}$$

   À la calculatrice, $P(X=10)\approx0{,}015.$
3. Le nombre moyen de paires ayant ce défaut est l'espérance de $X$ :

   $$E(X)=n\times p=50\times0{,}1=5.$$

   En moyenne, on trouve 5 paires de verres ayant ce défaut dans un échantillon de 50 paires.
