def already_exists(title):

    url = f"{WP_URL}/wp-json/wp/v2/posts?per_page=100"

    posts = wp_request(url)

    for post in posts:
        existing = html.unescape(
            post.get("title", {}).get("rendered", "")
        ).strip().lower()

        if existing == title.strip().lower():
            print("Duplicate skipped:", title)
            return True

    return False
