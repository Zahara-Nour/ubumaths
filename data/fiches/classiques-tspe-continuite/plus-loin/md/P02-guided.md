Une seule égalité peut-elle suffire à reconnaître une fonction ? On cherche les fonctions ~f~, définies sur $\mathbb{R}$, qui vérifient la relation (E) : pour **tous** réels ~x~ et ~y~,

$$f(x+y)=f(x)+f(y)$$

1. **Premières conséquences.**
   a. Soit ~a~ un réel. Vérifier que la fonction linéaire ~f~ définie par ~f(x)=ax~ vérifie la relation (E).

      Dans la suite, on cherche s'il y en a d'autres : ~f~ est une fonction quelconque qui vérifie (E).
   b. En choisissant bien ~x~ et ~y~, démontrer que ~f(0)=0~.
   c. Démontrer que ~f(-x)=-f(x)~ pour tout réel ~x~.
2. **Les entiers, puis les fractions.** On pose ~a=f(1)~.
   a. Soit ~x~ un réel. Démontrer par récurrence que, pour tout entier naturel ~n~ :

      $$f(n\times x)=n\times f(x)$$

   b. En déduire que ~f(n)=an~ pour tout entier naturel ~n~, puis que ~f(p)=ap~ pour tout entier relatif ~p~.
   c. Un nombre **rationnel** est un quotient $\dfrac{p}{q}$, où ~p~ est un entier relatif et ~q~ un entier supérieur ou égal à ~1~. En calculant de deux façons $f\left(q\times\dfrac{p}{q}\right)$, démontrer que :

      $$f\left(\dfrac{p}{q}\right)=a\times\dfrac{p}{q}$$

3. **Tous les réels.** On suppose maintenant que ~f~ est **continue** sur $\mathbb{R}$. On va approcher un réel par des nombres décimaux.

   **Un outil : la partie entière.** La partie entière d'un réel ~y~, notée $⌊y⌋$, est le plus grand entier relatif inférieur ou égal à ~y~. Par exemple, $⌊3.7⌋=3$, $⌊5⌋=5$ et $⌊-1.3⌋=-2$. L'entier suivant, $⌊y⌋+1$, est donc strictement supérieur à ~y~ :

   $$⌊y⌋\leqslant y<⌊y⌋+1$$

   Soit ~x~ un réel. Pour tout entier naturel ~n~, on pose :

   $$d_n=\dfrac{⌊10^n\times x⌋}{10^n}$$

   a. Pour s'entraîner : on prend $x=\sqrt{2}$, avec $\sqrt{2}\approx1.41421$. Calculer ~d_0~, ~d_1~, ~d_2~ et ~d_3~.
   b. On revient à un réel ~x~ quelconque. Justifier que ~d_n~ est un nombre rationnel, puis démontrer que :

      $$x-\dfrac{1}{10^n}<d_n\leqslant x$$

      En déduire la limite de la suite ~(d_n)~.
   c. Exprimer ~f(d_n)~ en fonction de ~a~ et de ~d_n~. En déduire que ~f(x)=ax~, puis conclure : quelles sont toutes les fonctions continues sur $\mathbb{R}$ qui vérifient (E) ?
4. **Une hypothèse plus faible.** On suppose seulement que ~f~ vérifie (E) et qu'elle est continue en ~0~.
   a. Soit ~x~ un réel. Simplifier ~f(x+h)-f(x)~ pour tout réel ~h~.
   b. On rappelle que ~f~ est continue en ~x~ lorsque $\lim\limits_{h \to 0} f(x+h)=f(x)$. Démontrer que ~f~ est continue sur $\mathbb{R}$. Que peut-on en conclure ?
5. **Les fonctions qui conservent les milieux.** Soit ~u~ une fonction continue sur $\mathbb{R}$ qui vérifie la relation (M) : pour tous réels ~x~ et ~y~,

   $$u\left(\dfrac{x+y}{2}\right)=\dfrac{u(x)+u(y)}{2}$$

   Autrement dit, l'image du milieu est le milieu des images. On pose ~b=u(0)~ et ~v(x)=u(x)-b~.
   a. Démontrer que ~v~ vérifie aussi la relation (M), et que ~v(0)=0~.
   b. Démontrer que $v\left(\dfrac{x}{2}\right)=\dfrac{v(x)}{2}$ pour tout réel ~x~. En déduire que ~v~ vérifie la relation (E).
   c. Déterminer toutes les fonctions continues sur $\mathbb{R}$ qui vérifient la relation (M).
