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
 (N'Chen Mei-Ling',  '05-272-0411', N'Information Management', 'mlchen@ccu.edu.tw'),
 (N'Lin Wei-Ting',   '05-272-0412', N'Information Management', 'wtlin@ccu.edu.tw'),
 (N'Wang Chih-Hao',  '05-272-0520', N'Accounting',             'chwang@ccu.edu.tw'),
 (N'Huang Ya-Wen',   '05-272-0631', N'Finance',                'ywhuang@ccu.edu.tw'),
 (N'Lee Jun-Kai',    '05-272-0745', N'Computer Science',       'jklee@ccu.edu.tw'),
 (N'Chang Hsin-Yi',  '05-272-0858', N'Library',                'hychang@ccu.edu.tw'),
 (N'Wu Tsung-Han',   '05-272-0962', N'Information Management', 'thwu@ccu.edu.tw'),
 (N'Tsai Pei-Shan',  '05-272-1073', N'Student Affairs',        'pstsai@ccu.edu.tw');
GO

SELECT * FROM dbo.Contacts;
GO
