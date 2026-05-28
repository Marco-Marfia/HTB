# VOID WHISPERS

The website has a page with a form where we can save some data: if we change some fields and click 'save', the changes are kept

![](./images/1-web-page.png)

Analyzing the source code, we see that the function called is updateSetting, in the /challenge/controllers/IndexController.php file. This function takes the form fields, checks that they aren't empty and that sendMailPath doesn't contain spaces, then runs the command 'which \<sendMailPath>' without sanitizing it, through the shell_exec function, so it is executed through a shell on the server side. Then it checks that the output of the command isn't empty and finally writes the form fields into the config.json file

![](./images/2-function.png)

We can abuse the sendMailPath field to run any command we want. Since the only check is on spaces, we can make a request to an endpoint passing the flag as a parameter in the URL and, wherever we need spaces, use the IFS environment variable, which contains the shell's default separator (space, tab, etc.)

![](./images/3-exploit.png)

Now we can use the webhook.site website, which gives us a unique, temporary URL to receive HTTP requests

![](./images/4-web-hook.png)

We put the string in the sendMailPath field, save and wait for the request to reach our URL. This way we get the flag

![](./images/5_1-form-exploit.png)\
![](./images/5_2-flag.png)
