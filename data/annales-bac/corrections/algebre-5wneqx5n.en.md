1. Between ~0~ and ~1~, the unit is divided into three equal parts: one division represents $\dfrac{1}{3}$. Count the divisions from ~0~:

   | Point | Coordinate |
   |:---:|:---:|
   | $K$ | $-1$ |
   | $L$ | $-\dfrac{2}{3}$ |
   | $M$ | $\dfrac{1}{3}$ |
   | $N$ | $\dfrac{3}{2}$ |
   | $O$ | $\dfrac{7}{3}$ |
   | $P$ | $3$ |

   The point $N$ is not on a division mark: it is halfway between the marks for $\dfrac{4}{3}$ and $\dfrac{5}{3}$, so its coordinate is $\dfrac{1}{2}\left(\dfrac{4}{3}+\dfrac{5}{3}\right)=\dfrac{3}{2}$.
2. Choose a unit that is easy to divide, for example 20 small squares (it must divide into four and into five).

   ```line
   start: -2
   end: 4
   step: 1
   points: A=3, B=-3/2, C=5/4, D=-2/5
   ```

   - $A$: ~3~ is on the mark for ~3~.
   - $B$: ~-1.5~ is halfway between ~-2~ and ~-1~.
   - $C$: $\dfrac{5}{4}=1+\dfrac{1}{4}$, divide the unit between ~1~ and ~2~ into four equal parts and take the first mark after ~1~.
   - $D$: $\dfrac{-2}{5}=-0.4$, divide the unit between ~-1~ and ~0~ into five equal parts and take the second mark to the left of ~0~.
   - $E$: $\sqrt{2}$ is not a rational number, so no division mark gives it: draw a square of side ~1~, one side being the segment from ~0~ to ~1~. By Pythagoras' theorem, its diagonal has length $\sqrt{1^2+1^2}=\sqrt{2}$. Use compasses to mark this length from ~0~, to the right.

     ```line
     start: 0
     end: 2
     step: 1
     points: E=sqrt(2)
     ```
