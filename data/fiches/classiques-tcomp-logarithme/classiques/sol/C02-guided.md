La vitesse dépend du logarithme du rapport des masses : pour gagner toujours la même vitesse, il faut chaque fois multiplier ce rapport. C'est ce qui rend les fusées si lourdes, et les étages si utiles.

1.
   a. On calcule :

      | $R$ | $3\ln(R)$ |
      | --- | --- |
      | $2$ | $2.08$ |
      | $4$ | $4.16$ |
      | $8$ | $6.24$ |

      On a $3\ln(2R)=3\ln(2)+3\ln(R)$. **Doubler ~R~ ajoute toujours la même vitesse, $3\ln(2)\approx2.08$ km/s.**

   b. Comme ~w>0~, $w\ln(R)>w$ équivaut à $\ln(R)>1$. La fonction $\ln$ est strictement croissante et $\ln(\mathrm{e})=1$, donc cela équivaut à $R>\mathrm{e}$. **Oui : la fusée va plus vite que ses gaz dès que $R>\mathrm{e}\approx2.72$.**
   c. On écrit $v(m)=3\ln(100)-3\ln(m)$. Donc **$v'(m)=-\dfrac{3}{m}$**. Ainsi :

      $$v'(100)=-0.03\text{ et }v'(10)=-0.3$$

      La dérivée est négative : la vitesse augmente quand la masse diminue. Quand la fusée pèse ~100~ tonnes, brûler une tonne fait gagner environ ~0.03~ km/s. Quand elle ne pèse plus que ~10~ tonnes, cela fait gagner environ ~0.3~ km/s, dix fois plus. **Le propergol est le plus efficace à la fin, quand la fusée est légère.**

2.
   a. On résout $3\ln(R)=9.4$ :

      $$\ln(R)=\dfrac{9.4}{3}\iff R=\mathrm{e}^{\frac{9.4}{3}}$$

      **Il faut $R\approx22.95$** : la fusée doit être environ ~23~ fois plus lourde au départ qu'à l'arrêt des moteurs.

   b. La masse de propergol est $m_0-m_1$. Sa part dans la masse au départ est :

      $$\dfrac{m_0-m_1}{m_0}=1-\dfrac{m_1}{m_0}=1-\dfrac{1}{R}$$

      Avec $R=\mathrm{e}^{\frac{9.4}{3}}$, on trouve environ ~0.956~. **Le propergol représente environ ~95.6~ % de la masse au départ.** Il reste moins de ~5~ % pour tout le reste.

   c. Pour une vitesse finale ~v~, le rapport est $\mathrm{e}^{\frac{v}{3}}$. Pour ~1~ km/s de plus, il devient :

      $$\mathrm{e}^{\frac{v+1}{3}}=\mathrm{e}^{\frac{v}{3}}\times\mathrm{e}^{\frac{1}{3}}$$

      **Il faut multiplier ~R~ par $\mathrm{e}^{\frac{1}{3}}\approx1.40$**, quelle que soit la vitesse déjà atteinte.

   d. On a maintenant $R=\mathrm{e}^{\frac{9.4}{4.4}}$, donc **$R\approx8.47$**. La part du propergol est $1-\dfrac{1}{R}\approx0.882$, soit **environ ~88.2~ %**. Des gaz plus rapides réduisent beaucoup le rapport nécessaire.

