On calcule la distance et la durée totales après ~n~ étapes avec la somme des termes d'une suite géométrique : elles restent bornées, quel que soit le nombre d'étapes.

1.
   a. Achille parcourt ~100~ m à ~10~ m/s : ~t_0=100/10=10~ s. Pendant ce temps, la tortue avance de ~10~ m. À l'étape suivante, Achille doit parcourir ces ~10~ m : ~d_1=10~.
   b. ~t_1=10/10=1~ s. La tortue avance de ~1~ m pendant ce temps, donc ~d_2=1~.

2.
   a. À l'étape ~n~, Achille parcourt ~d_n~ mètres à ~10~ m/s, donc $t_n=\dfrac{d_n}{10}=0.1d_n$. Pendant cette durée, la tortue avance à ~1~ m/s de ~1*t_n=0.1d_n~ mètres. C'est exactement la distance qu'Achille devra parcourir à l'étape suivante : ~d_{n+1}=0.1d_n~.
   b. La suite ~(d_n)~ est géométrique de raison ~0.1~ et de premier terme ~d_0=100~ : **~d_n=100*0.1^n~**. Donc ~t_n=0.1d_n~, soit **~t_n=10*0.1^n~**.

3.
   a. ~D_1=100~, ~D_2=110~, ~D_3=111~ et ~D_4=111.1~. La distance totale augmente de moins en moins ; elle semble se rapprocher d'un nombre voisin de ~111.1~.
   b. ~D_n~ est la somme des ~n~ premiers termes d'une suite géométrique de raison ~0.1~ :

      $$\begin{align*} D_n &= 100\times\dfrac{1-0.1^n}{1-0.1} \\ &= \dfrac{100}{0.9}\times(1-0.1^n) \\ &= \dfrac{1000}{9}\times(1-0.1^n) \end{align*}$$

      Chaque durée est égale à ~0.1~ fois la distance parcourue, donc ~R_n=0.1D_n~ :

      $$R_n=\dfrac{100}{9}\times(1-0.1^n)$$

   c. ~0.1^n>0~, donc ~1-0.1^n<1~. En multipliant par les nombres positifs $\dfrac{1000}{9}$ et $\dfrac{100}{9}$, on obtient $D_n<\dfrac{1000}{9}$ et $R_n<\dfrac{100}{9}$.

4. Au bout de ~t~ secondes, Achille est à ~10t~ mètres de son point de départ et la tortue à ~100+t~ mètres du même point. Il la rattrape quand :

   $$\begin{align*} 10t &= 100+t \\ 9t &= 100 \\ t &= \dfrac{100}{9} \end{align*}$$

   Il a alors parcouru $10\times\dfrac{100}{9}=\dfrac{1000}{9}$ mètres. **Achille rattrape la tortue au bout de $\dfrac{100}{9}$ s, soit environ ~11.1~ s, à environ ~111.1~ m de son point de départ.** Ce sont les deux nombres de la question 3) c).

5. Zénon découpe la course en une infinité d'étapes, et il en conclut qu'elle dure indéfiniment. C'est là l'erreur : **une infinité d'étapes peut tenir dans une durée bornée**, parce que les étapes sont de plus en plus courtes. Toutes les étapes décrites se déroulent avant l'instant $\dfrac{100}{9}$ s ; le raisonnement ne dit rien de ce qui se passe à cet instant ni après.
