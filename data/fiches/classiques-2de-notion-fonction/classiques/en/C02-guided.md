Car park A displays these charges: "€~3~ on entry, then €~2~ more each time a new hour begins." At exactly ~1~ h, the second hour begins. Let ~P(t)~ be the price to pay, in euros, for ~t~ hours of parking, with ~t>=0~.

1. The graph of the charges.
   a. Give the price to pay for ~40~ min, ~1~ h, ~2~ h ~30~ min and ~3~ h ~59~ min.
   b. Why is ~P~ really a function? Draw its graph on $[0\,;5[$. At the ends of each piece, draw a filled circle if the point belongs to the graph, and an open circle if it does not.
   c. Find all the values whose image under ~P~ is ~7~, then those whose image is ~6~.
   d. We have €~10~ in our pocket. How long can we park for?
2. The floor function. For any real number ~x~, let ~E(x)~ be the greatest integer less than or equal to ~x~. So it is the integer ~n~ such that ~n<=x<n+1~. For example, ~E(2.6)=2~ because ~2<=2.6<3~.
   a. Find ~E(3.7)~, ~E(5)~, ~E(-1.2)~, $E(\pi)$ and $E(\sqrt{50})$.
   b. Let ~n~ be a natural number and ~t~ a number in the interval $[n\,;n+1[$. How many times has €~2~ been added to the entry price? Deduce that ~P(t)=3+2E(t)~.
   c. Work out ~E(x+0.5)~ for ~x=3.2~, ~x=3.7~ and ~x=3.5~. What is this calculation used for?
3. True or false? Justify with a proof or with a counterexample.
   a. For any real number ~x~, ~E(x+1)=E(x)+1~.
   b. For any real number ~x~, ~E(2x)=2E(x)~.
4. Car park B displays: "€~1.50~ on entry, then €~1.50~ more each time a new half-hour begins." Let ~Q(t)~ be the price to pay, in euros, for ~t~ hours.
   a. Explain why ~Q(t)=1.5+1.5E(2t)~.
   b. Copy and complete the two tables.

      | $t$ | $[0\,;0.5[$ | $[0.5\,;1[$ | $[1\,;1.5[$ | $[1.5\,;2[$ |
      | --- | --- | --- | --- | --- |
      | $P(t)$ | | | | |
      | $Q(t)$ | | | | |

      | $t$ | $[2\,;2.5[$ | $[2.5\,;3[$ | $[3\,;3.5[$ | $[3.5\,;4[$ |
      | --- | --- | --- | --- | --- |
      | $P(t)$ | | | | |
      | $Q(t)$ | | | | |

   c. Solve the inequality ~Q(t)<P(t)~ on $[0\,;4[$. For which durations in this interval is car park A the cheaper one?
   d. Suppose that ~t>=2~ and let ~n=E(t)~. Show that ~E(2t)>=2n~. Deduce that car park A is always cheaper than car park B from ~2~ h onwards.
5. Car park C displays: "€~2~ per hour. Any hour started must be paid for in full." Here, exactly ~1~ h costs €~2~ and ~1~ h ~01~ min costs €~4~. Let ~R(t)~ be the price to pay, in euros, for ~t~ hours, with ~t>0~.
   a. Give ~R(0.5)~, ~R(1)~, ~R(1.5)~ and ~R(2)~. Show that the formula ~2+2E(t)~ is not suitable.
   b. Check that ~R(t)=-2E(-t)~ for these four values of ~t~.
   c. Let ~n~ be a strictly positive integer and ~t~ a number in the interval $]n-1\,;n]$. Between which two integers does ~-t~ lie? Deduce ~E(-t)~. Prove that ~R(t)=-2E(-t)~.
6. In Python. The function `E(x)` must return the floor of `x`, for a positive number `x`.

   ```python
   def E(x):
       n = 0
       while ......:
           n = ......
       return n
   ```

   a. Fill in the dots.
   b. Write a function `prix(t)` that returns the price to pay in car park A for `t` hours.
   c. Python has a function called `int`: `int(3.7)` returns `3`, but `int(-1.2)` returns `-1`. Is it the floor function?
