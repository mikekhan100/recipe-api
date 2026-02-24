from flask import Flask, jsonify, request
import json
from database import init_db, get_db_connection
from validation import validate_recipe_data, validate_search_params

# Create Flask app instance
app = Flask(__name__)

# Initialize database when app starts

init_db()

# Helper function to convert SQLite database rows to dicts
def row_to_dict(row):
    return {
        'id': row['id'],
        'name': row['name'],
        'ingredients': json.loads(row['ingredients']), # Convert JSON string back to list
        'instructions': row['instructions'],
        'prep_time': row['prep_time'],
        'cook_time': row['cook_time']
    }

# GET all recipes
@app.route('/api/recipes', methods=['GET'])
def get_recipes():
    """Get all recipes"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM recipes')
    rows = cursor.fetchall()
    conn.close() 
    
    recipes = [row_to_dict(row) for row in rows] 
    return jsonify(recipes), 200

# SEARCH recipes
@app.route('/api/recipes/search', methods=['GET'])
def search_recipes():
    """Search recipes by name or ingredient"""
    name_query = request.args.get('name', '').lower()
    ingredient_query = request.args.get('ingredient', '').lower()
    
    # Validate search parameters
    is_valid, error = validate_search_params(name_query, ingredient_query)
    if not is_valid:
        return jsonify({'error': error}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # Build SQL query based on what parameters are provided
        if name_query and ingredient_query:
            cursor.execute('''
                SELECT * FROM recipes 
                WHERE LOWER(name) LIKE ? 
                AND LOWER(ingredients) LIKE ?
            ''', (f'%{name_query}%', f'%{ingredient_query}%'))
        elif name_query:
            cursor.execute('''
                SELECT * FROM recipes 
                WHERE LOWER(name) LIKE ?
            ''', (f'%{name_query}%',))
        else:
            cursor.execute('''
                SELECT * FROM recipes 
                WHERE LOWER(ingredients) LIKE ?
            ''', (f'%{ingredient_query}%',))
        
        rows = cursor.fetchall()
        conn.close()
        
        recipes = [row_to_dict(row) for row in rows]
        
        return jsonify({
            'count': len(recipes),
            'recipes': recipes
        }), 200
    
    except Exception as e:
        conn.close()
        return jsonify({'error': 'Search error', 'details': str(e)}), 500# GET single recipe by ID
@app.route('/api/recipes/<int:recipe_id>', methods=['GET'])
def get_recipe(recipe_id):
    """Get single recipe by ID"""
    conn = get_db_connection()
    cursor = conn.cursor() 
    cursor.execute('SELECT * FROM recipes WHERE id = ?', (recipe_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row is None:
        return jsonify({'error': 'Recipe not found'}), 404
    
    return jsonify(row_to_dict(row)), 200

# POST - Create new recipe
@app.route('/api/recipes', methods=['POST'])
def create_recipe():
    """Create a new recipe"""
    data = request.get_json()
    
    # Check if request body is valid JSON
    if not data:
        return jsonify({'error': 'Request body must be valid JSON'}), 400
    
    # Validate the data
    is_valid, errors = validate_recipe_data(data, is_update=False)
    if not is_valid:
        return jsonify({'errors': errors}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Convert ingredients list to JSON string for storage
    ingredients_json = json.dumps(data.get('ingredients', []))
    
    try:
        cursor.execute('''
            INSERT INTO recipes (name, ingredients, instructions, prep_time, cook_time)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            data['name'].strip(),  # Remove leading/trailing whitespace
            ingredients_json,
            data.get('instructions', '').strip(),
            data.get('prep_time', 0),
            data.get('cook_time', 0)
        ))
        
        conn.commit()
        recipe_id = cursor.lastrowid
        conn.close()
        
        # Return the created recipe
        new_recipe = {
            'id': recipe_id,
            'name': data['name'].strip(),
            'ingredients': data.get('ingredients', []),
            'instructions': data.get('instructions', '').strip(),
            'prep_time': data.get('prep_time', 0),
            'cook_time': data.get('cook_time', 0)
        }
        
        return jsonify(new_recipe), 201
    
    except Exception as e:
        conn.close()
        return jsonify({'error': 'Database error', 'details': str(e)}), 500

# PUT - Update existing recipe
@app.route('/api/recipes/<int:recipe_id>', methods=['PUT'])
def update_recipe(recipe_id):
    """Update existing recipe"""
    data = request.get_json()
    
    # Check if request body is valid JSON
    if not data:
        return jsonify({'error': 'Request body must be valid JSON'}), 400
    
    # Validate the data (is_update=True means fields are optional)
    is_valid, errors = validate_recipe_data(data, is_update=True)
    if not is_valid:
        return jsonify({'errors': errors}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Check if recipe exists
    cursor.execute('SELECT * FROM recipes WHERE id = ?', (recipe_id,))
    row = cursor.fetchone()
    
    if row is None:
        conn.close()
        return jsonify({'error': 'Recipe not found'}), 404
    
    # Convert ingredients to JSON if provided
    if 'ingredients' in data:
        ingredients_json = json.dumps(data['ingredients'])
    else:
        ingredients_json = row['ingredients']
    
    try:
        cursor.execute('''
            UPDATE recipes
            SET name = ?, ingredients = ?, instructions = ?, prep_time = ?, cook_time = ?
            WHERE id = ?
        ''', (
            data.get('name', row['name']).strip() if 'name' in data else row['name'],
            ingredients_json,
            data.get('instructions', row['instructions']).strip() if 'instructions' in data else row['instructions'],
            data.get('prep_time', row['prep_time']),
            data.get('cook_time', row['cook_time']),
            recipe_id
        ))
        
        conn.commit()
        
        # Fetch updated recipe
        cursor.execute('SELECT * FROM recipes WHERE id = ?', (recipe_id,))
        updated_row = cursor.fetchone()
        conn.close()
        
        return jsonify(row_to_dict(updated_row)), 200
    
    except Exception as e:
        conn.close()
        return jsonify({'error': 'Database error', 'details': str(e)}), 500
    
# DELETE - Remove recipe
@app.route('/api/recipes/<int:recipe_id>', methods=['DELETE'])
def delete_recipe(recipe_id):
    """Delete a recipe"""
    conn = get_db_connection() 
    cursor = conn.cursor() 

    # Check if recipe exists
    cursor.execute('SELECT * FROM recipes WHERE id = ?', (recipe_id,)) 
    row = cursor.fetchone() 
    
    if row is None: 
        conn.close() 
        return jsonify({'error': 'Recipe not found'}), 404
    
    cursor.execute('DELETE FROM recipes WHERE id = ?', (recipe_id,)) 
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Recipe deleted successfully'}), 200
    
if __name__ == '__main__':
    app.run(debug=True, port=5000)