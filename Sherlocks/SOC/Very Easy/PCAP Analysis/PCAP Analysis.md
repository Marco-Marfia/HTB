## Scenario

We received a packet capture from P13's computer to analyze.

## Tools

- Wireshark

## Analysis

#### 1. Statistics

There are a lot of conversations, and most of them involve the same IP, 192.168.235.137. This should be P13's machine, since it's also the endpoint that sent and received most of the packets.

![](./Images/conversations.png)
![](./Images/endpoints.png)

Looking at the protocols, the interesting ones are HTTP and Data, because they aren't encrypted and we can read their content. Most of the packets are UDP, but that's just noise: it's mostly QUIC, which is encrypted browser traffic, so we can't read it.

![](./Images/protocols.png)

#### 2. The chat

Using `data` as a filter, Wireshark shows us one HTTP packet and 25 packets exchanged between our machine and 192.168.235.131. Following the TCP stream, we see a conversation between P13 and Cu713 that goes from 17:58:59 to 18:00:58. Cu713 has created a file encryption script and hidden it somewhere, and he challenges P13 to find it.

![](./Images/data_packets.png)
![](./Images/chat_conversation.png)

#### 3. The file

Let's take a look at the HTTP packets using `http && ip.addr == 192.168.235.137` as a filter. The interesting ones are the packets from our machine to 192.168.1.7, requesting the /panel.php page over port 80.

![](./Images/http_packets.png)

Following this stream, we can see that P13 made a POST request to upload a file called "file", and the server answered that it was uploaded successfully to the "uploads" directory (uploads/file) on 18:01:22.

![](./Images/http_request.png)
![](./Images/http_response.png)

If we want to check how long the upload took, we can go to Statistics -> Conversations -> TCP tab, where we can see the conversation between these two machines and its duration (0.0073 seconds).

![](./Images/duration.png)

## Summary

- P13 (192.168.235.137) and Cu713 (192.168.235.131) chat in clear text over TCP. Cu713 says he made a file encryption script and challenges P13 to find it
- Right after the chat, P13 uploads an encrypted file called "file" to the web panel at 192.168.1.7/panel.php, and the server saves it as uploads/file
- The upload takes only 0.0073 seconds
