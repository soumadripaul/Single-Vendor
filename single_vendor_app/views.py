import uuid
from decimal import Decimal

import requests
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt

from .models import (
	CartItem,
	Coupon,
	Order,
	OrderItem,
	OrderStatus,
	PaymentStatus,
	PaymentTransaction,
	Product,
)


def _validate_sslcommerz(val_id: str):
	"""Validate payment with SSLCommerz validation API."""
	params = {
		'val_id': val_id,
		'store_id': settings.SSLCZ_STORE_ID,
		'store_passwd': settings.SSLCZ_STORE_PASS,
		'format': 'json',
	}
	resp = requests.get(settings.SSLCZ_VALIDATION_URL, params=params, timeout=10)
	data = resp.json()
	if data.get('status') in {'VALID', 'VALIDATED'}:
		return data, resp.text
	return None, resp.text


def _apply_payment_status(payment: PaymentTransaction, status: str, val_id: str = '', raw: str = ''):
	payment.status = status
	if val_id:
		payment.val_id = val_id
	if raw:
		payment.raw_response = raw
	payment.save(update_fields=['status', 'val_id', 'raw_response', 'updated_at'])
	order = payment.order
	order.payment_status = status
	if status == PaymentStatus.SUCCESS:
		order.status = OrderStatus.PAID
	elif status in (PaymentStatus.FAILED, PaymentStatus.CANCELLED):
		order.status = OrderStatus.CANCELLED
	order.save(update_fields=['payment_status', 'status', 'updated_at'])
	return payment


def _start_sslcommerz_payment(request, order: Order, transaction: PaymentTransaction):
	"""Initiate SSLCommerz session and redirect customer to gateway."""
	payload = {
		'store_id': settings.SSLCZ_STORE_ID,
		'store_passwd': settings.SSLCZ_STORE_PASS,
		'total_amount': float(order.total_amount),
		'currency': 'BDT',
		'tran_id': transaction.transaction_id,
		'success_url': request.build_absolute_uri(reverse('payment_success')),
		'fail_url': request.build_absolute_uri(reverse('payment_fail')),
		'cancel_url': request.build_absolute_uri(reverse('payment_cancel')),
		'cus_name': request.user.get_full_name() or request.user.username,
		'cus_email': request.user.email or 'noemail@example.com',
		'cus_add1': order.shipping_address[:255],
		'cus_phone': order.phone or '0000000000',
		'shipping_method': 'NO',
		'product_name': 'Order',
		'product_category': 'General',
		'product_profile': 'general',
	}
	resp = requests.post(settings.SSLCZ_INIT_URL, data=payload, timeout=10)
	data = resp.json()
	if data.get('status') == 'SUCCESS' and data.get('GatewayPageURL'):
		transaction.session_key = data.get('sessionkey', '')
		transaction.raw_response = resp.text
		transaction.save(update_fields=['session_key', 'raw_response', 'updated_at'])
		return redirect(data['GatewayPageURL'])
	messages.error(request, 'Payment gateway initialization failed. Please try again.')
	return redirect('checkout')


def _get_cart_queryset(request):
	"""Return the cart queryset for the current user or session."""
	if request.user.is_authenticated:
		return CartItem.objects.filter(user=request.user)
	if not request.session.session_key:
		request.session.create()
	return CartItem.objects.filter(session_key=request.session.session_key)


def _get_owned_cart_item(request, item_id):
	return get_object_or_404(_get_cart_queryset(request), id=item_id)


def validate_coupon(request):
	"""AJAX endpoint to validate coupon code"""
	if request.method != 'POST':
		return JsonResponse({'success': False, 'error': 'Invalid request'})
	
	code = request.POST.get('code', '').strip().upper()
	try:
		cart_items = list(_get_cart_queryset(request).select_related('product'))
		subtotal = sum((item.line_total for item in cart_items), Decimal('0.00'))
	except:
		return JsonResponse({'success': False, 'error': 'Cart error'})
	
	if not code:
		return JsonResponse({'success': False, 'error': 'Please enter a coupon code'})
	
	try:
		coupon = Coupon.objects.get(code=code)
	except Coupon.DoesNotExist:
		return JsonResponse({'success': False, 'error': 'Invalid coupon code'})
	
	if not coupon.is_valid():
		return JsonResponse({'success': False, 'error': 'Coupon is expired or no longer active'})
	
	if subtotal < coupon.min_order_amount:
		return JsonResponse({'success': False, 'error': f'Minimum order amount is ৳{coupon.min_order_amount}'})
	
	discount = coupon.calculate_discount(subtotal)
	new_total = subtotal - discount
	
	# Store in session
	request.session['coupon_code'] = code
	request.session['coupon_id'] = coupon.id
	
	return JsonResponse({
		'success': True,
		'discount': float(discount),
		'new_total': float(new_total),
		'discount_type': coupon.get_discount_type_display(),
		'discount_value': float(coupon.discount_value)
	})


