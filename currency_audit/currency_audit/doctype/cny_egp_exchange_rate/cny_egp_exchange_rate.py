# Copyright (c) 2026, Omar Sabry and contributors
# For license information, please see license.txt

from frappe.model.document import Document


class CNYEGPExchangeRate(Document):
	"""One row per day's CNY->EGP market rate (1 CNY = `rate` EGP), derived from the
	provider's USD-based quotes as USDEGP / USDCNY (currency_audit.market_rate_fetcher).
	Created via the 60-day backfill or the daily 9am job; one row per calendar date,
	enforced by the deterministic autoname (CNY-EGP-<date>), so a concurrent duplicate
	insert hits the primary key (see market_rate_fetcher.store_rate). No deletion policy
	for now — kept indefinitely."""
