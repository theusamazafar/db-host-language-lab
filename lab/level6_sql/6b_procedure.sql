-- Exercise 6b: a stored procedure that adds a book
-- Rules: Copies must be at least 1; the same Title + Author must not exist.
-- Return one row: Success, Message, BookID.
USE LibraryDB;
GO
-- write CREATE OR ALTER PROCEDURE dbo.sp_AddBook @Title NVARCHAR(100), @Author NVARCHAR(60), @Copies INT AS ...
GO
