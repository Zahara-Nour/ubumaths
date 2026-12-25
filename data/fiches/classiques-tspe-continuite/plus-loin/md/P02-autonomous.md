Une seule égalité peut-elle suffire à reconnaître une fonction ? On cherche les fonctions ~f~, définies sur $\mathbb{R}$, qui vérifient la relation (E) : pour **tous** réels ~x~ et ~y~,

$$f(x+y)=f(x)+f(y)$$

**Deux notions utiles.** Un nombre **rationnel** est un quotient $\dfrac{p}{q}$, où ~p~ est un entier relatif et ~q~ un entier supérieur ou égal à ~1~.

La **partie entière** d'un réel ~y~, notée $⌊y⌋$, est le plus grand entier relatif inférieur ou égal à ~y~. Par exemple, $⌊3.7⌋=3$, $⌊5⌋=5$ et $⌊-1.3⌋=-2$. L'entier suivant, $⌊y⌋+1$, est donc strictement supérieur à ~y~ :

$$⌊y⌋\leqslant y<⌊y⌋+1$$

1. **La relation (E).** Démontrer que les fonctions **continues** sur $\mathbb{R}$ qui vérifient (E) sont exactement les fonctions linéaires, c'est-à-dire les fonctions de la forme $x\mapsto ax$, où ~a~ est un réel.

   On pourra poser ~a=f(1)~, puis calculer ~f(x)~ quand ~x~ est un entier naturel, un entier relatif, un rationnel, et enfin un réel quelconque. Pour cette dernière étape, on pourra étudier la suite ~(d_n)~ définie, pour tout entier naturel ~n~, par :

   $$d_n=\dfrac{⌊10^n\times x⌋}{10^n}$$

   Par exemple, pour $x=\sqrt{2}$, ses premiers termes sont ~1~, ~1.4~, ~1.41~ et ~1.414~.
2. **Une hypothèse plus faible.** On suppose seulement que ~f~ vérifie (E) et qu'elle est continue en ~0~. Démontrer que ~f~ est encore une fonction linéaire. On rappelle que ~f~ est continue en ~x~ lorsque $\lim\limits_{h \to 0} f(x+h)=f(x)$.
3. **Les fonctions qui conservent les milieux.** Déterminer toutes les fonctions ~u~, continues sur $\mathbb{R}$, telles que, pour tous réels ~x~ et ~y~ :

   $$u\left(\dfrac{x+y}{2}\right)=\dfrac{u(x)+u(y)}{2}$$

   On pourra étudier la fonction ~v~ définie par ~v(x)=u(x)-u(0)~.
4. **Une variante.** Déterminer toutes les fonctions ~w~, continues sur $\mathbb{R}$, telles que, pour tous réels ~x~ et ~y~ :

   $$w(x+y)=w(x)+w(y)+2xy$$
