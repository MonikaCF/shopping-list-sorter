#!/usr/bin/env python3
"""
Web-based Shopping List Sorter using Streamlit.
Run with: streamlit run shopping_list_sorter_web.py
"""

import re
import streamlit as st
from collections import defaultdict
from io import StringIO

# Standard Grocery Store Categories
GROCERY_CATEGORIES = {
    "Fruits & Vegetables": {
        "keywords": ["apple", "banana", "orange", "grape", "berry", "strawberry", "blueberry", 
                     "carrot", "tomato", "lettuce", "spinach", "onion", "potato", "cucumber",
                     "pepper", "broccoli", "cauliflower", "cabbage", "celery", "mushroom",
                     "avocado", "lemon", "lime", "peach", "pear", "plum", "cherry", "melon",
                     "watermelon", "pineapple", "mango", "kiwi", "zucchini", "eggplant",
                     "asparagus", "corn", "peas", "bean", "garlic", "ginger", "herb", "basil",
                     "parsley", "cilantro", "salad", "vegetable", "fruit", "produce"],
        "icon": "🥬"
    },
    "Dairy & Eggs": {
        "keywords": ["milk", "cheese", "yogurt", "butter", "cream", "sour cream", "cottage",
                     "egg", "mozzarella", "cheddar", "swiss", "parmesan", "ricotta", "feta",
                     "gouda", "brie", "cream cheese", "dairy", "margarine"],
        "icon": "🥛"
    },
    "Meat & Seafood": {
        "keywords": ["chicken", "beef", "pork", "turkey", "duck", "lamb", "steak", "ground",
                     "sausage", "bacon", "ham", "salami", "pepperoni", "prosciutto", "chorizo",
                     "fish", "salmon", "tuna", "cod", "shrimp", "crab", "lobster", "scallop",
                     "mussel", "oyster", "clam", "squid", "octopus", "meat", "seafood", "deli"],
        "icon": "🥩"
    },
    "Bakery": {
        "keywords": ["bread", "roll", "bagel", "croissant", "muffin", "donut", "doughnut",
                     "cake", "cookie", "biscuit", "cracker", "pretzel", "baguette", "loaf",
                     "pastry", "pie", "tart", "bun", "pita", "tortilla", "wrap", "naan",
                     "bakery", "baked"],
        "icon": "🍞"
    },
    "Pantry Staples": {
        "keywords": ["rice", "pasta", "noodle", "spaghetti", "macaroni", "penne", "flour",
                     "sugar", "salt", "pepper", "spice", "herb", "oil", "olive oil", "vinegar",
                     "soy sauce", "ketchup", "mustard", "mayonnaise", "sauce", "soup",
                     "broth", "stock", "canned", "bean", "chickpea", "lentil", "quinoa",
                     "barley", "oats", "cereal", "grain", "flour", "baking powder", "yeast",
                     "vanilla", "cinnamon", "nutmeg", "paprika", "cumin", "oregano", "thyme"],
        "icon": "🥫"
    },
    "Beverages": {
        "keywords": ["water", "juice", "soda", "cola", "pop", "drink", "tea", "coffee",
                     "wine", "beer", "alcohol", "wine", "champagne", "sparkling", "lemonade",
                     "iced tea", "sports drink", "energy drink", "milk", "almond milk",
                     "soy milk", "coconut milk", "smoothie", "beverage"],
        "icon": "🥤"
    },
    "Frozen Foods": {
        "keywords": ["frozen", "ice cream", "gelato", "sorbet", "frozen vegetable", "frozen fruit",
                     "frozen pizza", "frozen meal", "frozen dinner", "ice", "popsicle",
                     "frozen yogurt"],
        "icon": "🧊"
    },
    "Snacks": {
        "keywords": ["chip", "crisp", "cracker", "pretzel", "popcorn", "nuts", "almond",
                     "walnut", "peanut", "cashew", "pistachio", "trail mix", "granola",
                     "bar", "candy", "chocolate", "gum", "snack"],
        "icon": "🍿"
    },
    "Personal Care": {
        "keywords": ["shampoo", "conditioner", "soap", "body wash", "toothpaste", "toothbrush",
                     "floss", "mouthwash", "deodorant", "antiperspirant", "lotion", "cream",
                     "moisturizer", "sunscreen", "razor", "shaving", "tissue", "toilet paper",
                     "paper towel", "feminine", "tampon", "pad", "cotton", "q-tip", "bandage",
                     "vitamin", "supplement", "medicine", "pain relief"],
        "icon": "🧴"
    },
    "Household Items": {
        "keywords": ["detergent", "laundry", "fabric softener", "bleach", "cleaner", "disinfectant",
                     "sponge", "brush", "mop", "broom", "trash bag", "garbage bag", "ziploc",
                     "foil", "plastic wrap", "parchment", "wax paper", "bag", "container",
                     "tupperware", "battery", "light bulb", "candle", "matches", "lighter"],
        "icon": "🧹"
    },
    "Baby Care": {
        "keywords": ["diaper", "baby", "infant", "formula", "baby food", "pacifier", "bottle",
                     "wipes", "baby wipes"],
        "icon": "👶"
    },
    "Pet Supplies": {
        "keywords": ["pet", "dog", "cat", "pet food", "dog food", "cat food", "treat", "toy",
                     "litter", "leash", "collar"],
        "icon": "🐾"
    },
    "Other": {
        "keywords": [],
        "icon": "📦"
    }
}

