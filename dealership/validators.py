import re
from django.core.exceptions import ValidationError


UK_POSTCODE_REGEX = re.compile(
    r'^[A-Z]{1,2}\d[A-Z\d]?\s?\d[A-Z]{2}$',
    re.IGNORECASE,
)


def validate_uk_phone(value):
    """Validate UK phone number format."""
    compact = re.sub(r'[\s\-()]', '', value.strip())
    if not re.match(r'^(\+44|0)\d{9,11}$', compact):
        raise ValidationError(
            'Enter a valid UK phone number (e.g. 07123 456789 or +44 7123 456789).'
        )
    return value.strip()


def validate_uk_postcode(value):
    """Validate UK postcode format."""
    normalised = value.strip().upper()
    if not UK_POSTCODE_REGEX.match(normalised):
        raise ValidationError(
            'Enter a valid UK postcode (e.g. SW1A 1AA or M1 1AE).'
        )
    return normalised