def home(request):
	from .models import Banner
	products = Product.objects.all()[:8]
	featured = Product.objects.filter(is_featured=True)[:3]
	banners = Banner.objects.filter(is_active=True)[:3]
	return render(request, 'home.html', {'products': products, 'featured': featured, 'banners': banners})


def product_list(request):
	from django.core.paginator import Paginator
	products = Product.objects.all()
	
	# Search
	search_query = request.GET.get('search', '').strip()
	if search_query:
		products = products.filter(
			Q(name__icontains=search_query) | 
			Q(description__icontains=search_query) |
			Q(category__icontains=search_query)
		)
	
	# Filter by category
	category = request.GET.get('category', '').strip()
	if category and category != '':
		products = products.filter(category=category)
	
	# Filter by price range with error handling
	min_price = request.GET.get('min_price', '').strip()
	max_price = request.GET.get('max_price', '').strip()
	
	try:
		if min_price:
			min_price_decimal = Decimal(min_price)
			products = products.filter(price__gte=min_price_decimal)
	except (ValueError, TypeError):
		min_price = ''
	
	try:
		if max_price:
			max_price_decimal = Decimal(max_price)
			products = products.filter(price__lte=max_price_decimal)
	except (ValueError, TypeError):
		max_price = ''
	
	# Get unique categories
	categories = Product.objects.values_list('category', flat=True).distinct().exclude(category='')
	
	# Pagination
	paginator = Paginator(products, 9)
	page_number = request.GET.get('page')
	page_obj = paginator.get_page(page_number)
	
	context = {
		'page_obj': page_obj,
		'categories': categories,
		'search_query': search_query,
		'selected_category': category,
		'min_price': min_price,
		'max_price': max_price,
	}
	return render(request, 'product_list.html', context)


def product_detail(request, slug):
	product = get_object_or_404(Product, slug=slug)
	return render(request, 'product_detail.html', {'product': product})


def signup(request):
	from .models import UserProfile
	import secrets
	from django.core.mail import send_mail
	
	if request.user.is_authenticated:
		return redirect('home')
	if request.method == 'POST':
		form = UserCreationForm(request.POST)
		if form.is_valid():
			user = form.save(commit=False)
			user.is_active = False  # Deactivate until email verified
			user.save()
			
			# Create profile with verification token
			token = secrets.token_urlsafe(32)
			profile = UserProfile.objects.create(
				user=user,
				email_verification_token=token
			)
			
			# Send verification email
			verification_url = request.build_absolute_uri(
				reverse('verify_email') + f'?token={token}'
			)
			try:
				send_mail(
					'Verify your email',
					f'Click this link to verify your email: {verification_url}',
					settings.DEFAULT_FROM_EMAIL,
					[user.email],
					fail_silently=False,
				)
				messages.success(request, 'Account created! Please check your email to verify your account.')
			except Exception as e:
				messages.warning(request, f'Account created but email sending failed. Contact admin. ({str(e)})')
			return redirect('login')
	else:
		form = UserCreationForm()
	return render(request, 'signup.html', {'form': form})


def add_to_cart(request, product_id):
	product = get_object_or_404(Product, id=product_id)
	if not request.session.session_key:
		request.session.create()
	cart_qs = _get_cart_queryset(request)
	defaults = {'quantity': 1}
	filters = {'product': product}
	if request.user.is_authenticated:
		filters['user'] = request.user
	else:
		filters['session_key'] = request.session.session_key

	item, created = CartItem.objects.get_or_create(**filters, defaults=defaults)
	if not created:
		item.quantity += 1
		item.save(update_fields=['quantity'])
	messages.success(request, 'Added to cart')
	return redirect('view_cart')


