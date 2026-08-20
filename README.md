\# Zero Trust Gateway Wrapper Demo



A working proof-of-concept demonstrating the \*\*Gateway Wrapper Model\*\* proposed in my bachelor's thesis: \*"Challenges and Strategies for Implementing Zero Trust Architecture (NIST 800-207) within Legacy IT Infrastructures."\*



\## The Problem

Legacy IT systems (old servers, no MFA, no encryption) can't be upgraded to Zero Trust standards directly. This demo shows a low-cost alternative: wrapping the legacy system in an identity-checking gateway instead of replacing it.



\## What's in this repo

\- `legacy\_server.py` — simulates an old, unprotected system (no login required)

\- `gateway.py` — a Zero Trust checkpoint that verifies identity before forwarding any request to the legacy system



\## How it works

1\. A request hits the Gateway

2\. The Gateway checks for a valid identity token

3\. No token → request is blocked (`401 ACCESS DENIED`)

4\. Valid token → Gateway forwards the request to the legacy server and returns the result



\## Run it yourself

```bash

pip install flask requests



\# Terminal 1

python legacy\_server.py



\# Terminal 2

python gateway.py



\# Terminal 3 - test it

curl http://localhost:5000/legacy-data

curl -H "Authorization: Bearer alice-secret-token" http://localhost:5000/legacy-data

```



\## Why this matters

This demonstrates NIST SP 800-207 Tenet 2 and Tenet 6 ("never trust, always verify") applied to systems that cannot natively support modern identity protocols — a common real-world challenge covered in my thesis research.

