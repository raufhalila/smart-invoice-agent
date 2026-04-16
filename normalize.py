"""This file was created with AI assistance."""

import re
from datetime import datetime


DATE_FORMATS = [
    "%Y-%m-%d",
    "%d/%m/%Y",
    "%m/%d/%Y",
    "%d-%m-%Y",
    "%Y-%m-%d %H:%M:%S",
    "%m/%d/%Y %I:%M:%S %p",
    "%B %d, %Y",
    "%b %d, %Y",
]
PAYMENT_METHODS = {
    "Visa": ["visa"],
    "Mastercard": ["mastercard", "master card"],
    "Cash": ["cash"],
    "ACH": ["ach"],
    "PayPal": ["paypal"],
    "Amex": ["amex", "american express"],
}
CURRENCY_SYMBOLS = {
    "$": "USD",
    "\u20ac": "EUR",
    "\u00a3": "GBP",
}


def normalize_store(value):
    return str(value).strip() if value else None


def normalize_date(value):
    if not value:
        return None

    value = str(value).strip()

    for date_format in DATE_FORMATS:
        try:
            return datetime.strptime(value, date_format).strftime("%Y-%m-%d")
        except ValueError:
            pass

    return value


def normalize_total(value):
    if not value:
        return None

    value = str(value).strip().replace(",", ".")
    match = re.search(r"\d+(?:\.\d{1,2})?", value)

    if not match:
        return None

    return f"{float(match.group()):.2f}"


def normalize_receipt_number(value):
    return str(value).strip() if value else None


def normalize_payment_method(value):
    if not value:
        return "Unknown"

    value = str(value).strip().lower()

    for label, words in PAYMENT_METHODS.items():
        if any(word in value for word in words):
            return label

    return "Unknown"


def normalize_currency(value, total_value=None):
    if value:
        value = str(value).strip().upper()

        if value in ["USD", "EUR", "GBP"]:
            return value

        for symbol, code in CURRENCY_SYMBOLS.items():
            if symbol in value:
                return code

    if total_value:
        total_value = str(total_value)

        for symbol, code in CURRENCY_SYMBOLS.items():
            if symbol in total_value:
                return code

    return "Unknown"


def normalize_data(data):
    total = data.get("total")
    currency = data.get("currency")

    return {
        "store": normalize_store(data.get("store")),
        "date": normalize_date(data.get("date")),
        "total": normalize_total(total),
        "receipt_number": normalize_receipt_number(data.get("receipt_number")),
        "payment_method": normalize_payment_method(data.get("payment_method")),
        "currency": normalize_currency(currency, total),
    }
