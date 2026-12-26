L'idée est de compter les pièces et non les coffrets : ce sont les pièces qui ont toutes la même probabilité d'être tirées.

1. **En comptant les pièces.** Le coffret, puis le tiroir, sont choisis au hasard. Chacune des six pièces a donc la probabilité $\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$ d'être tirée : elles sont équiprobables. Trois pièces sont en or, dont deux dans le coffret 1. L'autre pièce est en or si on a choisi le coffret 1. **La probabilité cherchée est $\dfrac{2}{3}$.**

   **Avec un arbre.** On note $C_1$, $C_2$ et $C_3$ les évènements « le coffret 1 (2, 3) est choisi », et $R$ l'évènement « la pièce tirée est en or ».

   ```probtree
   C_1:1/3
     R:1
   C_2:1/3
     \overline{R}:1
   C_3:1/3
     R:1/2
     \overline{R}:1/2
   ```

   Deux chemins réalisent $R$ :

   $$P(C_1\cap R)=\dfrac{1}{3}\times1=\dfrac{1}{3}$$

   $$P(C_3\cap R)=\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$$

   Donc $P(R)=\dfrac{1}{3}+\dfrac{1}{6}=\dfrac{1}{2}$, et :

   $$P_R(C_1)=\dfrac{P(C_1\cap R)}{P(R)}=\dfrac{1}{3}\div\dfrac{1}{2}=\dfrac{2}{3}$$

   **On retrouve $\dfrac{2}{3}$.**

   **L'erreur.** Il reste bien deux coffrets possibles, mais ils ne sont plus équiprobables. Le coffret 1 montre toujours de l'or, le coffret 3 seulement une fois sur deux. Quand on voit de l'or, le coffret 1 est deux fois plus probable que le coffret 3.

2. Le modèle prévoit ~200~ parties pour chaque coffret. La pièce tirée est en or dans ~200+100=300~ parties, et en argent dans les ~300~ autres.

   Si l'autre pièce était du même métal une fois sur deux, il y aurait ~150+150=300~ parties avec deux pièces identiques. Or les coffrets à deux pièces identiques, 1 et 2, sont choisis dans ~200+200=400~ parties. Comme $400\neq300$, c'est une contradiction : **la supposition est fausse**.

3.
   a. Il y a ~10~ coffrets, donc ~20~ pièces, équiprobables. Parmi elles, ~2+9=11~ sont en or, dont ~2~ dans le coffret à deux pièces d'or. **La probabilité est $\dfrac{2}{11}\approx0.18$.**
   b. Il y a ~2~ pièces d'or dans le premier coffret et une dans chacun des ~m~ autres : ~m+2~ pièces d'or en tout, équiprobables. La probabilité est donc $\dfrac{2}{m+2}$. Comme ~m+2>0~ :

      $$\begin{align*} \dfrac{2}{m+2} &< 0.01 \\ 2 &< 0.01(m+2) \\ 200 &< m+2 \\ 198 &< m \end{align*}$$

      **La probabilité est inférieure à ~0.01~ à partir de ~m=199~.**
