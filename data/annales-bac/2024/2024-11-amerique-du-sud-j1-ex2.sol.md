**Partie A**

1.
   1. Si on a pioché une boule blanche dans $U_1$, on la place dans $U_2.$ L'urne $U_2$ contient alors 1 boule noire et 4 boules blanches, soit 5 boules. Chaque boule a la même probabilité d'être piochée, donc :

      $$P_{\overline{N_1}}(N_2)=\dfrac{1}{5}=0{,}2.$$
   2. L'urne $U_1$ contient 4 boules noires sur 10, donc $P(N_1)=0{,}4.$

      Si on a pioché une boule noire dans $U_1$, l'urne $U_2$ contient ensuite 2 boules noires et 3 boules blanches, donc $P_{N_1}(N_2)=\dfrac{2}{5}=0{,}4.$

      Sur chaque nœud, la somme des probabilités des branches vaut $1.$

      ```probtree
      N_1:0.4
        N_2:0.4
        \overline{N_2}:0.6
      \overline{N_1}:0.6
        N_2:0.2
        \overline{N_2}:0.8
      ```
2. On cherche la probabilité de $N_1\cap N_2$ :

   $$P(N_1\cap N_2)=0{,}4\times0{,}4=0{,}16.$$
3. Les évènements $N_1$ et $\overline{N_1}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(N_2)&=&P(N_1\cap N_2)+P\left(\overline{N_1}\,\cap\,N_2\right)\\
   &=&0{,}16+0{,}6\times0{,}2\\
   &=&0{,}28.\end{array}$$
4. On cherche la probabilité de $\overline{N_1}$ sachant $N_2$ :

   $$P_{N_2}\left(\overline{N_1}\right)=\dfrac{P\left(\overline{N_1}\,\cap\,N_2\right)}{P(N_2)}=\dfrac{0{,}12}{0{,}28}\approx0{,}43.$$

**Partie B**

1. On répète $n$ fois, de façon identique et indépendante, la même expérience. À chaque fois, on considère le succès « piocher une boule noire dans l'urne $U_2$ », de probabilité $0{,}28.$ La variable $X$ compte le nombre de succès.

   Donc $X$ suit la loi binomiale de paramètres $n$ et $p=0{,}28.$
2. On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}1-0{,}72^n\geqslant0{,}9&\iff&0{,}72^n\leqslant0{,}1\\
   &\iff&n\ln(0{,}72)\leqslant\ln(0{,}1)\\
   &\iff&n\geqslant\dfrac{\ln(0{,}1)}{\ln(0{,}72)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}72)$, qui est négatif.

   Or $\dfrac{\ln(0{,}1)}{\ln(0{,}72)}\approx7{,}009$, un peu plus grand que $7.$ Le plus petit entier $n$ qui convient est donc $8.$

   *Vérification :* $1-0{,}72^7\approx0{,}8997$ est plus petit que $0{,}9$, et $1-0{,}72^8\approx0{,}928$ est plus grand que $0{,}9.$
3. Le nombre $0{,}72^n$ est la probabilité de ne piocher aucune boule noire dans l'urne $U_2$ au cours des $n$ expériences. Donc $1-0{,}72^n$ est la probabilité d'en piocher au moins une, c'est-à-dire $P(X\geqslant1).$

   Il faut donc répéter l'expérience au moins 8 fois pour que la probabilité de piocher au moins une fois une boule noire dans l'urne $U_2$ soit supérieure ou égale à $0{,}9.$

**Partie C**

1. On choisit 2 boules parmi 10, sans tenir compte de l'ordre. Le nombre de tirages possibles est :

   $$\dbinom{10}{2}=\dfrac{10\times9}{2}=45.$$
2. On choisit une boule blanche parmi 6 et une boule noire parmi 4. D'après le principe multiplicatif, il y a $6\times4=24$ tirages possibles.
3. On note $D$ l'évènement « les deux boules piochées dans $U_1$ sont noires », $M$ l'évènement « une boule est blanche et l'autre est noire », et $B$ l'évènement « les deux boules sont blanches ».

   Il y a $\dbinom{4}{2}=6$ tirages de deux boules noires et $\dbinom{6}{2}=15$ tirages de deux boules blanches. On retrouve bien $6+24+15=45$ tirages. Ils sont équiprobables, donc :

   $$P(D)=\dfrac{6}{45},\quad P(M)=\dfrac{24}{45},\quad P(B)=\dfrac{15}{45}.$$

   Après ce tirage, l'urne $U_2$ contient 6 boules. Elle contient 3 boules noires si $D$ est réalisé, 2 si $M$ est réalisé, et 1 si $B$ est réalisé.

   On garde le nom $N_2$ pour l'évènement « piocher une boule noire dans l'urne $U_2$ ».

   ```probtree
   D:6/45
     N_2:3/6
     \overline{N_2}:3/6
   M:24/45
     N_2:2/6
     \overline{N_2}:4/6
   B:15/45
     N_2:1/6
     \overline{N_2}:5/6
   ```

   Les évènements $D$, $M$ et $B$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$P(N_2)=\dfrac{6}{45}\times\dfrac{3}{6}+\dfrac{24}{45}\times\dfrac{2}{6}+\dfrac{15}{45}\times\dfrac{1}{6}$$

   Comme $45\times6=270$, on réduit au même dénominateur :

   $$P(N_2)=\dfrac{18+48+15}{270}=\dfrac{81}{270}=0{,}3$$

   Comme $0{,}3>0{,}28$, la réponse est **oui** : la probabilité de piocher une boule noire dans l'urne $U_2$ est plus grande avec cette nouvelle expérience.
