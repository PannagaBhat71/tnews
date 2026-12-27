# tnews

A simple Python command-line application that fetches and displays news headlines and descriptions by keyword and category.

## API Details

- **Provider:** NewsData.io (news.io)
- **Endpoint:** `https://newsdata.io/api/2/news`
- **API Integration File:** `app.py`
- **API Key Storage:** `.env` (stored as `NEWSDATA_API_KEY`)

## Setup and Run

1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root and add your API key:
   ```env
   NEWSDATA_API_KEY=your_api_key_here
   ```

4. Run the application:
   ```bash
   python app.py
   ```

## How It Works

When you run the application, a menu is displayed. If you press `1`, it asks for a search query and a category, fetches the latest matching article from the API, and prints its headline and description. Press `2` to exit.

![tnews CLI output](screenshot.png)

## License

This project is licensed under the [MIT License](LICENSE).
