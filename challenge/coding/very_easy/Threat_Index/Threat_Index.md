# Threat Index

Let's start the challenge and open it in the browser. It explains that we need to monitor a data stream coming from suspicious TOR nodes. This stream contains keywords, each with its own weight: the more often a word appears, the more it contributes to the final score. We are given a list of words with their weights, and we need to multiply each weight by the number of occurrences and then add up all the results to get a risk score.

![](./images/1-description.png)

The starting script already contains `n`, which is the data stream, and a print, where we will put the final result.

![](./images/2_1-input.png)

To solve this challenge we create a dictionary with the keywords and their values, initialize the total risk score to 0 and loop over the dictionary, counting all the occurrences of each word. We calculate the risk for each word and add it to the total. At the end we print it. Clicking 'Run Code' gives us the flag.

![](./images/3_1-script.png)\
![](./images/3_2-flag.png)
