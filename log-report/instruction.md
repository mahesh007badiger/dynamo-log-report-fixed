# Task

An Apache-style access log is available at `/app/access.log`.

Analyze the log and generate a JSON report at `/app/report.json`.

## Success Criteria

1. Count the total number of requests in the access log and store it as `total_requests`.
2. Count the number of unique client IP addresses and store it as `unique_ips`.
3. Determine the most frequently requested path and store it as `top_path`.
4. Write the results as valid JSON to `/app/report.json`.
5. The output JSON must contain exactly these keys:
   - `total_requests`
   - `unique_ips`
   - `top_path`

## Output Format

The output file must be valid JSON in the following format:

```json
{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "top_path": "<string>"
}