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
 (N'Emily Johnson',  '05-272-0411', N'Information Management', 'ejohnson@ccu.edu.tw'),
 (N'Michael Anderson', '05-272-0412', N'Information Management', 'manderson@ccu.edu.tw'),
 (N'Sarah Williams', '05-272-0520', N'Accounting',             'swilliams@ccu.edu.tw'),
 (N'David Brown',    '05-272-0631', N'Finance',                'dbrown@ccu.edu.tw'),
 (N'Jessica Taylor', '05-272-0745', N'Computer Science',       'jtaylor@ccu.edu.tw'),
 (N'James Wilson',   '05-272-0858', N'Library',                'jwilson@ccu.edu.tw'),
 (N'Olivia Martin',  '05-272-0962', N'Information Management', 'omartin@ccu.edu.tw'),
 (N'Daniel Clark',   '05-272-1073', N'Student Affairs',        'dclark@ccu.edu.tw');
GO

SELECT * FROM dbo.Contacts;
GO
