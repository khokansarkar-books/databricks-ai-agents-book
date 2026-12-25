-- Building AI Agents on Databricks (January 2027 edition)
-- 24.3 The pipeline
-- As printed in the book. See ERRATA.md for corrections.

CREATE OR REFRESH STREAMING TABLE ap.invoices.extracted AS
SELECT
  path, received_at, doc_type,
  ai_extract(
    parsed,
    '{
      "supplier_name":   {"type": "string", "description": "Legal name of the company issuing the invoice"},
      "supplier_vat_id": {"type": "string", "description": "Supplier VAT or tax registration number"},
      "invoice_number":  {"type": "string", "description": "The supplier invoice or credit note number"},
      "invoice_date":    {"type": "string", "description": "Issue date in YYYY-MM-DD format"},
      "po_number":       {"type": "string", "description": "Our purchase order number, usually starting PO-"},
      "currency":        {"type": "enum", "enum": ["EUR", "GBP", "USD", "SEK"]},
      "subtotal":        {"type": "number", "description": "Total before tax"},
      "tax_amount":      {"type": "number", "description": "Total tax"},
      "total_amount":    {"type": "number", "description": "Amount due including tax; negative for credit notes"},
      "iban":            {"type": "string", "description": "Bank account for payment, if printed"},
      "line_items": {
        "type": "array",
        "items": {
          "description": {"type": "string"},
          "quantity":    {"type": "number"},
          "unit_price":  {"type": "number"},
          "line_total":  {"type": "number"}
        }
      }
    }',
    map(
      'version', '2.1',
      'mode', 'precision',
      'enableCitations', 'true',
      'enableConfidenceScores', 'true',
      'instructions', 'Each document is a supplier invoice or credit note sent to an online clothing retailer. Extract values exactly as printed; do not calculate missing values.'
    )
  ) AS extraction
FROM STREAM ap.invoices.classified
WHERE doc_type IN ('invoice', 'credit_note');
