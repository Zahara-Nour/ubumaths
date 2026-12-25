On suit le nombre de côtés et leur longueur, qui forment deux suites géométriques, puis on additionne les aires ajoutées à chaque étape.

1. À chaque étape, chaque côté est remplacé par ~4~ segments trois fois plus courts. Le nombre de côtés à l'étape ~n~ est donc ~3*4^n~ et la longueur d'un côté est $\left(\dfrac{1}{3}\right)^n$. Ainsi :

   $$p_n=3\times4^n\times\left(\dfrac{1}{3}\right)^n=3\times\left(\dfrac{4}{3}\right)^n$$

   La suite ~(p_n)~ est géométrique, de premier terme ~3>0~ et de raison ~4/3>1~ : elle est **strictement croissante**.

2. On multiplie le périmètre par ~4/3~ tant qu'il ne dépasse pas ~100~.

   ```python
   n = 0
   p = 3
   while p <= 100:
       n = n + 1
       p = p * 4 / 3
   print(n)
   ```

   Le programme affiche `13` : le périmètre dépasse ~100~ pour la première fois à **l'étape ~13~** ($p_{12}\approx94.7$ et $p_{13}\approx126.3$).

3. À l'étape ~n+1~, on ajoute un triangle sur chacun des ~3*4^n~ côtés de l'étape ~n~. Chacun est une réduction du triangle de départ, de rapport $\left(\dfrac{1}{3}\right)^{n+1}$, donc d'aire $\dfrac{A}{9^{n+1}}$. Ainsi :

   $$\begin{align*} a_{n+1}-a_n &= 3\times4^n\times\dfrac{A}{9^{n+1}} \\ &= \dfrac{A}{3}\times\left(\dfrac{4}{9}\right)^n \end{align*}$$

   On part de ~a_0=A~ et on ajoute les aires des étapes ~1~ à ~n~, pour ~n>=1~. On reconnaît la somme des ~n~ premiers termes d'une suite géométrique de raison ~4/9~ :

   $$\begin{align*} a_n &= A+\dfrac{A}{3}\left(1+\dfrac{4}{9}+\ldots+\left(\dfrac{4}{9}\right)^{n-1}\right) \\ &= A+\dfrac{A}{3}\times\dfrac{1-\left(\frac{4}{9}\right)^n}{1-\frac{4}{9}} \\ &= A+\dfrac{3A}{5}\left(1-\left(\dfrac{4}{9}\right)^n\right) \\ &= A\left(\dfrac{8}{5}-\dfrac{3}{5}\times\left(\dfrac{4}{9}\right)^n\right) \end{align*}$$

   Cette formule donne aussi ~a_0=A~.

4. **Le périmètre, oui** : on le multiplie par ~4/3~ à chaque étape, et il semble dépasser n'importe quel nombre pour ~n~ assez grand. **L'aire, non** : $\dfrac{3}{5}\times\left(\dfrac{4}{9}\right)^n$ est strictement positif, donc $a_n<\dfrac{8}{5}A$ pour tout ~n~. Le flocon a une aire bornée et un contour aussi long qu'on veut.
