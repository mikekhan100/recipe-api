def validate_recipe_data(data, is_update=False):
    """
    Validate recipe data for create/update operations
    
    Args:
        data: Dictionary containing recipe data
        is_update: Boolean, True if validating for update (fields are optional)
    
    Returns:
        Tuple: (is_valid, error_message)
    """
    errors = []
    
    # Name validation
    if 'name' in data:
        name = data['name']
        if not isinstance(name, str):
            errors.append('Name must be a string')
        elif len(name.strip()) == 0:
            errors.append('Name cannot be empty')
        elif len(name.strip()) < 3:
            errors.append('Name must be at least 3 characters long')
        elif len(name) > 200:
            errors.append('Name cannot exceed 200 characters')
    elif not is_update:
        # Name is required for create
        errors.append('Name is required')
    
    # Ingredients validation
    if 'ingredients' in data:
        ingredients = data['ingredients']
        if not isinstance(ingredients, list):
            errors.append('Ingredients must be a list')
        elif len(ingredients) == 0:
            errors.append('At least one ingredient is required')
        else:
            # Check each ingredient is a string
            for i, ingredient in enumerate(ingredients):
                if not isinstance(ingredient, str):
                    errors.append(f'Ingredient at position {i} must be a string')
                elif len(ingredient.strip()) == 0:
                    errors.append(f'Ingredient at position {i} cannot be empty')
    elif not is_update:
        # Ingredients required for create
        errors.append('Ingredients are required')
    
    # Instructions validation (optional field)
    if 'instructions' in data:
        instructions = data['instructions']
        if not isinstance(instructions, str):
            errors.append('Instructions must be a string')
        elif len(instructions) > 5000:
            errors.append('Instructions cannot exceed 5000 characters')
    
    # Prep time validation (optional field)
    if 'prep_time' in data:
        prep_time = data['prep_time']
        if not isinstance(prep_time, int):
            errors.append('Prep time must be an integer')
        elif prep_time < 0:
            errors.append('Prep time cannot be negative')
        elif prep_time > 1440:  # 24 hours in minutes
            errors.append('Prep time cannot exceed 1440 minutes (24 hours)')
    
    # Cook time validation (optional field)
    if 'cook_time' in data:
        cook_time = data['cook_time']
        if not isinstance(cook_time, int):
            errors.append('Cook time must be an integer')
        elif cook_time < 0:
            errors.append('Cook time cannot be negative')
        elif cook_time > 1440:  # 24 hours in minutes
            errors.append('Cook time cannot exceed 1440 minutes (24 hours)')
    
    # If there are errors, return them
    if errors:
        return False, errors
    
    return True, None


def validate_search_params(name_query, ingredient_query):
    """
    Validate search parameters
    
    Returns:
        Tuple: (is_valid, error_message)
    """
    if not name_query and not ingredient_query:
        return False, 'Please provide a name or ingredient to search'
    
    # Check for SQL injection attempts (basic check)
    dangerous_chars = [';', '--', '/*', '*/', 'xp_', 'sp_']
    
    for char_seq in dangerous_chars:
        if name_query and char_seq in name_query.lower():
            return False, 'Invalid characters in name search'
        if ingredient_query and char_seq in ingredient_query.lower():
            return False, 'Invalid characters in ingredient search'
    
    # Check length
    if name_query and len(name_query) > 100:
        return False, 'Name search query too long (max 100 characters)'
    if ingredient_query and len(ingredient_query) > 100:
        return False, 'Ingredient search query too long (max 100 characters)'
    
    return True, None