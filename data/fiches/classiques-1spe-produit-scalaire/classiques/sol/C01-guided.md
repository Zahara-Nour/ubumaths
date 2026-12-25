La formule d'Al-Kashi donne un angle à partir des trois côtés ; on en déduit son sinus, donc l'aire. Il reste à factoriser le résultat.

1.
   a. D'après la formule d'Al-Kashi, $c^2=a^2+b^2-2ab\cos\gamma$. Donc :

      $$\begin{align*} \cos\gamma &= \dfrac{13^2+14^2-15^2}{2\times13\times14} \\ &= \dfrac{140}{364} \\ &= \dfrac{5}{13} \end{align*}$$

   b. On a $\cos^2\gamma+\sin^2\gamma=1$, donc $\sin^2\gamma=1-\dfrac{25}{169}=\dfrac{144}{169}$. L'angle $\gamma$ est compris entre $0°$ et $180°$, donc son sinus est positif : $\sin\gamma=\dfrac{12}{13}$. Alors :

      $$S=\dfrac{1}{2}\times13\times14\times\dfrac{12}{13}=84$$

      L'aire du triangle est **~84~**.

2.
   a. De $c^2=a^2+b^2-2ab\cos\gamma$, on tire **$\cos\gamma=\dfrac{a^2+b^2-c^2}{2ab}$**.
   b. $2S=ab\sin\gamma$. On élève au carré, puis on utilise $\sin^2\gamma=1-\cos^2\gamma$ :

      $$\begin{align*} 4S^2 &= a^2b^2\sin^2\gamma \\ &= a^2b^2-a^2b^2\cos^2\gamma \end{align*}$$

   c. D'après la question 2) a), $ab\cos\gamma=\dfrac{a^2+b^2-c^2}{2}$. Donc :

      $$4S^2=a^2b^2-\dfrac{(a^2+b^2-c^2)^2}{4}$$

      En multipliant par ~4~, on obtient **$16S^2=4a^2b^2-(a^2+b^2-c^2)^2$**.

   d. Comme ~4a^2b^2=(2ab)^2~, on factorise avec $x^2-y^2=(x-y)(x+y)$. Les deux facteurs sont :

      $$\begin{align*} 2ab-(a^2+b^2-c^2) &= c^2-(a^2-2ab+b^2) \\ &= c^2-(a-b)^2 \\ 2ab+(a^2+b^2-c^2) &= (a^2+2ab+b^2)-c^2 \\ &= (a+b)^2-c^2 \end{align*}$$

      Donc **$16S^2=\left((a+b)^2-c^2\right)\left(c^2-(a-b)^2\right)$**.

   e. Chaque facteur est encore une différence de deux carrés :

      $$\begin{align*} (a+b)^2-c^2 &= (a+b+c)(a+b-c) \\ c^2-(a-b)^2 &= (c+a-b)(c-a+b) \end{align*}$$

      Donc ~16S^2~ est bien égal à **$(a+b+c)(a+b-c)(c+a-b)(c-a+b)$**.

3.
   a. On a ~a+b+c=2p~, donc ~a+b-c=2p-2c=2(p-c)~. De même, **~c+a-b=2(p-b)~** et **~c-a+b=2(p-a)~**.
   b. On remplace dans le résultat de la question 2) e) :

      $$\begin{align*} 16S^2 &= 2p\times2(p-c)\times2(p-b)\times2(p-a) \\ &= 16p(p-a)(p-b)(p-c) \end{align*}$$

      Donc $S^2=p(p-a)(p-b)(p-c)$ et, comme ~S~ est positif, **$S=\sqrt{p(p-a)(p-b)(p-c)}$**.

   c. Pour ~13~, ~14~ et ~15~ : ~p=21~ et on retrouve l'aire de la question 1) :

      $$S=\sqrt{21\times8\times7\times6}=\sqrt{7056}=84$$

      Pour ~7~, ~8~ et ~9~ : ~p=12~ et

      $$S=\sqrt{12\times5\times4\times3}=\sqrt{720}=12\sqrt{5}$$

      L'aire est **$12\sqrt{5}$, soit environ ~26.83~**.

4. On calcule le demi-périmètre, puis on applique la formule.

   ```python
   from math import sqrt

   def aire(a, b, c):
       p = (a + b + c) / 2
       return sqrt(p*(p-a)*(p-b)*(p-c))
   ```

5.
   a. Le triangle ~ABC~ a pour côtés ~130~, ~140~ et ~150~, donc son demi-périmètre est ~210~. Le triangle ~ACD~ a pour côtés ~150~, ~40~ et ~130~, donc son demi-périmètre est ~160~.

      $$\begin{align*} \sqrt{210\times80\times70\times60} &= 8400 \\ \sqrt{160\times10\times120\times30} &= 2400 \end{align*}$$

      L'aire de ~ABC~ est **~8400~ m²** et celle de ~ACD~ est **~2400~ m²**.

   b. ~8400+2400=10800~ : l'aire du champ est **~10800~ m², soit ~1.08~ ha**.

6.
   a. Le périmètre est ~16~ et ~a=6~, donc **~b+c=16-6=10~**. De plus ~p=8~, donc :

      $$\begin{align*} S^2 &= 8(8-6)(8-b)(8-c) \\ &= 16\left(64-8(b+c)+bc\right) \\ &= 16(bc-16) \end{align*}$$

   b. ~c=10-b~, donc **~bc=b(10-b)=-b^2+10b~**. C'est une fonction du second degré de la variable ~b~, avec un coefficient de ~b^2~ négatif. Elle est maximale pour $b=-\dfrac{10}{2\times(-1)}=5$ : le produit est maximal pour **~b=5~**, et il vaut alors ~25~.
   c. L'aire est maximale quand ~S^2~ est maximal, donc quand ~bc~ est maximal : ~b=5~ et ~c=5~. Ce triangle de côtés ~6~, ~5~ et ~5~ existe, car ~6<5+5~. Alors ~S^2=16(25-16)=144~. **Le triangle d'aire maximale est le triangle isocèle de côtés ~6~, ~5~ et ~5~ ; son aire est ~12~.**
