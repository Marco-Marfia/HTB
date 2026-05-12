# Hydroadmin

We land on a page with 2 buttons. The first one, 'system diagnostic', runs an internal check and shows the result in the terminal, nothing interesting

![](./images/1-first-btn.png)

The second one, 'access control room', leads to a page asking for a 4-character PIN; we can also see which URL the request is sent to

![](./images/2-url-pin.png)

Let's try to understand where and how the PIN is created. When the pin-access.html page loads, pin-access.js is called

![](./images/3-pista-html.png)

In the public/js/pin-access.js file, on load, generatePinOnLoad() is called, which does a fetch to /challenge/graphql with generatePin in the body

![](./images/4-pista-autoload.png)

In index.js we see that Apollo Server is used, a library that handles HTTP calls by specifying a server, in this case /schema/resolvers.js

![](./images/5-pista-apollo.png)

Inside schema/resolvers.js, generateNewPin() is called because it receives the generatePin request from the fetch in public/js/pin-access.js

![](./images/6-pista-resolver.png)

In models/controllpin.js we find the generateNewPin() function, which creates a number between 1000 and 9999 that expires after 3 minutes

![](./images/7-pista-generate-pin.png)

Inside index.js some limits are set, defined in utils/middleware.js, which limit requests to 10 per minute, so we can't brute force the PIN

![](./images/8-limiter.png)

Still in index.js, we see that the server accepts batched requests, which means it accepts an array of operations in a single call

![](./images/9-batch.png)

Let's write a Python exploit that makes the application generate a new PIN, sends requests with 1000 PINs each and, once the right one is found, prints the cookie it used in the terminal

![](./images/10-exploit.png)

We paste the cookie into the browser's cookies and we can see the control-room page

![](./images/11-flag-browser.png)

To prevent this kind of attack we already have the limit of 10 requests per minute, but we also need to disable allowBatchedHttpRequests in index.js, so that only one operation is accepted per request

![](./images/12-patch.png)
