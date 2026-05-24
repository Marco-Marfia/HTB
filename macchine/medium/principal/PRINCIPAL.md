# PRINCIPAL

With an nmap scan we find 2 open ports: 22 with SSH and 8080 with HTTP

![](./images/1-nmap.png)

The web page has only a login form. Trying to reset the password, it says this feature is still under development, and trying a brute force attack on the form and a directory enumeration, nothing interesting came up

![](./images/2_1-web-page.png)\
![](./images/2_2-web.page.png)

On the site we see it says 'Powered by pac4j'. We try an nmap scan with the NSE scripts and see that pac4j-jwt is version 6.0.3. pac4j is a Java framework that handles authentication, and pac4j-jwt is one of its libraries providing JWT support

![](./images/3_1-pac4j.png)\
![](./images/3_2-pac4j.png)

This version is vulnerable to CVE-2026-29000, which allows an authentication bypass. It is possible to create a PlainJWT, a JWT with "alg":"none" and therefore without a signature, containing arbitrary claims, and wrap it inside a JWE encrypted with the server's RSA public key. pac4j-jwt, in this version, correctly decrypts the JWE with its own private key but doesn't verify the signature of the inner JWT: since the PlainJWT doesn't have one, the forged claims are considered valid, allowing authentication without credentials

![](./images/4-CVE.png)

From the app.js source we recover the endpoint /api/auth/jwks, which is used to get the RSA public key, and we notice that the token is saved in sessionStorage under the auth_token key

![](./images/5-endpoint.png)

On GitHub there is a PoC for this exploit; it already makes a call to /api/auth/jwks, sets the role to ROLE_ADMIN, forges the JWE and tries to access /api/dashboard, a page only an authenticated user can see

![](./images/6-PoC.png)

Let's save it to a file and run it, specifying the target URL, to get the JWE with confirmation that it is valid

![](./images/7-JWE.png)

From DevTools we set the auth_token:JWE pair in sessionStorage and reload the page; the server validates the token and redirects us to the dashboard as admin

![](./images/8-dashboard.png)

In the Settings tab we find the encryptionKey field with its value in cleartext, a possible password. We get the user list from the Users tab, saving it to a file, and with Hydra we run a dictionary attack on SSH, finding out that the password belongs to the user svc-deploy

![](./images/9_1-key-ssh.png)\
![](./images/9_2-hydra.png)

We log in with the credentials we just found via SSH and find the first flag

![](./images/10-user-flag.png)

The site, under the Settings tab, specifies that the /opt/principal/ssh/ folder is the one containing the configuration for the CA (Certificate Authority), an entity that signs digital certificates

![](./images/11-web-CA.png)

The server trusts all SSH keys signed with the ca private key, which can be read by root and the deployers group, and we are part of this group, so we can sign an SSH public key as root and log in as that user

![](./images/12-CA.png)

We generate a key pair with ssh-keygen, sign the public one specifying which user the certificate is valid for, the principal, root, and authenticate as that user with the signed certificate, grabbing the final flag

![](./images/13-flag.png)
