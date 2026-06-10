# Dynamic Paths

Let's connect to the provided IP, where the challenge is explained. We are given a grid of numbers, with the number of rows and columns and the list of numbers. We start from the top-left number and must reach the bottom-right number, adding up all the numbers we pass through. The right path is the one that gives the lowest sum. There will be 100 grids, so we will have to write a script to solve them all, also because there is a time limit to answer

![](./images/1-descr-progr.png)

In this script we start from the main function: we connect to the service, read its output with recv_until_prompt() and create a loop that runs 100 times. At each iteration we pass the program's output to parse_and_solve(), take its return value and send it to the challenge, until we get the flag. This function reads the rows and columns and builds the grid, which it passes to min_path_sum(). This last function takes the grid and rebuilds it with the same number of rows and columns but, instead of the given numbers, it stores the minimum sums needed to get to each cell, and finally returns the last number of the last row, which is our goal

![](./images/2-program.png)

Let's run the script to get the flag at the end of the 100 rounds

![](./images/3_1-run-script.png)\
![](./images/3_2-flag.png)
