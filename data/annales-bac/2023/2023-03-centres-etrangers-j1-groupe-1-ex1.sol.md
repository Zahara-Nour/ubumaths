*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse c) : converge vers $0$.**

   Quand $n$ tend vers $+\infty$, le numérateur et le dénominateur tendent vers $+\infty$ : la forme est indéterminée. On met en facteur $2^n$ en haut et $5^n$ en bas :

   $$u_n=\dfrac{2^n}{5^n}\times\dfrac{\frac{1}{2^n}+1}{\frac{3}{5^n}+1}$$

   Le premier facteur est $\left(\dfrac{2}{5}\right)^n$. Il tend vers $0$, car $-1<\dfrac{2}{5}<1$. Le second facteur tend vers $\dfrac{0+1}{0+1}=1$. Par produit, $(u_n)$ converge vers $0$.
2. **Réponse b) : $f'(x)=x(2\ln x+1)$.**

   On dérive un produit. Pour tout $x>0$ :

   $$\begin{array}{rcl}f'(x)&=&2x\times\ln x+x^2\times\dfrac{1}{x}\\
   &=&2x\ln x+x\\
   &=&x(2\ln x+1)\end{array}$$
3. **Réponse a) : $H$ est positive sur $]{-}\infty\,;\,0]$.**

   Comme $H$ est une primitive de $h$, on a $H'=h$ : le signe de $h$ donne les variations de $H$.

   D'après le tableau, $h$ est négative sur $]{-}\infty\,;\,1]$. Donc $H$ est décroissante sur $]{-}\infty\,;\,1]$, ce qui élimine les réponses b) et d).

   Si $x\leqslant0$, alors $H(x)\geqslant H(0)$, puisque $H$ est décroissante sur cet intervalle. Or $H(0)=0$, donc $H(x)\geqslant0$ : la réponse a) est exacte.

   La réponse c) est fausse : $h$ est strictement négative avant $1$, donc $H$ est strictement décroissante et $H(-1)>H(0)=0$.
4. **Réponse d).**

   On reconnaît la méthode de dichotomie : on coupe l'intervalle $[a\,;\,b]$ en deux par son milieu $m$, et on garde la moitié qui contient $\alpha$.

   La fonction $f$ est strictement croissante. Si $f(m)<0$, alors $m<\alpha$ : la solution est à droite de $m$, et $m$ devient la nouvelle borne $a$. Sinon, $m$ devient la nouvelle borne $b$. On recommence tant que l'intervalle n'est pas assez petit. C'est ce que fait le programme d).

   Les autres programmes ne conviennent pas :
   - dans a), les deux bornes sont échangées : on garde la mauvaise moitié ;
   - dans b), `m` est calculé une seule fois, avant la boucle : l'intervalle cesse de diminuer après le premier passage, et la boucle ne s'arrête pas en général ;
   - dans c), la condition est à l'envers : si $b-a>0{,}001$, la boucle n'est jamais parcourue et le programme renvoie le milieu de $[a\,;\,b]$.
5. **Réponse d) : $\dbinom{3}{2}\left(\dfrac{7}{10}\right)\left(\dfrac{3}{10}\right)^2$.**

   Les tirages se font avec remise : ils sont identiques et indépendants. L'urne contient $3$ boules vertes sur $10$. Le nombre $X$ de boules vertes obtenues suit donc la loi binomiale de paramètres $n=3$ et $p=\dfrac{3}{10}$, et :

   $$P(X=2)=\dbinom{3}{2}\left(\dfrac{3}{10}\right)^2\left(\dfrac{7}{10}\right)^1$$
