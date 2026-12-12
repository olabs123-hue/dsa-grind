-- ======================================
-- LeetCode Problem: second highest salary
-- Language: SQL (generic)
-- Link: https://leetcode.com/problems/second-highest-salary/
-- Synced by: LinkCode
-- Date: 12/12/2026, 9:15:18 AM
-- ======================================


SELECT MAX(salary) AS SecondHighestSalary
FROM Employee
WHERE salary < (
    SELECT MAX(salary)
    FROM Employee
);