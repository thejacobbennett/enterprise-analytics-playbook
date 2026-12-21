-- Jacob Bennett - Enterprise Analytics Playbook
-- Duplicate dimension keys (expected no rows)
SELECT AccountKey, COUNT(*) AS KeyCount FROM Account GROUP BY AccountKey HAVING COUNT(*) > 1;
-- Unmapped ledger amounts (expected no rows in base fixture)
SELECT l.AccountKey, SUM(l.Amount) AS UnmappedAmount
FROM Ledger l LEFT JOIN Account a ON l.AccountKey = a.AccountKey
WHERE a.AccountKey IS NULL GROUP BY l.AccountKey;
-- Scenario/account classification totals; compare with DAX
SELECT l.Scenario, a.Category, SUM(l.Amount) AS TotalAmount
FROM Ledger l JOIN Account a ON l.AccountKey = a.AccountKey
GROUP BY l.Scenario, a.Category ORDER BY l.Scenario, a.Category;
