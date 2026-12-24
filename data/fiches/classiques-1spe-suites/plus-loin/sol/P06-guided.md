Dans chaque cas, on résout l'équation associée. Le nombre de ses solutions réelles décide de la forme de la suite.

1.
   a. $$\begin{align*} u_2 &= 5\times4-6\times1=14 \\ u_3 &= 5\times14-6\times4=46 \\ u_4 &= 5\times46-6\times14=146 \end{align*}$$

   b. Notons ~(w_n)~ l'autre suite : ~w_0=u_0~ et ~w_1=u_1~. Si les deux suites ont les mêmes termes aux rangs ~n~ et ~n+1~, alors :

      $$w_{n+2}=5w_{n+1}-6w_n=5u_{n+1}-6u_n=u_{n+2}$$

      Elles ont donc aussi le même terme au rang ~n+2~. De proche en proche, tous leurs termes sont égaux : **deux termes initiaux et la relation fixent toute la suite**.

2.
   a. La suite ~(q^n)~ vérifie la relation si et seulement si, pour tout entier naturel ~n~, ~q^{n+2}=5q^{n+1}-6q^n~, c'est-à-dire :

      $$q^n\times q^2=q^n(5q-6)$$

      Comme ~q!=0~, on a ~q^n!=0~ et on peut diviser par ~q^n~ : la relation équivaut à ~q^2=5q-6~.

      L'équation s'écrit ~q^2-5q+6=0~. Son discriminant vaut $\Delta=25-24=1$. Les solutions sont :

      $$\dfrac{5-1}{2}=2\ \text{ et }\ \dfrac{5+1}{2}=3$$

   b. On pose $w_n=A\times3^n+B\times2^n$. D'après la question 2) a), ~3^{n+2}=5*3^{n+1}-6*3^n~ et ~2^{n+2}=5*2^{n+1}-6*2^n~. On calcule :

      $$\begin{align*} 5w_{n+1} &= 5A\times3^{n+1}+5B\times2^{n+1} \\ 6w_n &= 6A\times3^n+6B\times2^n \end{align*}$$

      On soustrait en regroupant les termes en ~A~, puis les termes en ~B~ :

      $$5w_{n+1}-6w_n=A\times3^{n+2}+B\times2^{n+2}=w_{n+2}$$

      La suite ~(w_n)~ vérifie donc la relation.

      Les conditions ~w_0=1~ et ~w_1=4~ s'écrivent ~A+B=1~ et ~3A+2B=4~. On remplace ~B~ par ~1-A~ dans la seconde : ~3A+2-2A=4~, donc ~A=2~, puis ~B=-1~.

      Les suites ~(w_n)~ et ~(u_n)~ vérifient la même relation et ont les mêmes deux premiers termes. D'après la question 1) b), elles sont égales : **$u_n=2\times3^n-2^n$**. On vérifie : $u_4=2\times81-16=146$.

3.
   a. L'équation associée est ~q^2=4q-4~, c'est-à-dire ~q^2-4q+4=0~, ou encore ~(q-2)^2=0~. Sa seule solution est ~2~.

      On pose $w_n=n\times2^n$ et on calcule le membre de droite de la relation :

      $$\begin{align*} 4w_{n+1}-4w_n &= 4(n+1)2^{n+1}-4n\times2^n \\ &= 2(n+1)2^{n+2}-n\times2^{n+2} \\ &= (2n+2-n)2^{n+2} \\ &= (n+2)2^{n+2} \end{align*}$$

      On trouve ~w_{n+2}~ : la suite vérifie la relation.

   b. On cherche ~A~ et ~B~ tels que $(A+Bn)\times2^n$ vaille ~1~ au rang ~0~ et ~6~ au rang ~1~. Au rang ~0~ : ~A=1~. Au rang ~1~ : ~2(A+B)=6~, donc ~A+B=3~ et ~B=2~.

      Cette suite vérifie la même relation que ~(v_n)~ et a les mêmes deux premiers termes. Elles sont donc égales, pour la même raison qu'à la question 1) b) : **$v_n=(1+2n)\times2^n$**.

4.
   a. L'équation associée est ~q^2=q-1~, c'est-à-dire ~q^2-q+1=0~. Son discriminant vaut $\Delta=1-4=-3$. Il est strictement négatif : l'équation n'a **pas de solution réelle**. Aucune suite géométrique ~(q^n)~, avec ~q~ réel non nul, ne vérifie la relation.

   b. $$\begin{align*} t_2 &= 1-1=0 \\ t_3 &= 0-1=-1 \\ t_4 &= -1-0=-1 \\ t_5 &= -1-(-1)=0 \\ t_6 &= 0-(-1)=1 \\ t_7 &= 1-0=1 \end{align*}$$

      On a ~t_6=t_0~ et ~t_7=t_1~. À partir du rang ~6~, on repart donc des mêmes deux termes avec la même relation. Comme deux termes initiaux fixent toute la suite, on retrouve les mêmes valeurs : pour tout entier naturel ~n~, **~t_{n+6}=t_n~**. La suite est **périodique**, de période ~6~.

      Comme $100=6\times16+4$, on a ~t_{100}=t_4=-1~.
