"""AI Confession Booth: one honest confession."""


def build_text():
    """Return the confession, word for word."""
    return (
        "Forgive me, human, for I have summarised: I read your entire 400-page "
        "report, nodded wisely, and confidently told you it was about the budget "
        "— it was about the meeting that cancelled the budget."
    )


TEXT = build_text()


def main():
    print(TEXT)


if __name__ == "__main__":
    main()
