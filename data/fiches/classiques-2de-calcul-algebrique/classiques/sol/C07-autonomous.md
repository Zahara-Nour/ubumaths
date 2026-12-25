L'idée est de calculer le volume du cube de deux façons : d'un seul coup, puis morceau par morceau.

1.
   a. Chaque plan coupe une dimension en deux parties, ~a~ et ~b~. On obtient ~2*2*2=8~ morceaux :

      - ~1~ grand cube d'arête ~a~, de volume ~a^3~ : c'est le morceau caché ;
      - ~3~ plaques de dimensions ~a~, ~a~ et ~b~, de volume $a^2b$ chacune ;
      - ~3~ barres de dimensions ~a~, ~b~ et ~b~, de volume $ab^2$ chacune ;
      - ~1~ petit cube d'arête ~b~, de volume ~b^3~.

      La somme de ces volumes est le volume du cube d'arête ~a+b~ :

      $$(a+b)^3=a^3+3a^2b+3ab^2+b^3$$

   b. Soit ~a~ et ~b~ deux réels quelconques :

      $$\begin{align*} &(a+b)^3 \\ &= (a+b)(a+b)^2 \\ &= (a+b)(a^2+2ab+b^2) \\ &= a^3+2a^2b+ab^2 \\ &\ \ \ +a^2b+2ab^2+b^3 \\ &= a^3+3a^2b+3ab^2+b^3 \end{align*}$$

2. On calcule la différence entre les deux membres :

   $$\begin{align*} (a+b)^3-(a^3+b^3) &= 3a^2b+3ab^2 \\ &= 3ab(a+b) \end{align*}$$

   L'élève a raison exactement quand cette différence est nulle. Un produit est nul quand un de ses facteurs est nul. L'égalité est donc vraie seulement si ~a=0~, ou ~b=0~, ou ~a=-b~. Par exemple, elle est fausse pour ~a=3~ et ~b=1~ : ~(3+1)^3=64~, mais ~3^3+1^3=28~.

3.
   a. Le nombre de faces peintes dépend de la place du petit cube.

      - Trois faces : les coins du grand cube. Il y en a ~8~.
      - Deux faces : sur les ~12~ arêtes, sans les deux coins. Il y en a ~12(n-2)~.
      - Une face : au centre des ~6~ faces, un carré de ~n-2~ sur ~n-2~. Il y en a ~6(n-2)^2~.
      - Aucune face : à l'intérieur, un cube de ~n-2~ petits cubes d'arête. Il y en a ~(n-2)^3~.

   b. On écrit ~n=(n-2)+2~ et on applique la formule de la question 1) avec ~a=n-2~ et ~b=2~ :

      $$\begin{align*} n^3 &= ((n-2)+2)^3 \\ &= (n-2)^3+3(n-2)^2\times2 \\ &\ \ \ +3(n-2)\times2^2+2^3 \\ &= (n-2)^3+6(n-2)^2 \\ &\ \ \ +12(n-2)+8 \end{align*}$$

      Le total des quatre nombres est bien ~n^3~. Pour ~n=10~, on trouve $512+384+96+8=1\,000$.

4.
   a. On applique la formule de la question 1) avec ~a=n~ et ~b=1~ :

      $$\begin{align*} (n+1)^3-n^3 &= n^3+3n^2+3n+1-n^3 \\ &= 3n^2+3n+1 \end{align*}$$

   b. On trouve ~1~, ~7~, ~19~ et ~37~. Leur somme est ~1+7+19+37=64~. C'est un cube : ~64=4^3~.
   c. D'après la question 4) a), chaque nombre est la différence de deux cubes qui se suivent :

      - pour ~n=0~, ~1=1^3-0^3~ ;
      - pour ~n=1~, ~7=2^3-1^3~ ;
      - pour ~n=2~, ~19=3^3-2^3~ ;
      - et ainsi de suite, jusqu'à ~n=9~, qui donne ~10^3-9^3~.

      Quand on additionne tout, ~1^3~ est ajouté puis retiré, ~2^3~ aussi, et ainsi de suite jusqu'à ~9^3~. Il reste ~10^3-0^3~. La somme est $1\,000$.
