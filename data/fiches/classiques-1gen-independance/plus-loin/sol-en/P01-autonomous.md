The idea: a player whose choice can be guessed loses her advantage. For each strategy of the shooter, we work out the probability of a goal in the two cases, goalkeeper left and goalkeeper right, and we keep the smaller one.

1. **Pure strategies.** If the shooter always shoots left, the goalkeeper dives left: **the guarantee is ~0.6~**. If she always shoots right, the goalkeeper dives right: **the guarantee is ~0.7~**.

   **Heads or tails.** The coin does not depend on the goalkeeper: the probability of a shot to the left is ~0.5~, whichever way the goalkeeper dives. Here is the tree diagram if she dives left (L: “shot to the left”, R: “shot to the right”):

   ```probtree
   L:0.5
     Goal:0.6
     Miss:0.4
   R:0.5
     Goal:0.9
     Miss:0.1
   ```

   We multiply along each path that leads to a goal, then we add: ~0.5*0.6+0.5*0.9=0.75~. If the goalkeeper dives right, the probabilities of a goal become ~0.9~ and ~0.7~, and we get ~0.5*0.9+0.5*0.7=0.8~.

   The smaller of the two is ~0.75~: **the guarantee is ~0.75~, better than that of the two pure strategies**. The goalkeeper knows that the shooter tosses a coin, but this does not tell her which way the shot will go.

2.
   a. We do the same calculation with ~x~ and ~1-x~. If the goalkeeper dives left:

      $$\begin{align*} f(x) &= 0.6x+0.9(1-x) \\ &= 0.6x+0.9-0.9x \\ &= 0.9-0.3x \end{align*}$$

      If she dives right:

      $$\begin{align*} g(x) &= 0.9x+0.7(1-x) \\ &= 0.9x+0.7-0.7x \\ &= 0.7+0.2x \end{align*}$$

      **We get ~f(x)=0.9-0.3x~ and ~g(x)=0.7+0.2x~.**

   b. For each ~x~, the guarantee is the smaller of the two probabilities: on the graph, it is the lower line. The lines of ~f~ and ~g~ are dashed, the guarantee is the solid line.

      ```courbe
      x: 0 ; 1
      y: 0.5 ; 1
      grille: 0.1 ; 0.1
      axes: x = probability of shooting left ; y = probability of a goal
      f(x) = 0.9-0.3*x sur [0 ; 1]   bleu pointillé   nom=f
      g(x) = 0.7+0.2*x sur [0 ; 1]   orange pointillé   nom=g
      données: (0 ; 0.7) ; (0.4 ; 0.78) ; (1 ; 0.6)   noir
      points: E(0.4 ; 0.78)
      taille: moyenne
      description: The line of f, dashed, goes down from (0 ; 0.9) to (1 ; 0.6). The line of g, dashed, goes up from (0 ; 0.7) to (1 ; 0.9). They cross at E(0.4 ; 0.78). The guarantee, solid, follows g up to E, then f: it goes up, then down.
      ```

      The guarantee first follows ~g~, which is increasing, then ~f~, which is decreasing. So it is largest at the point ~E~, where the lines cross:

      $$\begin{align*} 0.9-0.3x &= 0.7+0.2x \\ 0.2 &= 0.5x \\ x &= 0.4 \end{align*}$$

      Moreover, ~f(0.4)=0.9-0.12=0.78~ and ~g(0.4)=0.7+0.08=0.78~.

      **The cautious strategy is to shoot left with probability ~0.4~ and right with probability ~0.6~. Its guarantee is ~0.78~.** In the long run, the shooter scores about ~78~ penalties out of ~100~, whichever way the goalkeeper dives.

   c. The shots alternate in two cases: left, right, left, right, or right, left, right, left. The choices are independent: we multiply the probabilities along the path. In the first case:

      $$\begin{align*} 0.4\times0.6\times0.4\times0.6 &= 0.24\times0.24 \\ &= 0.0576 \end{align*}$$

      In the second case, we multiply the same numbers in another order. We add: ~0.0576+0.0576=0.1152~. **The four shots alternate with probability ~0.1152~, that is about ~12~ % of the time.** So true randomness often gives two shots in a row to the same side.

      If a shooter always alternates, the goalkeeper eventually notices. She then works out each shot from the previous one and dives to the correct side. The probability of a goal drops to ~0.6~ for a shot to the left and to ~0.7~ for a shot to the right, instead of ~0.78~. **Alternating is not playing at random: the choices are no longer independent, each shot gives away the next one.**

3.
   a. The goalkeeper's choice is independent of the shooter's choice. For a shot to the left, we read the first row of the table:

      $$\begin{align*} 0.6y+0.9(1-y) &= 0.6y+0.9-0.9y \\ &= 0.9-0.3y \end{align*}$$

      For a shot to the right, we read the second row:

      $$\begin{align*} 0.9y+0.7(1-y) &= 0.9y+0.7-0.7y \\ &= 0.7+0.2y \end{align*}$$

      These are the same expressions as in question 2) a), with ~y~ instead of ~x~, because the table contains ~0.9~ twice. So we use the graph again, with ~y~ on the horizontal axis, and we follow the **higher** line. It goes down to the point ~E~, then it goes up: its lowest point is ~E~.

      **The goalkeeper should dive left with probability ~y=0.4~. The probability of a goal is then ~0.78~.**

   b. If the shooter keeps ~x=0.4~, the probability of a goal is ~0.78~ whether the goalkeeper dives left or right: the goalkeeper cannot lower it by changing on her own. If the goalkeeper keeps ~y=0.4~, the probability of a goal is ~0.78~ whether the shooter shoots left or right: the shooter cannot raise it by changing on her own.

      **Neither player has anything to gain by changing on her own: this is an equilibrium.** Both players reach the same number, ~0.78~, one by looking for the largest guarantee, the other by limiting goals.

4. If the goalkeeper dives left, nothing changes: the probability of a goal is ~f(x)=0.9-0.3x~. If she dives right, let ~h(x)~ be the new probability of a goal:

   $$\begin{align*} h(x) &= 0.9x+0.8(1-x) \\ &= 0.9x+0.8-0.8x \\ &= 0.8+0.1x \end{align*}$$

   The function ~h~ is increasing and ~f~ is decreasing: as in question 2) b), the guarantee is largest when the two probabilities are equal.

   $$\begin{align*} 0.9-0.3x &= 0.8+0.1x \\ 0.1 &= 0.4x \\ x &= 0.25 \end{align*}$$

   Moreover, ~f(0.25)=0.9-0.075=0.825~ and ~h(0.25)=0.8+0.025=0.825~.

   **The new cautious strategy is to shoot left with probability ~0.25~. Its guarantee is ~0.825~.** Training is useful: the guarantee goes from ~0.78~ to ~0.825~.

   **The shooter should not always shoot right.** The goalkeeper would dive right and the guarantee would only be ~0.8~. So the shooter shoots right more often than before, but she keeps one shot in four to the left, on average. This is what stops the goalkeeper from always diving right.
