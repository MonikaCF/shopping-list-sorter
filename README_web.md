# Shopping List Sorter - Web Version

A web-based application to sort shopping lists by categories, built with Streamlit.

## Installation

1. Install the required package:
```bash
pip install streamlit
```

Or install from requirements.txt:
```bash
pip install -r requirements.txt
```

## Running the Web App

Start the Streamlit server:
```bash
streamlit run shopping_list_sorter_web.py
```

The app will automatically open in your web browser at `http://localhost:8501`

## Features

- 📝 Paste or type your shopping list
- 📁 Upload shopping list files (.txt)
- 🔄 Automatic sorting by categories
- 📊 Category breakdown statistics
- 📥 Download sorted list as text file
- 🌐 Runs in your web browser

## Usage

1. **Enter your shopping list** in the text area (left side)
2. **Format options:**
   - Use category headers (e.g., "Fruits & Vegetables")
   - Use bullet points for items (e.g., "- Apples")
   - Or just list items (they'll be categorized automatically)
3. Click **"Sort Shopping List"** button
4. View the sorted result on the right
5. Download the sorted list as a text file

## Example Format

```
Fruits & Vegetables
- Apples
- Bananas
- Carrots

Dairy & Eggs
- Milk
- Cheese
- Eggs
```

## Deploying Online

To deploy this app online, you can use:

- **Streamlit Cloud**: https://streamlit.io/cloud
- **Heroku**: Deploy as a Python app
- **PythonAnywhere**: Host Python web apps
- **Any cloud platform** that supports Python/Streamlit

For Streamlit Cloud:
1. Push your code to GitHub
2. Go to https://share.streamlit.io
3. Connect your repository
4. Deploy!
