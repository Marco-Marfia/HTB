# LAME

First of all, let's map the hostname to its IP in /etc/hosts

![echo "10.129.10.63 lame.htb" | sudo tee -a /etc/hosts](./immagini/1-hostname.png)

We scan all the ports and find 5 open ones; the most interesting are 21, 139, 445 and 3632

![nmap -sV -p- -vv -oN scan.nmap lame.htb](./immagini/2-scan.png)

Let's start from port 21 with the vsftpd 2.3.4 service, known for a vulnerability as simple to exploit as it is effective: authenticating with any string ending in a smiley ':)' and any password opens a backdoor on port 6200 as root, but we see that in this case the service isn't vulnerable

![](./immagini/3-vsftpd.png)

Now let's try port 3632. The distccd service is used to compile C code on this server, avoiding overloading your own machine's RAM. Searching online, we see that version v1 of this service is vulnerable to CVE-2004-2687 and we find a Python exploit on GitHub. We need to modify the data we send to the target, because the sockets accept only raw bytes and not strings, which we can do with the 'encode()' method

![](./immagini/4-distccd-exploit.png)

Loading a reverse shell and running it, having listened on the chosen port, we get in as the user daemon. We can see the user flag but nothing more

![](./immagini/5-user-flag.png)

So let's focus on the Samba service. We list the shares with crackmapexec and see that ports 139 and 445 expose the same ones. We can see /tmp, but there is nothing interesting

![crackmapexec smb lame.htb -u '' -p '' --shares](./immagini/6-shares.png)

Let's check the service version, this time with Metasploit, by looking for an SMB scanner. We see that the version is Samba 3.0.20-Debian and, searching online, we see that it is vulnerable to CVE-2007-2447

![](./immagini/7-smb-version.png)

We look for an exploit, again in Metasploit, and run it. Setting the correct options, we get a shell as root and can grab the last flag

![](./immagini/8-root-flag.png)
