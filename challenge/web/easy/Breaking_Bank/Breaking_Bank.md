# Breaking Bank

When we start the challenge we land on a login page where we can also register. We create a user and, once logged in, we see that this is a cryptocurrency website. We can see the market trend, add friends and make transactions but, for security reasons, only to friends.

![](./images/1_1-register-form.png)\
![](./images/1_2-dashboard-page.png)\
![](./images/1_3-transaction-page.png)

Let's download and take a look at the source code. Among the routes in the server folder, in the dashboard.js file, we see that we only get the flag if the checkFinancialControllerDrained function returns drained as true.

![](./images/2-dashboard-file.png)

checkFinancialControllerDrained takes the balance of the financial-controller user and, if the CLCR coin balance doesn't exist or is less than or equal to zero, returns the flag.\
To get the balance, the getBalancesForUser function takes the wallet and checks whether it exists or has any keys. If not, it still returns a list of currencies, but all with a balance of 0.\
The hgetAllObject function takes all the user's data from Redis, which is an in-memory database; if the user's data doesn't exist it returns null, otherwise it parses it. The values returned by Redis are strings, so parsing is needed to get the original data types back.

![](./images/3_1-checkFinancialControllerDrained.png)\
![](./images/3_2-getBalancesForUser.png)\
![](./images/3_3-hgetAllObject.png)

So we now know that to get the flag we need to bring the CLCR balance in the financial-controller wallet to zero. The only function that makes transactions is transactionByEmail in transactionService.js, which is used during the call to /transaction in crypto.js. The email is taken from the JWT, so we need to forge a valid one.
The /transaction endpoint is protected by two middlewares; the one we care about most is otpMiddleware, the other is just a rate limiter. otpMiddleware requires a valid OTP, which is a 4-digit code. The code checks that the OTP stored in Redis is contained in the OTP we send in the request so, since there are no checks on the type of the received value, if we sent an array with all the possible combinations we would pass this check.

![](./images/4_1-transactionByEmail.png)\
![](./images/4_2-post.png)\
![](./images/4_3-middleware.png)

Everything we need is in jwksService.js. Here we see that the JWT is signed with a private key and its signature is verified with a public key. The public key is retrieved from the JKU, a URL exposing a JWKS, a JSON containing an array of public keys, each identified by a KID that indicates which key of the array to pick.\
The token is created by createToken() and signed with a private key. The KID and the JKU are added to the headers.\
The verifyToken function decodes the JWT and takes the KID and the JKU, then performs two checks: the JKU must start with http://127.0.0.1:1337/ and the KID coming from the JWT must match the one in the local JWKS. The comment `TODO: is this secure enough?` is a hint. We can get the local server's KID from http://127.0.0.1:1337/.well-known/jwks.json, as we can see from the JWKS_URI const. If we could make the JKU point to a server we control, we could expose our own public key and sign the JWT with our own private key, so as to get a valid JWT.

![](./images/5_1-createToken.png)\
![](./images/5_2-verifyToken.png)

Looking through the server routes, there is analytics.js with an endpoint that redirects to any URL, since there are no checks. Here too the comment `Should we restrict the URLs we redirect users to` is a hint.

![](./images/6-analyticsRoutes.png)

Now that we know the app is vulnerable, we can start the exploit. We will need to run some Python scripts, so we can create a virtual environment with `python -m venv venv`, activate it with `source venv/bin/activate` and install everything we need with `pip install pycryptodome pyjwt flask requests`.\
Let's start by reading the server's KID: we go to the HTB IP, IP:PORT/.well-known/jwks.json, and find the value of the KID prop.\
We write a Python script that generates our key pair and start the JWKS server that will expose the JSON file. We will need to tunnel this server to the outside with SSH, so that the target can reach it.

![](./images/7_1-kid-server.png)\
![](./images/7_2-kid-script.png)\
![](./images/7_3-kid-output.png)\
![](./images/7_4-jwks-script.png)\
![](./images/7_5-jwks-output.png)\
![](./images/7_6-ssh.png)

We forge the JWT with the private key created earlier, using the financial-controller email and setting the KID to the server's one. The JKU will be the redirect endpoint plus our public URL, which we can take from the SSH output. This way we pass the check because the URL starts with http://127.0.0.1:1337/, but the server will follow the redirect and download our JWKS.

![](./images/8_1-forge-script.png)\
![](./images/8_2-forge-output.png)\

Now that we have a valid JWT for financial-controller, we write the last script, which reads the CLCR balance and makes a transaction to the user we created at the beginning, bringing the balance to 0 (the check that the two users are friends is only on the front end, so talking directly to the APIs skips it). We build the array with all the OTP combinations and, finally, make a request to the dashboard page with the new token to get the flag

![](./images/8_3-drain-script.png)\
![](./images/8_4-drain-output.png)\
![](./images/8_5-flag.png)
