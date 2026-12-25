L'idée est de calculer le volume du cube de deux façons : d'un seul coup, puis morceau par morceau.

1.
   a. ~(3+1)^3=4^3=64~, et ~3^3+1^3=27+1=28~. Les deux résultats sont différents : **le cube d'une somme n'est pas la somme des cubes**.
   b. Chaque plan coupe une dimension en deux parties, ~a~ et ~b~. On obtient ~2*2*2=8~ morceaux. Le morceau caché est le grand cube d'arête ~a~, derrière une plaque, sous une autre et à gauche de la troisième.
   c. Pour chacune des trois dimensions, un morceau a pour longueur ~a~ ou ~b~.

      | Morceau | Nombre | Dimensions | Volume |
      | --- | --- | --- | --- |
      | Grand cube | $1$ | $a\times a\times a$ | $a^3$ |
      | Plaque | $3$ | $a\times a\times b$ | $a^2b$ |
      | Barre | $3$ | $a\times b\times b$ | $ab^2$ |
      | Petit cube | $1$ | $b\times b\times b$ | $b^3$ |

      On vérifie : ~1+3+3+1=8~ morceaux.

2.
   a. Le volume du cube d'arête ~a+b~ est ~(a+b)^3~. C'est aussi la somme des volumes des huit morceaux. Donc :

      $$(a+b)^3=a^3+3a^2b+3ab^2+b^3$$

   b. Pour ~a=3~ et ~b=1~ :

      $$\begin{align*} &3^3+3\times3^2\times1+3\times3\times1^2+1^3 \\ &= 27+27+9+1 \\ &= 64 \end{align*}$$

      On retrouve bien ~4^3=64~.

3.
   a. On sait que ~(a+b)^2=a^2+2ab+b^2~ pour tous les réels. Donc :

      $$\begin{align*} &(a+b)^3 \\ &= (a+b)(a+b)^2 \\ &= (a+b)(a^2+2ab+b^2) \\ &= a^3+2a^2b+ab^2 \\ &\ \ \ +a^2b+2ab^2+b^3 \\ &= a^3+3a^2b+3ab^2+b^3 \end{align*}$$

      **La formule est donc vraie pour tous les réels**, pas seulement pour des longueurs.

   b. Comme la formule est vraie pour tous les réels, on peut remplacer ~b~ par ~-b~. Or ~(-b)^2=b^2~ et ~(-b)^3=-b^3~. Donc :

      $$(a-b)^3=a^3-3a^2b+3ab^2-b^3$$

4.
   a. On écrit ~11=10+1~ et ~101=100+1~ :

      $$\begin{align*} 11^3 &= 1\,000+3\times100+3\times10+1 \\ &= 1\,331 \end{align*}$$

      $$\begin{align*} 101^3 &= 1\,000\,000+3\times10\,000 \\ &\ \ \ +3\times100+1 \\ &= 1\,030\,301 \end{align*}$$

   b. On écrit ~99=100-1~ :

      $$\begin{align*} 99^3 &= 1\,000\,000-3\times10\,000 \\ &\ \ \ +3\times100-1 \\ &= 970\,299 \end{align*}$$

   c. Avec ~a=1~ et ~b=0.1~ :

      $$\begin{align*} 1.1^3 &= 1+3\times0.1+3\times0.01+0.001 \\ &= 1.331 \end{align*}$$

      Le volume augmente de $33.1\,\%$. Le terme ~3a^2b=0.3~ correspond aux trois plaques : elles donnent à elles seules $30\,\%$. Les barres et le petit cube n'ajoutent que $3.1\,\%$.

      Avec une hausse de $1\,\%$ de l'arête, on trouve de même ~1.01^3=1.030301~ : le volume augmente d'à peu près $3\,\%$.

5.
   a. On utilise la formule de la question 2), puis on factorise par ~3ab~ :

      $$\begin{align*} (a+b)^3-(a^3+b^3) &= 3a^2b+3ab^2 \\ &= 3ab(a+b) \end{align*}$$

   b. L'égalité de l'élève est vraie exactement quand cette différence est nulle, donc quand ~3ab(a+b)=0~. Un produit est nul quand un de ses facteurs est nul. L'égalité est vraie seulement si ~a=0~, ou ~b=0~, ou ~a=-b~. Par exemple, ~a=5~ et ~b=-5~ donnent ~0~ des deux côtés. Pour deux longueurs, elle n'est jamais vraie.

6.
   a. Le nombre de faces peintes dépend de la place du petit cube.

      - Trois faces peintes : les coins du grand cube. Il y en a ~8~.
      - Deux faces peintes : sur chaque arête, on enlève les deux coins, et il reste ~1~ petit cube. Le cube a ~12~ arêtes : il y en a ~12~.
      - Une face peinte : au centre de chaque face. Il y en a ~6~.
      - Aucune face peinte : à l'intérieur. Il y en a ~1~.

      Le total est ~8+12+6+1=27=3^3~.

   b. Le long d'une arête, il reste ~n-2~ petits cubes quand on enlève les deux coins. Au centre d'une face, il reste un carré de ~n-2~ sur ~n-2~. À l'intérieur, il reste un cube de ~n-2~ petits cubes d'arête.

      | Faces peintes | Nombre | Pour $n=10$ |
      | --- | --- | --- |
      | $3$ | $8$ | $8$ |
      | $2$ | $12(n-2)$ | $96$ |
      | $1$ | $6(n-2)^2$ | $384$ |
      | $0$ | $(n-2)^3$ | $512$ |

      Le total pour ~n=10~ est $8+96+384+512=1\,000$, et c'est bien ~10^3~.

   c. On applique la formule avec ~a=n-2~ et ~b=2~ :

      $$\begin{align*} n^3 &= ((n-2)+2)^3 \\ &= (n-2)^3+3(n-2)^2\times2 \\ &\ \ \ +3(n-2)\times2^2+2^3 \\ &= (n-2)^3+6(n-2)^2 \\ &\ \ \ +12(n-2)+8 \end{align*}$$

      On reconnait les quatre nombres de la question 6) b). Leur total est donc toujours ~n^3~ : chaque petit cube a été compté une fois et une seule.
