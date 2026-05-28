# Computational Recruiting

Let's connect to the provided IP and port. We are asked to download the attached file, calculate the skills of 200 candidates and answer with the first name, last name and score of the top 14. We are also given the formula to use

![](./images/1-connect.png)

Let's download the file: it is a well-formatted txt, so we can calculate the scores of all the candidates with a script

![](./images/2-file.png)

Since the challenge says that the round() function is Python 3's, we write a Python script that reads the lines of the file with the names and scores, calculates the score for each skill and then the total score, and puts them all in a list. Then we sort them in descending order and print only the top 14

![](./images/3-script.png)

We run the script and it prints the string with the 14 best candidates

![](./images/4-result.png)

We copy the string above and send it to the challenge to get the flag in response

![](./images/5-flag.png)
