This problem, inspired by an American television show, was posed in 1975 by the statistician Steve Selvin. It has been famous since 1990.

There are three doors. A car is placed at random behind one of them, and a goat behind each of the other two. We choose door 1. The host knows where the car is. He opens another door and shows a goat; if he has a choice between two doors, he picks one at random. He then offers us the choice between keeping door 1 and switching to the other closed door. We win if the car is behind the door we finally choose.

To read a probability on a tree diagram, remember that each path is an outcome: the probability of an event is the sum of the probabilities of the paths for which it occurs.

1. Is it in our interest to switch? Answer by reasoning before a door is opened. Then suppose that the host has opened door 3, and check with a probability tree diagram and conditional probabilities.
2. Write a Python function `game(switch)` which simulates one game and returns ~1~ if we win, ~0~ otherwise. We switch doors if `switch` is `True`. How can it be used to compare the two strategies?
3. The absent-minded host no longer knows where the car is. He opens one of doors 2 and 3 at random and, by luck, shows a goat. Is it still in our interest to switch? Explain the difference with question 1).
4. Once again, the host knows where the car is, but there are ~100~ doors. We choose one, and he opens ~98~ others, all with a goat. Work out the probability of winning by keeping, then by switching. Generalise to ~n~ doors, where ~n>=3~.
