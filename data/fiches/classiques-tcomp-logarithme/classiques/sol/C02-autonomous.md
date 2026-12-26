La vitesse dépend du logarithme du rapport des masses : pour gagner toujours la même vitesse, il faut chaque fois multiplier ce rapport. C'est ce qui rend les fusées si lourdes, et les étages si utiles.

1. On calcule :

   | $R$ | $3\ln(R)$ |
   | --- | --- |
   | $2$ | $2.08$ |
   | $4$ | $4.16$ |
   | $8$ | $6.24$ |

   On a $3\ln(2R)=3\ln(2)+3\ln(R)$. **Doubler ~R~ ajoute toujours la même vitesse, $3\ln(2)\approx2.08$ km/s.**

   La fusée va plus vite que ses gaz si $3\ln(R)>3$, c'est-à-dire $\ln(R)>1$. La fonction $\ln$ est strictement croissante et $\ln(\mathrm{e})=1$. **La condition est donc $R>\mathrm{e}\approx2.72$.**

   Avec $m_0=100$, la vitesse gagnée est $v(m)=3\ln\left(\dfrac{100}{m}\right)=3\ln(100)-3\ln(m)$, pour ~m~ dans $]0\,;100]$. Donc $v'(m)=-\dfrac{3}{m}$. La dérivée est négative : la vitesse augmente quand la masse diminue.

   Brûler une tonne fait gagner environ $\dfrac{3}{m}$ km/s. C'est ~0.03~ km/s quand la fusée pèse ~100~ tonnes, mais ~0.3~ km/s quand elle n'en pèse plus que ~10~. **Le propergol est plus efficace à la fin, quand la fusée est légère.**

2. On résout $3\ln(R)=9.4$. On obtient $R=\mathrm{e}^{\frac{9.4}{3}}$, donc **$R\approx22.95$**. La masse de propergol est $m_0-m_1$. Sa part dans la masse au départ est :

   $$\dfrac{m_0-m_1}{m_0}=1-\dfrac{1}{R}\approx0.956$$

   **Le propergol représente environ ~95.6~ % de la masse au départ.**

   Pour ~s~ tonnes de structure, il y a ~9s~ tonnes de propergol. Donc $m_0=c+s+9s=c+10s$. À l'arrêt des moteurs, il n'y a plus de propergol : $m_1=c+s$. Ainsi :

   $$R=\dfrac{c+10s}{c+s}=\dfrac{10(c+s)-9c}{c+s}$$

   Donc **$R=10-\dfrac{9c}{c+s}$**. Comme $\dfrac{9c}{c+s}>0$, on a **~R<10~**.

   La fonction $\ln$ est strictement croissante : la vitesse finale est donc inférieure à $3\ln(10)\approx6.91$ km/s. Or ~6.91<9.4~. **On ne peut pas aller en orbite avec un seul étage, si grosse que soit la fusée.** Ajouter du propergol oblige à ajouter de la structure.

   La figure montre la vitesse finale pour une charge de ~1~ tonne. La courbe bleue s'approche de la droite en pointillé, d'équation $y=3\ln(10)$, sans l'atteindre. La droite orange, d'équation ~y=9.4~, est la vitesse nécessaire.

   ```courbe
   x: 0 ; 40
   y: 0 ; 10
   grille: 5 ; 1
   axes: x = Structure (tonnes) ; y = Vitesse finale (km/s)
   v(x) = 3*ln((1+10*x)/(1+x)) sur [0 ; 40]   bleu
   f(x) = 9.4   orange
   asymptotes: y=6.9078
   taille: grande
   description: La courbe bleue donne la vitesse finale selon la masse de la structure, pour une charge de 1 tonne. Elle monte vite, puis s'approche de la droite horizontale en pointillé de hauteur 6.91 environ. La droite horizontale orange, de hauteur 9.4, est nettement au-dessus.
   ```

