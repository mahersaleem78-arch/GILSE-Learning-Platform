# Personal Agent Starter

Offline prototype on this branch. No paid API required.

## Run
- `python3 personal-agent/job_matcher.py`
- `python3 -m unittest discover -s personal-agent -p 'test_*.py'`
- Supply local files with `--jobs /path/jobs.json --profile /path/profile.json`.

Jobs are a JSON array of objects with title, description, skills and url.
Profile is a JSON object with a keywords array. Matching counts keyword hits;
it is not an AI judgment. Results require human review.

The scheduled GitHub Actions workflow runs tests and matches the sample jobs
file. It does not search the web, submit applications, or run an LLM.
The repository is public: never commit private profiles, credentials or job
application documents. Use GitHub Actions secrets for credentials, never code.
Database integration is separate and requires secure authentication.
