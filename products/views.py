from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Order, OrderItem, Product


def home(request):
    products = Product.objects.all().order_by("-created_at")

    category = request.GET.get("category")
    search = request.GET.get("search")

    if category:
        products = products.filter(category__iexact=category)

    if search:
        products = products.filter(name__icontains=search)

    categories = (
        Product.objects
        .values_list("category", flat=True)
        .distinct()
    )

    return render(
        request,
        "products/home.html",
        {
            "products": products,
            "categories": categories,
        }
    )


def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    return render(
        request,
        "products/product_detail.html",
        {
            "product": product
        }
    )


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if product.stock <= 0:
        messages.error(request, "This product is out of stock.")
        return redirect("product_detail", product_id=product.id)

    cart = request.session.get("cart", {})

    product_id_str = str(product.id)

    if product_id_str in cart:
        if cart[product_id_str] < product.stock:
            cart[product_id_str] += 1
        else:
            messages.warning(
                request,
                "You cannot add more than available stock."
            )
    else:
        cart[product_id_str] = 1

    request.session["cart"] = cart
    request.session.modified = True

    messages.success(
        request,
        f"{product.name} added to cart."
    )

    return redirect("cart")


def cart(request):
    cart_data = request.session.get("cart", {})

    cart_items = []
    total = Decimal("0.00")

    for product_id, quantity in cart_data.items():

        product = get_object_or_404(
            Product,
            id=product_id
        )

        subtotal = product.price * quantity

        total += subtotal

        cart_items.append(
            {
                "product": product,
                "quantity": quantity,
                "subtotal": subtotal,
            }
        )

    return render(
        request,
        "products/cart.html",
        {
            "cart_items": cart_items,
            "total": total,
        }
    )


def update_cart(request, product_id):

    if request.method != "POST":
        return redirect("cart")

    quantity = int(request.POST.get("quantity", 1))

    product = get_object_or_404(
        Product,
        id=product_id
    )

    cart_data = request.session.get("cart", {})

    if quantity <= 0:

        cart_data.pop(
            str(product_id),
            None
        )

    elif quantity <= product.stock:

        cart_data[str(product_id)] = quantity

    else:

        messages.error(
            request,
            f"Only {product.stock} items available."
        )

    request.session["cart"] = cart_data
    request.session.modified = True

    return redirect("cart")


def remove_from_cart(request, product_id):

    cart_data = request.session.get("cart", {})

    cart_data.pop(
        str(product_id),
        None
    )

    request.session["cart"] = cart_data
    request.session.modified = True

    messages.success(
        request,
        "Product removed from cart."
    )

    return redirect("cart")


@login_required
def checkout(request):

    cart_data = request.session.get("cart", {})

    if not cart_data:
        messages.warning(
            request,
            "Your cart is empty."
        )

        return redirect("home")

    cart_items = []
    total = Decimal("0.00")

    for product_id, quantity in cart_data.items():

        product = get_object_or_404(
            Product,
            id=product_id
        )

        subtotal = product.price * quantity

        total += subtotal

        cart_items.append(
            {
                "product": product,
                "quantity": quantity,
                "subtotal": subtotal,
            }
        )

    if request.method == "POST":

        address = request.POST.get("address")
        phone = request.POST.get("phone")

        if not address or not phone:

            messages.error(
                request,
                "Please enter address and phone number."
            )

            return redirect("checkout")

        for item in cart_items:

            if item["quantity"] > item["product"].stock:

                messages.error(
                    request,
                    f"Not enough stock for {item['product'].name}."
                )

                return redirect("cart")

        order = Order.objects.create(
            user=request.user,
            total_amount=total,
            address=address,
            phone=phone
        )

        for item in cart_items:

            product = item["product"]

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item["quantity"],
                price=product.price
            )

            product.stock -= item["quantity"]
            product.save()

        request.session["cart"] = {}
        request.session.modified = True

        return redirect(
            "order_success",
            order_id=order.id
        )

    return render(
        request,
        "products/checkout.html",
        {
            "cart_items": cart_items,
            "total": total,
        }
    )


@login_required
def order_success(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    return render(
        request,
        "products/order_success.html",
        {
            "order": order
        }
    )


@login_required
def my_orders(request):

    orders = Order.objects.filter(
        user=request.user
    ).order_by("-created_at")

    return render(
        request,
        "products/my_orders.html",
        {
            "orders": orders
        }
    )