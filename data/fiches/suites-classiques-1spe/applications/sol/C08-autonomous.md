On suit le nombre de triangles colorés et leur côté : ce sont deux suites géométriques.

1. Chaque triangle coloré est partagé en quatre triangles de même aire et on en garde trois : $a_{n+1}=\dfrac{3}{4}a_n$, avec ~a_0=A~. La suite ~(a_n)~ est géométrique, donc :

   $$a_n=A\times\left(\dfrac{3}{4}\right)^n$$

   À la calculatrice, $\left(\dfrac{3}{4}\right)^{16}\approx0.01002$ et $\left(\dfrac{3}{4}\right)^{17}\approx0.0075$. La suite ~(a_n)~ est décroissante, car ~A>0~ et ~0<3/4<1~. L'aire est donc inférieure à ~1~ % de ~A~ à partir de **l'étape ~17~**.

2. À l'étape ~n~, il y a ~3^n~ triangles colorés, car leur nombre est multiplié par ~3~ à chaque étape. Leur côté est $\left(\dfrac{1}{2}\right)^n$, car il est divisé par ~2~ à chaque étape. Donc :

   $$\begin{align*} p_n &= 3^n\times3\times\left(\dfrac{1}{2}\right)^n \\ &= 3\times\left(\dfrac{3}{2}\right)^n \end{align*}$$

   La suite ~(p_n)~ est géométrique, de premier terme ~3>0~ et de raison ~3/2>1~ : elle est croissante. **L'aire semble se rapprocher de ~0~, alors que le périmètre total semble devenir aussi grand qu'on veut.**

3. À chaque étape, on retire un triangle par triangle coloré de l'étape précédente : ~1~, puis ~3~, jusqu'à ~3^{n-1}~ à l'étape ~n~. Au total, pour ~n>=1~ :

   $$\begin{align*} 1+3+\ldots+3^{n-1} &= \dfrac{1-3^n}{1-3} \\ &= \dfrac{3^n-1}{2} \end{align*}$$

   On a retiré $\dfrac{3^n-1}{2}$ triangles.
