On compte les poignées de main de deux façons : en ajoutant les personnes une par une, puis directement. La formule obtenue sert ensuite à compter les diagonales d'un polygone.

1.
   a. Une personne seule ne serre aucune main : ~p_1=0~. Avec deux personnes, ~p_2=1~. Avec trois personnes, ~p_3=3~. Avec quatre personnes ~A~, ~B~, ~C~ et ~D~, on relie : ~A~ à ~B~, ~C~ et ~D~ ; ~B~ à ~C~ et ~D~ ; ~C~ à ~D~. Donc ~p_4=3+2+1=6~.
   b. La personne qui arrive serre la main des ~n~ personnes déjà présentes : cela ajoute ~n~ poignées de main aux ~p_n~ déjà échangées. Donc ~p_{n+1}=p_n+n~.

2.
   a. On écrit la relation de proche en proche, pour ~n>=2~ :

      $$\begin{align*} p_2 &= p_1+1 \\ p_3 &= p_2+2 \\ &\ \,\vdots \\ p_n &= p_{n-1}+(n-1) \end{align*}$$

      On additionne membre à membre. Les termes ~p_2~, ~p_3~, jusqu'à ~p_{n-1}~ apparaissent des deux côtés et se simplifient. Il reste :

      $$p_n=p_1+1+2+\ldots+(n-1)$$

      Or ~p_1=0~ et la somme des ~n-1~ premiers entiers est $\dfrac{(n-1)n}{2}$. Donc $p_n=\dfrac{n(n-1)}{2}$. Pour ~n=1~, la formule donne ~0~ : elle est encore vraie.

   b. Chacune des ~n~ personnes serre ~n-1~ mains : on compte ~n(n-1)~ mains serrées. Mais chaque poignée de main est ainsi comptée deux fois, une fois par chacune des deux personnes. Donc ~2p_n=n(n-1)~, et on retrouve $p_n=\dfrac{n(n-1)}{2}$.

3.
   a. $p_{30}=\dfrac{30\times29}{2}=435$ : **~435~ poignées de main**.
   b. On résout ~p_n=190~, c'est-à-dire ~n(n-1)=380~, ou encore ~n^2-n-380=0~. Le discriminant est :

      $$\Delta=(-1)^2-4\times1\times(-380)=1521=39^2$$

      Les solutions sont $\dfrac{1-39}{2}=-19$ et $\dfrac{1+39}{2}=20$. Comme ~n~ est positif, il y avait **~20~ personnes**.

4.
   a. Chaque segment qui joint deux des ~n~ sommets correspond à une poignée de main entre deux personnes : il y a $\dfrac{n(n-1)}{2}$ segments. Parmi eux, ~n~ sont les côtés du polygone ; les autres sont les diagonales. Leur nombre est :

      $$\begin{align*} \dfrac{n(n-1)}{2}-n &= \dfrac{n(n-1)-2n}{2} \\ &= \dfrac{n(n-1-2)}{2} \\ &= \dfrac{n(n-3)}{2} \end{align*}$$

   b. On résout ~n(n-3)=70~, c'est-à-dire ~n^2-3n-70=0~. Le discriminant est :

      $$\Delta=(-3)^2-4\times1\times(-70)=289=17^2$$

      Les solutions sont $\dfrac{3-17}{2}=-7$ et $\dfrac{3+17}{2}=10$. Comme ~n~ est positif, le polygone a **~10~ côtés**.

5. Il y a ~2n~ personnes. Si chacune serrait la main de toutes les autres, on compterait $p_{2n}=\dfrac{2n(2n-1)}{2}=n(2n-1)$ poignées de main. Il faut en retirer ~n~, une par couple :

   $$\begin{align*} n(2n-1)-n &= n(2n-1-1) \\ &= n(2n-2) \\ &= 2n(n-1) \end{align*}$$

   On échange bien **~2n(n-1)~ poignées de main**. Par exemple, avec ~2~ couples, on en compte ~4~.
