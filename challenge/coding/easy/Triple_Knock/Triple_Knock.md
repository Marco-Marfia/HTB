# Triple Knock

Let's connect to this challenge. We are asked to check some suspicious traffic: it looks like someone is trying to log in as several users on critical infrastructure. We have the logs of these attempts, with the username, the day, the time of the attempt and whether the login succeeded or not. The first line gives us two numbers, the number of lines and the number of users in the log, and we need to show which user(s) failed at least 3 attempts in less than 10 minutes.

![](./images/1-descr.png)

Let's write a script that reads the number of lines and builds a list with all the lines. From this list we keep only the failed attempts and sort them, first by date, then by user and finally by time. We loop over this last list taking 3 consecutive attempts at a time, check that they belong to the same user and that they are less than 10 minutes apart and, if so, add that user to a list. Finally we build a sorted string to print as the result.

![](./images/2-script.png)
