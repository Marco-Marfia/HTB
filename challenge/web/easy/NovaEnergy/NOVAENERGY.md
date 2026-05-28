# NovaEnergy

This is a file-sharing web app accessible only to the employees of this company

![](./images/1-first.png)

Let's try to register: it forces us to use an email address with the gonuclear.com domain, but it sends an email with a link to activate the user, and without that link we can't log in

![](./images/2-email-registration.png)

There is nothing else on the page. Looking at the js code, we see that api.js contains several endpoints, but they need a token, so we must be authenticated

![](./images/3-api-source.png)

Let's try fuzzing the API URL: we find 2 endpoints, so let's focus on the documentation 

![](./images/4_1-fuzzing.png)\
![](./images/4_2-docs.png)

The /userDetail endpoint doesn't require the token. Trying it with the email we used to register, it tells us that our user isn't verified, but it returns a verification token 

![](./images/5-burp.png)

Now we can make a request to /verify-email, with our email and the token we just got, to activate our user

![](./images/6-verify.png)

Now that our email is verified we can log in and, once inside, download the flag.txt file

![](./images/7-flag.png)
