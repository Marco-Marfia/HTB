# Reversal

In this challenge we are given a string and we need to write it backwards

![](./images/1-description.png)

Let's write a script that uses slice syntax to reverse the string. It works like this:\
`n[x:y:z]`, where `x` is where to start, `y` is where to stop and `z` is how many characters to step forward. Leaving out `x` and `y` means using the whole length of the string, and putting a negative number in place of `z` means starting from the end and going backwards, in this case one character at a time. Let's click 'Run' to get the flag

![](./images/2-solution.png)
