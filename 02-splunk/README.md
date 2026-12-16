# SOC alert triage with Splunk
**Status: Planned lab — no results claimed.**

Use a local Splunk lab or authorized training environment. Create an index named `cyberlab`; import the synthetic CSV in this directory as CSV with the first row as field names and the timestamp field as event time. Set time range to All time.

Run:
```spl
index=cyberlab action=failed
| stats count by src_ip, user
| sort - count
```
```spl
index=cyberlab
| stats count(eval(action="failed")) as failures count(eval(action="success")) as successes by src_ip, user
| where failures>=3
```
Check the raw events before drawing conclusions; a successful authentication after failures does not by itself prove compromise. Document a triage timeline, severity rationale, what additional logs are needed, and escalation recommendation. Include sanitized screenshots of your actual queries. Data is synthetic; never ingest or publish unauthorized logs.
