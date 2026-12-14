-- ======================================
-- LeetCode Problem: rising temperature
-- Language: SQL (generic)
-- Link: https://leetcode.com/problems/rising-temperature/
-- Synced by: LinkCode
-- Date: 12/14/2026, 9:11:38 PM
-- ======================================


# Write your MySQL query statement below
SELECT w1.id
FROM Weather w1
JOIN Weather w2
    ON DATEDIFF(w1.recordDate, w2.recordDate) = 1
WHERE w1.temperature > w2.temperature;