-- Building AI Agents on Databricks (January 2027 edition)
-- 2.7 Hands-on: set up the book's workspace — Step 5 — Call a model from SQL
-- As printed in the book. See ERRATA.md for corrections.

SELECT order_id, status,
       ai_query('<chat endpoint name>',
                CONCAT('Write one friendly sentence telling a customer their order is ', status, '.')) AS message
FROM handbook.support.orders;