3.
   a. Pour ~s~ tonnes de structure, il y a ~9s~ tonnes de propergol. Donc **$m_0=c+s+9s=c+10s$**. À l'arrêt des moteurs, il n'y a plus de propergol : **$m_1=c+s$**. Ainsi :

      $$R(s)=\dfrac{m_0}{m_1}=\dfrac{c+10s}{c+s}$$

      Or $c+10s=10(c+s)-9c$. On divise par ~c+s~ : **$R(s)=10-\dfrac{9c}{c+s}$**.

   b. On dérive, avec ~c~ constant :

      $$R'(s)=\dfrac{9c}{(c+s)^2}$$

      Ce nombre est strictement positif : **~R~ est strictement croissante sur $]0\,;+\infty[$**. Quand ~s~ tend vers $+\infty$, $\dfrac{9c}{c+s}$ tend vers ~0~ : **$R(s)$ tend vers ~10~**. Enfin, $\dfrac{9c}{c+s}>0$, donc **$R(s)<10$**.

   c. La fonction $\ln$ est strictement croissante, donc $3\ln(R(s))<3\ln(10)$. Or $3\ln(10)\approx6.91$, et ~6.91<9.4~. **C'est impossible, si grosse que soit la fusée.** Ajouter du propergol oblige à ajouter de la structure.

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

   d. Avec un seul étage, la vitesse finale est $w\ln(R)$, avec ~R<10~ aussi proche de ~10~ que l'on veut. Il faut donc $w\ln(10)>9.4$. Comme $\ln(10)>0$ :

      $$w>\dfrac{9.4}{\ln(10)}\approx4.08$$

      **Il faut des gaz éjectés à plus de ~4.08~ km/s environ.** Avec ~w=3~, un seul étage ne suffit pas. Avec l'hydrogène, à ~4.4~ km/s, il suffirait en théorie ; mais l'hydrogène prend beaucoup de place : il faut des réservoirs plus grands, et la structure pèse plus que notre hypothèse ne le dit.

4.
   a. On part de $R=\dfrac{c+10s}{c+s}$ et on cherche ~s~ :

      $$\begin{align*} (c+s)R=c+10s &\iff cR-c=10s-sR \\ &\iff (R-1)c=(10-R)s \end{align*}$$

      Comme ~R<10~, on peut diviser par ~10-R~ : **$s=\dfrac{(R-1)c}{10-R}$**. La masse à l'allumage est $c+10s$ :

      $$\begin{align*} c+10s &= \dfrac{(10-R)c+10(R-1)c}{10-R} \\ &= \dfrac{10-R+10R-10}{10-R}\times c \end{align*}$$

      **La masse à l'allumage est donc $\dfrac{9R}{10-R}\times c$.**

   b. Les vitesses s'ajoutent :

      $$3\ln(R_1)+3\ln(R_2)=3\ln(R_1R_2)$$

      Avec $R_1=R_2$, on veut $3\ln(R_1^2)=9.4$, c'est-à-dire $6\ln(R_1)=9.4$. Donc :

      $$R_1=R_2=\mathrm{e}^{\frac{9.4}{6}}\approx4.79$$

      Ce rapport est inférieur à ~10~ : c'est possible. Chaque étage multiplie la masse de sa charge par $\dfrac{9R_1}{10-R_1}\approx8.28$. Le premier étage a pour charge le second étage chargé : on multiplie deux fois. La charge utile est donc multipliée par :

      $$\left(\dfrac{9R_1}{10-R_1}\right)^2\approx68.5$$

      **Pour ~10~ tonnes en orbite, il faut environ ~685~ tonnes au départ.** La charge utile en représente $\dfrac{10}{685}\approx0.015$, soit **environ ~1.5~ %**. Ce qui était impossible avec un étage devient possible avec deux, car on ne transporte plus la structure vide du premier.

   c. Avec trois étages de rapport ~R~, on veut $9\ln(R)=9.4$. Avec quatre, on veut $12\ln(R)=9.4$. On calcule, pour ~10~ tonnes en orbite :

      | Étages | $R$ | Facteur total | Masse (t) |
      | --- | --- | --- | --- |
      | $2$ | $4.79$ | $68.5$ | $685$ |
      | $3$ | $2.84$ | $45.6$ | $456$ |
      | $4$ | $2.19$ | $40.4$ | $404$ |

      Le facteur total est $\left(\dfrac{9R}{10-R}\right)^3$ pour trois étages et $\left(\dfrac{9R}{10-R}\right)^4$ pour quatre. Le troisième étage fait gagner environ ~229~ tonnes, le quatrième seulement environ ~52~. **Chaque étage de plus allège la fusée, mais le gain devient faible.**

5.
   a. L'objectif s'écrit $3\ln(R_1R_2)=9.4$, donc $\ln(R_1)+\ln(R_2)=k$. Or $\ln(R_1)=x$, donc $\ln(R_2)=k-x$ et **$R_2=\mathrm{e}^{k-x}$**.

      La condition $\mathrm{e}^x<10$ équivaut à $x<\ln(10)$. La condition $\mathrm{e}^{k-x}<10$ équivaut à $k-x<\ln(10)$, c'est-à-dire $x>k-\ln(10)$. **Donc ~x~ est dans $I=\left]k-\ln(10)\,;\ln(10)\right[$**, soit environ $]0.83\,;2.30[$.

   b. Pour $x<\ln(10)$, on a $10-\mathrm{e}^x>0$. Donc :

      $$\begin{align*} g(x) &= \ln(9)+\ln(\mathrm{e}^x)-\ln(10-\mathrm{e}^x) \\ &= \ln(9)+x-\ln(10-\mathrm{e}^x) \end{align*}$$

      La dérivée de $\ln(u)$ est $\dfrac{u'}{u}$. Ici, $u(x)=10-\mathrm{e}^x$ et $u'(x)=-\mathrm{e}^x$. Donc :

      $$\begin{align*} g'(x) &= 1+\dfrac{\mathrm{e}^x}{10-\mathrm{e}^x} \\ &= \dfrac{10-\mathrm{e}^x+\mathrm{e}^x}{10-\mathrm{e}^x} \end{align*}$$

      **On obtient $g'(x)=\dfrac{10}{10-\mathrm{e}^x}$.** Quand ~x~ augmente, $10-\mathrm{e}^x$ diminue en restant strictement positif, donc son inverse augmente : **~g'~ est strictement croissante**.

   c. Un étage de rapport $\mathrm{e}^x$ multiplie la masse de sa charge par $\dfrac{9\mathrm{e}^x}{10-\mathrm{e}^x}=\mathrm{e}^{g(x)}$. L'autre étage la multiplie par $\mathrm{e}^{g(k-x)}$. Le produit de ces deux nombres est $\mathrm{e}^{h(x)}$. **C'est donc le nombre par lequel il faut multiplier la charge utile pour obtenir la masse au départ.**

      La dérivée de $x\mapsto g(k-x)$ est $x\mapsto-g'(k-x)$. Donc $h'(x)=g'(x)-g'(k-x)$. Comme ~g'~ est strictement croissante :

      $$h'(x)>0\iff x>k-x\iff x>\dfrac{k}{2}$$

      De même, $h'(x)<0$ équivaut à $x<\dfrac{k}{2}$. **La fonction ~h~ est décroissante sur $\left]k-\ln(10)\,;\dfrac{k}{2}\right]$, puis croissante sur $\left[\dfrac{k}{2}\,;\ln(10)\right[$.** Son minimum est atteint en $\dfrac{k}{2}$.

      La fonction exponentielle est croissante : $\mathrm{e}^{h(x)}$ est minimal en même temps que $h(x)$. Pour $x=\dfrac{k}{2}$, on a $R_1=\mathrm{e}^{\frac{k}{2}}=R_2$. **La fusée est la plus légère quand les deux étages ont le même rapport.**

   d. Avec $R_1=3$, il faut $R_2=\dfrac{\mathrm{e}^k}{3}\approx7.65$. La charge utile est multipliée par :

      $$\dfrac{9R_1}{10-R_1}\times\dfrac{9R_2}{10-R_2}\approx113$$

      **Il faudrait environ $1\,130$ tonnes au départ, au lieu de ~685~** : ce partage inégal est bien moins bon.
