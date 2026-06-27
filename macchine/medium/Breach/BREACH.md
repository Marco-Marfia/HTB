# Breach

Let's start with an nmap scan: we immediately notice that it is a DC, its hostname is BREACHDC and the domain is breach.vl.

![](./images/1-scan.png)

Let's start from SMB, trying to list the shares with some default users, and we see that with the guest user we can write to and read from some of them.

![](./images/2-shares.png)

Inside the 'share' share there are 3 folders, and only transfer isn't empty. It contains 3 folders named after 3 users, but we can't enter any of them.

![](./images/3-users.png)

Checking whether these users have pre-auth disabled, we see that they don't.

![](./images/4_1-pre-auth.png)

Having write rights on a share, we can try a coercion opportunity. This consists of forcing a Windows machine to authenticate to our machine. By uploading a .url file into a folder inside an SMB share, when a user or a process opens it, Windows Explorer automatically loads certain types of files, such as URLs. At that point Explorer reads the file and automatically tries to download the icon, authenticating with NTLMv2 to us. Running Responder on our machine, we can capture the hash.

![](./images/5_1-url-file.png)\
![](./images/5_2-put-file.png)\
![](./images/5_4-get-hash.png)

We crack this hash with hashcat and find the password in cleartext.

![](./images/6-password.png)

This user's flag is in the 'share' SMB share: we log in with the password we just found and grab the first flag.

![](./images/7-user-flag.png)

We list the users in the domain with ldapsearch; one of the most interesting is svc_mssql, an MSSQL service account, so we also try to get its SPN with impacket to try a Kerberoasting attack.

![](./images/8_1-ldap-1.png)\
![](./images/8_2-ldap-2.png)\
![](./images/8_3-spn.png)

We request the TGS of this account for this service with impacket-GetUserSPNs and save the hash in the file tgs_hash.txt. Now we can crack it with hashcat, using the rockyou wordlist.

![](./images/9_1-tgs.png)\
![](./images/9_2-hash.png)\
![](./images/9_3-crack.png)

Since we have the credentials for the MSSQL service user, we can try a silver ticket attack and impersonate Administrator but, first, let's run BloodHound to get the information we need.
The silver ticket is a TGS created by us without contacting the DC; it is encrypted with the NT hash of the service account and in it we can claim to be Administrator, because the service will never ask the DC for confirmation.

![](./images/10-run-blood.png)

We take the domain SID: we search for breach.vl and in the information on the right we find it at the top. Then we need the NT hash of the svc_mssql account; having its password, we can get it with pypykatz. Finally, we use impacket's ticketer to forge the ticket.

![](./images/11_1-sid-domain.png)\
![](./images/11_2-pypykatz.png)\
![](./images/11_3-silver.png)

Now we use impacket to connect to the DB as administrator. We try to run commands with xp_cmdshell but we see that this component is turned off for security reasons: only someone with sysadmin privileges can enable it. Having authenticated as administrator, we have them, so we enable it and see that we are the user svc_mssql, because the commands are run with the service user.

![](./images/12_1-db.png)\
![](./images/12_2-get-shell.png)

We get a PowerShell reverse shell: we convert the characters to UTF-16, since PowerShell's -enc flag wants them in this format, encode it in base64 without newlines and paste this string into the command. First we start netcat on our machine to receive the shell.

![](./images/13_1-rev-base.png)\
![](./images/13_2-run-rev.png)\
![](./images/13_3-rev-nc.png)

Checking the permissions we have, we find 'SeImpersonatePrivilege', which lets us use one of the potato attacks to impersonate another user.

![](./images/14-priv.png)

We download GodPotato-NET4.exe, open an HTTP server with Python and download it onto the Windows machine.

![](./images/15_1-god-git.png)\
![](./images/15_2-god-download.png)

We check whether it works correctly and whether we are the user NT AUTHORITY\SYSTEM, and we are. We create a PowerShell reverse shell and, as we did before, convert the characters to UTF-16 and encode them in base64, then take the string and run it with GodPotato to get another reverse shell, this time as NT AUTHORITY\SYSTEM.

![](./images/16_1-priv-god.png)\
![](./images/16_2-rev-authority.png)\
![](./images/16_3-run-rev-auth.png)\
![](./images/16_4-get-rev-auth.png)

Now we go to the Administrator's Desktop and grab the flag

![](./images/17-flag.png)
