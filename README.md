# ShopSphere - Django E-Commerce Website

ShopSphere is a full-stack e-commerce web application built using **Python, Django, MySQL, HTML, CSS, and JavaScript**.

The application allows users to browse products, search and filter products, add products to a shopping cart, complete checkout, and manage their orders.

## Technologies Used

- Python
- Django
- MySQL
- HTML5
- CSS3
- JavaScript
- Git & GitHub

## Features

### User Features

- User Registration
- User Login and Logout
- Product Listing
- Product Details
- Product Search
- Product Categories
- Shopping Cart
- Increase/Decrease Cart Quantity
- Remove Products from Cart
- Checkout
- Order Placement
- View My Orders

### Admin Features

- Django Admin Dashboard
- Add Products
- Update Products
- Delete Products
- Manage Product Stock
- Manage Product Categories
- View Customer Orders
- Update Order Status

## Project Structure

```text
shopsphere-django-ecommerce/
│
├── accounts/
├── config/
├── products/
├── static/
│   └── css/
├── templates/
│   ├── accounts/
│   └── products/
│
├── media/
├── manage.py
├── requirements.txt
└── README.md
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/lohithanjal/shopsphere-django-ecommerce.git
```

### 2. Open the Project

```bash
cd shopsphere-django-ecommerce
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```powershell
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL

Create a MySQL database named:

```text
shopsphere
```

Then configure the database credentials in Django settings.

### 7. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Create Admin User

```bash
python manage.py createsuperuser
```

### 9. Start the Development Server

```bash
python manage.py runserver
```

Open the application at:

```text
http://127.0.0.1:8000/
```

## Database

The project uses **MySQL** as the database.

Main data models include:

- Product
- Order
- OrderItem
- User

## Future Improvements

- Online Payment Integration
- Product Reviews and Ratings
- Wishlist
- Order Tracking
- Email Notifications
- Product Pagination
- Responsive UI Improvements

## Project Status

**Completed**

## Author

**Lohith Anjal**

GitHub:  
https://github.com/lohithanjal
