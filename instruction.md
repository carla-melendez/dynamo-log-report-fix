Analyze the access log located at /app/access.log and create a JSON report at /app/report.json.

The JSON report must contain exactly these fields:

1. total_requests: the total number of requests in the log. The value must be 6.
2. unique_ips: the number of unique client IP addresses. The value must be 3.
3. top_path: the most frequently requested URL path. The value must be "/index.html".

The output at /app/report.json must be valid JSON.