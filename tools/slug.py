"""Helpers for turning titles into URL slugs."""

from slugify import slugify


def slugify_title(title: str) -> str:
    """Return a lowercase, hyphen-separated URL slug for ``title``."""
    return slugify(title)
