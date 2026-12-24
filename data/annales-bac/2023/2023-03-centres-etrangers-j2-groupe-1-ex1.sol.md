*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse b) : $F(x)=(x-1)\,\mathrm{e}^x$.**

   Une fonction $F$ est une primitive de $f$ lorsque $F'=f$. On dérive donc la fonction proposée, qui est un produit. Pour tout réel $x$ :

   $$\begin{array}{rcl}F'(x)&=&1\times\mathrm{e}^x+(x-1)\,\mathrm{e}^x\\
   &=&(1+x-1)\,\mathrm{e}^x\\
   &=&x\,\mathrm{e}^x\end{array}$$

   On retrouve bien $f(x)$.
2. **Réponse d) : pour tout $x\in\,]5\,;\,+\infty[$, $f(x)$ et $f''(x)$ sont de même signe.**

   On lit sur le graphique le signe de chaque fonction.
   - **Signe de $f$.** La courbe est sous l'axe des abscisses avant $1$, au-dessus après $1$.
   - **Signe de $f'$.** La fonction $f$ est croissante avant $3$, décroissante après $3$ : $f'$ est positive avant $3$, négative après $3$.
   - **Signe de $f''$.** L'unique point d'inflexion a pour abscisse $5$. La courbe est sous ses tangentes avant $5$ et au-dessus après $5$. Donc $f$ est concave puis convexe, et $f''$ est négative avant $5$, positive après $5$.

   Sur $]5\,;\,+\infty[$, $f(x)$ et $f''(x)$ sont donc positifs tous les deux : la réponse d) est exacte.

   Les autres sont fausses :
   - a) sur $]3\,;\,5[$, $f$ est positive et $f'$ est négative ;
   - b) sur $]5\,;\,+\infty[$, $f$ est positive et $f'$ est négative ;
   - c) sur $]0\,;\,3[$, $f'$ est positive et $f''$ est négative.
3. **Réponse d) : $a=6$ et $b=2$.**

   Comme $\mathrm{e}^0=1$, on a $g(0)=\dfrac{a}{b+1}$. La condition $g(0)=2$ donne $a=2(b+1)$.

   Comme $\lim\limits_{t\to+\infty}\mathrm{e}^{-t}=0$, la limite de $g$ en $+\infty$ est $\dfrac{a}{b}$ (avec $b$ non nul, sinon $g$ n'aurait pas de limite finie). La deuxième condition donne $a=3b$.

   On obtient $3b=2b+2$, donc $b=2$, puis $a=3\times2=6$.
4. **Réponse c) : $\dfrac{3}{5}$.**

   On note $A$ et $B$ les évènements « Alice choisit l'urne A » et « Alice choisit l'urne B », et $V$ l'évènement « la boule est verte ».

   L'urne est choisie au hasard : $P(A)=P(B)=\dfrac{1}{2}$. De plus, $P_A(V)=\dfrac{2}{4}=\dfrac{1}{2}$ et $P_B(V)=\dfrac{3}{4}$. Donc :

   $$P(A\cap V)=\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$$

   et

   $$P(B\cap V)=\dfrac{1}{2}\times\dfrac{3}{4}=\dfrac{3}{8}.$$

   Les évènements $A$ et $B$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$P(V)=\dfrac{1}{4}+\dfrac{3}{8}=\dfrac{5}{8}$$

   La probabilité cherchée est celle de $B$ sachant $V$ :

   $$P_V(B)=\dfrac{P(B\cap V)}{P(V)}=\dfrac{3}{8}\times\dfrac{8}{5}=\dfrac{3}{5}.$$
5. **Réponse b).**

   Avec `range(100)`, la variable `k` prend les valeurs entières de $0$ à $99$, donc `k+1` va de $1$ à $100$. À chaque passage, le script b) ajoute $\dfrac{1}{k+1}$ à `S`, qui vaut $0$ au départ. À la fin, `S` contient bien la somme cherchée.

   Les autres scripts ne conviennent pas :
   - dans a), `S` est remplacée à chaque passage au lieu d'être augmentée : le script renvoie seulement le dernier terme, $\dfrac{1}{100}$ ;
   - dans c) et d), `S` n'a pas de valeur de départ, ce qui provoque une erreur. De plus, `k` n'augmente jamais.
