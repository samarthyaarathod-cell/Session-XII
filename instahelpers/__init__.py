"""Instagram-style display helpers."""


def format_likes(count):
    """Format a non-negative like count using K and M suffixes."""
    if count >= 1_000_000:
        return f"{count / 1_000_000:.1f}M"
    if count >= 1_000:
        return f"{count / 1_000:.1f}K"
    return str(count)
