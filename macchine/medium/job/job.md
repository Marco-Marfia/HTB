# Job

Let's start with an nmap scan and find 5 open ports.

![](./images/1-scan.png)

Let's take a look at the web page. They say they are moving to open source software and that, to apply, the CV must be a LibreOffice document. This lets us use macros as an attack vector. We also have the email address to send the document to.

![](./images/2-web-page.png)

Let's go to Metasploit to create an ODT file with a macro. We look for the openoffice_document_macro module and set a 64-bit Windows executable as the payload. The command that will be run is a call to our web server to download the file rev.txt, a reverse shell. As the server host we put our tun0 IP and run it. In the last line we see where the file was saved, but we notice that a different URL from the one we specified was used.

![](./images/3_1-msf-macro-.png)\
![](./images/3_2-msf-macro.png)

We open the ODT file and inside Basic/Standard we find Module1.xml; we change the IP and the name of the file to download.

![](./images/4_1-odt-file.png)\
![](./images/4_2-odt-file.png)

We create the file shell.txt with a PowerShell reverse shell. The extension doesn't matter because the macro will use IEX on DownloadString, which downloads the content as text and runs it in memory; no file is ever written to the target.

![](./images/5-rev-shell.png)

We start the two listeners, an HTTP server on the port specified in the macro and a netcat on the port specified in the reverse shell. Then we send the email with swaks, specifying the recipient (the address seen on the site), the sender (any email with the same domain), the target IP and port, the subject, body and attachment. Shortly after sending it, we see the request for shell.txt on the HTTP server and, right after, the connection to our netcat.

![](./images/6_1-send-email.png)\
![](./images/6_2-send-email.png)\
![](./images/6_3-http-req.png)\
![](./images/6_4-rev-shell.png)

We check who we are, the user jack.black, and we can grab the first flag from his Desktop.

![](./images/7-user-flag.png)

Let's look at this user's privileges; the only notable thing is that he is part of the developers group. So let's check whether there are standard folders for developers, and we find C:\inetpub. Here we have write permissions in wwwroot, where the ASPX app is located, the same one we saw at the beginning from the browser.

![](./images/8_1-user-priv.png)\
![](./images/8_2-user-priv.png)

We take an ASPX reverse shell, put our IP and port in it, and start an HTTP server in the same folder. We download it onto the target with curl, directly into wwwroot. We start netcat on the chosen port and visit the page from the browser to immediately get a shell as iis apppool\defaultapppool.

![](./images/9_1-aspx-shell.png)\
![](./images/9_2-download.png)\
![](./images/9_3-iis-shell.png)

This user has the SeImpersonatePrivilege privilege, so we can try a potato attack. We download GodPotato onto our machine and then transfer it to the target.

![](./images/10_1-priv-iis.png)\
![](./images/10_2-god-git.png)\
![](./images/10_3-god-target.png)

We run GodPotato, using it to read the flag directly from the Administrator's Desktop.

![](./images/11-flag.png)
