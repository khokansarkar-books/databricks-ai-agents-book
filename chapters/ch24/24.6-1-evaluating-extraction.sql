-- Building AI Agents on Databricks (January 2027 edition)
-- 24.6 Evaluating extraction
-- As printed in the book. See ERRATA.md for corrections.

SELECT
  CASE
    WHEN confidence < 0.70 THEN '0.50-0.70'
    WHEN confidence < 0.80 THEN '0.70-0.80'
    WHEN confidence < 0.90 THEN '0.80-0.90'
    WHEN confidence < 0.95 THEN '0.90-0.95'
    ELSE '0.95-1.00'
  END AS band,
  COUNT(*) AS fields,
  AVG(CASE WHEN extracted_value = corrected_value THEN 1.0 ELSE 0.0 END) AS accuracy
FROM ap.invoices.field_reviews        -- corrections plus confirmed fields from sampled invoices
WHERE field IN ('total_amount', 'invoice_number', 'supplier_vat_id', 'po_number')
GROUP BY 1
ORDER BY 1;
