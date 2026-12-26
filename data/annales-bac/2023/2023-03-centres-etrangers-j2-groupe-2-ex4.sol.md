*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

**La loi de $X$.** On répète $n$ fois, de façon indépendante, la même épreuve : tirer une pièce. Elle est défectueuse avec la probabilité $0{,}04$. La variable aléatoire $X$ compte les pièces défectueuses : elle suit la loi binomiale de paramètres $n$ et $0{,}04$.

1. **Réponse b).**

   L'évènement contraire de « tirer au moins une pièce défectueuse » est « ne tirer aucune pièce défectueuse », c'est-à-dire $X=0$. Une pièce n'est pas défectueuse avec la probabilité $1-0{,}04=0{,}96$. Donc :

   $$p(X\geqslant1)=1-p(X=0)=1-0{,}96^{50}$$

   À la calculatrice, $p(X\geqslant1)\approx0{,}870$.
2. **Réponse b).**

   L'évènement $X\leqslant7$ est la réunion de deux évènements incompatibles : $X\leqslant3$ et $3<X\leqslant7$. Donc :

   $$p(X\leqslant7)=p(X\leqslant3)+p(3<X\leqslant7)$$

   et

   $$p(3<X\leqslant7)=p(X\leqslant7)-p(X\leqslant3).$$
3. **Réponse c).**

   On cherche le plus petit entier $k$ tel que $p(X\leqslant k)\geqslant0{,}95$. À la calculatrice, avec $n=50$ :

   $$p(X\leqslant3)\approx0{,}861\quad\text{et}\quad p(X\leqslant4)\approx0{,}951$$

   La première probabilité est inférieure à $0{,}95$, la seconde est supérieure. Le plus petit entier est donc $k=4$.
4. **Réponse a).**

   Ne tirer que des pièces défectueuses, c'est obtenir $n$ fois de suite une pièce défectueuse. Les tirages sont indépendants et chaque pièce est défectueuse avec la probabilité $0{,}04$, donc :

   $$p(X=n)=0{,}04^n.$$
5. **Réponse a).**

   Comme à la question 1, la probabilité de tirer au moins une pièce défectueuse parmi $n$ est $1-0{,}96^n$.

   La fonction part de $n=1$ et augmente $n$ de $1$ tant que cette probabilité est strictement inférieure à `x`. Elle s'arrête dès que $1-0{,}96^n$ est supérieur ou égal à `x`. La valeur renvoyée est donc le plus petit nombre $n$ tel que la probabilité de tirer au moins une pièce défectueuse soit supérieure ou égale à `x`.
