/* ============================================================
   Lab database 1: Telephone directory
   Run this whole file in SQL Server Management Studio (F5).
   ============================================================ */
IF DB_ID('PhoneBookDB') IS NULL
    CREATE DATABASE PhoneBookDB;
GO

USE PhoneBookDB;
GO

IF OBJECT_ID('dbo.Contacts', 'U') IS NOT NULL
    DROP TABLE dbo.Contacts;
GO

CREATE TABLE dbo.Contacts (
    ContactID   INT IDENTITY(1,1) PRIMARY KEY,
    Name        NVARCHAR(50)  NOT NULL,
    Phone       VARCHAR(20)   NOT NULL UNIQUE,
    Department  NVARCHAR(50)  NULL,
    Email       VARCHAR(100)  NULL
);
GO

INSERT INTO dbo.Contacts (Name, Phone, Department, Email) VALUES
 (N'Tom',              '05-272-0411', N'Information Management', 'tom@ccu.edu.tw'),
 (N'John',             '05-272-0412', N'Information Management', 'john@ccu.edu.tw'),
 (N'David',            '05-272-0520', N'Accounting',             'david@ccu.edu.tw'),
 (N'Mary',             '05-272-0631', N'Finance',                'mary@ccu.edu.tw'),
 (N'Anna',             '05-272-0745', N'Computer Science',       'anna@ccu.edu.tw'),
 (N'Daniel',           '05-272-0858', N'Library',                'daniel@ccu.edu.tw'),
 (N'Emma',             '05-272-0962', N'Information Management', 'emma@ccu.edu.tw'),
 (N'Peter',            '05-272-1073', N'Student Affairs',        'peter@ccu.edu.tw');
GO

SELECT * FROM dbo.Contacts;
GO
