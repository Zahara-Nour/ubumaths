The idea: with each generation, the number of ancestors doubles. If we go back far enough, we find more ancestors than people on Earth. So the same person must be counted several times.

1.
   a. Each ancestor has ~2~ parents: from one generation to the one before, the number of ancestors doubles. **We find ~u(2)=4~, ~u(3)=8~ and ~u(4)=16~.**
   b. We go from one term to the next by always multiplying by ~2~. **The sequence ~u~ is geometric, with common ratio ~2~.** Its first term is ~u(1)=2~. To go from term ~1~ to term ~n~, we multiply by ~2~ a total of ~n-1~ times:

      $$\begin{align*} u(n) &= 2\times2^{n-1} \\ &= 2^n \end{align*}$$

   c. $u(10)=2^{10}=1\,024$, and $10\times25=250$. **About ~250~ years ago, this gives $1\,024$ ancestors.**

2.
   a. $1\,000\div25=40$. **There are ~40~ generations in $1\,000$ years.**
   b. We want $u(40)=2^{40}$. We group the factors in tens:

      $$\begin{align*} 2^{40} &= (2^{10})^4 \\ &\approx (10^3)^4 \\ &\approx 10^{12} \end{align*}$$

      **The formula gives about $10^{12}$ ancestors, that is a thousand billion.** The calculator shows $2^{40}\approx1.1\times10^{12}$.

   c. ~300~ million is $3\times10^8$. We divide:

      $$\dfrac{1.1\times10^{12}}{3\times10^8}\approx3\,700$$

      **We find more than $3\,000$ times as many ancestors as people on Earth. This is impossible!**

3.
   a. The sequence ~u~ is increasing, because its terms are strictly positive and its common ratio ~2~ is greater than ~1~. With a calculator, $u(28)=268\,435\,456$ and $u(29)=536\,870\,912$. So $u(28)<300\,000\,000$ and $u(29)>300\,000\,000$. **The first generation to exceed ~300~ million is generation ~29~.**
   b. $29\times25=725$. **This is ~725~ years before us.**
   c. $1\,000\div30\approx33.3$: there are ~33~ complete generations. With a calculator, $2^{33}\approx8.6\times10^9$, or more than ~8~ billion ancestors. This is still nearly ~30~ times the population of the Earth at that time. **The problem does not disappear: changing the length of a generation does not solve anything.**

4.
   a. **We count ~2~ parents, ~4~ grandparents, but only ~6~ great-grandparents.** The first two numbers are indeed ~u(1)~ and ~u(2)~. But ~u(3)=8~: there are ~2~ people missing.

      The tree does have ~8~ places for great-grandparents. But the two people in orange each fill ~2~ places, one on each parent's side.

   b. Each of these ~6~ people has ~2~ parents, and $6\times2=12$. **In generation ~4~, there are ~12~ different ancestors, instead of ~u(4)=16~.**
   c. **The formula counts the places in the tree, not the people.** It assumes that all the ancestors are different.

      A thousand years ago, the tree has about a thousand billion places, for a few hundred million people. So the same person fills a very large number of places. And if we take two people at random, they have common ancestors: we are all distant cousins.
