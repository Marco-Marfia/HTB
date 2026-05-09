# EXPRESSWAY

Scanning the TCP ports with nmap we see that only port 22 is open

![nmap -sVC 10.10.11.87](./immagini/1-porte_tcp.png)

So let's try a scan of the UDP ports and we see port 500 open; this port uses the IKE protocol to handle authentication and key exchange in IPsec VPNs

![nmap -sU -F -T4 10.10.11.87](./immagini/2porte_udp.png)

We run an aggressive scan on the IKE protocol. It reveals an ID_USER_FQDN and a 20-byte hash; we put the hash in a file

![ike-scan -A 10.10.11.87](./immagini/3-ike_aggrssive.png)

This is the hash of the Pre-Shared Key (PSK) that a VPN client uses to connect to the server, and it can be cracked with psk-crack

![psk-crack hash.txt -d /usr/share/wordlists/rockyou.txt](./immagini/4-crack_hash.png)

Now let's connect via SSH with the ID and the cracked hash: we get a shell as the user ike and can grab the user flag

![ssh ike@10.10.11.87](./immagini/5-user_flag.png)

Once inside, we notice the sudo version. The chroot() function of this version is vulnerable to CVE-2025-32463, which involves loading configuration files and shared libraries chosen by the attacker, leading to root privileges. We look for this version with searchsploit and find the file 52352.txt

![sudo --version](./immagini/6.1-sudo_version.png)

![searchsploit 1.9.17](./immagini/6.2-file_52352.png)

At the bottom of this file there is the actual exploit, which we can copy into another file (.sh), move onto the target and make executable

![](./immagini/7-exploit.png)

Once run, we get a shell as the root user and can grab the last flag

![./file.sh](./immagini/8-root_flag.png)
