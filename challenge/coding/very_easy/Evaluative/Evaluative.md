# Evaluative

This challenge is about evaluating a polynomial, given 9 coefficients and `x`.\
A polynomial is a sum of terms, where each term is a coefficient multiplied by x raised to its position.\
In the example provided, the polynomial is calculated like this:\
(1 * 5^0) + (-2 * 5^1) + (3 * 5^2) + (-4 * 5^3) + (5 * 5^4) + (-6 * 5^5) + (7 * 5^6) + (-8 * 5^7) + (9 * 5^8) 

![](./images/1-description.png)

In the starting script we can see that `n` contains 10 numbers: the first 9 are the coefficients and the last one is `x`

![](./images/2-start.png)

Let's write a script that stores `x` in an int variable and the coefficients in a list of ints, and initializes the value of the polynomial to 0. We loop over the list of coefficients together with their index and compute each term by multiplying the coefficient by `x` to the power of the index; at each iteration we add this result to `result`

![](./images/3-script.png)

Let's click 'Run' to get the flag

![](./images/4-flag.png)
