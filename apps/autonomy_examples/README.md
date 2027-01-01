# Fictional job decision example

This example shows how a small deterministic program can check a candidate's chosen search scope before an AI attempts an action. It does not send applications or create accounts. Open the [human guide](../../docs/AUTONOMOUS_JOB_APPLICATIONS.md) first.

Run the checks from the repository root:

```text
python -B -m unittest discover -s tests -p test_job_autonomy.py
```

The [fictional scope record](../../docs/job_autonomy.example.json) is sample data only. Do not put actual contact details, identity documents, credentials or real application records here. The eligible result does not grant any provider, external send or account registration permission.
