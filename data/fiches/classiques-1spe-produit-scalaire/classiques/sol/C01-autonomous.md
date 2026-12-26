La formule d'Al-Kashi donne un angle à partir des trois côtés ; on en déduit son sinus, donc l'aire. Il reste à factoriser le résultat.

1. D'après la formule d'Al-Kashi, $c^2=a^2+b^2-2ab\cos\gamma$. Donc :

   $$\begin{align*} \cos\gamma &= \dfrac{13^2+14^2-15^2}{2\times13\times14} \\ &= \dfrac{140}{364} \\ &= \dfrac{5}{13} \end{align*}$$

   Alors $\sin^2\gamma=1-\dfrac{25}{169}=\dfrac{144}{169}$. L'angle $\gamma$ est compris entre $0°$ et $180°$, donc son sinus est positif : $\sin\gamma=\dfrac{12}{13}$. On obtient :

   $$S=\dfrac{1}{2}\times13\times14\times\dfrac{12}{13}=84$$

   L'aire du triangle est **~84~**.

2. Dans un triangle quelconque, la formule d'Al-Kashi donne $2ab\cos\gamma=a^2+b^2-c^2$. De plus $4S=2ab\sin\gamma$ et $\sin^2\gamma=1-\cos^2\gamma$. Donc :

   $$\begin{align*} 16S^2 &= 4a^2b^2-4a^2b^2\cos^2\gamma \\ &= (2ab)^2-(a^2+b^2-c^2)^2 \end{align*}$$

   C'est une différence de deux carrés. Ses deux facteurs sont :

   $$\begin{align*} 2ab+(a^2+b^2-c^2) &= (a+b)^2-c^2 \\ 2ab-(a^2+b^2-c^2) &= c^2-(a-b)^2 \end{align*}$$

   Chacun est encore une différence de deux carrés :

   $$\begin{align*} (a+b)^2-c^2 &= (a+b+c)(a+b-c) \\ c^2-(a-b)^2 &= (c+a-b)(c-a+b) \end{align*}$$

   Or ~a+b+c=2p~, donc ~a+b-c=2(p-c)~, ~c+a-b=2(p-b)~ et ~c-a+b=2(p-a)~. Ainsi :

   $$\begin{align*} 16S^2 &= 2p\times2(p-c)\times2(p-b)\times2(p-a) \\ &= 16p(p-a)(p-b)(p-c) \end{align*}$$

   Comme ~S~ est positif, **$S=\sqrt{p(p-a)(p-b)(p-c)}$**.

3. On applique la formule aux deux triangles formés par la diagonale. Les côtés de ~ABC~ sont ~130~, ~140~ et ~150~ : son demi-périmètre est ~210~. Ceux de ~ACD~ sont ~150~, ~40~ et ~130~ : son demi-périmètre est ~160~.

   $$\begin{align*} \sqrt{210\times80\times70\times60} &= 8400 \\ \sqrt{160\times10\times120\times30} &= 2400 \end{align*}$$

   ~8400+2400=10800~ : l'aire du champ est ~10800~ m², soit **~1.08~ ha**.

4. On prend ~a=6~. Alors ~p=8~ et ~b+c=10~. La formule de Héron donne :

   $$\begin{align*} S^2 &= 8(8-6)(8-b)(8-c) \\ &= 16\left(64-8(b+c)+bc\right) \\ &= 16(bc-16) \end{align*}$$

   L'aire est donc maximale quand ~bc~ est maximal. Or ~bc=b(10-b)=-b^2+10b~ : cette fonction du second degré de la variable ~b~ est maximale pour $b=-\dfrac{10}{2\times(-1)}=5$. Alors ~c=5~ ; le triangle de côtés ~6~, ~5~ et ~5~ existe, car ~6<5+5~, et ~S^2=16(25-16)=144~.

   **Le triangle d'aire maximale est le triangle isocèle de côtés ~6~, ~5~ et ~5~ ; son aire est ~12~.**
