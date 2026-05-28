# FLAG COMMAND

Going to the provided IP, we see that this is a multiple-choice game

![](./images/1-first.png)

Let's take a look at the code right away. There are 3 js files: commands.js exports some variables, static strings or arrays of strings with messages to show on screen, nothing interesting

![](./images/2-commands.png)

The second one, game.js, exports two functions that show a message in the terminal with some options such as CSS or sound effects; again, nothing interesting

![](./images/3-games.png)

The most interesting one is the third file, main.js, which seems to contain the first 3 correct answers. Let's try them

![](./images/4-main-resp.png)

These 3 are correct and lead to the fourth question, but trying each of the 4 answers always sends us back to the start, so this is a dead end

![](./images/5-last-ans.png)

Let's take another look at main.js. We notice that the answers we can give aren't only those 4, which are in availableOptions[currentStep], but can also be the ones in availableOptions['secret']

![](./images/6-secret.png)

I couldn't find these secrets anywhere in the code, so let's set a breakpoint in the js, then in the terminal type an answer we know is valid to any question and press enter. Now we can see that it is an array with a single string

![](./images/7-find-secret.png)

We copy that string and send it as the answer to any question to get the flag in response

![](./images/8-flag.png)
