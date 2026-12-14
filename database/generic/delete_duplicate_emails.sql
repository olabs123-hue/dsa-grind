-- ======================================
-- LeetCode Problem: delete duplicate emails
-- Language: SQL (generic)
-- Link: https://leetcode.com/problems/delete-duplicate-emails/
-- Synced by: LinkCode
-- Date: 12/14/2026, 7:39:38 PM
-- ======================================


# Write your MySQL query statement below
DELETE p1
FROM Person p1
JOIN Person p2
    ON p1.email = p2.email
    AND p1.id > p2.id;