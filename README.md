# Recipe API

A RESTful API for managing recipes, built with Flask and SQLite

## 🚀 Features

- **Full CRUD operations** - Create, Read, Update, Delete recipes
- **Search functionality** - Search recipes by name or ingredient
- **Data validation** - Comprehensive input validation
- **SQLite database** - Persistent storage with SQL
- **RESTful design** - Standard HTTP methods and status codes
- **JSON responses** - Easy to consume from any client
- **SQL injection protection** - Parameterised queries for security

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

## 🔧 Installation

1. **Clone the repository**
```bash
   git clone https://github.com/mikekhan100/recipe-api.git
   cd recipe-api
```

2. **Create virtual environment**
```bash
   python -m venv venv
```

3. **Activate virtual environment**
   - **Windows (PowerShell):**
```powershell
     venv\Scripts\Activate.ps1
```
   - **Windows (CMD):**
```cmd
     venv\Scripts\activate.bat
```
   - **Mac/Linux:**
```bash
     source venv/bin/activate
```

4. **Install dependencies**
```bash
   pip install -r requirements.txt
```

5. **Initialise database with sample data**
```bash
   python seed_db.py
```

6. **Run the application**
```bash
   python app.py
```

The API will be available at `http://localhost:5000`

## 📚 API Endpoints

### Get All Recipes
```http
GET /api/recipes
```

**Response:**
```json
[
  {
    "id": 1,
    "name": "Chocolate Chip Cookies",
    "ingredients": ["flour", "sugar", "chocolate chips", "butter", "eggs"],
    "instructions": "Mix ingredients and bake at 350°F for 12 minutes",
    "prep_time": 15,
    "cook_time": 12
  }
]
```

### Get Single Recipe
```http
GET /api/recipes/{id}
```

### Create Recipe
```http
POST /api/recipes
Content-Type: application/json

{
  "name": "Pancakes",
  "ingredients": ["flour", "milk", "eggs", "sugar"],
  "instructions": "Mix and cook on griddle",
  "prep_time": 5,
  "cook_time": 10
}
```

**Response:** `201 Created`

### Update Recipe
```http
PUT /api/recipes/{id}
Content-Type: application/json

{
  "name": "Fluffy Pancakes",
  "prep_time": 8
}
```

**Response:** `200 OK`

### Delete Recipe
```http
DELETE /api/recipes/{id}
```

**Response:** `200 OK`

### Search Recipes
```http
GET /api/recipes/search?name=cookie
GET /api/recipes/search?ingredient=chocolate
GET /api/recipes/search?name=cookie&ingredient=chocolate
```

## 🧪 Testing with PowerShell

**Get all recipes:**
```powershell
Invoke-RestMethod -Uri http://localhost:5000/api/recipes
```

**Create a recipe:**
```powershell
$body = @{
    name = "Test Recipe"
    ingredients = @("ingredient1", "ingredient2")
    instructions = "Test instructions"
    prep_time = 10
    cook_time = 20
} | ConvertTo-Json

Invoke-RestMethod -Uri http://localhost:5000/api/recipes -Method Post -Body $body -ContentType "application/json"
```

**Search recipes:**
```powershell
Invoke-RestMethod -Uri "http://localhost:5000/api/recipes/search?name=cookie"
```

## 📂 Project Structure
```
recipe-api/
├── venv/                 # Virtual environment (not in git)
├── __pycache__/          # Python cache (not in git)
├── app.py                # Main Flask application
├── database.py           # Database connection and initialisation
├── validation.py         # Input validation functions
├── seed_db.py            # Script to populate database with sample data
├── recipes.db            # SQLite database (created on first run)
├── requirements.txt      # Python dependencies
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## 🔒 Security Features

- **SQL Injection Protection** - All queries use parameterised statements
- **Input Validation** - Comprehensive validation on all user inputs
- **Type Checking** - Routes validate parameter types automatically
- **Error Handling** - Graceful error responses with appropriate status codes

## 🛠️ Technologies Used

- **Flask** - Web framework
- **SQLite** - Database
- **Python 3.x** - Programming language

## 📖 Skills Utilised

- Flask routing and decorators
- HTTP methods (GET, POST, PUT, DELETE)
- SQL and database operations
- RESTful API design principles
- Input validation and error handling
- SQL injection prevention
- JSON serialisation
- Python virtual environments
- Git version control

## 🚧 Future Enhancements

- [ ] Add user authentication (JWT)
- [ ] Add recipe categories/tags
- [ ] Add pagination for large result sets
- [ ] Add recipe ratings and reviews
- [ ] Add image upload for recipes
- [ ] Deploy to a cloud platform
- [ ] Add unit tests
- [ ] Add API documentation (Swagger/OpenAPI)

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👤 Author

**Michael Khan**
- GitHub: [@mikekhan100](https://github.com/mikekhan100)
- LinkedIn: [mikekhan100](https://linkedin.com/in/mikekhan100)

## 🙏 Acknowledgments

- Built as part of my Python portfolio
- Thanks to the Flask and Python communities for excellent documentation

---

⭐ Star this repo if you found it helpful!
```