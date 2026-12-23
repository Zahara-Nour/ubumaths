1. **Affirmation 1 : vraie.**

   On calcule l'intégrale par parties. On pose, pour $x$ dans $[1\,;\,\mathrm{e}]$ :

   - $u(x)=\ln(x)$, donc $u'(x)=\dfrac{1}{x}$ ;
   - $v'(x)=x$, et on choisit $v(x)=\dfrac{x^2}{2}$.

   Les fonctions $u$ et $v$ sont dérivables et leurs dérivées sont continues sur $[1\,;\,\mathrm{e}]$. Donc :

   $$\displaystyle\int_1^{\mathrm{e}}x\ln(x)\,\mathrm{d}x=\left[\dfrac{x^2}{2}\ln(x)\right]_1^{\mathrm{e}}-\displaystyle\int_1^{\mathrm{e}}\dfrac{x}{2}\,\mathrm{d}x$$

   On calcule séparément les deux termes. Comme $\ln(\mathrm{e})=1$ et $\ln(1)=0$ :

   $$\left[\dfrac{x^2}{2}\ln(x)\right]_1^{\mathrm{e}}=\dfrac{\mathrm{e}^2}{2}$$

   et

   $$\displaystyle\int_1^{\mathrm{e}}\dfrac{x}{2}\,\mathrm{d}x=\left[\dfrac{x^2}{4}\right]_1^{\mathrm{e}}=\dfrac{\mathrm{e}^2-1}{4}$$

   Par différence :

   $$\displaystyle\int_1^{\mathrm{e}}f(x)\,\mathrm{d}x=\dfrac{2\mathrm{e}^2-\left(\mathrm{e}^2-1\right)}{4}=\dfrac{\mathrm{e}^2+1}{4}.$$
2. **Affirmation 2 : vraie.**

   On écrit les deux membres avec des factorielles. On remarque que $(n-1)-(k-1)=n-k$, donc :

   $$n\times\dbinom{n-1}{k-1}=\dfrac{n\times(n-1)!}{(k-1)!\,(n-k)!}$$

   Or $n\times(n-1)!=n!$, donc le membre de gauche est égal à :

   $$\dfrac{n!}{(k-1)!\,(n-k)!}$$

   D'autre part, $k!=k\times(k-1)!$ et $k$ n'est pas nul, donc on peut simplifier par $k$ :

   $$k\times\dbinom{n}{k}=\dfrac{k\times n!}{k!\,(n-k)!}=\dfrac{n!}{(k-1)!\,(n-k)!}$$

   Les deux membres sont égaux.
3. **Affirmation 3 : vraie.**

   On cherche un réel $t$ qui donne les coordonnées de $A(-1\,;\,-3\,;\,2)$. L'égalité $t+1=-1$ donne $t=-2$. On vérifie les deux autres coordonnées avec $t=-2$ :

   - $2t+1=2\times(-2)+1=-3$ ;
   - $-t=2$.

   Ce sont bien celles de $A$. Le point $A$ appartient à la droite $d$.

   **Affirmation 4 : fausse.**

   Les droites $d$ et $d'$ sont sécantes si elles ont un unique point commun. On cherche donc des réels $t$ et $t'$ tels que :

   $$\begin{cases}t+1=2t'-1\\
   2t+1=-t'+2\\
   -t=t'+1\end{cases}$$

   La troisième équation donne $t=-t'-1$. On remplace dans la première : $-t'=2t'-1$, donc $t'=\dfrac{1}{3}$, puis $t=-\dfrac{4}{3}$.

   On teste ces valeurs dans la deuxième équation :

   - à gauche : $2t+1=-\dfrac{8}{3}+1=-\dfrac{5}{3}$ ;
   - à droite : $-t'+2=-\dfrac{1}{3}+2=\dfrac{5}{3}$.

   Les deux membres sont différents, donc le système n'a pas de solution. Les droites $d$ et $d'$ n'ont aucun point commun : elles ne sont pas sécantes.

   **Affirmation 5 : vraie.**

   On vérifie les deux conditions de la définition.

   **Le plan $P$ est orthogonal à $(AB)$.** Un vecteur normal à $P$ est $\vec{n}\,(2\,;\,1\,;\,-2)$. Le vecteur $\overrightarrow{AB}$ a pour coordonnées $(-4\,;\,-2\,;\,4)$, donc $\overrightarrow{AB}\,=-2\vec{n}$. Le vecteur $\overrightarrow{AB}$ est colinéaire à $\vec{n}$ : la droite $(AB)$ est orthogonale à $P$.

   **Le plan $P$ passe par le milieu de $[AB]$.** Ce milieu $M$ a pour coordonnées :

   $$\left(\dfrac{-1-5}{2}\,;\,\dfrac{-3-5}{2}\,;\,\dfrac{2+6}{2}\right)$$

   c'est-à-dire $M(-3\,;\,-4\,;\,4)$. On remplace dans l'équation de $P$ :

   $$2\times(-3)+(-4)-2\times4+18=0$$

   Donc $M$ appartient à $P$.

   Le plan $P$ est bien le plan médiateur du segment $[AB]$.
