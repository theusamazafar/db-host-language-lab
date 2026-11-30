-- Exercise 6b: a stored procedure that adds a book
-- Rules: Copies must be at least 1; the same Title + Author must not exist.
-- Return one row: Success, Message, BookID.
USE LibraryDB;
GO
CREATE OR ALTER PROCEDURE dbo.sp_AddBook
    @Title NVARCHAR(100), @Author NVARCHAR(60), @Copies INT
AS
BEGIN
    SET NOCOUNT ON;
    IF @Copies < 1
    BEGIN SELECT 0 AS Success, N'Copies must be at least 1.' AS Message, NULL AS BookID; RETURN; END
    IF EXISTS (SELECT 1 FROM dbo.Books WHERE Title = @Title AND Author = @Author)
    BEGIN SELECT 0 AS Success, N'This book already exists.' AS Message, NULL AS BookID; RETURN; END
    BEGIN TRANSACTION;
    DECLARE @BookID INT = (SELECT ISNULL(MAX(BookID), 0) + 1 FROM dbo.Books WITH (UPDLOCK, HOLDLOCK));
    INSERT INTO dbo.Books (BookID, Title, Author, Copies, Available)
    VALUES (@BookID, @Title, @Author, @Copies, @Copies);
    COMMIT TRANSACTION;
    SELECT 1 AS Success, N'Book added.' AS Message, @BookID AS BookID;
END;
GO
