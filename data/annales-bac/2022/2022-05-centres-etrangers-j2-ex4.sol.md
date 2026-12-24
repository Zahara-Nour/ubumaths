1.
   1. On note $B$ l'évènement « le jeton tiré est blanc » ; $\overline{B}$ est alors l'évènement « le jeton tiré est noir ». L'urne contient 5 jetons, dont 3 blancs. Le tirage est avec remise : les probabilités sont les mêmes au second tirage.

      ```probtree
      B:3/5
        B:3/5
        \overline{B}:2/5
      \overline{B}:2/5
        B:3/5
        \overline{B}:2/5
      ```
   2. Le joueur perd 9 € lorsque les deux jetons sont blancs. On multiplie les probabilités le long du chemin :

      $$\dfrac{3}{5}\times\dfrac{3}{5}=\dfrac{9}{25}=0{,}36.$$

      La probabilité de perdre 9 € est $0{,}36.$
2.
   1. L'urne contient $N+3$ jetons. À chaque tirage, la probabilité d'obtenir un jeton blanc est :

      $$\dfrac{3}{N+3}$$

      et celle d'obtenir un jeton noir est :

      $$\dfrac{N}{N+3}$$

      Les deux tirages sont indépendants.

      La variable $X$ prend les valeurs $-9$, $-1$ et $5.$

      Deux jetons blancs :

      $$P(X=-9)=\left(\dfrac{3}{N+3}\right)^2=\dfrac{9}{(N+3)^2}$$

      Deux jetons noirs :

      $$P(X=-1)=\left(\dfrac{N}{N+3}\right)^2=\dfrac{N^2}{(N+3)^2}$$

      Deux couleurs différentes, blanc puis noir ou noir puis blanc :

      $$P(X=5)=2\times\dfrac{3\times N}{(N+3)^2}=\dfrac{6N}{(N+3)^2}$$

      *Vérification :* la somme des numérateurs est $9+N^2+6N=(N+3)^2$, donc la somme des probabilités vaut bien $1.$
   2. Le discriminant du trinôme est :

      $$\Delta=30^2-4\times(-1)\times(-81)=576=24^2$$

      Ses racines sont :

      $$\dfrac{-30+24}{-2}=3\quad\text{et}\quad\dfrac{-30-24}{-2}=27$$

      Le coefficient de $x^2$ est négatif : le trinôme est strictement positif entre ses racines. L'ensemble des solutions est $]3\,;\,27[.$
   3. Le jeu est favorable au joueur lorsque l'espérance de $X$ est strictement positive. On calcule :

      $$\begin{array}{rcl}E(X)&=&\dfrac{-9\times9-1\times N^2+5\times6N}{(N+3)^2}\\
      \;\\
      &=&\dfrac{-N^2+30N-81}{(N+3)^2}\end{array}$$

      Le dénominateur est strictement positif, donc $E(X)$ a le signe de $-N^2+30N-81$. D'après la question précédente, $E(X)>0$ équivaut à $3<N<27.$

      Comme $N$ est un entier, le jeu est favorable au joueur lorsque l'urne contient **entre 4 et 26 jetons noirs**.
   4. Le gain moyen est l'espérance de $X$. On étudie donc, sur $[2\,;\,+\infty[$, la fonction $g$ définie par :

      $$g(x)=\dfrac{-x^2+30x-81}{(x+3)^2}$$

      Le numérateur est $u(x)=-x^2+30x-81$ et le dénominateur est $v(x)=(x+3)^2$. On a $u'(x)=-2x+30$ et $v'(x)=2(x+3)$, donc :

      $$g'(x)=\dfrac{(x+3)^2\,u'(x)-2(x+3)\,u(x)}{(x+3)^4}$$

      On simplifie par $x+3$, qui n'est pas nul :

      $$g'(x)=\dfrac{(x+3)\,u'(x)-2\,u(x)}{(x+3)^3}$$

      On développe les deux termes du numérateur :

      $$\begin{array}{l}(x+3)\,u'(x)=-2x^2+24x+90\\
      -2\,u(x)=2x^2-60x+162\end{array}$$

      Leur somme est $-36x+252$, c'est-à-dire $36(7-x).$

      Donc :

      $$g'(x)=\dfrac{36(7-x)}{(x+3)^3}$$

      Sur $[2\,;\,+\infty[$, $(x+3)^3>0$, donc $g'(x)$ a le signe de $7-x$. La fonction $g$ est croissante sur $[2\,;\,7]$, puis décroissante sur $[7\,;\,+\infty[$ : elle est maximale en $7.$

      Le joueur doit demander **7 jetons noirs**. Son gain moyen est alors $g(7)=\tfrac{-49+210-81}{10^2}=0{,}8$, soit $0{,}80$ € par partie.
3. Pour $N=7$, la probabilité qu'un joueur gagne 5 euros est :

   $$P(X=5)=\dfrac{6\times7}{10^2}=0{,}42$$

   Les 10 joueurs jouent indépendamment les uns des autres. Le nombre $Y$ de joueurs gagnant 5 euros suit donc la loi binomiale de paramètres $n=10$ et $p=0{,}42.$

   L'évènement contraire de « au moins un joueur gagne 5 euros » est $Y=0$. Donc :

   $$\begin{array}{rcl}P(Y\geqslant1)&=&1-P(Y=0)\\
   &=&1-0{,}58^{10}\\
   &\approx&0{,}996\end{array}$$

   La probabilité cherchée est environ $0{,}996.$
