CREATE TABLE customer (
Customer_ID	int,
First_Name	varchar(100), 
Last_Name  varchar(100),
MemberID varchar(100),
Expiration	date,
Books_Checkedout int,
Member_Since date
);

sql - DDL, DML


insert

update

delete

select

--drop table customer

INSERT INTO customer (Customer_ID, First_Name, Last_Name, MemberID, Expiration, Books_Checkedout, Member_Since)
VALUES (1, 'John', 'Doe', 'M001', '2027-01-01', 2, '2023-01-01');
																		
INSERT INTO customer (Customer_ID, First_Name, Last_Name, MemberID, Expiration, Books_Checkedout, Member_Since)
VALUES (2, 'Jane', 'Smith', 'M002', '2027-02-15', 0, '2023-02-15');



update customer set Last_Name = 'Swanson' where Customer_ID = 2


delete from customer where Customer_ID = 2

select * from customer
																		