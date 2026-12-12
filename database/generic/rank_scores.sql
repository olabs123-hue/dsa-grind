-- ======================================
-- LeetCode Problem: rank scores
-- Language: SQL (generic)
-- Link: https://leetcode.com/problems/rank-scores/
-- Synced by: LinkCode
-- Date: 12/12/2026, 11:23:31 AM
-- ======================================


# Write your MySQL query statement below
SELECT
    score,
    DENSE_RANK() OVER (ORDER BY score DESC) AS `rank`
FROM Scores
ORDER BY score DESC;