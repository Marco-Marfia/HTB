# Barrier

We scan the target with nmap and find 6 open ports, 5 of them with HTTP and one with SSH. Before we start analyzing them, let's add a line to the /etc/hosts file with the IP and the names barrier.vl and GitLab.barrier.vl

![](./images/1-nmap.png)

Let's start with port 8080, which is Tomcat's default one; to enter the /manager/html and host-manager/html pages we need credentials

![](./images/2-8080.png)

Ports 9000 and 9443 host Authentik, a platform that manages authentication and authorization in a centralized way; to log in it first asks for an email or a username and then a password

![](./images/3-authentik.png)

When we try to connect on port 80 we are redirected to port 443, which hosts GitLab. We try to register and log in, but it says our account must be unlocked by the administrator

![](./images/4-gitlab-registration.png)

At the bottom left there is a link, explore, which takes us to a repository of the user satoru. This repo contains a Python script. In the auth_data object we see the username satoru and, as the password, some asterisks
![](./images/5-first-repo.png)

We check the old commits of this repository and find this user's password in cleartext

![](./images/6-satoru-psw.png)

We connect to GitLab with the new credentials, find another user and, on the help page, we can see that GitLab is version 17.3.2, but there is nothing else

![](./images/7_1-akadmin.png)\
![](./images/7_2-help.png)

We log in to Authentik with the user satoru. Here we find two applications: GitLab, which we already knew, and Guacamole, which is used to connect to remote desktops and servers directly from the browser without having to install anything, but for the user satoru there are no connections

![](./images/8_1-authentik.png)\
![](./images/8_2-guacamole.png)

We look for exploits, and GitLab at this version with SAML SSO enabled, in our case Authentik, is vulnerable to CVE-2024-45409. This concerns the ruby-saml library, which uses an XML for authentication, and it is possible to manipulate it to authenticate as any user. We find this PoC on GitHub, which turns an XML into a ready-to-send response

![](./images/9_1-cve.png)\
![](./images/9_2-poc.png)

From GitLab we click 'Single Sign On', intercept the communication with Burp Suite and, when we see a 'SAMLResponse' in a request, we copy it into CyberChef and decode it first as URL, then base64 and finally do a DEFLATE decompression with Raw Inflate to get the XML file in cleartext. We save it to a file and pass it to the script we found earlier on GitHub to get the SAMLResponse to copy into Burp Suite

![](./images/10_1-saml-resp.png)\
![](./images/10_2-cyberchef.png)\
![](./images/10_3-saml.png)

We let the authentication flow continue and are redirected to GitLab as akadmin

![](./images/11-admin-gitlab.png)

We click 'admin' at the bottom left and, among the various features, we see that there is a runner that runs inside a docker; if it is paused, it needs to be enabled


![](./images/12_runner.png)

We create a project with the .gitlab-ci.yml file, assign the runner to the project and trigger the pipeline with a commit. Trying several commands, with env we find AUTHENTIK_TOKEN, which is needed to query the Authentik APIs


![](./images/13_1-env.png)\
![](./images/13_2-resp.png)

We look for other users through the APIs and, besides akadmin and satoru, we find the user maki and a service user

![](./images/14_1-api.png)\
![](./images/14_2-maki.png)

Thanks to the super user token and Authentik's 'can_impersonate' capability, we can impersonate the user maki. We can see the capabilities in the head of the HTML of the Authentik page

![](./images/15_1-cap-raw.png)\
![](./images/15_2-cap-json.png)

We get maki's token with an API call and put it in the cookies, reload the page and we have managed to impersonate him

![](./images/16_1-token-curl.png)\
![](./images/16_2-impersonation.png)

We go into the Guacamole app to see that there is a connection, and we use it to access the terminal on this machine and grab the first flag

![](./images/17_1-conn.png)\
![](./images/17_2-flag.png)

There is nothing in our home and we can't enter the other users' homes. Among the configuration files, we find the Guacamole ones in /etc/guacamole and we find the guacamole.properties file, which reveals credentials for a local MySQL DB

![](./images/18-guac-prop.png)

We connect to this service and find the guac_db database, which contains several tables. Looking through them, inside guacamole_connection_parameter we find the SSH private key of the user maki_adm and the passphrase

![](./images/19_1-db.png)\
![](./images/19_2-ssh-key.png)

We save the SSH key to a file, change its permissions and connect via SSH; it will also ask for the passphrase

![](./images/20_1-permission.png)\
![](./images/20_2-ssh.png)

Once inside as maki_adm, in the home, in the .bash-history file, we find the command to become super user and the password

![](./images/21-su.png)

We run sudo su, paste the password we found to become root, and now we can grab the last flag

![](./images/22-flag.png)
