-- ======================================
-- LeetCode Problem: combine two tables
-- Language: SQL (generic)
-- Link: https://leetcode.com/problems/combine-two-tables/
-- Synced by: LinkCode
-- Date: 12/12/2026, 1:42:34 AM
-- ======================================


SELECT
    firstName,
    lastName,
    city,
    state
FROM Person
LEFT JOIN Address
USING (personId);