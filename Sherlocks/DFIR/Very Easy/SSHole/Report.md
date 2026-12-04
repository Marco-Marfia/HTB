## Scenario

Suspicious traffic was observed from a misconfigured jumpbox to a suspicious domain. You have been provided with evidence pulled from the jumpbox server. Determine how the attackers gained access to the server and what activity they performed afterwards.

## Analysis

They provided us with 4 directories, etc, home, root, and var. This is a Linux machine and in /etc/os-release we figured out this is an `Alpine v3.24.3`

![](./Images/directories.png)
![](./Images/os-version.png)

Looking for vulnerabilities in this OS version I found `CVE-2026-123158`, explained here `https://sshhole.com/`, On Alpine, OpenSSH has a bug that lets an attacker log in to an account whose password field is an "*". This works if at least one account has a "\$5$" or "\$6$" password hash. The attacker sends any password, between 257 and 1024 bytes long, the `crypt()` function fails and returns "\*", and that matches the stored password field. In /etc/shadow there is, one user with `*` as password, adminsvc, and one user with \$6$ hash password, root.

![](./Images/cve-search.png)
![](./Images/users-shadow.png)

Looking for some ssh connections in /var/log/messages, we found user `adminsvc` connected to the server from 192.168.72.1 on `November 6 11:27:08` until 12:20:02, 52 minutes 54 seconds.

![](./Images/ssh-connection.png)

In his home directory there is his .ssh directory with a key pair, his command history file and scanreport.txt.

![](./Images/home-dir.png)

In his history file we can see his activity:
1. They scanned all ports on every IP of the subnet 192.168.18.0/24 with nc
2. They created scanreport.txt with vi and wrote the results in it by hand
3. They downloaded a .sh script from GitHub, and ran it with `bash` command. The script is never saved to disk, so there is no file to analyze. An article says the GitHub user `papinyurii33` is link to threat actors, so the script was probably an information stealer `https://www.securityweek.com/threat-actors-abuse-github-to-distribute-multiple-information-stealers/`
4. They found the hidden file `/temp/.devenv`, probably created by the script, and uploaded it to an external server
5. They deleted the file with `shred -u`, which overwrites it before deleting so it can't be recovered

![](./Images/adminsvc-commands.png)\
![](./Images/scanreport.png)

## Timeline (Nov 6)

Time | Event
-- | --
11:27:05 | Failed login for adminsvc from 192.168.72.1
11:27:08 | Accepted login for adminsvc from 192.168.72.1
11:27-12:20 | Internal scan, script execution, data exfiltration
12:20:02 | adminsvc disconnected

## IOCs

Type | Value | Role
-- | -- | --
IP | 192.168.72[.]1 | Attacker IP
URL | hxxps://devv.coding[.]eu/process | Exfiltration server
URL | hxxps://raw.githubusercontent[.]com/papinyurii33/devscripts/refs/heads/main/setup.sh | Downloaded script
Account | adminsvc | Compromised account
File | /temp/.devenv | Exfiltrated and deleted file