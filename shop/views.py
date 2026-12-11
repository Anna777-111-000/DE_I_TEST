from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from datetime import datetime
from .models import Products, Stockitems, Orders, Orderdetails, Users, Categorys


def login_view(request):
    if request.method == 'POST':
        login = request.POST.get('login')
        user = Users.objects.filter(login=login).first()
        if user:
            request.session['user_id'] = user.userid
            request.session['role_id'] = user.roleid.roleid
            return redirect('home')
        return render(request, 'login.html', {'error': 'Пользователь не найден'})
    return render(request, 'login.html')


def logout_view(request):
    request.session.flush()
    return redirect('login')


def home_view(request):
    products = Products.objects.all()
    categories = Categorys.objects.all()

    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(categoryid=category_id)

    search_query = request.GET.get('search')
    if search_query:
        search_query = search_query.strip()
        if search_query:
            products = products.filter(
                Q(tovarnameid__tovarname__icontains=search_query) |
                Q(deskription__icontains=search_query)
            )

    sort = request.GET.get('sort')
    if sort == 'asc':
        products = products.order_by('price')
    elif sort == 'desc':
        products = products.order_by('-price')

    return render(request, 'home.html', {
        'products': products,
        'categories': categories,
        'current_category': category_id,
        'current_sort': sort,
        'current_search': search_query
    })


def manager_orders_view(request):
    if request.session.get('role_id') not in [1, 2]:
        return redirect('home')
    orders = Orders.objects.all()
    return render(request, 'manager_orders.html', {'orders': orders})


def order_detail_view(request, pk):
    if request.session.get('role_id') not in [1, 2]:
        return redirect('home')
    order = get_object_or_404(Orders, ordersid=pk)
    details = Orderdetails.objects.filter(orderid=order)
    total_sum = sum(item.price * item.count for item in details)
    return render(request, 'order_detail.html', {
        'order': order,
        'details': details,
        'total_sum': total_sum
    })


def product_detail_view(request, pk):
    product = get_object_or_404(Products, productsid=pk)
    stock_items = Stockitems.objects.filter(tovarnameid=product.tovarnameid, count__gt=0)
    return render(request, 'product_detail.html', {
        'product': product,
        'stock_items': stock_items
    })


def add_to_cart(request, si_id):
    if not request.session.get('user_id'):
        return redirect('login')
    si = get_object_or_404(Stockitems, stockitemsid=si_id)
    cart = request.session.get('cart', {})
    si_id_str = str(si_id)
    cart[si_id_str] = cart.get(si_id_str, 0) + 1
    request.session['cart'] = cart
    product = Products.objects.filter(tovarnameid=si.tovarnameid).first()
    return redirect('product_detail', pk=product.productsid)


def cart_view(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total_sum = 0
    for si_id, count in cart.items():
        si = Stockitems.objects.filter(stockitemsid=si_id).first()
        if si:
            product = Products.objects.filter(tovarnameid=si.tovarnameid).first()
            if product:
                price = product.sale_price if product.sale_price else product.price
                item_total = price * count
                total_sum += item_total
                cart_items.append({
                    'si': si,
                    'product': product,
                    'count': count,
                    'price': price,
                    'total': item_total
                })
    return render(request, 'cart.html', {'cart_items': cart_items, 'total_sum': total_sum})


def checkout_view(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('cart')
    user = Users.objects.filter(userid=request.session.get('user_id')).first()
    order = Orders.objects.create(
        number=int(datetime.now().timestamp()),
        date=datetime.now().strftime("%d.%m.%Y"),
        userid=user
    )
    for si_id, count in cart.items():
        si = Stockitems.objects.filter(stockitemsid=si_id).first()
        if si:
            product = Products.objects.filter(tovarnameid=si.tovarnameid).first()
            if product:
                price = product.sale_price if product.sale_price else product.price
                Orderdetails.objects.create(
                    orderid=order,
                    tovarnameid=si.tovarnameid,
                    sizeid=si.sizeid,
                    count=count,
                    price=price
                )
                si.count -= count
                si.save()
    request.session['cart'] = {}
    return render(request, 'success.html', {'order': order})