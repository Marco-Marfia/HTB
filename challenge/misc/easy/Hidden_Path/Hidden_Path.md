# Hidden Path

Let's start the challenge and go to the page. This is a web app to check the status of the NSA servers; trying some of the options we get a response, but there is nothing interesting.

![](./images/1-web.page.png)

Let's take a look at the source code. This is a Node app with two endpoints: one returns the HTML page we saw before, and the other sends the array index of the chosen command, which must be a number and is used to take the command from the commands array. So this number can't be greater than the length of the commands array.

![](./images/2-code.png)

The only odd thing is the space after "choice," and "'ps aux',": Visual Studio Code tells me it is the U+3164 character. Searching online, this character is called Hangul Filler and it is simply a blank space. This means we can pass it as a parameter and, by setting a command as its value, it will become the element of the array with index 6.

![](./images/3-vuln.png)

Let's intercept the request with Burp Suite, copy the Hangul Filler character from the source code and add it after choice. Trying the ls command, we immediately see the flag file. Now we replace 'ls' with 'cat flag.txt' to get the flag.

![](./images/4_1-burp.png)\
![](./images/4_2-flag-file.png)
