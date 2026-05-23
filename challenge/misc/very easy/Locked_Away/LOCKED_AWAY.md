# LOCKED AWAY

Connecting to the provided IP we get a shell we can interact with, but after one test I get kicked out

![](./images/1-first.png)

We can download the source code, where we notice that to print the flag we need to call the open_chest() function, but we can't call it directly because the string 'open' is in the blacklist, as its last word

![](./images/2-source-code.png)

So we need to remove 'open' from the array with the pop() function, which removes the last item, and then call open_chest()

![](./images/3-flag.png)
