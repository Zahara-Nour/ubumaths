On ramène le problème à ~n+1~ disques au problème à ~n~ disques : on obtient une relation de récurrence, puis une formule explicite grâce à une suite géométrique.

1.
   a. Un seul déplacement suffit pour un disque : ~h_1=1~. Pour ~2~ disques : le petit va de ~A~ à ~B~, le grand de ~A~ à ~C~, le petit de ~B~ à ~C~. Cela fait ~3~ déplacements. On ne peut pas faire moins : le petit disque doit bouger une fois pour libérer le grand, puis une fois pour revenir sur lui, et le grand doit bouger au moins une fois. Donc ~h_2=3~.
   b. On numérote les disques du plus petit, ~1~, au plus grand, ~3~.

      | Déplacement | Disque | De | Vers |
      | ----------- | ------ | -- | ---- |
      | $1$ | $1$ | $A$ | $C$ |
      | $2$ | $2$ | $A$ | $B$ |
      | $3$ | $1$ | $C$ | $B$ |
      | $4$ | $3$ | $A$ | $C$ |
      | $5$ | $1$ | $B$ | $A$ |
      | $6$ | $2$ | $B$ | $C$ |
      | $7$ | $1$ | $A$ | $C$ |

2.
   a. La manœuvre comporte trois phases, soit en tout ~h_n+1+h_n=2h_n+1~ déplacements :

      - déplacer les ~n~ plus petits disques de ~A~ vers ~B~ : ~h_n~ déplacements (le plus grand disque, resté en bas, ne gêne pas) ;
      - déplacer le plus grand disque de ~A~ vers ~C~ : ~1~ déplacement ;
      - déplacer les ~n~ plus petits disques de ~B~ vers ~C~ : ~h_n~ déplacements.

   b. Pour que le plus grand disque puisse bouger, il doit être seul sur sa tige, et la tige d'arrivée doit être vide, car il ne peut être posé sur aucun autre disque. **Les ~n~ autres disques sont donc tous empilés sur la troisième tige.**

      Avant le premier déplacement du grand disque, il a donc fallu déplacer toute la pile des ~n~ autres vers une autre tige : au moins ~h_n~ déplacements. Après son dernier déplacement, il faut ramener cette pile sur lui : encore au moins ~h_n~ déplacements. Avec au moins ~1~ déplacement du grand disque, on ne peut pas faire moins de ~2h_n+1~ déplacements.

   c. La manœuvre de la question a) atteint ce minimum, donc **~h_{n+1}=2h_n+1~**. Ainsi ~h_3=2*3+1=7~, ~h_4=2*7+1=15~ et ~h_5=2*15+1=31~.

3.
   a. Pour tout entier ~n>=1~ :

      $$\begin{align*} v_{n+1} &= h_{n+1}+1 \\ &= 2h_n+1+1 \\ &= 2(h_n+1) \\ &= 2v_n \end{align*}$$

      La suite ~(v_n)~ est géométrique de raison ~2~, et ~v_1=h_1+1=2~.

   b. Donc ~v_n=2*2^{n-1}=2^n~. Comme ~h_n=v_n-1~, on obtient **~h_n=2^n-1~**.

4. Il faut ~2^{64}-1~ secondes. Une année de ~365~ jours compte ~365*24*3600=31536000~ secondes. Or :

   $$\dfrac{2^{64}-1}{31536000}\approx5.8\times10^{11}$$

   Il faut environ **~580~ milliards d'années** : aucun risque de voir la fin du jeu.

5. Une heure compte ~3600~ secondes. On calcule ~h_{11}=2^{11}-1=2047~ et ~h_{12}=2^{12}-1=4095~. Comme ~2047<=3600<4095~ et que la suite ~(h_n)~ est croissante, on peut déplacer au plus **~11~ disques**.
