/* ============================================================
   Lab database 2: Library system
   Run this whole file in SQL Server Management Studio (F5).
   ============================================================ */
IF DB_ID('LibraryDB') IS NULL
    CREATE DATABASE LibraryDB;
GO

USE LibraryDB;
GO

IF OBJECT_ID('dbo.LoanLog', 'U') IS NOT NULL DROP TABLE dbo.LoanLog;
IF OBJECT_ID('dbo.vw_OverdueLoans', 'V') IS NOT NULL DROP VIEW dbo.vw_OverdueLoans;
IF OBJECT_ID('dbo.sp_AddBook', 'P') IS NOT NULL DROP PROCEDURE dbo.sp_AddBook;
IF OBJECT_ID('dbo.Loans', 'U')   IS NOT NULL DROP TABLE dbo.Loans;
IF OBJECT_ID('dbo.Books', 'U')   IS NOT NULL DROP TABLE dbo.Books;
IF OBJECT_ID('dbo.Members', 'U') IS NOT NULL DROP TABLE dbo.Members;
GO

CREATE TABLE dbo.Members (
    MemberID  INT           PRIMARY KEY,
    Name      NVARCHAR(50)  NOT NULL,
    Email     VARCHAR(100)  NULL
);

CREATE TABLE dbo.Books (
    BookID     INT            PRIMARY KEY,
    Title      NVARCHAR(100)  NOT NULL,
    Author     NVARCHAR(60)   NOT NULL,
    Copies     INT            NOT NULL CHECK (Copies >= 0),
    Available  INT            NOT NULL CHECK (Available >= 0),
    CONSTRAINT CK_Books_Available CHECK (Available <= Copies)
);

CREATE TABLE dbo.Loans (
    LoanID      INT IDENTITY(1,1) PRIMARY KEY,
    BookID      INT  NOT NULL REFERENCES dbo.Books(BookID),
    MemberID    INT  NOT NULL REFERENCES dbo.Members(MemberID),
    LoanDate    DATE NOT NULL DEFAULT CAST(GETDATE() AS DATE),
    DueDate     DATE NOT NULL,
    ReturnDate  DATE NULL
);
GO

INSERT INTO dbo.Members (MemberID, Name, Email) VALUES
 (1001, N'Tom',              'tom@ccu.edu.tw'),
 (1002, N'John',             'john@ccu.edu.tw'),
 (1003, N'David',            'david@ccu.edu.tw');

INSERT INTO dbo.Books (BookID, Title, Author, Copies, Available) VALUES
 (1, N'Database System Concepts',          N'Silberschatz', 3, 3),
 (2, N'Fundamentals of Database Systems',  N'Elmasri',      2, 2),
 (3, N'SQL Server Programming',            N'Ben-Gan',      1, 1),
 (4, N'Python Crash Course',               N'Matthes',      2, 2),
 (5, N'Flask Web Development',             N'Grinberg',     1, 1);

/* One overdue loan so the "overdue" exercise has data */
INSERT INTO dbo.Loans (BookID, MemberID, LoanDate, DueDate) VALUES
 (2, 1003, DATEADD(DAY, -30, CAST(GETDATE() AS DATE)), DATEADD(DAY, -16, CAST(GETDATE() AS DATE)));
UPDATE dbo.Books SET Available = Available - 1 WHERE BookID = 2;
GO

/* ------------------------------------------------------------
   Stored procedure: borrow a book
   Rules: member and book must exist, a copy must be available,
          a member may hold at most 3 books, loan period 14 days.
   Returns one row: Success (1/0), Message
   ------------------------------------------------------------ */
CREATE OR ALTER PROCEDURE dbo.sp_BorrowBook
    @MemberID INT,
    @BookID   INT
AS
BEGIN
    SET NOCOUNT ON;

    IF NOT EXISTS (SELECT 1 FROM dbo.Members WHERE MemberID = @MemberID)
    BEGIN
        SELECT 0 AS Success, N'Member does not exist.' AS Message;
        RETURN;
    END

    IF NOT EXISTS (SELECT 1 FROM dbo.Books WHERE BookID = @BookID)
    BEGIN
        SELECT 0 AS Success, N'Book does not exist.' AS Message;
        RETURN;
    END

    IF (SELECT COUNT(*) FROM dbo.Loans
        WHERE MemberID = @MemberID AND ReturnDate IS NULL) >= 3
    BEGIN
        SELECT 0 AS Success, N'Member already holds 3 books.' AS Message;
        RETURN;
    END

    BEGIN TRY
        BEGIN TRANSACTION;

        UPDATE dbo.Books
        SET Available = Available - 1
        WHERE BookID = @BookID AND Available > 0;

        IF @@ROWCOUNT = 0
        BEGIN
            ROLLBACK TRANSACTION;
            SELECT 0 AS Success, N'No copy available.' AS Message;
            RETURN;
        END

        INSERT INTO dbo.Loans (BookID, MemberID, DueDate)
        VALUES (@BookID, @MemberID, DATEADD(DAY, 14, CAST(GETDATE() AS DATE)));

        COMMIT TRANSACTION;
        SELECT 1 AS Success, N'Borrowed. Due in 14 days.' AS Message;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
        SELECT 0 AS Success, ERROR_MESSAGE() AS Message;
    END CATCH
END
GO

/* ------------------------------------------------------------
   Stored procedure: return a book
   Returns one row: Success (1/0), Message
   ------------------------------------------------------------ */
CREATE OR ALTER PROCEDURE dbo.sp_ReturnBook
    @LoanID INT
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @BookID INT;
    SELECT @BookID = BookID FROM dbo.Loans
    WHERE LoanID = @LoanID AND ReturnDate IS NULL;

    IF @BookID IS NULL
    BEGIN
        SELECT 0 AS Success, N'No open loan with this ID.' AS Message;
        RETURN;
    END

    BEGIN TRY
        BEGIN TRANSACTION;
        UPDATE dbo.Loans SET ReturnDate = CAST(GETDATE() AS DATE) WHERE LoanID = @LoanID;
        UPDATE dbo.Books SET Available = Available + 1 WHERE BookID = @BookID;
        COMMIT TRANSACTION;
        SELECT 1 AS Success, N'Book returned.' AS Message;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
        SELECT 0 AS Success, ERROR_MESSAGE() AS Message;
    END CATCH
END
GO

SELECT * FROM dbo.Books;
SELECT * FROM dbo.Loans;
GO

/* Optional test in SSMS (select the two lines and press F5):
   EXEC dbo.sp_BorrowBook @MemberID = 1001, @BookID = 3;
   EXEC dbo.sp_BorrowBook @MemberID = 1002, @BookID = 3;   -- No copy available.
   Run this whole file again afterwards to reset the data. */
