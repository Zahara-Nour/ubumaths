Quand l'équation $ax^2+bx+c=0$ a deux solutions réelles, leur somme vaut $-\dfrac{b}{a}$ et leur produit vaut $\dfrac{c}{a}$ : les coefficients renseignent sur les racines sans qu'on les calcule. Cet exercice étend cette idée au troisième degré. Dans toute la suite, ~a~, ~b~ et ~c~ ne sont plus des coefficients : ce sont **les racines cherchées**.

**Outil 1 : comparer les coefficients (admis)**

Si deux polynômes sont égaux pour tout réel ~x~, alors ils ont les mêmes coefficients. Par exemple, si $px^2+qx+r=3x^2-5$ pour tout réel ~x~, on écrit $3x^2-5=3x^2+0x-5$ et on en déduit ~p=3~, ~q=0~ et ~r=-5~.

**Outil 2 : factoriser avec trois racines (admis)**

Une **racine** d'un polynôme est un nombre pour lequel il s'annule. Si un polynôme de la forme $x^3+mx^2+nx+r$ a trois racines réelles distinctes ~a~, ~b~ et ~c~, alors, pour tout réel ~x~ :

$$x^3+mx^2+nx+r=(x-a)(x-b)(x-c)$$

Par exemple, ~x^3-4x~ s'annule pour ~-2~, ~0~ et ~2~, donc $x^3-4x=(x+2)\times x\times(x-2)$.

1. Le lien entre coefficients et racines. Soit ~a~, ~b~ et ~c~ trois réels.
   a. Développer $(x-a)(x-b)$, puis démontrer que, pour tout réel ~x~ :

      $$\begin{align*} &(x-a)(x-b)(x-c) \\ &= x^3-(a+b+c)x^2+(ab+bc+ca)x-abc \end{align*}$$

   b. On suppose que $x^3+mx^2+nx+r$ a trois racines distinctes ~a~, ~b~ et ~c~. Exprimer $a+b+c$, $ab+bc+ca$ et $abc$ en fonction de ~m~, ~n~ et ~r~.
   c. En écrivant $(a+b+c)^2=(a+b+c)(a+b+c)$, démontrer que :

      $$(a+b+c)^2=a^2+b^2+c^2+2(ab+bc+ca)$$

2. Retrouver trois nombres. On cherche trois réels ~a~, ~b~ et ~c~ tels que :

   $$\begin{align*} a+b+c &= 4 \\ ab+bc+ca &= 1 \\ abc &= -6 \end{align*}$$

   a. Démontrer que ces trois nombres sont des solutions de l'équation ~x^3-4x^2+x+6=0~.
   b. Vérifier que ~-1~ est une solution de cette équation, puis que $x^3-4x^2+x+6=(x+1)(x^2-5x+6)$ pour tout réel ~x~.
   c. Déterminer les trois nombres, puis vérifier les trois conditions.
3. Un pavé droit. Un pavé droit a pour dimensions ~a~, ~b~ et ~c~, en centimètres. La somme des longueurs de ses ~12~ arêtes est $48\,\text{cm}$, son aire totale est $94\,\text{cm}^2$ et son volume est $60\,\text{cm}^3$. La figure n'est pas à l'échelle.

   ```figure
   fenetre: -0.5 ; 6.1 ; -0.5 ; 3.5
   description: Un pavé droit en perspective, de dimensions a, b et c, avec une grande diagonale notée d, en tirets orange.
   ---
   A = point(0, 0, visible=faux)
   B = point(4, 0, visible=faux)
   C = point(4, 2.6, visible=faux)
   D = point(0, 2.6, visible=faux)
   E = point(1.6, 0.6, visible=faux)
   F = point(5.6, 0.6, visible=faux)
   G = point(5.6, 3.2, visible=faux)
   H = point(1.6, 3.2, visible=faux)
   segment(A, B, couleur="bleu")
   segment(B, C, couleur="bleu")
   segment(C, D, couleur="bleu")
   segment(D, A, couleur="bleu")
   segment(B, F, couleur="bleu")
   segment(F, G, couleur="bleu")
   segment(G, C, couleur="bleu")
   segment(G, H, couleur="bleu")
   segment(H, D, couleur="bleu")
   segment(A, E, couleur="gris", trait="pointillé")
   segment(E, F, couleur="gris", trait="pointillé")
   segment(E, H, couleur="gris", trait="pointillé")
   segment(A, G, couleur="orange", trait="tirets")
   texte(2, -0.25, "a", couleur="bleu")
   texte(4.95, 0.1, "b", couleur="bleu")
   texte(5.85, 1.9, "c", couleur="bleu")
   texte(2.4, 1.7, "d", couleur="orange")
   ```

   a. Démontrer que $a+b+c=12$, $ab+bc+ca=47$ et $abc=60$.
   b. La longueur ~d~ d'une grande diagonale du pavé vérifie $d^2=a^2+b^2+c^2$ (théorème de Pythagore appliqué deux fois). Calculer ~d~ sans chercher les dimensions, avec la question 1) c).
   c. Quelle équation du troisième degré les dimensions vérifient-elles ? Vérifier que ~3~ est une solution, puis déterminer deux réels ~p~ et ~q~ tels que, pour tout réel ~x~ :

      $$x^3-12x^2+47x-60=(x-3)(x^2+px+q)$$

      On développera le membre de droite et on comparera les coefficients.
   d. Déterminer les dimensions du pavé. Retrouver alors la valeur de ~d~.
4. Des racines qu'on ne sait pas calculer. On pose ~f(x)=x^3-3x+1~.
   a. Calculer ~f(-2)~, ~f(-1)~, ~f(1)~ et ~f(2)~. On admet que la courbe de ~f~ se trace sans lever le crayon : si ~f~ change de signe entre deux nombres, la courbe coupe l'axe des abscisses entre ces deux nombres. En déduire que l'équation ~f(x)=0~ a au moins trois solutions réelles distinctes ~a~, ~b~ et ~c~, avec ~a<b<c~.
   b. Avec l'outil 2, justifier qu'il n'y en a pas d'autre. Donner $a+b+c$, $ab+bc+ca$ et $abc$ sans calculer ~a~, ~b~ et ~c~.
   c. En déduire la valeur exacte de $a^2+b^2+c^2$.
   d. Justifier que ~0~ n'est pas une solution, puis calculer $\dfrac{1}{a}+\dfrac{1}{b}+\dfrac{1}{c}$ en réduisant au même dénominateur.
   e. Justifier que $a^3=3a-1$. En déduire la valeur exacte de $a^3+b^3+c^3$.
   f. La calculatrice donne $a\approx-1.879$, $b\approx0.347$ et $c\approx1.532$. Contrôler les résultats des questions c), d) et e).
