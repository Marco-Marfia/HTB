# Cred Hunter

Let's start the challenge. We are told that during a red team engagement we gained access to an insecure platform storing sensitive data in cleartext, such as passwords and email addresses. The email addresses all follow the same pattern: first name + first letter of the last name + domain. We are also told that many users might have their first name inside their password, and our job is to find as many credentials as possible. Valid credentials are made of the email and the password(s) that contain the user's first name. We are given the number of lines in the dump, followed by the X lines of the dump, each of which can be either an email or a password.

![](./images/1-descr.png)

Let's write a Python script that reads the number of lines, loops over the input and splits it into two lists, one with the emails and one with the passwords. We loop over the emails and take only the first name, check whether it appears inside any of the passwords and, if so, add the pair to a list of tuples. Once done, we sort the list first by email and then by password, and print each pair on a separate line to get the flag.

![](./images/2-script.png)
