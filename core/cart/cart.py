from shop.models import ProductModel, ProductStatusType
from .models import *


class CartSession:
    total_payment_price = 0

    def __init__(self, session, user=None):
        self.session = session
        self.user = user
        self._cart = self.session.setdefault(
            "cart",
            {
                "items": [],
                "total_price": 0,
                "total_items": 0,
            },
        )
        # تبدیل داده‌های قدیمی session (که عدد هستند) به رشته
        for item in self._cart["items"]:
            item["product_id"] = str(item["product_id"])

    def update_product_quantity(self, product_id, quantity):
        product_id = str(product_id)
        for item in self._cart["items"]:
            if product_id == item["product_id"]:
                item["quantity"] = quantity
                break
        self.save()

    def add_product(self, product_id):
        product_id = str(product_id)
        for item in self._cart["items"]:
            if product_id == item["product_id"]:
                item["quantity"] += 1
                break
        else:
            new_item = {"product_id": product_id, "quantity": 1}
            self._cart["items"].append(new_item)
        self.save()

    def remove_product(self, product_id):
        product_id = str(product_id)
        for item in self._cart["items"]:
            if product_id == item["product_id"]:
                self._cart["items"].remove(item)
                break
        self.save()

    def clear(self):
        self._cart = self.session["cart"] = {"items": []}
        self.save()

    def get_cart_dict(self):
        return self._cart

    def get_items(self):
        self.total_payment_price = 0
        total_items = 0
        result = []
        for item in self._cart["items"]:
            product_obj = ProductModel.objects.filter(
                id=item["product_id"], status=ProductStatusType.publish.value
            ).first()
            if not product_obj:
                continue
            total = int(item["quantity"]) * product_obj.get_price()
            self.total_payment_price += total
            total_items += item["quantity"]
            result.append({**item, "product_obj": product_obj, "total_price": total})

        self._cart["total_price"] = self.total_payment_price
        self._cart["total_items"] = total_items
        self.session.modified = True
        return result

    def get_total_payment_price(self):
        return self.total_payment_price

    def get_total_quantity(self):
        return len(self._cart["items"])

    def save(self):
        self.session.modified = True

    def sync_cart_items_from_db(self, user):
        cart, created = CartModel.objects.get_or_create(user=user)
        cart_items = CartItemModel.objects.filter(cart=cart)

        for cart_item in cart_items:
            for item in self._cart["items"]:
                if str(cart_item.product_id) == item["product_id"]:
                    cart_item.quantity = item["quantity"]
                    cart_item.save()
                    break
            else:
                new_item = {
                    "product_id": str(cart_item.product_id),
                    "quantity": cart_item.quantity,
                }
                self._cart["items"].append(new_item)

        self.merge_cart_session_in_db(user)
        self.save()

    def merge_cart_session_in_db(self, user):
        cart, created = CartModel.objects.get_or_create(user=user)

        for item in self._cart["items"]:
            product_obj = ProductModel.objects.filter(
                id=item["product_id"], status=ProductStatusType.publish.value
            ).first()
            if product_obj is None:
                continue
            cart_item, created = CartItemModel.objects.get_or_create(
                cart=cart, product=product_obj
            )
            cart_item.quantity = item["quantity"]
            cart_item.save()

        session_product_ids = [item["product_id"] for item in self._cart["items"]]
        CartItemModel.objects.filter(cart=cart).exclude(
            product__id__in=session_product_ids
        ).delete()