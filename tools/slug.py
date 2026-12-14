"""Helpers for turning titles into URL-friendly slugs."""

from slugify import slugify


def slugify_title(title: str) -> str:
    """Return a lowercase, hyphen-separated slug for ``title``."""
    return slugify(title)
