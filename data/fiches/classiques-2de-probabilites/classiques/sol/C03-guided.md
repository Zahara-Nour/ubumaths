L'idée est de compter les pièces et non les coffrets : ce sont les pièces qui ont toutes la même probabilité d'être tirées.

1.
   a. Le coffret est choisi au hasard : chacun a la probabilité $\dfrac{1}{3}$. Le tiroir aussi : chacun des deux a la probabilité $\dfrac{1}{2}$. Chaque pièce est au bout d'un chemin de probabilité :

      $$\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$$

      **Les six pièces sont donc équiprobables.**

   b. Il y a trois pièces d'or, équiprobables : deux dans le coffret 1 et une dans le coffret 3. L'autre pièce est en or si on a choisi le coffret 1. **La probabilité cherchée est $\dfrac{2}{3}$**, et non $\dfrac{1}{2}$.

2.
   a. Dans le coffret 1, la pièce est toujours en or. Dans le coffret 2, elle est toujours en argent. Dans le coffret 3, elle est en or une fois sur deux.

      ```probtree
      C_1:1/3
        R:1
      C_2:1/3
        \overline{R}:1
      C_3:1/3
        R:1/2
        \overline{R}:1/2
      ```

   b. On multiplie les probabilités le long des chemins :

      $$P(C_1\cap R)=\dfrac{1}{3}\times1=\dfrac{1}{3}$$

      $$P(C_3\cap R)=\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$$

      Ces deux chemins sont les seuls qui réalisent $R$ : **$P(R)=\dfrac{1}{3}+\dfrac{1}{6}=\dfrac{1}{2}$**.

   c. On utilise la définition d'une probabilité conditionnelle :

      $$P_R(C_1)=\dfrac{P(C_1\cap R)}{P(R)}=\dfrac{1}{3}\div\dfrac{1}{2}=\dfrac{2}{3}$$

      $$P_R(C_3)=\dfrac{P(C_3\cap R)}{P(R)}=\dfrac{1}{6}\div\dfrac{1}{2}=\dfrac{1}{3}$$

      L'autre pièce est en or quand on a choisi le coffret 1 : **on retrouve $\dfrac{2}{3}$**.

   d. **Le coffret 1 montre toujours de l'or, le coffret 3 seulement une fois sur deux.** Quand on voit de l'or, le coffret 1 devient donc deux fois plus probable que le coffret 3.

3.
   a. Chaque coffret est choisi ~200~ fois.

      | | $C_1$ | $C_2$ | $C_3$ | Total |
      | --- | --- | --- | --- | --- |
      | En or | $200$ | $0$ | $100$ | $300$ |
      | En argent | $0$ | $200$ | $100$ | $300$ |
      | Total | $200$ | $200$ | $200$ | $600$ |

   b. Parmi les ~300~ parties où la pièce est en or, ~200~ viennent du coffret 1. **On retrouve $P_R(C_1)=\dfrac{200}{300}=\dfrac{2}{3}$.**

4.
   a. La pièce tirée est en or dans ~300~ parties : l'autre serait en or dans ~150~ d'entre elles. La pièce tirée est en argent dans les ~300~ autres : l'autre serait en argent dans ~150~ d'entre elles. **Il y aurait ~150+150=300~ parties avec deux pièces identiques.**
   b. Les coffrets à deux pièces identiques sont les coffrets 1 et 2. Ils sont choisis dans ~200+200=400~ parties. Or $400\neq300$ : c'est une contradiction. **La réponse tentante est donc fausse.**

5.
   a. Il y a ~10~ coffrets, donc ~20~ pièces, équiprobables. Parmi elles, ~2+9=11~ sont en or, dont ~2~ dans le coffret à deux pièces d'or. **La probabilité est $\dfrac{2}{11}\approx0.18$.** Avant d'ouvrir le tiroir, elle était $\dfrac{1}{10}$ : voir une pièce d'or l'a augmentée.
   b. Le coffret à deux pièces d'or en contient ~2~, et les ~m~ autres coffrets en contiennent une chacun. Il y a donc ~m+2~ pièces d'or, équiprobables, dont ~2~ conviennent. **La probabilité est bien $\dfrac{2}{m+2}$.**
   c. On résout l'inéquation. Comme ~m+2>0~, on peut multiplier les deux membres par ~m+2~ :

      $$\begin{align*} \dfrac{2}{m+2} &< 0.01 \\ 2 &< 0.01(m+2) \\ 200 &< m+2 \\ 198 &< m \end{align*}$$

      **La probabilité est inférieure à ~0.01~ à partir de ~m=199~.**
