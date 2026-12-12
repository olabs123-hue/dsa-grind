-- ======================================
-- LeetCode Problem: consecutive numbers
-- Language: SQL (generic)
-- Link: https://leetcode.com/problems/consecutive-numbers/
-- Synced by: LinkCode
-- Date: 12/12/2026, 4:16:42 PM
-- ======================================


SELECT DISTINCT l1.num AS ConsecutiveNums
FROM Logs l1
JOIN Logs l2 ON l1.id = l2.id - 1
JOIN Logs l3 ON l2.id = l3.id - 1
WHERE l1.num = l2.num
AND l2.num = l3.num;