def categorize_item(item):
    """Automatically categorize an item based on keywords."""
    item_lower = item.lower()
    
    # Check each category for keyword matches
    for category, data in GROCERY_CATEGORIES.items():
        if category == "Other":
            continue
        for keyword in data["keywords"]:
            if keyword in item_lower:
                return category
    
    return "Other"

def parse_shopping_list_text(text, auto_categorize=True):
    """Parse shopping list text and extract items by category."""
    items_by_category = defaultdict(list)
    current_category = "Uncategorized"
    
    if not text:
        return None
    
    lines = text.split('\n')
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # Check if line is a category header (no bullet point)
        if not line.startswith('-') and not line.startswith('*'):
            # Check if it looks like a category name
            if len(line) > 0 and not line.lower().startswith('shopping'):
                current_category = line
        elif line.startswith('-') or line.startswith('*'):
            # Extract item name (remove bullet point)
            item = re.sub(r'^[-*]\s*', '', line)
            if item:
                items_by_category[current_category].append(item)
        else:
            # If line doesn't start with bullet, treat as item without category
            if line and not line.lower().startswith('shopping'):
                items_by_category[current_category].append(line)
    
    return items_by_category

def format_sorted_list(items_by_category):
    """Format sorted shopping list as text using standard grocery store categories."""
    if not items_by_category:
        return ""
    
    output_lines = []
    output_lines.append("Shopping List (Sorted by Grocery Store Categories)")
    output_lines.append("=" * 60)
    output_lines.append("")
    
    # Sort categories in grocery store order (standard categories first, then others)
    standard_categories = [cat for cat in GROCERY_CATEGORIES.keys() if cat in items_by_category]
    other_categories = [cat for cat in sorted(items_by_category.keys()) if cat not in GROCERY_CATEGORIES]
    
    sorted_categories = standard_categories + other_categories
    
    for category in sorted_categories:
        if items_by_category[category]:
            icon = GROCERY_CATEGORIES.get(category, {}).get("icon", "📦")
            output_lines.append(f"{icon} {category}")
            # Sort items within category
            sorted_items = sorted(items_by_category[category], key=str.lower)
            for item in sorted_items:
                output_lines.append(f"  - {item}")
            output_lines.append("")
    
    return "\n".join(output_lines)

