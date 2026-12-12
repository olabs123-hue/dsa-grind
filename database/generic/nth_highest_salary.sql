-- ======================================
-- LeetCode Problem: nth highest salary
-- Language: SQL (generic)
-- Link: https://leetcode.com/problems/nth-highest-salary/
-- Synced by: LinkCode
-- Date: 12/12/2026, 9:32:18 AM
-- ======================================


CREATE FUNCTION getNthHighestSalary(N INT) RETURNS INT
BEGIN
    SET N = N - 1;

    RETURN (
        SELECT DISTINCT salary
        FROM Employee
        ORDER BY salary DESC
        LIMIT 1 OFFSET N
    );
END