# Book Price Tracker

A small Python project that collects book pricing data from `https://books.toscrape.com` (Travel, Mystery, and Science categories) into `books.json` and generates a price comparison report without making any live API or LLM calls.

## Running the report and tests

Run the report:

```bash
uv run python report.py
```

Run the test suite:

```bash
uv run pytest
```

If `books.json` is missing, `report.py` prints a clear message explaining what to do instead of crashing with a traceback.

## Collecting the data again

1. Set your Firecrawl API key in your shell environment (never commit it to the repository):
   ```powershell
   $env:FIRECRAWL_API_KEY="fc-your-key-here"
   ```
2. Register the Firecrawl MCP server with Claude Code:
   ```powershell
   claude mcp add firecrawl -e FIRECRAWL_API_KEY="$env:FIRECRAWL_API_KEY" -- npx -y firecrawl-mcp
   ```
3. Map `https://books.toscrape.com` first to locate the **Travel**, **Mystery**, and **Science** category URLs, then scrape all pages in those three categories (including page 2 of Mystery) into `books.json` with keys `title`, `category`, `price`, `rating`, and `in_stock`.

## Data verification (Requirement 4)

Verified `books.json` against the live category pages on `books.toscrape.com` in the browser:

- **Counts checked:**
  - Travel: 11 books (average £39.79)
  - Mystery: 32 books across 2 pages (average £31.72)
  - Science: 14 books (average £33.09)
  - Total: 57 books (average £33.61), cheapest book *The Origin of Species* (£10.01), 8 five-star books
- **Field-by-field checks (3 books per category):**
  - **Travel:** *It's Only the Himalayas* (£45.17, 2 stars, in stock), *Full Moon over Noah’s Ark: An Odyssey to Mount Ararat and Beyond* (£49.43, 4 stars, in stock), *See America: A Celebration of Our National Parks & Treasured Sites* (£48.87, 3 stars, in stock)
  - **Mystery:** *Sharp Objects* (£47.82, 4 stars, in stock), *In a Dark, Dark Wood* (£19.63, 1 star, in stock), *The Past Never Ends* (£56.50, 4 stars, in stock)
  - **Science:** *The Most Perfect Thing: Inside (and Outside) a Bird's Egg* (£42.96, 4 stars, in stock), *Immunity: How Elie Metchnikoff Changed the Course of Modern Medicine* (£57.36, 5 stars, in stock), *Sorting the Beef from the Bull: The Science of Food Fraud Forensics* (£44.74, 4 stars, in stock)
- **Notes:** Used the link `title` attribute so long titles are not truncated with `...`, converted prices to numeric floats in pounds, mapped `star-rating` CSS classes to integer ratings `1`–`5`, and included Mystery page 2 so all 32 Mystery books are present.
