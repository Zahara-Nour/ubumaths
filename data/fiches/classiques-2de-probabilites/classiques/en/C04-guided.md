This problem, inspired by an American television show, was posed in 1975 by the statistician Steve Selvin. It has been famous since 1990.

There are three doors. A car is placed at random behind one of them, and a goat behind each of the other two. We choose door 1. The host knows where the car is. He opens another door and shows a goat; if he has a choice between two doors, he picks one at random. He then offers us the choice between keeping door 1 and switching to the other closed door. We win if the car is behind the door we finally choose.

Is it in our interest to switch?

1. Reasoning before a door is opened. We decide in advance always to keep our door, or always to switch.
   a. What is the probability that the car is behind door 1? Deduce the probability of winning by keeping.
   b. Suppose that the car is not behind door 1. Explain why we are certain to win by switching. Deduce the probability of winning by switching.
2. Reasoning after a door is opened. Let $V_1$, $V_2$ and $V_3$ be the events "the car is behind door 1 (2, 3)", and $O_2$ and $O_3$ the events "the host opens door 2 (3)".
   a. Represent the situation with a probability tree diagram.
   b. Work out $P(V_1\cap O_3)$ and $P(V_2\cap O_3)$. Each path of the tree is an outcome: by adding the probabilities of the paths for which $O_3$ occurs, work out $P(O_3)$.
   c. The host opened door 3. Work out $P_{O_3}(V_1)$ and $P_{O_3}(V_2)$. What should we do?
3. A simulation. The function `game(switch)` simulates one game and returns ~1~ if we win, ~0~ otherwise. We switch doors if `switch` is `True`. The instruction `randint(1, 3)` returns a random integer between ~1~ and ~3~.
   a. Fill in the dotted lines. For the last one, notice that the numbers of doors 2 and 3 add up to ~5~.

      ```python
      from random import randint

      def game(switch):
          car = randint(1, 3)
          choice = 1
          if car == 1:
              opened = randint(2, 3)
          if car == 2:
              opened = .........
          if car == 3:
              opened = .........
          if switch:
              choice = .........
          if choice == car:
              return 1
          return 0
      ```

   b. We simulated ~10000~ games while keeping, then ~10000~ games while switching. The relative frequencies of games won are ~0.3329~ and ~0.669~. Is this consistent with the previous questions?
4. The absent-minded host. He no longer knows where the car is. He opens one of doors 2 and 3 at random. Let $C$ be the event "he shows a goat".
   a. Represent this situation with a probability tree diagram, with $V_1$, $V_2$, $V_3$, then $C$ and $\overline{C}$.
   b. Work out $P(V_1\cap C)$ and $P(C)$.
   c. By luck, he shows a goat. Work out $P_C(V_1)$. Is it in our interest to switch?
   d. In both cases, we see an open door and a goat. Why is the probability not the same?
5. More doors. Once again, the host knows where the car is. We choose a door, he opens others, all with a goat, and leaves only one door closed besides ours.
   a. There are ~100~ doors and he opens ~98~ of them. Work out the probability of winning by keeping, then by switching.
   b. Give these two probabilities with ~n~ doors, where ~n>=3~.