def view_cart(request):
	cart_items = list(_get_cart_queryset(request).select_related('product'))
	total = sum((item.line_total for item in cart_items), Decimal('0.00'))
	return render(request, 'cart.html', {'cart_items': cart_items, 'total': total})


def update_cart(request, item_id):
	item = _get_owned_cart_item(request, item_id)
	try:
		qty = int(request.POST.get('quantity', '1'))
	except ValueError:
		qty = 1
	item.quantity = max(1, qty)
	item.save(update_fields=['quantity'])
	messages.info(request, 'Cart updated')
	return redirect('view_cart')


def remove_from_cart(request, item_id):
	item = _get_owned_cart_item(request, item_id)
	item.delete()
	messages.info(request, 'Removed from cart')
	return redirect('view_cart')


@login_required
def checkout(request):
	cart_items = list(_get_cart_queryset(request).select_related('product'))
	if not cart_items:
		messages.warning(request, 'Your cart is empty')
		return redirect('product_list')

	subtotal = sum((item.line_total for item in cart_items), Decimal('0.00'))
	
	# Get applied coupon if exists
	coupon = None
	discount_amount = Decimal('0.00')
	if request.session.get('coupon_id'):
		try:
			coupon = Coupon.objects.get(id=request.session['coupon_id'])
			if coupon.is_valid() and subtotal >= coupon.min_order_amount:
				discount_amount = coupon.calculate_discount(subtotal)
		except Coupon.DoesNotExist:
			request.session.pop('coupon_id', None)
			request.session.pop('coupon_code', None)
	
	total = subtotal - discount_amount

	if request.method == 'POST':
		shipping_address = request.POST.get('shipping_address', '')
		phone = request.POST.get('phone', '')
		notes = request.POST.get('notes', '')

		order = Order.objects.create(
			user=request.user,
			coupon=coupon,
			subtotal=subtotal,
			discount_amount=discount_amount,
			total_amount=total,
			shipping_address=shipping_address,
			phone=phone,
			notes=notes,
		)

		for item in cart_items:
			OrderItem.objects.create(
				order=order,
				product=item.product,
				quantity=item.quantity,
				price=item.product.price,
			)

		# Increment coupon usage
		if coupon:
			coupon.usage_count += 1
			coupon.save(update_fields=['usage_count'])
			request.session.pop('coupon_id', None)
			request.session.pop('coupon_code', None)

		transaction_id = str(uuid.uuid4())
		transaction = PaymentTransaction.objects.create(
			order=order,
			transaction_id=transaction_id,
			amount=order.total_amount,
		)

		CartItem.objects.filter(id__in=[ci.id for ci in cart_items]).delete()

		return _start_sslcommerz_payment(request, order, transaction)

	context = {
		'cart_items': cart_items,
		'subtotal': subtotal,
		'discount_amount': discount_amount,
		'total': total,
		'coupon': coupon,
		'coupon_code': request.session.get('coupon_code', ''),
	}
	return render(request, 'checkout.html', context)



@login_required
def dashboard(request):
	from .models import UserProfile
	orders = Order.objects.filter(user=request.user).prefetch_related('items__product')
	profile, _ = UserProfile.objects.get_or_create(user=request.user)
	return render(request, 'dashboard.html', {'orders': orders, 'profile': profile})


def _get_payment_by_tran(tran_id: str):
	return PaymentTransaction.objects.filter(transaction_id=tran_id).select_related('order').first()


def payment_success(request):
	tran_id = request.GET.get('tran_id')
	val_id = request.GET.get('val_id')
	if not tran_id or not val_id:
		messages.error(request, 'Missing transaction information.')
		return render(request, 'payment_result.html', {'payment': None, 'result': 'fail'})

	payment = _get_payment_by_tran(tran_id)
	if not payment:
		messages.error(request, 'Payment record not found.')
		return render(request, 'payment_result.html', {'payment': None, 'result': 'fail'})

	validation_data, raw = _validate_sslcommerz(val_id)
	if not validation_data:
		_apply_payment_status(payment, PaymentStatus.FAILED, val_id, raw)
		messages.error(request, 'Validation failed.')
		return render(request, 'payment_result.html', {'payment': payment, 'result': 'fail'})

	amount = Decimal(str(validation_data.get('amount', '0')))
	if amount != payment.order.total_amount:
		_apply_payment_status(payment, PaymentStatus.FAILED, val_id, raw)
		messages.error(request, 'Amount mismatch detected.')
		return render(request, 'payment_result.html', {'payment': payment, 'result': 'fail'})

	_apply_payment_status(payment, PaymentStatus.SUCCESS, val_id, raw)
	return render(request, 'payment_result.html', {'payment': payment, 'result': 'success'})


