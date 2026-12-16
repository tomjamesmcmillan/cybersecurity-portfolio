# Network traffic investigation with Wireshark
**Status: Planned lab — findings not yet verified.**

## Objective
Identify normal DNS, TCP and TLS traffic and document a repeatable packet analysis workflow using only an authorized personal lab or public sample capture.

## Steps
1. Install Wireshark from https://www.wireshark.org/download.html. Obtain a public sample from https://wiki.wireshark.org/SampleCaptures or capture traffic on your own isolated lab network.
2. Open the capture and note its source, time span and packet count.
3. Apply display filters: `dns`, `tcp.flags.syn == 1 && tcp.flags.ack == 0`, `tls`, and `icmp`.
4. Inspect a DNS query/response and a TCP handshake; record frame numbers and observed fields. Use Statistics > Conversations to summarize endpoints.
5. Document what is observable and what encrypted traffic prevents you from seeing. Distinguish observations from conclusions.

## Deliverables
- Sanitized screenshots and a written report using [the template](REPORT.md).
- No private captures, credentials, internal addresses, or military information in this public repository.

## Completion criteria
Explain a DNS resolution, TCP handshake, and TLS connection using actual evidence; verify all claims before marking complete.
