from django import template

register = template.Library()


@register.filter
def splitlines_clean(value):
    if not value:
        return []
    out = []
    for raw in str(value).splitlines():
        line = raw.strip().lstrip("-•* ").strip()
        if line:
            out.append(line)
    return out
