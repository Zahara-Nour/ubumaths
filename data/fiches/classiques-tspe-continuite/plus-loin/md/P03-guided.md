On dit parfois qu'une fonction est continue quand on trace sa courbe « sans lever le crayon ». Voici une fonction pour laquelle cette image ne suffit plus. Dirichlet l'a donnée en exemple en 1829.

**Rappels.** Un nombre **rationnel** est un quotient $\dfrac{p}{q}$, où ~p~ est un entier relatif et ~q~ un entier supérieur ou égal à ~1~. Un réel qui n'est pas rationnel est dit **irrationnel**. La somme, la différence et le produit de deux rationnels sont des rationnels ; le quotient d'un rationnel par un rationnel non nul aussi. On admet que $\sqrt{2}$ est irrationnel.

**La fonction de Dirichlet** est la fonction ~D~ définie sur $\mathbb{R}$ par :

$$D(x)=\begin{cases}1 & \text{si } x \text{ est rationnel}\\ 0 & \text{si } x \text{ est irrationnel}\end{cases}$$

1. **Quelques images.**
   a. Déterminer $D\left(\dfrac{1}{3}\right)$, ~D(0.75)~ et $D(\sqrt{2})$.
   b. En raisonnant par l'absurde, démontrer que $1+\sqrt{2}$ est irrationnel. En déduire $D(1+\sqrt{2})$.
2. **Un outil pour prouver une discontinuité.** Soit ~F~ une fonction définie sur $\mathbb{R}$ et ~c~ un réel. On sait que, si ~F~ est continue en ~c~ et si une suite ~(t_n)~ converge vers ~c~, alors la suite ~(F(t_n))~ converge vers ~F(c)~. Donc, si l'on trouve **une seule** suite ~(t_n)~ qui converge vers ~c~, alors que ~(F(t_n))~ ne converge pas vers ~F(c)~, on a prouvé que ~F~ **n'est pas continue en ~c~**.

   Par exemple, soit ~H~ la fonction qui vaut ~0~ si ~x<0~ et ~1~ si $x\geqslant0$. La suite de terme général $t_n=-\dfrac{1}{n}$, avec ~n>=1~, converge vers ~0~. Tous ses termes sont strictement négatifs, donc ~H(t_n)=0~ : la suite ~(H(t_n))~ converge vers ~0~. Or ~H(0)=1~. Donc ~H~ n'est pas continue en ~0~.

   On applique cet outil à ~D~ en un nombre **rationnel** ~r~. Pour tout entier ~n>=1~, on pose :

   $$u_n=r+\dfrac{\sqrt{2}}{n}$$

   a. Déterminer la limite de la suite ~(u_n)~.
   b. Exprimer $\sqrt{2}$ en fonction de ~n~, de ~u_n~ et de ~r~. En déduire, par l'absurde, que ~u_n~ est irrationnel.
   c. Démontrer que ~D~ n'est pas continue en ~r~.
3. **En un nombre irrationnel.** La **partie entière** d'un réel ~y~, notée $⌊y⌋$, est le plus grand entier relatif inférieur ou égal à ~y~. Par exemple, $⌊3.7⌋=3$, $⌊5⌋=5$ et $⌊-1.3⌋=-2$. L'entier suivant, $⌊y⌋+1$, est donc strictement supérieur à ~y~ :

   $$⌊y⌋\leqslant y<⌊y⌋+1$$

   Soit ~x~ un réel. Pour tout entier naturel ~n~, on pose :

   $$d_n=\dfrac{⌊10^n\times x⌋}{10^n}$$

   Par exemple, pour $x=\sqrt{2}$, les premiers termes sont ~1~, ~1.4~, ~1.41~ et ~1.414~.

   a. Justifier que ~d_n~ est rationnel, puis démontrer que :

      $$x-\dfrac{1}{10^n}<d_n\leqslant x$$

      En déduire la limite de la suite ~(d_n)~.
   b. On suppose que ~x~ est irrationnel. Démontrer que ~D~ n'est pas continue en ~x~.
   c. En quels réels la fonction ~D~ est-elle continue ? Pourquoi ne peut-on pas tracer sa courbe ?
4. **Des périodes trop nombreuses.** Un réel ~T>0~ est une **période** de ~D~ lorsque ~D(x+T)=D(x)~ pour tout réel ~x~.
   a. Soit ~T~ un rationnel strictement positif. Démontrer que ~x+T~ est rationnel si et seulement si ~x~ est rationnel. En déduire que ~T~ est une période de ~D~.
   b. La fonction ~D~ a-t-elle une plus petite période strictement positive ?
5. **Continue en un seul point.** Soit ~f~ la fonction définie sur $\mathbb{R}$ par $f(x)=x\times D(x)$.
   a. Justifier que $|f(x)|\leqslant|x|$ pour tout réel ~x~. En déduire que ~f~ est continue en ~0~.
   b. En utilisant les suites ~(u_n)~ et ~(d_n)~, démontrer que ~f~ n'est continue en aucun réel non nul.
6. **Dérivable en un seul point.** Soit ~g~ la fonction définie sur $\mathbb{R}$ par $g(x)=x^2\times D(x)$.
   a. Pour tout réel ~h~ non nul, simplifier $\dfrac{g(h)-g(0)}{h}$. En déduire que ~g~ est dérivable en ~0~ et donner ~g'(0)~.
   b. Démontrer que ~g~ n'est dérivable en aucun réel non nul.
