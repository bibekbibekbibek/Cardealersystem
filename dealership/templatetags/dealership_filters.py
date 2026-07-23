from django import template

register = template.Library()


@register.filter
def currency(value):
    """Format a number as GBP currency."""
    try:
        return f"£{float(value):,.2f}"
    except (ValueError, TypeError):
        return value
