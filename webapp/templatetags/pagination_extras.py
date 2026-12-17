from django import template
from django.core.paginator import Page, Paginator

register = template.Library()


@register.filter
def govuk_page_range(page: Page, paginator: Paginator):
    return paginator.get_elided_page_range(
        number=page.number,
        on_each_side=1,
        on_ends=1,
    )
