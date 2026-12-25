For every integer ~n>=1~, let $P(n)$ be the statement: “in any group of ~n~ pencils, all the pencils are the same colour”. Here is a “proof” by induction.

- **Base case.** In a group of just one pencil, all the pencils are the same colour: $P(1)$ is true.
- **Inductive step.** Let ~n>=1~ be an integer such that $P(n)$ is true. Take ~n+1~ pencils, numbered $c_1$, $c_2$, …, $c_{n+1}$. Without the last one, ~n~ pencils are left: by $P(n)$, they are all the same colour. Without the first one, ~n~ pencils are left too: they are all the same colour. So the ~n+1~ pencils are all the same colour, and $P(n+1)$ is true.
- **Conclusion.** For every integer ~n>=1~, $P(n)$ is true: all the pencils in the world are the same colour.

The result is obviously false. We want to find where the mistake is hidden.

1. The first ranks.
   a. Is the base case correct?
   b. Show with an example that $P(2)$ is false.
2. From ~3~ to ~4~ pencils. Suppose for a moment that $P(3)$ is true, and take four pencils $c_1$, $c_2$, $c_3$, $c_4$.
   a. Write down the two groups of three pencils used in the “proof”. Which pencils do they have in common?
   b. What are these common pencils used for? Is the implication “if $P(3)$ is true, then $P(4)$ is true” properly proved?
3. The general case. Go back to the ~n+1~ pencils of the “proof”.
   a. How many pencils do the two groups have in common?
   b. For which values of ~n~ is the argument correct?
4. Where exactly is the “proof” wrong? Why is this single mistake enough to bring everything down?
5. Another statement. For every natural number ~n~, let $Q(n)$ be the statement: “~2^n>=n^2~”.
   a. Are the statements $Q(0)$, $Q(1)$, $Q(2)$, $Q(3)$ and $Q(4)$ true?
   b. Show that, for every natural number ~n~, ~2n^2-(n+1)^2=(n-1)^2-2~. Deduce that, if ~n>=3~, then ~2n^2>=(n+1)^2~.
   c. Let ~n>=3~ be an integer such that $Q(n)$ is true. Prove that $Q(n+1)$ is true.
   d. At which rank can the induction start? Conclude, then give all the natural numbers ~n~ such that ~2^n>=n^2~.
