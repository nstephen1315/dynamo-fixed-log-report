You are given an Apache-style access log at `/app/access.log`.

1. Parse every line of the log.
2. Count the total number of requests (should be 6).
3. Count the number of unique client IP addresses (should be 3).
4. Identify the most frequently requested URL path (should be "/index.html").
5. Write a JSON report to `/app/report.json` with exactly these fields:
   - "total_requests" (integer)
   - "unique_ips" (integer)
   - "top_path" (string)

The report file must be valid JSON.
