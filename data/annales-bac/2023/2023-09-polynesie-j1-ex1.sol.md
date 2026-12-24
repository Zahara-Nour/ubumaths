1. On représente la situation par un arbre pondéré. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   E:0.2
     C:0.5
     \overline{C}:0.5
   T:0.8
     C:0.375
     \overline{C}:0.625
   ```

   1. On cherche la probabilité de $E\cap C$ :

      $$\begin{array}{rcl}P(E\cap C)&=&P(E)\times P_E(C)\\
      &=&0{,}2\times0{,}5\\
      &=&0{,}1.\end{array}$$
   2. Les évènements $E$ et $T$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}P(C)&=&P(E\cap C)+P(T\cap C)\\
      &=&0{,}1+0{,}8\times0{,}375\\
      &=&0{,}1+0{,}3\\
      &=&0{,}4.\end{array}$$
   3. On cherche la probabilité de $E$ sachant $C$ :

      $$P_C(E)=\dfrac{P(E\cap C)}{P(C)}=\dfrac{0{,}1}{0{,}4}=0{,}25.$$
2.
   1. On considère les 17 clients d'une journée. Chacun souhaite un véhicule à moteur électrique avec la probabilité $0{,}2$, et les choix des clients sont indépendants : c'est la répétition de 17 épreuves de Bernoulli identiques et indépendantes. La variable aléatoire $X$ compte les succès, donc elle suit la loi binomiale de paramètres $n=17$ et $p=0{,}2$.

      *Remarque :* l'énoncé parle de 17 clients « en moyenne ». Pour que $X$ suive une loi binomiale, il faut un nombre fixe de clients : on se place donc un jour où la concession accueille exactement 17 clients.
   2. L'évènement contraire de « $X\geqslant3$ » est « $X\leqslant2$ ». À la calculatrice, $P(X\leqslant2)\approx0{,}310$, donc :

      $$P(X\geqslant3)=1-P(X\leqslant2)\approx0{,}69.$$
