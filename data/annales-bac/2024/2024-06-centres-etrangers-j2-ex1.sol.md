1. Un tirage est un triplet d'éléments de l'ensemble $\{1\,;\,2\,;\,\ldots\,;\,8\}$, qui compte $8$ éléments. Le nombre de tirages possibles est donc :

   $$8^3=512.$$
2.
   1. Un tirage sans répétition est un triplet d'éléments distincts de cet ensemble. Il y a $8$ choix pour le premier numéro, puis $7$ pour le deuxième et $6$ pour le troisième. Le nombre de tirages sans répétition est :

      $$8\times7\times6=336.$$
   2. Les tirages contenant au moins une répétition sont tous les autres :

      $$512-336=176.$$

      Il y a $176$ tirages contenant au moins une répétition de numéro.
3. La variable aléatoire $X_1$ prend les valeurs entières de $1$ à $8$. Les huit jetons sont indiscernables au toucher : ils ont tous la même probabilité d'être piochés. Pour tout entier $k$ compris entre $1$ et $8$ :

   $$P(X_1=k)=\dfrac{1}{8}.$$
4. Par définition de l'espérance :

   $$E(X_1)=1\times\dfrac{1}{8}+2\times\dfrac{1}{8}+\cdots+8\times\dfrac{1}{8}$$

   On factorise par $\dfrac{1}{8}$ :

   $$E(X_1)=\dfrac{1}{8}\times(1+2+\cdots+8)$$

   Or $1+2+\cdots+8=\dfrac{8\times9}{2}=36$, donc :

   $$E(X_1)=\dfrac{36}{8}=4{,}5.$$
5. Les variables aléatoires $X_1$, $X_2$ et $X_3$ suivent la même loi : elles ont la même espérance $4{,}5$. Par linéarité de l'espérance :

   $$\begin{array}{rcl}E(S)&=&E(X_1)+E(X_2)+E(X_3)\\
   &=&3\times4{,}5\\
   &=&13{,}5.\end{array}$$
6. Chaque numéro est inférieur ou égal à $8$. La somme vaut $24$ seulement si les trois numéros sont égaux à $8$. Les variables aléatoires $X_1$, $X_2$ et $X_3$ sont indépendantes, donc :

   $$P(S=24)=\left(\dfrac{1}{8}\right)^3=\dfrac{1}{512}.$$
7.
   1. La somme est au plus $24$. Le joueur gagne donc si elle vaut $24$, $23$ ou $22$. On compte les tirages dans chaque cas.

      **Somme 24.** Les trois numéros sont égaux à $8$. Il y a $1$ tirage : $(8\,;\,8\,;\,8)$.

      **Somme 23.** Il manque $1$ pour atteindre $24$ : un numéro est $7$ et les deux autres sont $8$. Le $7$ peut occuper trois places, soit $3$ tirages : $(7\,;\,8\,;\,8)$, $(8\,;\,7\,;\,8)$ et $(8\,;\,8\,;\,7)$.

      **Somme 22.** Il manque $2$ pour atteindre $24$. Deux cas sont possibles :

      – un numéro est $6$ et les deux autres sont $8$, soit $3$ tirages : $(6\,;\,8\,;\,8)$, $(8\,;\,6\,;\,8)$ et $(8\,;\,8\,;\,6)$ ;

      – deux numéros sont $7$ et le troisième est $8$, soit $3$ tirages : $(7\,;\,7\,;\,8)$, $(7\,;\,8\,;\,7)$ et $(8\,;\,7\,;\,7)$.

      Au total, $1+3+3+3=10$ : il existe exactement $10$ tirages permettant de gagner un lot.
   2. Les $512$ tirages sont équiprobables, et $10$ d'entre eux font gagner un lot :

      $$P(S\geqslant22)=\dfrac{10}{512}=\dfrac{5}{256}\approx0{,}02.$$

      La probabilité de gagner un lot est $\dfrac{5}{256}$, soit environ $2\,\%$.
