*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

L'énoncé donne $P(A)=\dfrac{2}{5}$, $P_A(G)=\dfrac{7}{10}$ et $P(G)=\dfrac{12}{25}$.

1. **Réponse c).**

   On cherche la probabilité de $A\cap G$ :

   $$P(A\cap G)=P(A)\times P_A(G)=\dfrac{2}{5}\times\dfrac{7}{10}=\dfrac{7}{25}.$$
2. **Réponse b).**

   Le joueur choisit soit le monde A, soit le monde B : $A$ et $B$ forment une partition de l'univers, et $P(B)=1-\dfrac{2}{5}=\dfrac{3}{5}$. D'après la formule des probabilités totales :

   $$P(G)=P(A\cap G)+P(B\cap G)$$

   Donc $P(B\cap G)=\dfrac{12}{25}-\dfrac{7}{25}=\dfrac{1}{5}$, puis :

   $$P_B(G)=\dfrac{P(B\cap G)}{P(B)}=\dfrac{1}{5}\times\dfrac{5}{3}=\dfrac{1}{3}.$$
3. **Réponse c).**

   On note $X$ le nombre de parties gagnées. Les $10$ parties sont assimilées à un tirage avec remise, et chacune est gagnée avec la probabilité $\dfrac{12}{25}=0{,}48$. Donc $X$ suit la loi binomiale de paramètres $10$ et $0{,}48$.

   À la calculatrice, $P(X=6)\approx0{,}188$.
4. **Réponse b).**

   « Gagner au plus $n$ parties » se traduit par $X\leqslant n$. À la calculatrice :

   $$\begin{array}{rcl}P(X\leqslant2)&\approx&0{,}070\\
   P(X\leqslant3)&\approx&0{,}207\\
   P(X\leqslant4)&\approx&0{,}427\end{array}$$

   Donc $n=3$.
5. **Réponse d).**

   L'évènement contraire de « gagner au moins une partie » est « perdre les $10$ parties », c'est-à-dire $X=0$. Chaque partie est perdue avec la probabilité $1-\dfrac{12}{25}=\dfrac{13}{25}$, donc :

   $$P(X\geqslant1)=1-P(X=0)=1-\left(\dfrac{13}{25}\right)^{10}.$$
