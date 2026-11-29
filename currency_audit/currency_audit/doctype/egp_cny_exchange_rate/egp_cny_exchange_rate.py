# Copyright (c) 2026, Omar Sabry and contributors
# For license information, please see license.txt

from frappe.model.document import Document


class EGPCNYExchangeRate(Document):
	"""One row per day's EGP->CNY market rate (1 EGP = `rate` CNY), derived from the
	provider's USD-based quotes as USDCNY / USDEGP (currency_audit.market_rate_fetcher).
	Created via the 60-day backfill or the daily 9am job; one row per calendar date,
	enforced by the deterministic autoname (EGP-CNY-<date>), so a concurrent duplicate
	insert hits the primary key (see market_rate_fetcher.store_rate). No deletion policy
	for now — kept indefinitely."""
