from database import get_db_connection
import json

def seed_database():
    """Add initial recipes to the database"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Clear existing data
    cursor.execute('DELETE FROM recipes')
    
    # Sample recipes
    recipes = [
        {
            'name': 'Chocolate Chip Cookies',
            'ingredients': ['flour', 'sugar', 'chocolate chips', 'butter', 'eggs'],
            'instructions': 'Mix ingredients and bake at 350°F for 12 minutes',
            'prep_time': 15,
            'cook_time': 12
        },
        {
            'name': 'Spaghetti Carbonara',
            'ingredients': ['spaghetti', 'eggs', 'parmesan', 'pancetta', 'black pepper'],
            'instructions': 'Cook pasta, mix with egg mixture and pancetta',
            'prep_time': 10,
            'cook_time': 15
        },
        {
            'name': 'Chicken Curry',
            'ingredients': ['chicken', 'garlic', 'ginger', 'garam masala', 'turmeric', 'coconut milk', 'onion', 'tomatoes', 'chilli', 'pepper'],
            'instructions': 'Cube chicken, mix with spices and cook with coconut milk, onions, and tomatoes',
            'prep_time': 15,
            'cook_time': 30
        }
    ]
    
    for recipe in recipes:
        cursor.execute('''
            INSERT INTO recipes (name, ingredients, instructions, prep_time, cook_time)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            recipe['name'],
            json.dumps(recipe['ingredients']),
            recipe['instructions'],
            recipe['prep_time'],
            recipe['cook_time']
        ))
    
    conn.commit()
    conn.close()
    print("Database seeded successfully!")

if __name__ == '__main__':
    seed_database()