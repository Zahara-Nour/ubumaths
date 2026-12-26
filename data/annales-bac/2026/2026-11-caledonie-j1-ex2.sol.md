**Partie A**

1. On choisit 3 personnes parmi 15, sans ordre et sans répétition : c'est une combinaison de 3 éléments d'un ensemble à 15 éléments. Le nombre de choix possibles est :

   $$\dbinom{15}{3}=\dfrac{15\times14\times13}{3\times2\times1}=455.$$
2. On choisit d'abord 1 homme parmi 5 : il y a 5 possibilités. On choisit ensuite 2 femmes parmi 10 :

   $$\dbinom{10}{2}=\dfrac{10\times9}{2\times1}=45$$

   Chaque choix de l'homme peut être associé à chaque choix des deux femmes. D'après le principe multiplicatif, il y a $5\times45=225$ manières de choisir les 3 personnes.

**Partie B**

1. D'après l'énoncé, $P(V)=0{,}2$ et $P_V(B)=\dfrac{3}{4}=0{,}75$. On complète avec $P\left(\overline{V}\right)=1-0{,}2=0{,}8$ et $P_V\left(\overline{B}\right)=1-0{,}75=0{,}25$.

   ```probtree
   V:0.2
     B:0.75
     \overline{B}:0.25
   \overline{V}:0.8
     B:\;
     \overline{B}:\;
   ```
2. On cherche la probabilité de $V\,\cap\,B$ :

   $$\begin{array}{rcl}P(V\cap B)&=&P(V)\times P_V(B)\\
   &=&0{,}2\times0{,}75\\
   &=&0{,}15.\end{array}$$
3. La moitié des participants ont consommé une boisson, donc $P(B)=0{,}5$. Les évènements $V$ et $\overline{V}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$P(B)=P(V\cap B)+P\left(\overline{V}\,\cap\,B\right)$$

   On en déduit $P\left(\overline{V}\,\cap\,B\right)=0{,}5-0{,}15=0{,}35$. Donc :

   $$P_{\overline{V}}(B)=\dfrac{P\left(\overline{V}\,\cap\,B\right)}{P\left(\overline{V}\right)}=\dfrac{0{,}35}{0{,}8}=\dfrac{7}{16}.$$

**Partie C**

1.
   1. Un lancer a deux issues : réussi, avec la probabilité $0{,}2$, ou manqué. On répète 5 fois cette épreuve de façon indépendante, et $N$ compte les succès. Donc $N$ suit la loi binomiale de paramètres $n=5$ et $p=0{,}2$.
   2. La formule de la loi binomiale donne :

      $$P(N=3)=\begin{pmatrix}5\\3\end{pmatrix}\times0{,}2^3\times0{,}8^2$$

      Le coefficient binomial vaut $10$, donc :

      $$P(N=3)=10\times0{,}008\times0{,}64=0{,}0512.$$
   3. Chaque lancer réussi rapporte 10 points et un lancer manqué n'en rapporte aucun, donc $X=10N$.

      Comme $N$ suit une loi binomiale :

      $$E(N)=np=5\times0{,}2=1$$

      et la variance de $N$ est :

      $$V(N)=np(1-p)=5\times0{,}2\times0{,}8=0{,}8$$

      Par linéarité de l'espérance, $E(X)=10\,E(N)=10$.

      Pour la variance, le coefficient est élevé au carré : $V(X)=10^2\,V(N)=100\times0{,}8=80$.
2. La somme de quatre dés vaut au plus $4\times6=24$, et elle vaut $24$ seulement quand les quatre dés affichent 6. Les dés sont équilibrés et indépendants, donc :

   $$P(Y=24)=\left(\dfrac{1}{6}\right)^4=\dfrac{1}{1\,296}.$$
3. On note $Z=X+Y$ le nombre total de points marqués aux deux jeux. Le joueur gagne une peluche lorsque $Z\geqslant44$.

   **Espérance et variance de $Z$.** Par linéarité de l'espérance, $E(Z)=E(X)+E(Y)=10+14=24.$

   L'énoncé ne le dit pas, mais on suppose que les résultats des deux jeux sont indépendants : les anneaux lancés n'influencent pas les dés. Les variables aléatoires $X$ et $Y$ sont alors indépendantes, donc leurs variances s'ajoutent :

   $$V(Z)=V(X)+V(Y)=80+\dfrac{35}{3}=\dfrac{275}{3}$$

   **Lien avec un écart à l'espérance.** Si $Z\geqslant44,$ alors $Z-24\geqslant20$, donc $|Z-24|\geqslant20$. L'évènement $\{Z\geqslant44\}$ est inclus dans l'évènement $\{|Z-24|\geqslant20\}$, donc :

   $$P(Z\geqslant44)\leqslant P\left(|Z-24|\geqslant20\right)$$

   **Inégalité de Bienaymé-Tchebychev.** On l'applique à $Z$ avec $\delta=20$ :

   $$P\left(|Z-24|\geqslant20\right)\leqslant\dfrac{V(Z)}{20^2}$$

   Or $\dfrac{V(Z)}{20^2}=\dfrac{275}{1\,200}\approx0{,}229$, et $0{,}229\leqslant0{,}25$.

   Donc $P(Z\geqslant44)\leqslant0{,}25$ : la probabilité que le joueur gagne une peluche est bien inférieure ou égale à $0{,}25$.
