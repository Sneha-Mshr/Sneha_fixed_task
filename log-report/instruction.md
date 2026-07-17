There is an Apache-style access log at `/app/access.log`. Parse it and write a
JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these three keys:

1. `total_requests` — integer count of all non-empty log lines.
2. `unique_ips` — integer count of distinct client IP addresses (the first
   field of each log line).
3. `top_path` — string containing the request path (e.g. `/index.html`) that
   appears most often across all requests. If there is a tie, any of the
   tied paths is acceptable.

Example output shape (values will differ for the real log):

​```json
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
​```

Success criteria:

1. `/app/report.json` exists and contains valid JSON.
2. The JSON object contains `total_requests`, `unique_ips`, and `top_path`,
   with values that exactly match what can be computed from `/app/access.log`.