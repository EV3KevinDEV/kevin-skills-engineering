# Procurement record

Look up the exact regional product and maker first. Use current documentation and a dated offer. For configurable products such as MISUMI or igus, regenerate after choosing every option. For McMaster-Carr or Grainger, keep the supplier identifier even if the maker is unknown. Never infer an OEM from a family photo. Check distributor matching suggestions at DigiKey, Mouser or RS against maker documents and verify packaging. Look for per-part drawings at AutomationDirect.

Capture only relevant fields in a usable BOM. One row per configuration and alternate, grouped by assembly revision. Preserve separate offers and original units.

```csv
assembly_rev,line,maker,mpn,options,qty_per,spares,usable_stock,required,seller,sku,region,offer_date,expiry,currency,price_basis,price,moq,multiple,order_qty,freight,tax,confirmed_qty,arrival,lifecycle,doc_rev,source,alternate,qualification,open_issue
```

Net demand is the nonnegative difference between build demand plus spares and usable unreserved stock. For positive demand round up to the order multiple after applying the minimum. Verify whether supplier multiples apply from zero or after the minimum. For increments I after minimum M and positive net demand N use M + I × ceil(max(0, N − M) / I). Bypass zero-stock or zero-origin calculators if incompatible. Check delivered cost per required good unit and show surplus separately. Mark missing amounts unknown. Count each physical lot once.

For alternates compare ratings at actual conditions, tolerance, envelope, connector, pinout, software behavior, process, support and end-of-life risks. Record deviations, requalification cost, sample plan and who accepts exceptions. Check model availability and rights separately. Request a dated quote through an authorized channel if public data cannot support the decision.
