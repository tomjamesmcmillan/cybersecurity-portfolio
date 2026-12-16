# Python authentication log analysis
**Status: Starter code provided — run and verify before claiming completion.**

The script reads the synthetic CSV used in the Splunk project, counts failed logins by source and user, and flags repeated failures for investigation. It does not contact any system or block accounts.

From the repository root, run:
```sh
python 05-python-log-analysis/analyze.py 02-splunk/auth_sample.csv
python -m unittest discover -s 05-python-log-analysis -p 'test_*.py'
```

Expected result on the synthetic input: one pair with three failures, at 192.0.2.10. This is a hypothesis, not proof of compromise. Record actual terminal output, test edge cases, explain the code and propose improvements.
