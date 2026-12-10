# Industrial Catalog Benchmarks — Open Synthetic BMEcat 2005 & DATANORM 4/5 Test Fixtures

100% synthetic, CC0-licensed benchmark specifications, SHA-256 checksums, and standalone Python verification scripts for testing **BMEcat 2005 XML** and **DATANORM 4/5** parsers, converters, and two-period catalog comparators.

> **Disclaimer & Scope:** Maintained by the engineers behind [Pimboard](https://pimboard.com/en/benchmarks) (Heberey LLC). Contains **zero** proprietary commercial supplier catalogs. These fixtures do not constitute official BME, ETIM, or ECLASS XSD certification suites and measure only the explicitly documented synthetic scenarios (`RULE_VERSION 2026.12.2`).

## Benchmark Suites (18 SHA-256 Verified Artifacts)

1. **`PB-RES-001` — Two-Period Industrial Catalog Comparison**
   - 25 frozen edge cases (17 core + 8 holdout): packaging-factor shifts (`NO_CU_PER_OU`), content-unit changes (`PCE -> MTR`), price-quantity changes, territory shifts (`DE -> AT`), 4-decimal sub-cent pricing (`0.0125 -> 0.0130`), leading-zero SKU separation (`0010` vs. `10`), dual-tier updates (`LOWER_BOUND`), cross-supplier guardrails, and `T_UPDATE_PRICES` delta vs. full snapshot isolation.
   - Results: Naive VLOOKUP/float (`5/25`), normalized Excel/Power Query (`22/25`), deterministic context-normalized engine (`25/25`). 5-repeat Linux Docker (`1 CPU / 768 MiB`) engine timing up to 25,000 SKUs/catalog (`7.717 s` median, `270.7 MiB` peak RSS).
   - Reports: [English (`PB-RES-001`)](https://pimboard.com/en/benchmarks/pb-res-001) · [Deutsch (`PB-RES-001`)](https://pimboard.com/de/benchmarks/pb-res-001)

2. **`PB-RES-002` — DATANORM 4/5 Encoding, Multi-File ZIPs & Price Scaling**
   - Synthetic DOS CP850 fixture (`datanorm4-cp850.001`, byte `0x81` = `ü`), split multi-file ZIP (`DATANORM.001` + `.002`), reversed archive order ZIP, mixed-supplier ZIP (`archive_mixed_suppliers` rejection), and DATANORM 5 bare-integer price ambiguity (`ambiguous_datanorm5_price_scale`).
   - Reports: [English (`PB-RES-002`)](https://pimboard.com/en/benchmarks/pb-res-002) · [Deutsch (`PB-RES-002`)](https://pimboard.com/de/benchmarks/pb-res-002)

3. **`PB-RES-003` — BMEcat 2005 to CSV & Multi-Sheet XLSX Data Retention**
   - Ground-truth synthetic BMEcat 2005 XML (`rich-bmecat2005-ground-truth.xml`) testing 18 structured dimensions (`BUYER_PID`, `CONTENT_UNIT`, `TERRITORY`, tiered pricing, multilingual `deu`/`eng`, ETIM-10.0 features, media references, leading-zero GTIN/SKU strings, and OOXML `<f>` formula-injection safety).
   - Reports: [English (`PB-RES-003`)](https://pimboard.com/en/benchmarks/pb-res-003) · [Deutsch (`PB-RES-003`)](https://pimboard.com/de/benchmarks/pb-res-003)

## Download & Checksum Verification

Official hosted fixture archive & SHA-256 manifest: https://pimboard.com/benchmarks/SHA256SUMS.txt

See `SHA256SUMS.txt` and `verify_benchmarks.py` in this repository to download and verify all 18 synthetic benchmark artifacts independently using Python 3.9+ stdlib only.

## Kurzbeschreibung (Deutsch)

Dieses öffentliche Repository dokumentiert 18 vollständig synthetische, CC0-lizenzierte Testdateien und Rohmessdaten für **BMEcat 2005** und **DATANORM 4/5** (keine realen Lieferantendaten, kein offizieller BME-/ETIM-Zertifizierungsanspruch). Vollständige deutschsprachige Studienberichte: https://pimboard.com/de/benchmarks.
