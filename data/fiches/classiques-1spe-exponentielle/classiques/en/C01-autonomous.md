A living organism constantly renews its carbon-14. When it dies, this supply stops and the carbon-14 gradually disappears. The proportion of carbon-14 left ~t~ years after death is modelled by $p(t)=e^{-\lambda t}$, where $\lambda$ is a strictly positive real number. The **half-life** of carbon-14 is ~5730~ years: after this time, half of it is left.

Source: H. Godwin, "Half-life of Radiocarbon", Nature, 1962.

1. Which equation does $\lambda$ satisfy? Deduce, without any approximate value, the proportion left after ~n~ half-lives, where ~n~ is a natural number. Finally, check that $\lambda=1.21\times10^{-4}$ works, to within ~0.001~; this value is used from now on.
2. Study whether ~p~ is increasing or decreasing. Show that the loss of carbon-14 per year is proportional to what is left, then work out the percentage lost in one century.
3. A mummy was found in the Alps in 1991. We suppose that $53\%$ of its carbon-14 is left. Write a Python function `age(r)` that returns the smallest integer ~t~ such that $e^{-\lambda t}$ is less than or equal to ~r~. Date the mummy, then find a lower and an upper bound for its age if we only know that the proportion is between $52\%$ and $54\%$.
4. Can this method date a bone that is ~50000~ years old? A dinosaur fossil that is ~66~ million years old?
