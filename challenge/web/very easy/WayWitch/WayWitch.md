# Way Witch

On the website we can only submit tickets, nothing more

![web site](./images/1-web-page.png)

In the source code, in the database.js file, a table called tickets is created and the flag is inserted into it

![create database](./images/2-db-flag.png)

The same file also contains a function that gets all the rows of that table

![get tickets](./images/3-get-tickets.png)

That function is called in only one place in the project, during a GET request to the /tickets endpoint. The token is passed to the getUsernameFromToken() function, which returns our username, and to get the flag it must be admin

![http get](./images/4-endpoint.png)

The getUsernameFromToken() function decodes the JWT token and returns the username; the secret key is also written there

![get username](./images/5-get-username.png)

Intercepting the GET /tickets request with Burp Suite and sending it to Repeater, we can see the token payload with the username prop. Let's change it to admin

![change payload](./images/6-jwt.png)

Then, in the JWT Editor tab, we create a symmetric key with the secret found in the code, since the token is encoded and decoded with the same key, and save it. We will need it to sign the new token

![Create key](./images/7-key.png)

Now in Repeater we sign the new token by clicking 'sign' and send the request. This way we get back all the rows of the tickets table, flag included

![](./images/8-flag.png)
