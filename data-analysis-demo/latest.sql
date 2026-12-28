-- BigQuery Standard SQL. Synthetic events, no tables required.
-- Expected result: A shipped, B refunded.
WITH events AS (
  SELECT 'A' AS order_id, TIMESTAMP '2025-01-02 12:00:00 UTC' AS changed_at, 2 AS seq, 'shipped' AS status
  UNION ALL SELECT 'A', TIMESTAMP '2025-01-01 10:00:00 UTC', 1, 'paid'
  UNION ALL SELECT 'B', TIMESTAMP '2025-01-03 09:00:00 UTC', 1, 'paid'
  UNION ALL SELECT 'B', TIMESTAMP '2025-01-03 09:00:00 UTC', 2, 'refunded'
)
SELECT order_id, status
FROM events
QUALIFY ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY changed_at DESC, seq DESC) = 1
ORDER BY order_id;
