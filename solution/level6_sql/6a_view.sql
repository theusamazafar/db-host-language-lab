-- Exercise 6a: a view of overdue loans
-- Run: SQL Server panel > New Query > paste > Ctrl+Shift+E
--  or: sqlcmd -S db -U sa -P "$DB_PASSWORD" -C -i 6a_view.sql
USE LibraryDB;
GO
CREATE OR ALTER VIEW dbo.vw_OverdueLoans AS
SELECT L.LoanID, M.Name, M.Email, B.Title, L.DueDate,
       DATEDIFF(DAY, L.DueDate, GETDATE()) AS DaysLate
FROM dbo.Loans L
JOIN dbo.Members M ON M.MemberID = L.MemberID
JOIN dbo.Books   B ON B.BookID   = L.BookID
WHERE L.ReturnDate IS NULL AND L.DueDate < CAST(GETDATE() AS DATE);
GO
