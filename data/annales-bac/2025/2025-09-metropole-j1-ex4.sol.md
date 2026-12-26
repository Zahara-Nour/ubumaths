1. **Affirmation 1 : fausse.**

   On choisit les chiffres un par un, de gauche à droite :

   - premier chiffre : 9 choix (tous sauf 0) ;
   - deuxième chiffre : 9 choix (tous sauf le premier ; 0 est permis) ;
   - troisième chiffre : 8 choix ;
   - quatrième chiffre : 7 choix.

   D'après le principe multiplicatif, le nombre de codes est :

   $$9\times9\times8\times7=4\,536$$

   Ce n'est pas $5\,040$.
2. **Affirmation 2 : fausse.**

   On note $L$ l'évènement « la personne a acheté son billet en ligne » et $A$ l'évènement « la personne choisit l'audioguide ». On cherche $P_{\overline{L}}\left(\overline{A}\right)$.

   ```probtree
   L:0.7
     A:0.8
     \overline{A}:0.2
   \overline{L}:0.3
     A:...
     \overline{A}:...
   ```

   Les évènements $L$ et $\overline{L}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$P\left(\overline{A}\right)=P\left(L\,\cap\,\overline{A}\right)+P\left(\overline{L}\,\cap\,\overline{A}\right)$$

   Or $P\left(\overline{A}\right)=0{,}32$ et $P\left(L\,\cap\,\overline{A}\right)=0{,}7\times0{,}2=0{,}14$. Donc :

   $$P\left(\overline{L}\,\cap\,\overline{A}\right)=0{,}32-0{,}14=0{,}18$$

   On en déduit la probabilité cherchée :

   $$P_{\overline{L}}\left(\overline{A}\right)=\dfrac{P\left(\overline{L}\,\cap\,\overline{A}\right)}{P\left(\overline{L}\right)}=\dfrac{0{,}18}{0{,}3}=0{,}6$$

   Comme $0{,}6<\dfrac{2}{3}$, l'affirmation est fausse.
3. **Affirmation 3 : vraie.**

   Un visiteur choisit l'audioguide avec la probabilité $1-0{,}32=0{,}68$. On répète 12 fois, de façon indépendante, la même épreuve de Bernoulli. Le nombre $Y$ de visiteurs qui optent pour l'audioguide suit donc la loi binomiale de paramètres $n=12$ et $p=0{,}68$.

   La moitié des visiteurs, c'est 6 visiteurs :

   $$P(Y=6)=\dbinom{12}{6}\times0{,}68^6\times0{,}32^6$$

   Or $\dbinom{12}{6}=924$ et $0{,}68^6\times0{,}32^6=(0{,}68\times0{,}32)^6=0{,}2176^6$. Donc :

   $$P(Y=6)=924\times0{,}2176^6.$$
4. **Affirmation 4 : fausse.**

   On convertit les durées en minutes : 1 h 20 min = 80 min et 1 h 40 min = 100 min. L'espérance de $X$, en minutes, est :

   $$\begin{array}{rcl}E(X)&=&50\times0{,}1+80\times0{,}6+100\times0{,}3\\
   &=&5+48+30\\
   &=&83\end{array}$$

   L'espérance de $X$ est 83 minutes, et non 77.
