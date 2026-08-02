# Sekur Julius

Let's download the files and we find two of them. The Python file is the one we need to solve: it reads the file secret.txt, all in uppercase, creates a random 1337-byte key and writes the encrypted content of secret.txt into output.txt (the second downloaded file). We need to understand how this text is encrypted in order to decrypt it. The first function called is encrypt, which loops over the key and, for each byte, calls julius_encrypt passing the message and the integer value of the byte (when iterating over a bytes object, Python directly returns the integer 0-255). This function encrypts every character of the message with every byte of the key like this:
- if the character is a space, it replaces it with a zero '0'
- if it is an uppercase letter, it calculates its index in the alphabet (0-25) `o = ord(p) - 65`, applies the shift by adding the value of the byte modulo 26 and turns it back into an uppercase letter with `ct += chr(65 + (o + shift) % 26)`.
- otherwise it leaves the character unchanged
This is called a Caesar cipher, that is, a fixed shift of every letter along the alphabet. The encrypt function applies it 1337 times, once for each byte of the key.

![](./images/1_1-py-file.png)\
![](./images/1_2-output-file.png)

The weak point is that chaining several Caesar ciphers is the same as applying just one: the shifts add up, so the 1337-byte key boils down to a single shift between 0 and 25. Let's write a script to solve this challenge: we need to do the same steps in reverse for all 26 possibilities, checking which one is correct so that we only see the right result. We take the output.txt file and try every shift from 0 to 25, replace the zeros with spaces and leave the characters that aren't uppercase letters as they are. We put all the results into an array of tuples, also calculating a score of how much the output looks like an English sentence by counting how many times some common words appear in the message. Running this script gives us the plaintext message with the flag.

![](./images/2_1-solve.png)\
![](./images/2_2-flag.png)
