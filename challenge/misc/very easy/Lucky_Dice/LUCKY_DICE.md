# LUCKY DICE

Connecting to the provided IP we see that this is a game: the players roll the dice and the one with the highest score wins (the dice are rolled by the app). Once we have the results we have to say which player got the highest score but, even when answering correctly, the game says we were too slow

![](./images/1-first.png)

We can download the source code, where we see that the logic is in the loop() function. Between 8 and 13 players are created. For each player, some random numbers from 1 to 6 are generated (how many depends on the round), and their sum is saved, which will be used to determine the winner. Then the players are sorted in ascending order and the last one, the one with the highest score, is taken. We have 0.3s to answer, too little time to do it manually

![](./images/2-source-code.png)

We need to write a script that connects to the provided IP and port. We wait for the message asking whether we are ready and answer "1", then we take the lines starting with "Player", add up the numbers on the same line and save the player's number with the sum in scores. When the game asks which player won, we sort them the same way the original script does, take the last one and send it

![](./images/3-solve-py.png)

We install the pwntools module and run the script: after the 100 rounds the app gives us the flag

![](./images/4-flag.png)
