# SpeedNet

This is the web page of an Internet Service Provider, and we are tasked with bug hunting on this app. We are told that there is a mail service at /emails/ for the email test@email.htb

![](./images/1-first.png)

We can register and log in and, once inside, we can update our profile or view some data

![](./images/2-profile.png)

We try several attacks, directory and subdomain enumeration, template injection and SQLi, but they lead nowhere. Looking at the js code, we see that it is minified; it must be written in React, or anyway be an app built with Vite

![](./images/3-nothing.png)

We intercept a request with Burp Suite and see that the backend uses GraphQL. We check whether introspection is enabled, that is, we ask it to list all the available calls with the details of the parameters they accept and what they return. The answer is yes

![](./images/4-introspection.png)

Let's install the InQL extension for Burp Suite, which will help us test these APIs

![](./images/5-InQL.png)

Now we send a GraphQL request to InQL to examine it

![](./images/6-send-InQL.png)

Analyzing it, we get a tree with all the queries, the equivalent of a GET, and mutations, the equivalent of a POST, PUT or DELETE

![](./images/7-tree.png)

One of the queries we can try is userProfile, which takes a user id as input and returns that user's data. We try id 1 and it seems to be an admin

![](./images/8-admin-info.png)

We notice that it has two-factor authentication enabled. Let's enable it on our user too and log in to see what the OTP looks like: it is a 4-digit number

![](./images/9_1-2FA.png)\
![](./images/9_2-OTP.png)


Now we can reset the admin's password: we abuse devForgotPassword with the admin's email to get a token

![](./images/10-get-token.png)

Then we use resetPassword with the token we got and set a password of our choice

![](./images/11-reset.png)

Now we can try to brute force the OTP. From Burp Suite we log in and take the token, put it in the verifyTwoFactor request and send it to Intruder. We select the payload and set it to a 4-digit number starting from 0000 and ending at 9999. We click 'Start attack', but it is too slow and after a certain number of attempts the requests get blocked

![](./images/12_1-login.png)\
![](./images/12_2-intruder.png)

Let's check whether GraphQL supports batching, multiple queries in a single request, and it does: with 2 queries it returns two errors arrays

![](./images/13-batch.png)

We write a Python script that calls the verifyTwoFactor mutation with a number of queries per request, to brute force the correct OTP

![](./images/14-script.png)

Now we go to the browser and try to log in as admin; we intercept the request with Burp Suite and copy the token to put into the Python script

![](./images/15-login-token.png)

We run the script and, after a few tries, we get the admin JWT

![](./images/16-jwt.png)

We go to the browser, put the new token in localStorage and reload the page: we find the flag on the billing page

![](./images/17-flag.png)
