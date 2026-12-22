-- ======================================
-- LeetCode Problem: trips and users
-- Language: SQL (generic)
-- Link: https://leetcode.com/problems/trips-and-users/
-- Synced by: LinkCode
-- Date: 12/22/2026, 5:58:39 PM
-- ======================================


SELECT
    t.request_at AS Day,
    ROUND(
        AVG(
            CASE
                WHEN t.status != 'completed' THEN 1
                ELSE 0
            END
        ), 2
    ) AS 'Cancellation Rate'
FROM Trips t
JOIN Users c
    ON t.client_id = c.users_id
JOIN Users d
    ON t.driver_id = d.users_id
WHERE c.banned = 'No'
    AND d.banned = 'No'
    AND t.request_at BETWEEN '2013-10-01' AND '2013-10-03'
GROUP BY t.request_at;