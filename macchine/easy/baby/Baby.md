
# BABY

Let's map a hostname to the IP

![echo '10.129.12.219 baby.htb' | sudo tee -a /etc/hosts](./immagini/1-hostname.png)

Let's scan the target with nmap. From port 389 we find out that the machine is part of an AD domain, so we also add the baby.vl domain to the /etc/hosts file

![nmap -sV -oN scan.nmap baby.htb ](./immagini/2-scan.png)

We can query LDAP with ldapsearch and get several pieces of information about the domain. Looking at the users, we see that Teresa Bell wrote her initial password in the description field. Trying it with SMB, WinRM and xfreerdp3 doesn't work but, since it is an initial password, it may have been used for other users too 

![ldapsearch -x -H ldap://baby.vl -b "DC=baby,DC=vl" > ldap.info](./immagini/3_1-ldap-command.png)\
![](./immagini/3_2-ldap-info.png)

We put the usernames, the ones in sAMAccountName, into a file and try a password spraying attack on SMB: we see that the user Caroline.Robinson still has to change her password

![](./immagini/4_1-users-list.png)\
![netexec smb baby.vl --shares -u users.txt  -p 'BabyStart123!' --continue-on-success](./immagini/4_2-smb-spray.png)

With smbpasswd we can change the password and set one of our choice

![smbpasswd -r baby.htb -U baby.vl\\Caroline.Robinson](./immagini/5-change-psw.png)

Now we can log in with this user and our new password through WinRM and grab the first flag

![evil-winrm -i baby.vl -u Caroline.Robinson -p 'NewPass123!'](./immagini/6-user-flag.png)

Since this is a domain-joined machine, let's see if BloodHound shows any privilege escalation path. We use bloodhound-python to collect all the information as JSON files: this command talks to the target through LDAP, receives the data over the network and saves it directly on our machine. 
Unfortunately, searching in BloodHound we don't find anything interesting

![bloodhound-python -u Caroline.Robinson -p 'NewPass123!' -d baby.vl -ns 10.129.12.219 -c All](./immagini/7-bloodhound-python.png)

Let's look at our user's privileges. We have SeBackupPrivilege, which lets us read the content of any file. We can enter the administrator's home directory but can't read the root flag. 
What we can do is obtain the encrypted ntds.dit file (the AD database) and the key to decrypt it, which is inside the HKLM\SYSTEM hive. This way we could read the password hashes of all the users

![whoami /priv](./immagini/9-caroline-priv.png)

Now let's create a temporary folder to work in

![mkdir C:\temp](./immagini/10-temp-dir.png)

Let's save the HKLM/SYSTEM hive, which contains the Boot Key needed to decrypt the secrets inside ntds.dit, and download it to Kali

![reg save HKLM\SYSTEM C:\temp\SYSTEM](./immagini/11-system-reg.png)

We can't get the ntds.dit file directly, because it is a file always in use, so we need to make a copy of the disk, which we can do because we are in the Backup Operators group, with diskshadow. We need this script, which takes a snapshot of the disk and mounts it on the virtual drive z:

![](./immagini/12_1-shadow-script.png)\
![diskshadow /s shadow.txt](./immagini/12_2-diskshadow.png)

To copy the ntds.dit file we need robocopy in backup mode '/b', to bypass the permissions, and then download it to our Kali 

![robocopy /b z:\Windows\NTDS\ C:\temp ntds.dit](./immagini/13-copy-file.png)

With impacket we can use the SYSTEM and ntds.dit files to obtain, among other things, the users' password hashes

![impacket-secretsdump -ntds ntds.dit -system SYSTEM LOCAL](./immagini/14-hashes.png)

We use the administrator hash to log in with evil-winrm and grab the last flag

![evil-winrm -i baby.htb -u Administrator -H ee4457ae59f1e3fbd764e33d9cef123d](./immagini/15-root-flag.png)
