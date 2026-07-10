from django import template

register = template.Library()


@register.filter
def status_class(value):
    value = str(value).lower().strip().replace(" ", "-")
    return value.replace("_", "-")


@register.filter
def initials(value):
    """Return initials for a two-word display name."""
    words = str(value).split()
    return "".join(word[:1] for word in words[:2]).upper()
