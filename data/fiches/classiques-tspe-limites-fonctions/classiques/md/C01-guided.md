Un accélérateur pousse des électrons de plus en plus vite. Jusqu'où peut-on aller ? On note ~v~ la vitesse de l'électron et ~c~ celle de la lumière, avec $c\approx3\times10^8$ m/s. On pose $x=\dfrac{v}{c}$, avec $0\leqslant x<1$. Voici deux formules pour l'énergie cinétique de l'électron, en mégaélectronvolts (MeV) : ~E(x)~ est celle d'Einstein, ~C(x)~ est la formule classique, plus ancienne. Le nombre ~0.511~ est l'énergie de masse de l'électron, en MeV.

$$\begin{align*} E(x) &= 0.511\left(\dfrac{1}{\sqrt{1-x^2}}-1\right) \\ C(x) &= \dfrac{0.511\,x^2}{2} \end{align*}$$

1. Comparer les deux formules.
   a. Recopier et compléter le tableau. Arrondir à trois chiffres significatifs.

      | $x$ | $E(x)$ | $C(x)$ |
      | --- | --- | --- |
      | $0.1$ | $0.00257$ | $0.00256$ |
      | $0.5$ | … | … |
      | $0.9$ | … | … |
      | $0.99$ | $3.11$ | $0.250$ |
      | $0.999$ | … | … |

   b. Pour quelles vitesses les deux formules semblent-elles donner presque la même énergie ?
2. Vers la vitesse de la lumière.
   a. Soit ~a~ et ~b~ deux réels tels que $0\leqslant a<b<1$. Comparer ~E(a)~ et ~E(b)~. En déduire le sens de variation de la fonction ~E~ sur $[0\,;1[$.
   b. Déterminer $\lim\limits_{x \to 1,\ x<1} E(x)$. Interpréter graphiquement.
   c. Une machine fournit à l'électron une énergie finie, aussi grande qu'on veut. Peut-elle lui donner la vitesse ~c~ ?
   d. Déterminer la limite de ~C(x)~ quand ~x~ tend vers ~1~. La formule classique signale-t-elle l'obstacle ?
3. Aux petites vitesses. Pour $0<x<1$, on pose $s=\sqrt{1-x^2}$.
   a. Montrer que $\dfrac{1}{s}-1=\dfrac{x^2}{s(1+s)}$.
   b. Justifier que $1-x^2\leqslant s\leqslant1$. En déduire la limite de ~s~ quand ~x~ tend vers ~0~.
   c. Exprimer $\dfrac{E(x)}{C(x)}$ en fonction de ~s~, puis déterminer sa limite quand ~x~ tend vers ~0~. Interpréter.
4. L'énergie fixe la vitesse. Soit $y\geqslant0$ une énergie en MeV. On pose $g=1+\dfrac{y}{0.511}$.
   a. Montrer que l'équation ~E(x)=y~ a une seule solution dans $[0\,;1[$ : le nombre $\sqrt{1-\dfrac{1}{g^2}}$. On note ~V(y)~ cette solution.
   b. Déterminer la limite de ~V(y)~ quand ~y~ tend vers $+\infty$. Interpréter graphiquement.
   c. Calculer ~V(0.511)~. Quel nombre positif ~x~ la formule classique donnerait-elle pour cette énergie ? Commenter.
5. Un record. En 2000, au CERN, l'accélérateur LEP donnait à des électrons une énergie cinétique d'environ $104\,500$ MeV.
   a. Calculer ~g~, puis ~V(y)~ avec la calculatrice. Qu'affiche-t-elle ?
   b. On note $x=V(y)$. Montrer que $1-x=\dfrac{1}{g^2(1+x)}$, puis que $\dfrac{1}{2g^2}\leqslant1-x\leqslant\dfrac{1}{g^2}$.
   c. En déduire un encadrement de l'écart de vitesse ~c-v~, en m/s.
