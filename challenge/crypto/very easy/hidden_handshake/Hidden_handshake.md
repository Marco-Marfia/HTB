# Hidden Handshake

Let's download the files and we find a Python script. On startup it generates an 8-character server_secret that stays the same for the whole session, then it enters a loop that, at each iteration, takes two strings as input: pass2, which must be exactly 8 characters long, and user, which can be up to 1336 characters long. With these two values it builds a message to encrypt, shared_secret. This message is encrypted with AES in CTR mode and the result is printed in hexadecimal.\
CTR mode turns AES into a stream cipher that works like this:

- a block is built from a nonce + a counter, a number that always starts from 0
- AES encrypts this 16-byte block with the key, in this case the SHA-256 of server_secret + pass2, producing 16 pseudo-random bytes (one block of keystream)
- the counter is incremented and the process repeats until the keystream is as long as the message (any extra part is cut off)
- finally the ciphertext is obtained by XORing (⊕) the keystream with the plaintext

![](./images/1-script.png)

Our goal is to decrypt the ciphertext we get back. Computing keystream ⊕ ciphertext would be enough, the problem is that we don't have the keystream.
The vulnerability (Keystream reuse - CWE-323) is that the keystream depends on the key and on the nonce, and both are derived from pass2: the key is SHA-256(server_secret + pass2) while the nonce is pass2. server_secret is constant for the whole session and we choose pass2 (so we can keep it the same). With these two values fixed, the keystream will always be the same. Since XOR is reversible:\
ciphertext = keystream ⊕ plaintext => what the server does\
keystream = ciphertext ⊕ plaintext => what we will do\
We know the ciphertext, while of the plaintext we only know the fixed parts ("Agent ", ", your clearance for Operation Blackout is: ", etc.) and we directly control one part, user. What we don't know is the flag.\
The point is that with a single request with a short user (e.g. "A") we can't recover the keystream at the positions where the flag is, because there the plaintext is unknown to us. So we need two requests in the same session, with the same pass2:

1. Short user ("A"): the resulting ciphertext contains the flag, at a position we can't decrypt. Let's call 'n' the length of the ciphertext.
2. Long user ("A" repeated n-6 times): the first 6 bytes of the message are the known "Agent ", followed by our "A"s, and this covers exactly the positions we are interested in.

From the second request we get keystream = known_plaintext ⊕ ciphertext. This will be long enough to cover the whole ciphertext of the first request. At that point we apply this keystream to the first ciphertext and recover the whole message, flag included.

![](./images/2-cwe.png)

Let's write a Python exploit that connects to the host only once and sends two requests with the same pass2. In the first request it sends a user made of a single 'A' character and measures the length of the ciphertext, which we call n: this is the length of the keystream we need to decrypt all of it. Since the message starts with "Agent " (6 bytes) followed by user, subtracting these 6 bytes from n gives us how long the second user must be. In the second request we send a user of n-6 'A' characters; this way we know the first n bytes of the plaintext entirely ("Agent " + our "A"s) and, with known_plaintext ⊕ ciphertext, we recover n bytes of keystream. Finally we compute keystream ⊕ first_ciphertext and get the plaintext with the flag.

![](./images/3_1-exploit.png)\
![](images/3_2-flag.png)
