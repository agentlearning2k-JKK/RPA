from playwright.sync_api import sync_playwright, TimeoutError

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            page.goto("https://www.cricbuzz.com/cricket-match/live-scores", wait_until="domcontentloaded")

            # Wait for the first live match card link to load
            match_selector = 'a[href*="/live-cricket-scores/"]'
            page.wait_for_selector(match_selector, timeout=15000)

            # Grab the first match card
            first_match = page.locator(match_selector).first

            # Get all non-empty lines inside the match card dynamically
            # Typical lines: [Match Info, Team 1, Score 1, Team 2, Score 2, Status]
            lines = [line.strip() for line in first_match.inner_text().split("\n") if line.strip()]
            
            # Extract just the first team's score (line index 2) or print the full live score block
            score = lines[2] if len(lines) > 2 else first_match.inner_text()
            print(f"Live Score: {score}")

            page.screenshot(path="score.png")
            print("Saved score.png")

        except TimeoutError:
            print("No live match score appeared within the timeout period.")
        finally:
            browser.close()

if __name__ == "__main__":
    main()