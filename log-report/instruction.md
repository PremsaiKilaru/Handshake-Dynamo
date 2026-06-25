# Parse Access Log Into JSON Report

There's an Apache access log sitting at `/app/access.log`. Read through it and write a summary to `/app/report.json`.

The report should be a JSON object with three fields:

| Field | Type | What it means |
|---|---|---|
| `total_requests` | integer | Total number of lines in the log |
| `unique_ips` | integer | How many distinct client IPs made requests |
| `top_path` | string | The URL path that showed up the most |

The IP is always the first field on each line. The path is the second token inside the quoted request, so `"GET /index.html HTTP/1.1"` gives you `/index.html`.

```json
{"total_requests": 42, "unique_ips": 7, "top_path": "/index.html"}
```

## Success criteria

1. `/app/report.json` exists and is valid JSON.
2. `total_requests` is the exact count of non-empty lines in the log.
3. `unique_ips` is the exact count of distinct IP addresses in the log.
4. `top_path` is the path with the highest request count.
