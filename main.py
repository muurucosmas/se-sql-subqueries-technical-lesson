import sqlite3
import pandas as pd
conn = sqlite3.connect('data.sqlite')
q = """
SELECT lastName,firstName,officeCode
FROM employees
JOIN offices
USING(officeCode)
WHERE country = "USA"
"""
print(pd.read_sql(q,conn))

p = """
SELECT lastName,firstName,officeCode
FROM employees
WHERE officeCode IN(
SELECT officeCode FROM 
offices 
WHERE country = "USA"
)
;
"""
print(pd.read_sql(p,conn))

c = """
SELECT lastName,firstName,officeCode
FROM employees
WHERE officeCode IN(
SELECT officeCode FROM 
offices 
JOIN employees
USING(officeCode)
GROUP BY 1
HAVING COUNT(employeeNumber) >= 5
)
;
"""
print(pd.read_sql(c,conn))


e = """
SELECT AVG(customerAvgPayment) AS averagePayment FROM(
SELECT AVG(amount) AS customerAvgPayment
FROM payments
JOIN customers
USING(customerNumber)
GROUP BY customerNumber
)
;
"""
print(pd.read_sql(e,conn))

f = """
SELECT lastName,firstName,employeeNumber 
FROM employees
WHERE employeeNumber IN(
SELECT salesRepEmployeeNumber
FROM customers
WHERE country = "USA"
)
"""
print(pd.read_sql(f,conn))