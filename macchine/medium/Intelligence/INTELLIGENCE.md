# INTELLIGENCE

An nmap scan reveals several open ports; let's start from 80.

![](./images/1-nmap.png)

This web app is a static page but with two links to two PDFs. The name format of these PDFs looks standard: YYYY-MM-dd-upload.pdf. Trying to change the date in the name from 2020-01-01 to 2020-01-02, we find another file.

![](./images/2_1-link-pdf.png)\
![](./images/2_2-hidden-file.png)

Both files are from 2020, so with a Python script we generate a list of dates for that whole year to look for more PDFs.

![](./images/3_1-python-date.png)\
![](./images/3_2-run-python-date.png)

With ffuf we enumerate the PDFs and save them to a JSON file to analyze them later.

![](./images/4-ffuf.png)

As we can see, the PDF URL was saved in the url prop. We use jq to take the results prop from the root, enumerate the items of the array and, for each object, take the url prop and save it to a txt file.

![](./images/5_1-json-ffuf.png)\
![](./images/5_3-urls-file.png)

With curl we download the PDFs keeping the same name they have on the server but, since there are many of them, we use xargs to pass it one URL at a time with 5 parallel threads.

![](./images/6-download-pdf.png)

To analyze them, we convert them to text: we loop over all the PDFs in the current folder and pass them to pdftotext.

![](./images/7-pdftotext.png)\
![](./images/7-result.png)

Now we use grep to take some keywords from the text extracted from the PDFs; in the file 2020-06-04-upload.txt there seem to be some credentials.

![](./images/8-grep.png)

Looking at the file, we see that it describes the steps to follow when logging in for the first time, with the default password, and it says to use your own username.

![](./images/9-default-psw.png)

We look for these usernames in the PDF files' metadata: with exiftool we take the file creators and clean up the output. With grep we exclude the lines containing ^=====, with cut we split the string by ':' and take the second field, and with tr we remove the spaces, saving everything to a txt file.

![](./images/10-username.png)

With crackmapexec we do a password spray and find out that the user Tiffany.Molina still uses the default password.

![](./images/11-smb-user.png)

We list the available shares and, inside Users, in the user's desktop, we find the first flag.

![](./images/12-shares.png)\
![](./images/13-flag.png)

In the IT share, instead, we find a PowerShell script that is run every 5 minutes. This script takes all the DNS records of the intelligence.htb domain that start with 'web' and sends an HTTP request with some default credentials and, if the response is negative, it sends an email to Ted Graves.

![](./images/14_1-ps1-get.png)\
![](./images/14_2-ps1-file.png)

To get the credentials we can inject a DNS record that starts with web and points to our IP. To do this we need dnstool.

![](./images/15_1-dns-added.png)

Now we need to start Responder, on the VPN interface, to receive the NTLMv2 hash of the password. It is important that the HTTP server is ON; if it isn't, it can be changed in the /usr/share/responder/Responder.conf file. What Responder does is start an actual HTTP server, because getting the hash requires a handshake: the target will send us a request, our server will reply with a 401, the target will send a request saying it is ready to negotiate, Responder will send it a challenge, and only now will we receive the NTLM.

![](./images/16_1-responder.png)\
![](./images/16_2-hash.png)

We crack the hash with hashcat and find the password. Since the PowerShell script sends an email to the user Ted.Graves, there is a chance that this is his password.

![](./images/17-psw-ted.png)

We run BloodHound with this user and the new password: we manage to enumerate the AD objects.

![](./images/18-bloodhound-python.png)

With BloodHound we see that our user is part of the ITSUPPORT group, which has the ReadGMSAPassword delegation over the user SVC_INT$. With this delegation we can read the hash of its password but, since this isn't a standard user (it is used by Windows to manage services, scheduled tasks, etc.), it might have elevated privileges.

![](./images/19-outbound-control.png)

In fact, looking at its delegations, we see that it has AllowedToDelegate over the DC, which means it can request a ST impersonating any user in the domain.

![](./images/20-svc-privileges.png)

So with bloodyAD we can get the password hash of SVC_INT$.

![](./images/21-bloodyAD.png)

With impacket-getST and the hash we can get a ticket as Administrator for the SPN WWW/DC.intelligence.htb but, since my PC has a different time from the DC, the clocks need to be synchronized. faketime is the right tool for this.

![](./images/22-admin-ticket.png)

With the .ccache file exported into the KRB5CCNAME environment variable we can use impacket to connect to SMB, through Pass-the-ticket, as Administrator and get the last flag.

![](./images/23-flag.png)
