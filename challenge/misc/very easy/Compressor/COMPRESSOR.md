# COMPRESSOR

Connecting with netcat to the provided IP and port, we see that we can choose between some components and, after selecting one, we have some commands available

![](./images/1-connect.png)

After a few tests we can see that this app is written in Python

![](./images/2-python.png)

Once a component is chosen we can see which commands will be run in the shell, and the only interactive one is zip, which we can use after creating an artifact

![](./images/3-zip.png)

We compress a file called \__main__.py, which imports a shell, using the -T option to tell zip to test the archive it just created
and --unzip-command to specify which command it should use to test the zip. We test it with the python3 command, which supports running zip files and will automatically execute the \__main__.py file. This way we get an interactive shell

![](./images/4-shell.png)

Once we have the shell, we find the flag in our user's home directory

![](./images/5-flag.png)
