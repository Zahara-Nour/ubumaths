1. The longest side is ~5~. We have $3^2+4^2=9+16=25$ and $5^2=25$, so $3^2+4^2=5^2$: by the converse of Pythagoras' theorem, the triangle is right-angled and its hypotenuse is ~5~, a whole number. The sides about the right angle, ~3~ and ~4~, are consecutive whole numbers. **So this triangle is an almost isosceles right-angled triangle.**
2. Let ~n~ and ~n+1~ be the sides about the right angle, where ~n~ is a whole number greater than or equal to ~1~. By Pythagoras' theorem, the hypotenuse ~c~ satisfies $c^2=n^2+(n+1)^2$. The triangle is suitable if this number is the square of a whole number.

   The algorithm tries every value of ~n~ from ~1~ to ~1000~. For each one, it increases ~c~ by ~1~ as long as ~c^2~ is too small, then checks whether ~c^2~ is equal to the required number.

   ```python
   c = 1
   for n in range(1, 1001):
       s = n**2 + (n + 1)**2
       while c**2 < s:
           c = c + 1
       if c**2 == s:
           print(n, n + 1, c)
   ```

   There is no need to reset ~c~ to ~1~ for each ~n~: when ~n~ increases, so does the hypotenuse.

   The program prints four triangles:

   | Sides about the right angle | Hypotenuse |
   |:---:|:---:|
   | ~3~ and ~4~ | ~5~ |
   | ~20~ and ~21~ | ~29~ |
   | ~119~ and ~120~ | ~169~ |
   | ~696~ and ~697~ | ~985~ |

   Check the second one: $20^2+21^2=400+441=841=29^2$.
