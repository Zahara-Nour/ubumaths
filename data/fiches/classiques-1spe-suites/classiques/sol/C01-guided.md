On suit séparément le nombre de côtés et leur longueur, qui forment deux suites géométriques ; leur produit donne le périmètre. Pour l'aire, on additionne les aires ajoutées à chaque étape.

1.
   a. Le triangle a trois côtés de longueur ~1~ : ~c_0=3~, ~l_0=1~ et ~p_0=3~.
   b. Chaque côté est partagé en trois ; le segment du milieu est effacé et remplacé par les deux autres côtés du petit triangle. Un côté est donc remplacé par **~4~ segments**, trois fois plus courts. Donc ~c_1=3*4=12~, ~l_1=1/3~ et ~p_1=12*1/3=4~.

2.
   a. D'après la question 1) b), ~c_{n+1}=4c_n~ et ~l_{n+1}=1/3 l_n~. La suite ~(c_n)~ est géométrique de raison ~4~ et de premier terme ~c_0=3~ ; la suite ~(l_n)~ est géométrique de raison ~1/3~ et de premier terme ~l_0=1~.
   b. On en déduit ~c_n=3*4^n~ et $l_n=\left(\dfrac{1}{3}\right)^n$. Les ~c_n~ côtés ont tous la longueur ~l_n~, donc :

      $$\begin{align*} p_n &= c_n\times l_n \\ &= 3\times4^n\times\left(\dfrac{1}{3}\right)^n \\ &= 3\times\left(\dfrac{4}{3}\right)^n \end{align*}$$

   c. La suite ~(p_n)~ est géométrique, de premier terme ~3>0~ et de raison ~4/3>1~ : elle est **strictement croissante**.

3.
   a. On continue tant que le périmètre ne dépasse pas `S`, et on multiplie le périmètre par ~4/3~ à chaque étape.

      ```python
      def seuil(S):
          n = 0
          p = 3
          while p <= S:
              n = n + 1
              p = p * 4 / 3
          return n
      ```

   b. `seuil(100)` renvoie `13` : $p_{12}\approx94.7$ et $p_{13}\approx126.3$. Le périmètre dépasse ~100~ pour la première fois à l'étape ~13~. `seuil(1000)` renvoie `21`. On conjecture que **le périmètre devient aussi grand qu'on veut** lorsque ~n~ devient grand.

4.
   a. Un triangle ajouté à l'étape ~n+1~ est équilatéral, de côté $l_{n+1}=\left(\dfrac{1}{3}\right)^{n+1}$. C'est donc une réduction du triangle de départ, de rapport $\left(\dfrac{1}{3}\right)^{n+1}$. Les aires sont multipliées par le carré de ce rapport, c'est-à-dire par $\left(\dfrac{1}{9}\right)^{n+1}$ : son aire est $\dfrac{A}{9^{n+1}}$.
   b. On ajoute un triangle sur chaque côté de l'étape ~n~, soit ~c_n=3*4^n~ triangles. Donc :

      $$\begin{align*} a_{n+1}-a_n &= 3\times4^n\times\dfrac{A}{9^{n+1}} \\ &= \dfrac{3A}{9}\times\dfrac{4^n}{9^n} \\ &= \dfrac{A}{3}\times\left(\dfrac{4}{9}\right)^n \end{align*}$$

   c. Soit ~n>=1~. On part de ~a_0=A~ et on ajoute les aires des étapes ~1~ à ~n~ :

      $$a_n=A+\dfrac{A}{3}\left(1+\dfrac{4}{9}+\ldots+\left(\dfrac{4}{9}\right)^{n-1}\right)$$

      La parenthèse est la somme des ~n~ premiers termes d'une suite géométrique de raison ~4/9~ :

      $$\begin{align*} 1+\dfrac{4}{9}+\ldots+\left(\dfrac{4}{9}\right)^{n-1} &= \dfrac{1-\left(\frac{4}{9}\right)^n}{1-\frac{4}{9}} \\ &= \dfrac{9}{5}\left(1-\left(\dfrac{4}{9}\right)^n\right) \end{align*}$$

      Donc :

      $$\begin{align*} a_n &= A+\dfrac{3A}{5}\left(1-\left(\dfrac{4}{9}\right)^n\right) \\ &= A\left(\dfrac{8}{5}-\dfrac{3}{5}\times\left(\dfrac{4}{9}\right)^n\right) \end{align*}$$

      Pour ~n=0~, la formule donne ~8/5-3/5=1~, donc ~a_0=A~ : elle est encore vraie.

   d. Le nombre $\dfrac{3}{5}\times\left(\dfrac{4}{9}\right)^n$ est strictement positif : on retire un nombre positif à ~8/5~, donc $a_n<\dfrac{8}{5}A$.

5. Le périmètre du flocon devient aussi grand qu'on veut, alors que son aire ne dépasse jamais $\dfrac{8}{5}A$, c'est-à-dire ~1.6~ fois l'aire du triangle de départ. **Une figure d'aire bornée peut donc avoir un contour aussi long qu'on veut.**
