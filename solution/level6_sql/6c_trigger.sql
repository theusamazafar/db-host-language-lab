-- Exercise 6c: a trigger that logs every new loan
USE LibraryDB;
GO
IF OBJECT_ID('dbo.LoanLog') IS NULL
CREATE TABLE dbo.LoanLog (
    LogID    INT IDENTITY PRIMARY KEY,
    LoanID   INT NOT NULL,
    MemberID INT NOT NULL,
    BookID   INT NOT NULL,
    LoggedAt DATETIME2 NOT NULL DEFAULT SYSDATETIME()
);
GO
CREATE OR ALTER TRIGGER dbo.trg_Loans_Insert
ON dbo.Loans
AFTER INSERT
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO dbo.LoanLog (LoanID, MemberID, BookID)
    SELECT LoanID, MemberID, BookID FROM inserted;
END;
GO
