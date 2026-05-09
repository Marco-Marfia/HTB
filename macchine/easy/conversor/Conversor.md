
# CONVERSOR

Let's map the IP to a hostname in /etc/hosts

![echo "10.129.11.216 conversor.htb" | sudo tee -a /etc/hosts](./immagini/1-hostname.png)

Let's scan the machine with nmap and see that there are 2 open ports, 22 and 80. We save the scan to an XML file, which we will need later

![nmap -sV -oX scan.xml conversor.htb](./immagini/2-scan.png)

We visit the website and see that we can register

![](./immagini/3-register.png)

Once inside, we notice that from the about page we can download the site's source code

![](./immagini/4-about.png)

After downloading and extracting the .tar, we see there are 3 interesting files:

1- install.md, which mentions a crontab that runs all the Python files in /var/www/conversor.htb/scripts/

2- app.py, where, inside the convert function, it describes how the files are imported. When the XML file is processed by the parser, it is prevented from: reading files internal to the server, making network requests, and it only loads XML files with correct syntax

3- instance/user.db, empty, but it could be useful once we get our hands on the target

![tar xvf source_code.tar.gz](./immagini/5_1-tar.png)\
![](./immagini/5_2-install.png)\
![](./immagini/5_3-python.png)

Let's start with some fingerprinting. We look at the version and vendor of the engine that transforms these files and, searching online, we notice that the version is outdated

![](./immagini/6-info.png)

As we saw, we can't read files on the server, but we could try to write to it. We need an XML file, and the nmap scan from before is more than enough. With the information we have, we can write an XSLT file that creates a Python file with a reverse shell in the /var/www/conversor.htb/scripts/ folder, since the Python scripts here are probably run by the crontab

![](./immagini/7-rev-shell.png)

We start a listener with netcat and convert the two files from the web page; shortly after, we get a shell as www-data

![](./immagini/8-www-data.png)

We upgrade to a more stable shell and take a look at the users.db file mentioned earlier, where we see 2 credentials, the user we created before and another one

![](./immagini/9-db.png)

Now we put the hash in a file to find out what kind of hash it is with hash-identifier and to crack it with hashcat. We see that it is MD5 and this way we find the password for the user fismathack

![hash-identifier](./immagini/10_1-hashIdentifier.png)\
![](./immagini/10_2-hashcat.png)

With these credentials we connect with SSH and immediately find the first flag

![ssh fismathack@conversor.htb](./immagini/11-user-flag.png)

Let's start this privilege escalation by looking at which commands we can run with sudo, and we see that we can run needrestart without even needing the password.
needrestart is a piece of software used to restart daemons after libraries have been updated

![sudo -l ](./immagini/12-sudo.png)

Let's run it with the --help option to see what information we can get, and we notice that we can specify a configuration file with -c

![needrestart --help](./immagini/13-help.png)

Let's take a look at the original configuration file and notice that it is written in Perl

![cat /etc/needrestart/needrestart.conf](./immagini/14-config.png)

We can create a Perl file with a reverse shell, specify it as the configuration file and run the command with sudo. If everything goes as planned, the configuration file will be run as root and we will get a shell as that user

![](./immagini/15-perl-shell.png)

We start the listener on our machine and then run needrestart with sudo, specifying our Perl file as the configuration file. We get a shell as root and can grab the last flag

![](./immagini/16-root-flag.png)
