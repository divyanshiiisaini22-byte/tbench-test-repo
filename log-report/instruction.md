Read the Apache-style access log at /app/access.log and create /app/report.json.

1. The output must be a valid UTF-8 JSON object containing exactly three keys: "total_requests" as an integer, "unique_ips" as an integer, and "top_path" as a string.
2. Set "total_requests" to the number of nonempty records in /app/access.log.
3. Set "unique_ips" to the number of distinct client IP addresses. The client IP address is the first whitespace-separated field of each record.
4. Set "top_path" to the request target that occurs most frequently in the quoted HTTP request lines. If multiple targets have the same highest count, use the lexicographically smallest target.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.