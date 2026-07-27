"""Task 4: test like-count formatting."""

from instahelpers import format_likes


for likes in (999, 1_200, 1_500_000):
    print(f"{likes}: {format_likes(likes)}")
