# E-Commerce Website with Django

A server-rendered e-commerce application built with Django. It supports product browsing and category filtering, session-based cart management, customer registration and login, checkout, order history, and product/order administration through the Django admin.

## Features

- Browse products and filter the catalog by category
- Add, increase, decrease, or remove products in a shopping cart
- Register and authenticate customers
- View the cart, complete checkout, and submit delivery details
- View order history with pending/completed status
- Manage categories, products, customers, and orders in Django Admin
- Serve uploaded product images during development

## Tech Stack

- **Backend:** Python, Django 3.1.7
- **Database:** SQLite
- **Templates:** Django Template Language
- **Frontend:** HTML, CSS, Bootstrap 4
- **Image handling:** Pillow

## Project Structure

```text
E-commerceWebsite_using_Django/
|-- Eshop/
|   |-- settings.py       # Project configuration
|   |-- urls.py           # Top-level URL configuration
|   `-- wsgi.py           # WSGI application entry point
|-- store/
|   |-- middlewares/      # Session-based authentication middleware
|   |-- migrations/       # Database migrations
|   |-- models/           # Product, Category, Customer, and Order models
|   |-- templates/        # Django HTML templates
|   |-- templatetags/     # Cart and currency template filters
|   |-- views/            # Catalog, authentication, cart, and order views
|   |-- admin.py          # Django admin registrations
|   `-- urls.py           # Store routes
|-- uploads/products/     # Uploaded product images
|-- db.sqlite3            # Development database
|-- manage.py
`-- requirements.txt
```

## Application Routes

| Route | Description |
|---|---|
| `/` | Redirects to the product catalog |
| `/store` | Displays products and category filters |
| `/signup` | Customer registration |
| `/login` | Customer login |
| `/logout` | Ends the current session |
| `/cart` | Displays the authenticated customer's cart |
| `/check-out` | Creates orders from cart contents |
| `/orders` | Displays the authenticated customer's order history |
| `/admin/` | Django administration interface |

## Getting Started

### Prerequisites

- Python 3.8 or 3.9 is recommended for Django 3.1.7 compatibility
- `pip`
- `venv` (recommended)

Python 3.10 and newer may require an updated Django release.

### 1. Clone the Repository

```bash
git clone <repository-url>
cd E-commerceWebsite_using_Django
```

### 2. Create and Activate a Virtual Environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS/Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Apply Database Migrations

```bash
python manage.py migrate
```

The project includes `db.sqlite3`. Running migrations ensures that it is initialized with the latest schema.

### 5. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Open:

- Store: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Usage

1. Open Django Admin and create categories and products.
2. Add product images; uploaded files are stored under `uploads/products/`.
3. Use the store page to browse or filter products.
4. Add products to the session-based cart.
5. Register and log in before checking out.
6. Enter an address and phone number at checkout to create orders.
7. Open the Orders page to review order status.

Cart contents are stored in the Django session. Order and customer data are stored in SQLite.

## Running Checks and Tests

Run Django's system checks:

```bash
python manage.py check
```

Run the test suite:

```bash
python manage.py test
```

The test suite currently contains no custom test cases.

## Data Model

| Model | Purpose |
|---|---|
| `Category` | Groups products by category name |
| `Products` | Stores name, price, category, description, and image |
| `Customer` | Stores account and contact information |
| `Order` | Links a customer and product to quantity, price, delivery details, date, and status |

## Development and Production Notes

This repository is configured as a development project:

- `DEBUG` is enabled.
- `ALLOWED_HOSTS` is empty.
- The Django secret key is stored in `settings.py`.
- SQLite is used as the database.
- Checkout creates orders but does not process payments.
- Cart and authentication use Django sessions.
- The project should not be deployed as-is to production.

Before deploying, move sensitive settings to environment variables, disable debug mode, configure allowed hosts, use HTTPS and a production database, and enable a supported Django and Python version combination.

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Add focused tests for behavioral changes.
4. Run Django checks and tests.
5. Submit a pull request with a clear description.

## License

No license is currently specified. Add a license file before distributing or publishing this project.
