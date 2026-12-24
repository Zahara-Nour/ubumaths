On ramène le problème à ~n+1~ disques au problème à ~n~ disques, puis on passe par une suite géométrique.

1. Un disque demande un déplacement : ~h_1=1~. Pour ~2~ disques, le petit va sur ~B~, le grand sur ~C~, puis le petit sur ~C~. On ne peut pas faire moins, car le petit doit bouger avant et après le grand : ~h_2=3~. Pour ~3~ disques, on déplace les deux petits vers ~B~ (~3~ déplacements), le grand vers ~C~, puis les deux petits vers ~C~ (~3~ déplacements), soit ~7~ déplacements. La question 2) montre qu'on ne peut pas faire moins : ~h_3=7~.

2. **On peut le faire en ~2h_n+1~ déplacements** : on déplace les ~n~ plus petits disques vers ~B~ (~h_n~ déplacements), le plus grand vers ~C~ (~1~ déplacement), puis les ~n~ plus petits vers ~C~ (~h_n~ déplacements).

   **On ne peut pas faire moins** : quand le plus grand disque bouge, il est seul sur sa tige et la tige d'arrivée est vide. Les ~n~ autres sont donc tous empilés sur la troisième tige. Il a fallu au moins ~h_n~ déplacements pour les y amener avant le premier déplacement du grand disque, et il en faut au moins ~h_n~ après son dernier déplacement pour les ramener sur lui.

   Donc, pour tout entier ~n>=1~, ~h_{n+1}=2h_n+1~.

3. On pose ~v_n=h_n+1~. Pour tout entier ~n>=1~ :

   $$\begin{align*} v_{n+1} &= 2h_n+1+1 \\ &= 2(h_n+1) \\ &= 2v_n \end{align*}$$

   La suite ~(v_n)~ est géométrique de raison ~2~ et de premier terme ~v_1=2~, donc ~v_n=2*2^{n-1}=2^n~. Ainsi **~h_n=2^n-1~**.

4. Une année de ~365~ jours compte ~31536000~ secondes. Pour ~64~ disques :

   $$\dfrac{2^{64}-1}{31536000}\approx5.8\times10^{11}$$

   Il faut environ **~580~ milliards d'années**.

   En une heure, on fait au plus ~3600~ déplacements. Or ~h_{11}=2047~ et ~h_{12}=4095~, et la suite ~(h_n)~ est croissante : la plus grande pile compte **~11~ disques**.
