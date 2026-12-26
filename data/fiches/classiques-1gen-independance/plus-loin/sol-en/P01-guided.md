The idea: a player whose choice can be guessed loses her advantage. By choosing at random, with the right probabilities, the shooter can no longer be guessed.

1.
   a. The goalkeeper dives right, to the side of the shot: the probability of a goal is ~0.7~, instead of ~0.9~ if she dived left. **The guarantee is ~0.7~.**
   b. The goalkeeper dives left: the probability of a goal is ~0.6~, instead of ~0.9~. **The guarantee is ~0.6~.**
   c. The shooter shoots to the other side, left. **The probability of a goal is then ~0.9~.** For both players, being guessed is costly.

2.
   a. The shooter's choice is independent of the goalkeeper's choice. So even when the goalkeeper dives left, the probability of a shot to the left is still ~0.5~. The probabilities of a goal are read in the "Goalkeeper left" column of the table. In the tree, L means “shot to the left” and R “shot to the right”.

      ```probtree
      L:0.5
        Goal:0.6
        Miss:0.4
      R:0.5
        Goal:0.9
        Miss:0.1
      ```

      Two paths lead to a goal. We multiply along each path, then we add:

      $$\begin{align*} 0.5\times0.6+0.5\times0.9 &= 0.3+0.45 \\ &= 0.75 \end{align*}$$

      **If the goalkeeper dives left, the probability of a goal is ~0.75~.**

   b. The tree is the same, with the probabilities of a goal from the "Goalkeeper right" column: ~0.9~ for a shot to the left, ~0.7~ for a shot to the right.

      $$\begin{align*} 0.5\times0.9+0.5\times0.7 &= 0.45+0.35 \\ &= 0.8 \end{align*}$$

      **If the goalkeeper dives right, the probability of a goal is ~0.8~.**

   c. The smaller of the two probabilities is ~0.75~: **the guarantee is ~0.75~**. This is better than ~0.7~ and than ~0.6~. The goalkeeper knows that the shooter tosses a coin, but this does not tell her which way the shot will go.

      If the goalkeeper varies her dives, the probability of a goal stays between ~0.75~ and ~0.8~: it never drops below the guarantee.

3.
   a. We repeat the calculation of question 2), with ~x~ and ~1-x~ instead of ~0.5~ and ~0.5~. If the goalkeeper dives left:

      $$\begin{align*} f(x) &= 0.6x+0.9(1-x) \\ &= 0.6x+0.9-0.9x \\ &= 0.9-0.3x \end{align*}$$

      If she dives right:

      $$\begin{align*} g(x) &= 0.9x+0.7(1-x) \\ &= 0.9x+0.7-0.7x \\ &= 0.7+0.2x \end{align*}$$

      Check with ~x=0.5~: ~f(0.5)=0.9-0.15=0.75~ and ~g(0.5)=0.7+0.1=0.8~, as in question 2).

   b. The functions ~f~ and ~g~ are linear: two points are enough for each line. We have ~f(0)=0.9~ and ~f(1)=0.6~, then ~g(0)=0.7~ and ~g(1)=0.9~. The two lines are dashed, the guarantee is the solid line.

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

   c. The guarantee line first follows ~g~, which is increasing, then ~f~, which is decreasing. Its highest point is therefore the point ~E~, where the two lines cross:

      $$\begin{align*} 0.9-0.3x &= 0.7+0.2x \\ 0.2 &= 0.5x \\ x &= 0.4 \end{align*}$$

      The guarantee is ~f(0.4)=0.9-0.12=0.78~. Check: ~g(0.4)=0.7+0.08=0.78~.

      **The cautious strategy is to shoot left with probability ~0.4~ and right with probability ~0.6~. Its guarantee is ~0.78~.** In the long run, the shooter scores about ~78~ penalties out of ~100~, whichever way the goalkeeper dives. With a pure strategy, a well-informed goalkeeper would have kept her to ~70~ out of ~100~ at best.

4.
   a. The goalkeeper's choice is independent of the shooter's choice. For a shot to the left, we read the first row of the table:

      $$\begin{align*} 0.6y+0.9(1-y) &= 0.6y+0.9-0.9y \\ &= 0.9-0.3y \end{align*}$$

      For a shot to the right, we read the second row:

      $$\begin{align*} 0.9y+0.7(1-y) &= 0.9y+0.7-0.7y \\ &= 0.7+0.2y \end{align*}$$

      **These are the same expressions as in question 3) a), with ~y~ instead of ~x~.** This comes from the table: it contains ~0.9~ twice, for the two cases where the sides are different. With other numbers, the expressions could be different.

   b. We can use the graph from question 3) b) again, with ~y~ on the horizontal axis. This time, we follow the **higher** line. It goes down to the point ~E~, then it goes up: its lowest point is ~E~.

      **The goalkeeper should dive left with probability ~y=0.4~. The probability of a goal is then ~0.78~.** This is better for her than always diving right: in question 1) c), the shooter scored with probability ~0.9~.

   c. If the shooter keeps ~x=0.4~, the probability of a goal is ~0.78~ whether the goalkeeper dives left or right, because ~f(0.4)=g(0.4)~. So the goalkeeper cannot lower it by changing on her own.

      If the goalkeeper keeps ~y=0.4~, the probability of a goal is ~0.78~ whether the shooter shoots left or right. So the shooter cannot raise it by changing on her own.

      **Neither player has anything to gain by changing on her own: this is an equilibrium.** Both players reach the same number, ~0.78~, one by looking for the largest guarantee, the other by limiting goals.

5.
   a. The shooter shoots left with probability ~0.4~, right with probability ~0.6~. The four choices are independent: we multiply the probabilities along the path. For left, right, left, right:

      $$\begin{align*} 0.4\times0.6\times0.4\times0.6 &= 0.24\times0.24 \\ &= 0.0576 \end{align*}$$

      For right, left, right, left, we multiply the same numbers in another order: we also get ~0.0576~. We add: ~0.0576+0.0576=0.1152~.

      **The four shots alternate with probability ~0.1152~, that is about ~12~ % of the time.** So true randomness often gives two shots in a row to the same side.

   b. The goalkeeper knows the previous shot: so she knows where the next one will go and dives to the correct side. **The probability of a goal is ~0.6~ for a shot to the left and ~0.7~ for a shot to the right.** Both are smaller than ~0.78~. Yet the shooter who alternates shoots left half of the time, as with a coin. What is missing is independence: each shot gives away the next one.
   c. She must shoot left with probability ~0.4~. We need ~4~ digits out of ~10~, because $\dfrac{4}{10}=0.4$. **For example, she shoots left if the digit is ~0~, ~1~, ~2~ or ~3~, and right otherwise.** She does this again before each penalty. As she decides nothing herself, her shots follow no habit that the goalkeeper could guess.
