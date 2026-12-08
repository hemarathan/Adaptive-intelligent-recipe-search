import pandas as pd

print("Loading dataset...")

df = pd.read_csv("RAW_recipes.csv")

# Select needed columns
df = df[['name', 'ingredients', 'description', 'steps', 'minutes']]

# Fill missing values safely
df = df.fillna("")

# Convert everything to string (important)
df['name'] = df['name'].astype(str)
df['ingredients'] = df['ingredients'].astype(str)
df['description'] = df['description'].astype(str)
df['steps'] = df['steps'].astype(str)

# Ensure minutes is numeric
df['minutes'] = pd.to_numeric(df['minutes'], errors='coerce').fillna(0)

# Create searchable text
df['text'] = df['name'] + " " + df['ingredients'] + " " + df['description']

# Reduce size for demo
df = df.head(2000)

# Save cleaned data
df.to_json("recipes.json", orient="records")

print("✅ Data prepared successfully!")