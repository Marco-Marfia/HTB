# Not Posixtive

Let's download the source code right away: there is only one Python file, server.py

![](./images/1-file.png)

Let's start from the main function. It defines 2 arrays and 2 variables, prints the banner and, depending on the number we type from 1 to 5, calls a specific function that sets one of the 4 variables, except for the fifth option, which calls a function passing it all 4 arguments. If we type anything other than a number from 1 to 5, the program exits with an error, code 1

![](./images/2-main.png)

Let's go in order and look at one function at a time. The first one is check_operands: it takes a string as input and returns an integer. It takes only the first 2 characters of the string and checks that none of them is contained in operands, then it tries to convert the string to an int; if it can't, it returns 0

![](./images/3-check_operands.png)

The check_stricter_values function takes the first 4 characters of a string, checks that it isn't empty and that every character is a letter or a dot; if so it returns the first 4 characters of the string, otherwise an empty string

![](./images/4-check_stricter_values.png)

The check_values function does the same as the previous one, but takes the first 13 characters

![](./images/5-check_values.png)

The last function is check_win, which receives the 4 variables. In two separate ifs, it checks that the first 2 items of the switches and args arrays and the bin variable are set, and that mode is an int. If so, eval() passes these values to the run function, which executes the command bin switch compl on the machine, excluding all Python builtins through the globs object. The execute method takes the first 2 characters, if there are any, and returns them together with the exit code multiplied by mode. Then it enters the last if, which checks that the two numbers are different, both as ints and as strings, that they are of the same type and that they have the same hash, in order to get the flag.

![](./images/6-check-win.png)

The exploit for this challenge lies right in the check_win method, in the last if, because it must receive two integer values that are different from each other but have the same hash, which leads us to a hash collision. This is a CPython quirk: the value -1 is reserved as an error value and is automatically remapped to -2. Let's see the steps to follow:
- In the first method we enter '~0', the bitwise NOT operator (~0 = -(0+1) = -1), which returns -1
- In the second method we enter 'grep', the command (at most 4 characters) that will be executed
- In the third method we enter 'flag.txt,stuvwxyz', the two files grep will search in: the first must exist and the second must not
- In the fourth method we enter 'abcdefgh,abcdefgh', the patterns grep will search for, which must not exist in the file
- When we run the fifth method, execute() will run two commands: 'grep abcdefgh flag.txt' and 'grep abcdefgh stuvwxyz'. The first one returns exit code 1, because the file exists but the pattern doesn't, while the second returns exit code 2, because the file doesn't exist. Multiplying these two values by -1 we get debug[0] = -1 and debug[1] = -2. These are two different ints which, thanks to the hash collision, have the same hash, so we satisfy all the conditions of the last if and get the flag

![](./images/7-flag.png)