def main():
    st.set_page_config(
        page_title="Shopping List Sorter",
        page_icon="🛒",
        layout="wide"
    )
    
    st.title("🛒 Shopping List Sorter")
    st.markdown("Sort your shopping list by categories automatically!")
    
    # Sidebar with instructions
    with st.sidebar:
        st.header("📖 Instructions")
        st.markdown("""
        1. **Paste or type** your shopping list in the text area
        2. **Format options:**
           - Use category headers (e.g., "Fruits & Vegetables")
           - Use bullet points for items (e.g., "- Apples")
           - Or just list items (they'll be categorized automatically)
        3. Click **"Sort Shopping List"** to organize by categories
        4. **Download** the sorted list as a text file
        """)
        
        st.header("💡 Example Format")
        st.code("""
Fruits & Vegetables
- Apples
- Bananas
- Carrots

Dairy & Eggs
- Milk
- Cheese
- Eggs
        """)
    
    # Main content area
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📝 Your Shopping List")
        
        # File upload option (moved up for better UX)
        uploaded_file = st.file_uploader(
            "📁 Or upload a file (.txt)",
            type=['txt'],
            help="Upload a text file containing your shopping list",
            key="file_uploader"
        )
        
        # Initialize session state for file content
        if 'file_content' not in st.session_state:
            st.session_state['file_content'] = ""
        
        # Handle file upload
        if uploaded_file is not None:
            stringio = StringIO(uploaded_file.getvalue().decode("utf-8"))
            file_content = stringio.read()
            st.session_state['file_content'] = file_content
            st.success(f"✅ File '{uploaded_file.name}' loaded!")
        
        # Text area with file content if available
        default_value = st.session_state.get('file_content', '')
        input_text = st.text_area(
            "Enter or paste your shopping list:",
            value=default_value,
            height=400,
            placeholder="""Apples
Bananas
Milk
Bread
Chicken
Rice
Shampoo
Toothpaste""",
            key="input_text_area"
        )
        
        # Clear file content button
        if st.session_state.get('file_content'):
            if st.button("🗑️ Clear uploaded file", use_container_width=True):
                st.session_state['file_content'] = ""
                st.rerun()
        
        # Auto-categorize option
        auto_categorize = st.checkbox(
            "✨ Auto-categorize items (recommended)",
            value=True,
            help="Automatically categorize items into grocery store categories"
        )
        
        sort_button = st.button("🔄 Sort Shopping List", type="primary", use_container_width=True)
    
    with col2:
        st.subheader("✨ Sorted Result")
        
        if sort_button and input_text:
            # Parse and sort the shopping list
            items_by_category = parse_shopping_list_text(input_text)
            
            if items_by_category:
                # Format the sorted list
                sorted_text = format_sorted_list(items_by_category)
                
                # Display the sorted list
                st.text_area(
                    "Sorted shopping list:",
                    value=sorted_text,
                    height=400,
                    key="sorted_output"
                )
                
                # Statistics
                total_items = sum(len(items) for items in items_by_category.values())
                num_categories = len([cat for cat in items_by_category.keys() if items_by_category[cat]])
                
                st.success(f"✅ Sorted! Found {num_categories} categories with {total_items} items total.")
                
                # Download button
                st.download_button(
                    label="📥 Download Sorted List",
                    data=sorted_text,
                    file_name="shopping_list_sorted.txt",
                    mime="text/plain",
                    use_container_width=True
                )
                
                # Show category breakdown
                with st.expander("📊 Category Breakdown"):
                    for category in sorted(items_by_category.keys()):
                        if category != "Uncategorized" or items_by_category[category]:
                            item_count = len(items_by_category[category])
                            st.write(f"**{category}**: {item_count} items")
            else:
                st.warning("⚠️ Could not parse the shopping list. Please check the format.")
        
        elif sort_button and not input_text:
            st.error("❌ Please enter a shopping list first!")
        
        else:
            st.info("👈 Enter your shopping list on the left and click 'Sort Shopping List' to get started.")
    

if __name__ == "__main__":
    main()
