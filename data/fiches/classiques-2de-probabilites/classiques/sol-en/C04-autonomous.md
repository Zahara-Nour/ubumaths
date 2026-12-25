The idea is that the host does not choose his door at random: he avoids the car. So the door he leaves closed tells us more than ours does.

1. **Before a door is opened.** The car is placed at random: we assume that the three doors are equally likely. By keeping, we win if it is behind door 1: the probability is $\dfrac{1}{3}$. Otherwise, the host opens the other door with a goat, and the door left closed hides the car: we win by switching. The probability is $1-\dfrac{1}{3}=\dfrac{2}{3}$. **It is in our interest to switch.**

   **After door 3 is opened.** Let $V_1$, $V_2$ and $V_3$ be the events "the car is behind door 1 (2, 3)", and $O_2$ and $O_3$ the events "the host opens door 2 (3)".

   ```probtree
   V_1:1/3
     O_2:1/2
     O_3:1/2
   V_2:1/3
     O_3:1
   V_3:1/3
     O_2:1
   ```

   $O_3$ occurs for two paths:

   $$P(V_1\cap O_3)=\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$$

   $$P(V_2\cap O_3)=\dfrac{1}{3}\times1=\dfrac{1}{3}$$

   So $P(O_3)=\dfrac{1}{6}+\dfrac{1}{3}=\dfrac{1}{2}$, and:

   $$P_{O_3}(V_1)=\dfrac{1}{6}\div\dfrac{1}{2}=\dfrac{1}{3}$$

   $$P_{O_3}(V_2)=\dfrac{1}{3}\div\dfrac{1}{2}=\dfrac{2}{3}$$

   **We find $\dfrac{1}{3}$ by keeping and $\dfrac{2}{3}$ by switching again.**

2. If the car is not behind door 1, the host has no choice. If we switch, we take whichever of doors 2 and 3 is still closed. Their numbers add up to ~5~, so its number is ~5~ minus the number of the open door.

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

   We simulate a large number of games with each strategy, and compare the relative frequencies of games won. For example, with ~10000~ games, we got ~0.3329~ by keeping and ~0.669~ by switching. **This is consistent with $\dfrac{1}{3}$ and $\dfrac{2}{3}$.**

3. Let $C$ be the event "he shows a goat". If the car is behind door 2 or door 3, he has one chance in two of avoiding it.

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

   $C$ occurs for three paths:

   $$P(C)=\dfrac{1}{3}+\dfrac{1}{6}+\dfrac{1}{6}=\dfrac{2}{3}$$

   $$P_C(V_1)=\dfrac{P(V_1\cap C)}{P(C)}=\dfrac{1}{3}\div\dfrac{2}{3}=\dfrac{1}{2}$$

   The other closed door also hides the car with probability $\dfrac{1}{2}$. **Keeping or switching makes no difference.**

   The host who knows always shows a goat: this tells us nothing about door 1. The absent-minded host sometimes shows the car. If he shows a goat, this is more likely when the car is behind door 1. **How the information was obtained matters as much as the information itself.**

4. By keeping, we win if the first choice is right: **the probability is $\dfrac{1}{100}$**. Otherwise, the host leaves the door with the car closed, and we win by switching: **the probability is $1-\dfrac{1}{100}=\dfrac{99}{100}$**.

   With ~n~ doors, the same reasoning gives **$\dfrac{1}{n}$ by keeping** and, by switching:

   $$1-\dfrac{1}{n}=\dfrac{n-1}{n}$$

   **The more doors there are, the more it is in our interest to switch.**