def payment_fail(request):
	tran_id = request.GET.get('tran_id')
	payment = _get_payment_by_tran(tran_id) if tran_id else None
	if payment:
		_apply_payment_status(payment, PaymentStatus.FAILED)
	return render(request, 'payment_result.html', {'payment': payment, 'result': 'fail'})


def payment_cancel(request):
	tran_id = request.GET.get('tran_id')
	payment = _get_payment_by_tran(tran_id) if tran_id else None
	if payment:
		_apply_payment_status(payment, PaymentStatus.CANCELLED)
	return render(request, 'payment_result.html', {'payment': payment, 'result': 'cancel'})


@csrf_exempt
def payment_ipn(request):
	"""IPN endpoint: SSLCommerz posts val_id/tran_id to confirm payment server-side."""
	tran_id = request.POST.get('tran_id') or request.GET.get('tran_id')
	val_id = request.POST.get('val_id') or request.GET.get('val_id')
	if not tran_id or not val_id:
		return render(request, 'payment_result.html', {'payment': None, 'result': 'fail'})

	payment = _get_payment_by_tran(tran_id)
	if not payment:
		return render(request, 'payment_result.html', {'payment': None, 'result': 'fail'})

	validation_data, raw = _validate_sslcommerz(val_id)
	if validation_data and Decimal(str(validation_data.get('amount', '0'))) == payment.order.total_amount:
		_apply_payment_status(payment, PaymentStatus.SUCCESS, val_id, raw)
	else:
		_apply_payment_status(payment, PaymentStatus.FAILED, val_id, raw)
	return render(request, 'payment_result.html', {'payment': payment, 'result': payment.status})


@login_required
def generate_invoice(request, order_id):
	"""Generate and download PDF invoice for an order"""
	order = get_object_or_404(Order, id=order_id, user=request.user)
	
	try:
		from weasyprint import HTML, CSS
		from io import BytesIO
		from django.http import HttpResponse
	except ImportError:
		messages.error(request, 'PDF generation not available. Please contact support.')
		return redirect('dashboard')
	
	html_string = render(request, 'invoice.html', {'order': order}).content.decode('utf-8')
	
	html = HTML(string=html_string, base_url=request.build_absolute_uri('/'))
	
	pdf = html.write_pdf()
	response = HttpResponse(pdf, content_type='application/pdf')
	response['Content-Disposition'] = f'attachment; filename="invoice-{order.id}.pdf"'
	return response


def verify_email(request):
	from .models import UserProfile
	token = request.GET.get('token')
	if not token:
		messages.error(request, 'Invalid verification link.')
		return redirect('home')
	
	try:
		profile = UserProfile.objects.get(email_verification_token=token)
		profile.email_verified = True
		profile.email_verification_token = ''
		profile.save()
		profile.user.is_active = True
		profile.user.save()
		messages.success(request, 'Email verified successfully! You can now login.')
		return redirect('login')
	except UserProfile.DoesNotExist:
		messages.error(request, 'Invalid or expired verification link.')
		return redirect('home')


@login_required
def profile(request):
	from .models import UserProfile
	profile, _ = UserProfile.objects.get_or_create(user=request.user)
	
	if request.method == 'POST':
		# Update profile
		profile.phone = request.POST.get('phone', '')
		profile.address = request.POST.get('address', '')
		profile.city = request.POST.get('city', '')
		profile.postal_code = request.POST.get('postal_code', '')
		profile.country = request.POST.get('country', 'Bangladesh')
		
		if 'avatar' in request.FILES:
			profile.avatar = request.FILES['avatar']
		
		profile.save()
		
		# Update user info
		request.user.first_name = request.POST.get('first_name', '')
		request.user.last_name = request.POST.get('last_name', '')
		request.user.email = request.POST.get('email', '')
		request.user.save()
		
		messages.success(request, 'Profile updated successfully!')
		return redirect('profile')
	
	return render(request, 'profile.html', {'profile': profile})
