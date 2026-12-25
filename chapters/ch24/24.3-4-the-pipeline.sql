-- Building AI Agents on Databricks (January 2027 edition)
-- 24.3 The pipeline
-- As printed in the book. See ERRATA.md for corrections.

CREATE OR REFRESH MATERIALIZED VIEW ap.invoices.headers AS
SELECT
  path, received_at, doc_type,
  extraction:response:supplier_name:value::string     AS supplier_name,
  extraction:response:supplier_vat_id:value::string   AS supplier_vat_id,
  extraction:response:invoice_number:value::string    AS invoice_number,
  try_to_date(extraction:response:invoice_date:value::string) AS invoice_date,
  extraction:response:po_number:value::string         AS po_number,
  extraction:response:currency:value::string          AS currency,
  extraction:response:subtotal:value::decimal(18,2)   AS subtotal,
  extraction:response:tax_amount:value::decimal(18,2) AS tax_amount,
  extraction:response:total_amount:value::decimal(18,2) AS total_amount,
  extraction:response:iban:value::string              AS iban,
  least(
    extraction:response:supplier_vat_id:confidence_score::double,
    extraction:response:invoice_number:confidence_score::double,
    extraction:response:total_amount:confidence_score::double,
    extraction:response:po_number:confidence_score::double
  ) AS min_key_confidence,
  extraction:error_message::string AS extraction_error
FROM ap.invoices.extracted;
