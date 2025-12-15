# 🛒 VendorShop - Single Vendor E-commerce Platform

A full-featured Django-based e-commerce platform with integrated payment gateway, user authentication, product management, and order processing capabilities.

---

## 📋 Table of Contents

- [Features](#-features)
- [Technologies](#-technologies-used)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Admin Panel](#-admin-panel)
- [Payment Gateway](#-payment-gateway-setup)
- [Google OAuth](#-google-oauth-setup)
- [Project Structure](#-project-structure)
- [Screenshots](#-screenshots)
- [Contributing](#-contributing)

---

## ✨ Features

### 🎨 Frontend Features

#### **Home Page**
- ✅ Responsive hero section with animated gradients
- ✅ Carousel/banner slider with 3+ promotional slides
- ✅ Featured products showcase
- ✅ Latest arrivals section
- ✅ Modern Tailwind CSS design with glass-morphism effects

#### **Navigation**
- ✅ Fixed glass-morphism navbar with logo
- ✅ Product browsing, Cart, Login/Register links
- ✅ User profile dropdown after authentication
- ✅ Responsive mobile menu

#### **Product Pages**
- ✅ **Product List**: Grid layout with search, filters, and pagination
  - Real-time search across name/description/category
  - Category dropdown filter
  - Price range filter (min/max)
  - Active filter badges with individual removal
  - Pagination with filter preservation
- ✅ **Product Details**: Full product information, add to cart
- ✅ Professional product cards with hover effects

#### **Footer**
- ✅ Company information and branding
- ✅ Contact details
- ✅ Social media links
- ✅ Copyright notice

---

### 🔐 Authentication System

#### **User Registration & Login**
- ✅ Email/username registration with validation
- ✅ Password strength requirements
- ✅ Email verification system with token-based activation
- ✅ Secure login with session management
- ✅ Logout with confirmation

#### **Google OAuth Integration**
- ✅ Sign in with Google button
- ✅ One-click registration/login
- ✅ Automatic profile creation
- ✅ Secure OAuth 2.0 flow

#### **Password Security**
- ✅ Django's built-in password hashing
- ✅ Password validation (length, complexity)
- ✅ CSRF protection on all forms

---

### 👤 User Dashboard

- ✅ **Profile Management**
  - View/edit personal information
  - Avatar upload with image preview
  - Contact details (phone, address, city, postal code)
  - Email verification status badge

- ✅ **Order History**
  - Complete list of all orders
  - Order status tracking (Pending, Paid, Processing, Shipped, Delivered, Cancelled)
  - Payment status indicators
  - Order item details with quantities
  - Total amount display

- ✅ **Invoice Download**
  - PDF invoice generation for paid orders
  - Professional invoice template with branding
  - Detailed order breakdown with discounts

---

### 🛍️ Shopping Cart & Checkout

#### **Shopping Cart**
- ✅ Add products to cart (guest and authenticated users)
- ✅ Update product quantities
- ✅ Remove items from cart
- ✅ Session-based cart for guests
- ✅ User-specific cart for logged-in users
- ✅ Real-time total calculation
- ✅ Product images and details in cart

#### **Checkout Process**
- ✅ **Order Summary**: Review items before payment
- ✅ **Shipping Information**: Address, phone number collection
- ✅ **Coupon System** 🎁:
  - Apply discount codes
  - Real-time validation via AJAX
  - Percentage or fixed amount discounts
  - Minimum order requirements
  - Usage limits and expiry dates
  - Visual discount display
- ✅ **Order Notes**: Special delivery instructions
- ✅ Subtotal, discount, and total calculation

---

### 💳 Payment Gateway Integration

#### **SSLCommerz Payment Gateway**
- ✅ Secure payment processing
- ✅ Sandbox and production mode support
- ✅ Multiple callback handlers:
  - Success callback with transaction validation
  - Failure callback with error handling
  - Cancel callback for user-initiated cancellations
  - IPN (Instant Payment Notification) webhook
- ✅ Transaction amount verification
- ✅ Automatic order status updates
- ✅ Payment transaction logging
- ✅ BDT currency support

---

### 🎟️ Coupon & Discount System

- ✅ **Coupon Types**:
  - Percentage discount (e.g., 20% off)
  - Fixed amount discount (e.g., ৳100 off)

- ✅ **Coupon Management**:
  - Unique coupon codes
  - Minimum order amount requirements
  - Usage limits (max uses, current count)
  - Expiry date validation
  - Active/inactive status toggle

- ✅ **User Experience**:
  - Real-time coupon validation
  - Success/error messages
  - Applied coupon display
  - Discount breakdown in order summary

---

### 📄 PDF Invoice Generation

- ✅ **Professional Invoices**:
  - Company header with logo and details
  - Customer information section
  - Order details table with quantities and prices
  - Subtotal, discount, and total calculations
  - Order status and payment status badges
  - Footer with terms and contact info

- ✅ **Features**:
  - WeasyPrint-based PDF generation
  - Custom styling for print
  - Download button in dashboard
  - Secure access (only order owner)
  - Filename: `invoice-{order_id}.pdf`

---

### 🛠️ Admin Dashboard

#### **Product Management**
- ✅ Add new products with images
- ✅ Edit existing products (name, price, stock, category)
- ✅ Delete products
- ✅ Manage product categories
- ✅ Set featured products
- ✅ Stock management
- ✅ Auto-generated slugs for SEO

#### **Order Management**
- ✅ View all customer orders
- ✅ Filter by order status and payment status
- ✅ Update order status (Pending → Paid → Processing → Shipped → Delivered)
- ✅ View order items and customer details
- ✅ Order subtotal, discount, and total display

#### **Banner/Carousel Management**
- ✅ Create promotional banners
- ✅ Upload banner images
- ✅ Set banner order and active status
- ✅ Manage banner links and text

#### **Coupon Management**
- ✅ Create/edit discount coupons
- ✅ Set discount type and value
- ✅ Configure minimum order amount
- ✅ Set usage limits and expiry
- ✅ Track coupon usage statistics

#### **User Management**
- ✅ View all registered users
- ✅ User profile access
- ✅ Email verification status
- ✅ Account activation/deactivation

---

### 🔍 Advanced Features

#### **Product Search & Filtering**
- ✅ Text search across name, description, and category
- ✅ Category-based filtering with dropdown
- ✅ Price range filtering (min/max)
- ✅ Combined multi-filter support
- ✅ Filter preservation across pagination
- ✅ Active filter badges with removal
- ✅ "Clear all" filters option

#### **Pagination**
- ✅ 9 products per page
- ✅ First/Previous/Next/Last navigation
- ✅ Current page indicator
- ✅ Filter preservation in page links

---

## 🛠️ Technologies Used

### **Backend**
- **Django 6.0** - Web framework
- **Python 3.13** - Programming language
- **SQLite** - Database (development)

### **Frontend**
- **HTML5** - Markup
- **Tailwind CSS** - Utility-first CSS framework (via CDN)
- **Vanilla JavaScript** - Interactivity (AJAX for coupons)

### **Authentication**
- **django-allauth** - User authentication and OAuth
- **Google OAuth 2.0** - Social login

### **Payment Gateway**
- **SSLCommerz** - Payment processing (Bangladesh)

### **PDF Generation**
- **WeasyPrint** - HTML to PDF conversion

### **Other Libraries**
- **Pillow** - Image processing
- **python-dotenv** - Environment variable management
- **requests** - HTTP library for API calls
- **PyJWT** - JSON Web Token handling
- **cryptography** - Secure encryption

---

## 📦 Installation

### **Prerequisites**
- Python 3.11+ installed
- pip package manager
- Virtual environment (recommended)
- Git (optional)

### **Step 1: Clone the Repository**
```bash
git clone <repository-url>
cd "Vendor E-commerce"
```

### **Step 2: Create Virtual Environment**
```bash
# Windows
python -m venv vendor
vendor\Scripts\activate

# Linux/Mac
python3 -m venv vendor
source vendor/bin/activate
```

### **Step 3: Install Dependencies**
```bash
pip install -r requirements.txt
```

### **Step 4: Environment Configuration**
Create a `.env` file in the project root (copy from `.env.example`):

```env
# SSLCommerz Configuration
SSLCZ_STORE_ID=your_store_id
SSLCZ_STORE_PASS=your_store_password
SSLCZ_SANDBOX=true

# Google OAuth (optional)
GOOGLE_CLIENT_ID=your_google_client_id
GOOGLE_CLIENT_SECRET=your_google_client_secret

# Email Configuration (optional)
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password
```

### **Step 5: Database Setup**
```bash
python manage.py makemigrations
python manage.py migrate
```

### **Step 6: Create Superuser**
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### **Step 7: Load Static Files** (Optional)
```bash
python manage.py collectstatic
```

### **Step 8: Run Development Server**
```bash
python manage.py runserver
```

Visit: **http://127.0.0.1:8000/**

---

## ⚙️ Configuration

### **Database Configuration**
By default, the project uses SQLite. To switch to PostgreSQL or MySQL, update `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### **Email Configuration**
For production email sending, update `.env`:

```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password
```

**Gmail Setup:**
1. Enable 2-Factor Authentication
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Use app password in `.env`

---

## 🚀 Usage

### **Customer Workflow**

1. **Browse Products**
   - Visit homepage or products page
   - Use search and filters to find products

2. **Add to Cart**
   - Click "Add to Cart" on product cards
   - View cart and adjust quantities

3. **Register/Login**
   - Create account via email or Google
   - Verify email (if using email registration)

4. **Checkout**
   - Review order summary
   - Apply coupon code (if available)
   - Enter shipping address
   - Proceed to payment

5. **Payment**
   - Redirected to SSLCommerz gateway
   - Complete payment with card details
   - Return to site with payment status

6. **View Orders**
   - Access dashboard to see order history
   - Download PDF invoice for paid orders

---

## 🔑 Admin Panel

### **Access Admin Panel**
URL: **http://127.0.0.1:8000/admin/**

Login with superuser credentials created earlier.

### **Admin Capabilities**

#### **Products**
- Add new products: Click "Products" → "Add Product"
- Required fields: Name, Price, Stock
- Optional: Category, Description, Image, Featured status
- Slug is auto-generated from product name

#### **Orders**
- View all orders with status and payment info
- Update order status as needed
- View order items inline

#### **Coupons**
1. Click "Coupons" → "Add Coupon"
2. Enter unique code (e.g., "SAVE20")
3. Choose discount type (Percentage or Fixed)
4. Set discount value
5. Optional: Min order amount, max uses, expiry date
6. Save and activate

#### **Banners**
- Upload promotional banners for homepage carousel
- Set order to control display sequence
- Toggle active/inactive status

---

## 💳 Payment Gateway Setup

### **SSLCommerz Integration**

#### **Sandbox (Testing)**
1. Visit: https://developer.sslcommerz.com/
2. Register for sandbox credentials
3. Get `STORE_ID` and `STORE_PASS`
4. Update `.env` file:
   ```env
   SSLCZ_STORE_ID=testbox
   SSLCZ_STORE_PASS=qwerty
   SSLCZ_SANDBOX=true
   ```

#### **Test Cards**
- **Visa**: 4111111111111111
- **MasterCard**: 5555555555554444
- **CVV**: Any 3 digits
- **Expiry**: Any future date

#### **Production Setup**
1. Complete SSLCommerz merchant registration
2. Verify business documents
3. Get production credentials
4. Update `.env`:
   ```env
   SSLCZ_STORE_ID=your_prod_store_id
   SSLCZ_STORE_PASS=your_prod_password
   SSLCZ_SANDBOX=false
   ```

---

## 🔐 Google OAuth Setup

### **Step 1: Create Google Cloud Project**
1. Visit: https://console.cloud.google.com/
2. Create new project or select existing
3. Enable "Google+ API"

### **Step 2: Create OAuth Credentials**
1. Go to: **APIs & Services** → **Credentials**
2. Click **Create Credentials** → **OAuth client ID**
3. Application type: **Web application**
4. **Authorized JavaScript origins**:
   ```
   http://localhost:8000
   http://127.0.0.1:8000
   ```
5. **Authorized redirect URIs**:
   ```
   http://localhost:8000/accounts/google/login/callback/
   http://127.0.0.1:8000/accounts/google/login/callback/
   ```

### **Step 3: Configure Credentials**
1. Copy **Client ID** and **Client Secret**
2. Update `.env`:
   ```env
   GOOGLE_CLIENT_ID=your_client_id_here.apps.googleusercontent.com
   GOOGLE_CLIENT_SECRET=your_client_secret_here
   ```
3. Restart Django server

### **Step 4: Test Google Login**
1. Visit `/accounts/login/`
2. Click "Sign in with Google"
3. Authorize application
4. Account created automatically

---

## 📁 Project Structure

```
Vendor E-commerce/
├── db.sqlite3                  # SQLite database
├── manage.py                   # Django management script
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (create from .env.example)
├── .env.example               # Environment template
├── README.md                   # This file
│
├── media/                      # User-uploaded files
│   ├── avatars/               # User profile pictures
│   ├── banners/               # Homepage carousel images
│   └── products/              # Product images
│
├── static/                     # Static files (CSS, JS)
│
├── templates/                  # HTML templates
│   ├── base.html              # Base template with navbar/footer
│   ├── home.html              # Homepage
│   ├── product_list.html      # Product listing with filters
│   ├── product_detail.html    # Single product page
│   ├── cart.html              # Shopping cart
│   ├── checkout.html          # Checkout with coupon
│   ├── dashboard.html         # User dashboard
│   ├── profile.html           # User profile editor
│   ├── invoice.html           # PDF invoice template
│   ├── payment_result.html    # Payment success/failure
│   ├── signup.html            # Custom signup
│   ├── account/               # django-allauth templates
│   │   ├── login.html
│   │   ├── signup.html
│   │   └── logout.html
│   └── socialaccount/         # Social auth templates
│       ├── login.html         # Google OAuth confirm
│       ├── signup.html        # Complete profile
│       └── connections.html   # Manage accounts
│
├── single_vendor/              # Project settings
│   ├── settings.py            # Django settings
│   ├── urls.py                # Main URL config
│   └── wsgi.py                # WSGI entry point
│
└── single_vendor_app/          # Main application
    ├── models.py              # Database models
    ├── views.py               # View functions
    ├── urls.py                # App URL patterns
    ├── admin.py               # Admin configuration
    └── migrations/            # Database migrations
```

---

## 🎨 Screenshots

### **Homepage**
- Modern hero section with gradient backgrounds
- Carousel with promotional banners
- Featured products showcase
- Latest arrivals grid

### **Product List**
- Sidebar with search, category, and price filters
- Active filter badges with removal
- Paginated product grid
- Responsive card design

### **Checkout**
- Order summary with product details
- Coupon code input with real-time validation
- Discount display with breakdown
- SSLCommerz payment integration

### **Dashboard**
- Order history with status tracking
- PDF invoice download buttons
- Profile statistics
- Quick links to profile editor


## 🧪 Testing

### **Manual Testing Checklist**

✅ **Authentication**
- [ ] User registration with email verification
- [ ] User login/logout
- [ ] Google OAuth sign-in
- [ ] Password validation

✅ **Products**
- [ ] Browse products
- [ ] Search functionality
- [ ] Category filtering
- [ ] Price range filtering
- [ ] Pagination

✅ **Cart & Checkout**
- [ ] Add products to cart
- [ ] Update quantities
- [ ] Remove items
- [ ] Apply coupon codes
- [ ] Complete checkout

✅ **Payment**
- [ ] SSLCommerz payment flow
- [ ] Success callback handling
- [ ] Failure callback handling
- [ ] Transaction validation

✅ **Orders**
- [ ] View order history
- [ ] Download PDF invoices
- [ ] Order status updates

✅ **Admin**
- [ ] Product CRUD operations
- [ ] Order management
- [ ] Coupon management
- [ ] Banner management

---

## 🐛 Common Issues & Solutions

### **Issue: ModuleNotFoundError: No module named 'dotenv'**
**Solution:**
```bash
pip install python-dotenv
```

### **Issue: SSLCommerz payment fails**
**Solution:**
- Verify `SSLCZ_STORE_ID` and `SSLCZ_STORE_PASS` in `.env`
- Ensure `SSLCZ_SANDBOX=true` for testing
- Check network connectivity

### **Issue: Google OAuth not working**
**Solution:**
- Verify callback URL matches Google Console settings
- Check `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET`
- Ensure Google+ API is enabled

### **Issue: PDF generation fails**
**Solution:**
```bash
pip install weasyprint
# Windows may require GTK3 runtime
```

### **Issue: Images not displaying**
**Solution:**
- Ensure `MEDIA_URL` and `MEDIA_ROOT` configured
- Check `urls.py` includes media URL patterns:
  ```python
  from django.conf.urls.static import static
  urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
  ```

