For every integer ~n>=1~, let $P(n)$ be the statement: “in any group of ~n~ pencils, all the pencils are the same colour”. Here is a “proof” by induction.

- **Base case.** In a group of just one pencil, all the pencils are the same colour: $P(1)$ is true.
- **Inductive step.** Let ~n>=1~ be an integer such that $P(n)$ is true. Take ~n+1~ pencils, numbered $c_1$, $c_2$, …, $c_{n+1}$. Without the last one, ~n~ pencils are left: by $P(n)$, they are all the same colour. Without the first one, ~n~ pencils are left too: they are all the same colour. So the ~n+1~ pencils are all the same colour, and $P(n+1)$ is true.
- **Conclusion.** For every integer ~n>=1~, $P(n)$ is true: all the pencils in the world are the same colour.

1. Find the mistake: say which sentence is wrong, and for which values of ~n~ it is wrong.
2. Does the argument given for the inductive step allow us to go from ~3~ to ~4~ pencils? Explain why the “proof” collapses all the same.
3. Find all the natural numbers ~n~ such that ~2^n>=n^2~. Justify by induction, choosing the rank of the base case carefully.
