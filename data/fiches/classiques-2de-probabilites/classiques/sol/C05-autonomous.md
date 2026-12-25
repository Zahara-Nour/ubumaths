L'idée est de ne pas confondre $P_I(T)$ et $P_T(I)$ : la première regarde parmi les innocents, la seconde parmi les personnes dont la trace correspond.

1. L'énoncé donne la probabilité de correspondre, sachant qu'on est innocent : $P_I(T)=\dfrac{1}{10000}$. Le procureur parle de la probabilité d'être innocent, sachant que la trace correspond : c'est $P_T(I)$. **Il confond ces deux probabilités.**

   En moyenne, $\dfrac{200000}{10000}=20$ innocents correspondent. Le coupable correspond à coup sûr.

   | | $T$ | $\overline{T}$ | Total |
   | --- | --- | --- | --- |
   | Innocents | $20$ | $199980$ | $200000$ |
   | Coupable | $1$ | $0$ | $1$ |
   | Total | $21$ | $199980$ | $200001$ |

   Un habitant est pris au hasard : on suppose tous les habitants équiprobables. Parmi les ~21~ personnes qui correspondent, ~20~ sont innocentes :

   $$P_T(I)=\dfrac{20}{21}\approx0.952$$

   **Avec cette seule trace, la personne accusée est très probablement innocente.**

2. Avant l'examen de la trace, la probabilité d'être le coupable est $\dfrac{1}{200001}$. Après, elle est $\dfrac{1}{21}$. On divise la seconde par la première :

   $$\begin{align*} \dfrac{1}{21}\div\dfrac{1}{200001} &= \dfrac{200001}{21} \\ &= \dfrac{66667}{7} \\ &\approx 9524 \end{align*}$$

   **La probabilité a été multipliée par environ ~9524~ : la trace est un indice très utile, et la défense se trompe aussi.** Mais la probabilité de départ était si petite que cet indice seul ne suffit pas.

3.
   a. En moyenne, $\dfrac{N}{10000}$ innocents correspondent. Avec le coupable, cela fait $\dfrac{N}{10000}+1$ personnes. Donc :

      $$P_T(I)=\dfrac{\dfrac{N}{10000}}{\dfrac{N}{10000}+1}$$

      On multiplie le numérateur et le dénominateur par ~10000~ : **$P_T(I)=\dfrac{N}{N+10000}$**.

   b. Comme ~N+10000>0~, on peut multiplier les deux membres par ~N+10000~ :

      $$\begin{align*} \dfrac{N}{N+10000} &\leqslant 0.01 \\ N &\leqslant 0.01N+100 \\ 0.99N &\leqslant 100 \\ N &\leqslant \dfrac{100}{0.99} \end{align*}$$

      Or $\dfrac{100}{0.99}\approx101.01$ et ~N~ est entier : **il faut ~N<=101~**.

      **La trace seule ne prouve rien. Mais si l'enquête a déjà réduit les suspects à une centaine de personnes, elle devient un indice très fort.**

4.
   a. On note $A$ l'évènement « un trajet se termine par un accident » et $M$ l'évènement « le trajet reste à moins de ~50~ km de la maison ». La première phrase regarde parmi les accidents : elle parle de $P_A(M)$. La conclusion parle du danger près de chez soi, c'est-à-dire de $P_M(A)$. **On ne peut pas passer de l'une à l'autre.** Les accidents sont nombreux près de la maison peut-être simplement parce que la plupart des trajets y restent.
   b. On choisit un animal au hasard. On note $C$ l'évènement « c'est un chat » et $Q$ l'évènement « il a quatre pattes ». La première phrase dit que $P_C(Q)=1$. La conclusion voudrait $P_Q(C)=1$. **C'est faux** : un chien a aussi quatre pattes.
