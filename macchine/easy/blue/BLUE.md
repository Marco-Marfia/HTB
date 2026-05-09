# BLUE 

Mapped the hostname to the IP in /etc/hosts

![echo "10.129.6.209 blue.htb | sudo tee /etc/hosts"](./immagini/1-hostname.png)

With an nmap scan we notice that we are dealing with a Windows 7 machine with RPC, NetBIOS and SMB

![nmap -sVC blue.htb -oN scan.nmap](./immagini/2-nmap.png)

Looking for an exploit for Windows 7 Professional 7601, we see that it might be vulnerable to EternalBlue

![Windows 7 Professional 7601 exploit](./immagini/3-google-exploit.png)

We search msfconsole for an EternalBlue exploit for Windows 7

![search eternalblue](./immagini/4-select-exploit.png)

We set the hosts, remote and local

![](./immagini/5-set-options.png)

Launching the exploit, we manage to get a shell as system

![](./immagini/6-get-shell.png)

In the folder C:\Users\haris\Desktop we find the user flag

![](./immagini/7-user-flag.png)

In the folder C:\Users\Administrator\Desktop we find the root flag

![](./immagini/8-root-flag.png)
