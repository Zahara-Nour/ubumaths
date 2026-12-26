In each question, the whole art lies in choosing the drawers well: there must be fewer of them than objects.

1. **The principle.** Suppose that each drawer contains at most ~1~ object. Then the ~n~ drawers contain at most ~n~ objects in total. But we put away more than ~n~ of them: this is a contradiction. **So at least one drawer contains at least ~2~ objects.**

   **Handshakes.** Let ~p~ be the number of people, with $p\geqslant2$. Each of them has shaken hands with ~0~ to ~p-1~ other people: this makes ~p~ possible values, as many as there are people. But the values ~0~ and ~p-1~ cannot appear together: a person who has shaken hands with all the others has shaken hands with the one who supposedly shook none, which is a contradiction.

   The objects are the ~p~ people, the drawers are the numbers of hands shaken, and at most ~p-1~ drawers are used. **So at least two people have shaken the same number of hands.**

2.
   a. We divide an integer by ~2~ as long as it is even. It gets smaller each time, so we end up with an odd number ~m~: the integer can be written $2^a\times m$. For an integer between ~1~ and ~100~, ~m~ is one of the ~50~ odd numbers from ~1~ to ~99~.

      The objects are the ~51~ numbers chosen, the drawers are the ~50~ values of ~m~. So at least two numbers have the same value of ~m~. We write them $2^a\times m$ and $2^c\times m$, with ~a<c~, because they are different. Then:

      $$2^c\times m=2^{c-a}\times\left(2^a\times m\right)$$

      The number $2^{c-a}$ is an integer. **So the smaller of the two numbers divides the other.**
   b. **No.** Let us choose the ~50~ integers from ~51~ to ~100~. A multiple of one of them, other than itself, is at least its double, so at least ~102~: it is not in the list. None of these numbers divides another.

3. The objects are the non-empty groups, that is, the non-empty subsets of the set of the ~10~ numbers: there are $2^{10}-1=1\,023$ of them.

   The drawers are the possible sums. A sum is at least ~1~, and at most the sum of the ~10~ greatest integers:

   $$91+92+\ldots+100=10\times\dfrac{91+100}{2}=955$$

   There are at most ~955~ sums for $1\,023$ groups. By the pigeonhole principle, two different groups ~A~ and ~B~ have the same sum.

   We remove from ~A~ and ~B~ their common elements. We remove the same amount from both sums: they remain equal. The two groups obtained no longer have any element in common. If one were empty, its sum would be zero, so the other would also have a sum of zero, and would be empty. We would then have ~A=B~, which is false.

   **So we have found two non-empty groups, with no element in common, with the same sum.** The principle says that these groups exist, but not how to find them.
