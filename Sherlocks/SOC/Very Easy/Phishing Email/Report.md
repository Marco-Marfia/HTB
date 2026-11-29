## Scenario

We received an email to analyze, claimed to be sent from PayPal. My goal is to decide whether it's malicious and extract IOCs.

## Header Analysis

### Sending server
```
Received: from foresthillrestaurant.com (capchrist.org. [134.195.196[.]43])
          by mx.google.com
          for <krystyalia@gmail.com>;
```

This Received header was added by Gmail's server (mx.google.com), so it can be trusted: the email came from 134.195.196[.]43.\
There is another Received header below it, from efianalytics[.]com (efianalytics[.]com. 216.244.76[.]116). It was written by the sender, so I didn't trust it.\
The timestamps are consistent: Date: 10:35:01 -0400 = 14:35:01 UTC, and Gmail received it at 07:35:02 -0700 = 14:35:02 UTC.\
The sending IP is owned by GlobalTeleHost, a Canadian hosting provider. https://gthost.com/

![](./Images/whois.png)

### Authentication

| Check | Result |
| --- | --- |
| SPF | pass |
| DKIM | none |
| DMARC | none |

SPF passed, but for designclub.uk[.]com domain, not for PayPal. It only proves that the attacker's own domain allows that IP to send email.

### Sender vs. recipient
| Header | Value | Observation |
| -- | -- | -- |
| From | "☆P.A.Y.P.A.L☆" <IHKH0MFEWW@kodehexa[.]net> | Claims to be PayPal, but the domain isn't paypal.com
| Return-Path | bounce@rjttznyzjjzydnillquh.designclub.uk[.]com | Different from the From domain
| To | <[an18]@itlgopk.uk> | Not the victim's address
| Delivered-To | krystyalia@gmail.com | The real recipient → the victim was Bcc'd

The From and Return-Path domains are no longer registered.

![](./Images/kodehexa.png)
![](./Images/designclub.png)

### Subject

📩 𝐖𝐢𝐫 𝐡𝐚𝐛𝐞𝐧 𝐒𝐢𝐞 𝐚𝐧𝐠𝐞𝐫𝐮𝐟𝐞𝐧, 𝐒𝐢𝐞 𝐡𝐚𝐛𝐞𝐧 𝐧𝐢𝐜𝐡𝐭 𝐠𝐞𝐚𝐧𝐭𝐰𝐨𝐫𝐭𝐞𝐭_______________0759338487

German for "We called you, you did not answer".\
The random number at the end makes each copy unique.

## Body Analysis

### German original - English translation

- The victim has a "PayPal-Guthabenkarte 1000" (€1000 prepaid card) waiting since 09.08.2022 and must confirm the delivery: urgency
- The "customer name" Krystyalia is just the email username, filled in automatically.
- All 5 links point to the same page on Google Cloud Storage: hxxps://storage.googleapis.com/hqyoqzatqthj/aemmfcylvxeo[.]html#QORHNZC44FT4.QORHNZC44FT4?dYCTywccxr3jcxxrmcdcKBdmc5D6qfcJVcbbb4M
- Today the googleapis web page points to a different domain: ww547.weatherthisday[.]com, which is not a paypal form

![](./Images/googleapis.png)
![](./Images/german_html.png)
![](./Images/english_html.png)

## IOCs

| Type | Value | Role |
| -- | -- | -- |
| URL | hxxps://storage.googleapis.com/hqyoqzatqthj/aemmfcylvxeo[.]html |Phishing landing page
| IP | 134.195.196[.]43 | Sending server
| Email | IHKH0MFEWW@kodehexa[.]net | From
| Email | bounce@rjttznyzjjzydnillquh.designclub.uk[.]com | Return-Path

## Escalation

Verdict: True Positive, phishing (PayPal brand impersonation, reward lure).

### Requests:
1. Search web proxy logs for storage.googleapis[.]com/hqyoqzatqthj to find out whether anyone visited the page.
2. Search mailboxes for other recipients (IP 134.195.196[.]43, domains kodehexa[.]net / designclub.uk[.]com, the URL in the body).
3. Block the URL (hxxps://storage.googleapis[.]com/hqyoqzatqthj), the sender domains (kodehexa[.]net / designclub.uk[.]com,) and the sending IP (134.195.196[.]43).

