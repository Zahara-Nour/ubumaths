L'idée est de ne pas confondre $P_I(T)$ et $P_T(I)$ : la première regarde parmi les innocents, la seconde parmi les personnes dont la trace correspond.

1.
   a. L'énoncé donne la probabilité qu'une personne corresponde, sachant qu'elle est innocente : **$P_I(T)=\dfrac{1}{10000}$**.
   b. Le procureur parle de la probabilité que la personne soit innocente, sachant que sa trace correspond : c'est **$P_T(I)$**. **Son erreur est de remplacer $P_T(I)$ par $P_I(T)$**, alors que ces deux probabilités n'ont aucune raison d'être égales.

2.
   a. En moyenne, un innocent sur ~10000~ correspond : cela fait $\dfrac{200000}{10000}=20$ innocents. Le coupable correspond à coup sûr.

      | | $T$ | $\overline{T}$ | Total |
      | --- | --- | --- | --- |
      | Innocents | $20$ | $199980$ | $200000$ |
      | Coupable | $1$ | $0$ | $1$ |
      | Total | $21$ | $199980$ | $200001$ |

   b. Un habitant est pris au hasard : on suppose tous les habitants équiprobables. Parmi les ~21~ personnes qui correspondent, ~20~ sont innocentes :

      $$P_T(I)=\dfrac{20}{21}\approx0.952$$

      **Avec cette seule trace, la personne accusée est très probablement innocente.** Le procureur annonçait $\dfrac{1}{10000}=0.0001$ : c'est tout le contraire.

3.
   a. Avant l'examen de la trace, la probabilité d'être le coupable est **$\dfrac{1}{200001}$**. Si la trace correspond, elle devient **$\dfrac{1}{21}$**, car il y a un seul coupable parmi les ~21~ personnes.
   b. On divise la seconde probabilité par la première :

      $$\begin{align*} \dfrac{1}{21}\div\dfrac{1}{200001} &= \dfrac{200001}{21} \\ &= \dfrac{66667}{7} \\ &\approx 9524 \end{align*}$$

      **La probabilité a été multipliée par environ ~9524~ : la trace est un indice très utile.** La défense se trompe aussi. Mais la probabilité de départ était si petite que cet indice seul ne suffit pas.

4.
   a. En moyenne, un innocent sur ~10000~ correspond, soit $\dfrac{N}{10000}$ innocents. Avec le coupable, cela fait $\dfrac{N}{10000}+1$ personnes. Donc :

      $$P_T(I)=\dfrac{\dfrac{N}{10000}}{\dfrac{N}{10000}+1}$$

      On multiplie le numérateur et le dénominateur par ~10000~ : **$P_T(I)=\dfrac{N}{N+10000}$**. Pour ~N=200000~, on retrouve bien $\dfrac{20}{21}$.

   b. Pour ~N=10000~, **$P_T(I)=\dfrac{10000}{20000}=\dfrac{1}{2}$**.
   c. Comme ~N+10000>0~, on peut multiplier les deux membres par ~N+10000~ :

      $$\begin{align*} \dfrac{N}{N+10000} &\leqslant 0.01 \\ N &\leqslant 0.01N+100 \\ 0.99N &\leqslant 100 \\ N &\leqslant \dfrac{100}{0.99} \end{align*}$$

      Or $\dfrac{100}{0.99}\approx101.01$ et ~N~ est entier : **il faut ~N<=101~**.

      **La trace seule ne prouve rien. Mais si l'enquête a déjà réduit les suspects à une centaine de personnes, elle devient un indice très fort.**

5.
   a. La phrase regarde parmi les accidents : elle parle de **$P_A(M)$**. Le danger près de chez soi serait $P_M(A)$, la probabilité d'un accident sachant que le trajet reste proche de la maison. **La phrase ne prouve rien sur $P_M(A)$.** Les accidents sont nombreux près de la maison peut-être simplement parce que la plupart des trajets y restent.
   b. Tous les chats ont quatre pattes : **$P_C(Q)=1$**. Mais « un animal à quatre pattes est sûrement un chat » voudrait dire $P_Q(C)=1$. **C'est faux** : un chien a aussi quatre pattes.
