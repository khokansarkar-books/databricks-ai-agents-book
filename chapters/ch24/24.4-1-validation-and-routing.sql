-- Building AI Agents on Databricks (January 2027 edition)
-- 24.4 Validation and routing
-- As printed in the book. See ERRATA.md for corrections.

CREATE OR REFRESH MATERIALIZED VIEW ap.invoices.routed AS
WITH checks AS (
  SELECT
    h.*,
    h.min_key_confidence >= 0.90                                     AS ok_confidence,
    abs(h.subtotal + h.tax_amount - h.total_amount) <= 0.01          AS ok_totals,
    s.supplier_id IS NOT NULL                                        AS ok_supplier,
    po.po_number IS NOT NULL
      AND abs(h.subtotal - po.amount) <= 0.02 * po.amount            AS ok_po,
    NOT EXISTS (
      SELECT 1 FROM ap.invoices.posted p
      WHERE p.supplier_id = s.supplier_id AND p.invoice_number = h.invoice_number
    )                                                                AS ok_not_duplicate,
    h.iban IS NULL OR h.iban = s.iban                                AS ok_bank_details
  FROM ap.invoices.headers h
  LEFT JOIN erp.master.suppliers s   ON s.vat_id = h.supplier_vat_id
  LEFT JOIN erp.purchasing.orders po ON po.po_number = h.po_number
  WHERE h.extraction_error IS NULL
)
SELECT *,
  CASE
    WHEN NOT ok_bank_details  THEN 'review_two_person'
    WHEN NOT ok_not_duplicate THEN 'hold_duplicate'
    WHEN ok_confidence AND ok_totals AND ok_supplier AND ok_po THEN 'ready'
    ELSE 'review'
  END AS route
FROM checks;