3.
   a. Comme à la question 2), $R=\dfrac{c+10s}{c+s}$, où ~s~ est la masse de la structure de l'étage. On cherche ~s~ :

      $$\begin{align*} (c+s)R=c+10s &\iff cR-c=10s-sR \\ &\iff (R-1)c=(10-R)s \end{align*}$$

      Comme ~R<10~, on peut diviser par ~10-R~ : $s=\dfrac{(R-1)c}{10-R}$. La masse à l'allumage est $c+10s$ :

      $$\begin{align*} c+10s &= \dfrac{(10-R)c+10(R-1)c}{10-R} \\ &= \dfrac{10-R+10R-10}{10-R}\times c \end{align*}$$

      **La masse à l'allumage est donc $\dfrac{9R}{10-R}\times c$.**

   b. Les vitesses s'ajoutent. Avec $R_1=R_2$, on veut $3\ln(R_1)+3\ln(R_1)=9.4$, c'est-à-dire $6\ln(R_1)=9.4$. Donc :

      $$R_1=R_2=\mathrm{e}^{\frac{9.4}{6}}\approx4.79$$

      Ce rapport est inférieur à ~10~ : c'est possible. Chaque étage multiplie la masse de sa charge par $\dfrac{9R_1}{10-R_1}\approx8.28$. Le premier étage a pour charge le second étage chargé : on multiplie deux fois. La charge utile est donc multipliée par :

      $$\left(\dfrac{9R_1}{10-R_1}\right)^2\approx68.5$$

      **Pour ~10~ tonnes en orbite, il faut environ ~685~ tonnes au départ.** La charge utile en représente $\dfrac{10}{685}\approx0.015$, soit **environ ~1.5~ %**. Ce qui était impossible avec un étage devient possible avec deux, car on ne transporte plus la structure vide du premier.

4. Pour $x<\ln(10)$, on a $10-\mathrm{e}^x>0$, donc $g(x)=\ln(9)+x-\ln(10-\mathrm{e}^x)$. La dérivée de $\ln(u)$ est $\dfrac{u'}{u}$, avec ici $u(x)=10-\mathrm{e}^x$ et $u'(x)=-\mathrm{e}^x$. Donc :

   $$\begin{align*} g'(x) &= 1+\dfrac{\mathrm{e}^x}{10-\mathrm{e}^x} \\ &= \dfrac{10-\mathrm{e}^x+\mathrm{e}^x}{10-\mathrm{e}^x} \end{align*}$$

   **On obtient $g'(x)=\dfrac{10}{10-\mathrm{e}^x}$.** Quand ~x~ augmente, $10-\mathrm{e}^x$ diminue en restant strictement positif, donc son inverse augmente : ~g'~ est strictement croissante.

   L'objectif s'écrit $3\ln(R_1)+3\ln(R_2)=9.4$, donc $\ln(R_1)+\ln(R_2)=k$. Or $\ln(R_1)=x$, donc $R_2=\mathrm{e}^{k-x}$. Les deux rapports doivent être inférieurs à ~10~ : il faut $x<\ln(10)$ et $k-x<\ln(10)$. Donc ~x~ est dans l'intervalle $I=\left]k-\ln(10)\,;\ln(10)\right[$, soit environ $]0.83\,;2.30[$.

   D'après la question 3) a), le premier étage multiplie la masse de sa charge par $\mathrm{e}^{g(x)}$ et le second par $\mathrm{e}^{g(k-x)}$. La charge utile est multipliée par le produit de ces deux nombres. **Le logarithme népérien de ce produit est $h(x)=g(x)+g(k-x)$.**

   La dérivée de $x\mapsto g(k-x)$ est $x\mapsto-g'(k-x)$. Donc $h'(x)=g'(x)-g'(k-x)$ sur ~I~. Comme ~g'~ est strictement croissante :

   $$h'(x)>0\iff x>k-x\iff x>\dfrac{k}{2}$$

   De même, $h'(x)<0$ équivaut à $x<\dfrac{k}{2}$. La fonction ~h~ est décroissante sur $\left]k-\ln(10)\,;\dfrac{k}{2}\right]$, puis croissante sur $\left[\dfrac{k}{2}\,;\ln(10)\right[$. Son minimum est atteint en $\dfrac{k}{2}$.

   La fonction exponentielle est croissante : la masse au départ est minimale en même temps que $h(x)$. Pour $x=\dfrac{k}{2}$, on a $R_1=\mathrm{e}^{\frac{k}{2}}=R_2$. **La fusée est la plus légère quand les deux étages ont le même rapport.**

   Avec $R_1=3$, il faut $R_2=\dfrac{\mathrm{e}^k}{3}\approx7.65$. La charge utile est multipliée par :

   $$\dfrac{9R_1}{10-R_1}\times\dfrac{9R_2}{10-R_2}\approx113$$

   **Au lieu de ~68.5~, c'est nettement moins bon** : pour ~10~ tonnes en orbite, il faudrait environ $1\,130$ tonnes au départ au lieu de ~685~.
