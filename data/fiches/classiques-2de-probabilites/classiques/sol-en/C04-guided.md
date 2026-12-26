The idea is that the host does not choose his door at random: he avoids the car. So the door he leaves closed tells us more than ours does.

1.
   a. The car is placed at random: we assume that the three doors are equally likely. It is behind door 1 with probability $\dfrac{1}{3}$. By keeping, we win in exactly this case: **the probability of winning by keeping is $\dfrac{1}{3}$**.
   b. If the car is not behind door 1, it is behind door 2 or door 3. The host opens the one that hides a goat. So the other closed door hides the car, and we are certain to win by switching.

      This happens with probability $1-\dfrac{1}{3}=\dfrac{2}{3}$. If the car is behind door 1, we lose by switching. **The probability of winning by switching is $\dfrac{2}{3}$.**

2.
   a. If the car is behind door 1, the host has a choice. Otherwise, he has to open the other door with a goat.

      ```probtree
      V_1:1/3
        O_2:1/2
        O_3:1/2
      V_2:1/3
        O_3:1
      V_3:1/3
        O_2:1
      ```

   b. We multiply the probabilities along the paths:

      $$P(V_1\cap O_3)=\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$$

      $$P(V_2\cap O_3)=\dfrac{1}{3}\times1=\dfrac{1}{3}$$

      These two paths are the only ones for which $O_3$ occurs: **$P(O_3)=\dfrac{1}{6}+\dfrac{1}{3}=\dfrac{1}{2}$**.

   c. We use the definition of a conditional probability:

      $$P_{O_3}(V_1)=\dfrac{1}{6}\div\dfrac{1}{2}=\dfrac{1}{3}$$

      $$P_{O_3}(V_2)=\dfrac{1}{3}\div\dfrac{1}{2}=\dfrac{2}{3}$$

      The car is twice as likely to be behind door 2. **We should switch.**

3.
   a. If the car is behind door 2, the host opens door 3, and vice versa. If we switch, we take whichever of doors 2 and 3 is still closed: its number is ~5~ minus the number of the open door.

      ```python
      from random import randint

      def game(switch):
          car = randint(1, 3)
          choice = 1
          if car == 1:
              opened = randint(2, 3)
          if car == 2:
              opened = 3
          if car == 3:
              opened = 2
          if switch:
              choice = 5 - opened
          if choice == car:
              return 1
          return 0
      ```

   b. When the number of games is large, the relative frequency is usually close to the probability. Here, ~0.3329~ is close to $\dfrac{1}{3}$ and ~0.669~ is close to $\dfrac{2}{3}$. **This is consistent.** It is not a proof, but it allows us to rule out the idea that the two strategies are equally good.

4.
   a. If the car is behind door 1, he always shows a goat. Otherwise, he has one chance in two of opening the door with the car.

      ```probtree
      V_1:1/3
        C:1
      V_2:1/3
        C:1/2
        \overline{C}:1/2
      V_3:1/3
        C:1/2
        \overline{C}:1/2
      ```

   b. Following the first path, **$P(V_1\cap C)=\dfrac{1}{3}\times1=\dfrac{1}{3}$**. $C$ occurs for three paths. The other two each have probability $\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$:

      $$P(C)=\dfrac{1}{3}+\dfrac{1}{6}+\dfrac{1}{6}=\dfrac{2}{3}$$

   c. We work out:

      $$P_C(V_1)=\dfrac{P(V_1\cap C)}{P(C)}=\dfrac{1}{3}\div\dfrac{2}{3}=\dfrac{1}{2}$$

      The car is behind one of the two closed doors: the other door also hides it with probability $\dfrac{1}{2}$. **Keeping or switching makes no difference.**

   d. The host who knows always shows a goat: this tells us nothing about door 1, which keeps its probability $\dfrac{1}{3}$. The absent-minded host sometimes shows the car. If he shows a goat, this is more likely when the car is behind door 1. **What matters is not only what we see, but how the information was obtained.**

5.
   a. By keeping, we win if the first choice is right: **the probability is $\dfrac{1}{100}$**. If the first choice is wrong, the host leaves the door with the car closed, and we win by switching: **the probability is $1-\dfrac{1}{100}=\dfrac{99}{100}$**.
   b. The same reasoning gives **$\dfrac{1}{n}$ by keeping** and, by switching:

      $$1-\dfrac{1}{n}=\dfrac{n-1}{n}$$

      For ~n=3~, we find $\dfrac{1}{3}$ and $\dfrac{2}{3}$ again. **The more doors there are, the more it is in our interest to switch.**
