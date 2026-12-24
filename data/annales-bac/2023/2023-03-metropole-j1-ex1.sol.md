*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

L'énoncé donne $p(G)=0{,}2$, $p(G\cap D)=0{,}002$ et $p(D)=0{,}082$.

1. **Réponse b) : $0{,}01$.**

   Par définition d'une probabilité conditionnelle :

   $$p_G(D)=\dfrac{p(G\cap D)}{p(G)}=\dfrac{0{,}002}{0{,}2}=0{,}01.$$
2. **Réponse b) : $0{,}08$.**

   Une machine défectueuse est soit sous garantie, soit hors garantie. D'après la formule des probabilités totales :

   $$p(D)=p(G\cap D)+p\left(\overline{G}\,\cap\,D\right)$$

   Donc $p\left(\overline{G}\,\cap\,D\right)=0{,}082-0{,}002=0{,}08.$
3. **Réponse b) : $0{,}024$.**

   On cherche la probabilité que la machine soit sous garantie, sachant qu'elle est défectueuse :

   $$p_D(G)=\dfrac{p(G\cap D)}{p(D)}=\dfrac{0{,}002}{0{,}082}\approx0{,}024.$$
4. **Réponse b) : $0{,}789$.**

   $X$ suit la loi binomiale de paramètres $50$ et $0{,}082$. L'évènement contraire de $X>2$ est $X\leqslant2$. À la calculatrice, $p(X\leqslant2)\approx0{,}211$, et :

   $$p(X>2)=1-p(X\leqslant2)\approx0{,}789.$$
5. **Réponse c) : $10$.**

   « Toutes les machines du lot fonctionnent correctement » se traduit par $X=0$. Chaque machine fonctionne avec la probabilité $1-0{,}082=0{,}918$, donc :

   $$p(X=0)=0{,}918^n$$

   On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}0{,}918^n>0{,}4&\iff&n\ln(0{,}918)>\ln(0{,}4)\\
   &\iff&n<\dfrac{\ln(0{,}4)}{\ln(0{,}918)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}918)$, qui est négatif.

   Or $\dfrac{\ln(0{,}4)}{\ln(0{,}918)}\approx10{,}7$. La plus grande valeur possible de $n$ est donc $10$.
