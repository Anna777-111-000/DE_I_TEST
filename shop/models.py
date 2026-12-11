from django.db import models
from datetime import datetime

class Categorys(models.Model):
    categoryid = models.AutoField(db_column='CategoryID', primary_key=True)
    category = models.TextField(db_column='Category', blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'Categorys'
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
    def __str__(self): return self.category

class Productions(models.Model):
    productionid = models.AutoField(db_column='ProductionID', primary_key=True)
    production = models.TextField(db_column='Production', blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'Productions'
        verbose_name = "Производство"
        verbose_name_plural = "Производства"
    def __str__(self): return self.production

class Tovarnames(models.Model):
    tovarnameid = models.AutoField(db_column='TovarNameID', primary_key=True)
    tovarname = models.TextField(db_column='TovarName', blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'TovarNames'
        verbose_name = "Наименование"
        verbose_name_plural = "Наименования"
    def __str__(self): return self.tovarname

class Sizes(models.Model):
    sizeid = models.AutoField(db_column='SizeID', primary_key=True)
    size = models.FloatField(db_column='Size', blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'Sizes'
        verbose_name = "Размер"
        verbose_name_plural = "Размеры"
    def __str__(self): return str(self.size)

class Roles(models.Model):
    roleid = models.AutoField(db_column='RoleID', primary_key=True)
    role = models.TextField(db_column='Role', blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'Roles'
        verbose_name = "Роль"
        verbose_name_plural = "Роли"
    def __str__(self): return self.role

class Subcategorys(models.Model):
    subcategoryid = models.AutoField(db_column='SubcategoryID', primary_key=True)
    subcategory = models.TextField(db_column='Subcategory', blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'Subcategorys'
        verbose_name = "Подкатегория"
        verbose_name_plural = "Подкатегории"
    def __str__(self): return self.subcategory

class Users(models.Model):
    userid = models.AutoField(db_column='UserID', primary_key=True)
    ferstname = models.TextField(db_column='Ferstname', blank=True, null=True)
    name = models.TextField(db_column='Name', blank=True, null=True)
    surname = models.TextField(db_column='Surname', blank=True, null=True)
    login = models.TextField(db_column='Login', blank=True, null=True)
    roleid = models.ForeignKey(Roles, models.DO_NOTHING, db_column='RoleID', blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'Users'
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
    def __str__(self): return f"{self.ferstname} {self.name} {self.surname}"

class Products(models.Model):
    productsid = models.AutoField(db_column='ProductsID', primary_key=True)
    images = models.TextField(db_column='Images', blank=True, null=True)
    tovarnameid = models.ForeignKey('Tovarnames', models.DO_NOTHING, db_column='TovarNameID', blank=True, null=True)
    productionid = models.ForeignKey(Productions, models.DO_NOTHING, db_column='ProductionID', blank=True, null=True)
    deskription = models.TextField(db_column='Deskription', blank=True, null=True)
    content = models.TextField(db_column='Content', blank=True, null=True)
    price = models.IntegerField(db_column='Price', blank=True, null=True)
    subcategoryid = models.ForeignKey('Subcategorys', models.DO_NOTHING, db_column='SubcategoryID', blank=True, null=True)
    categoryid = models.ForeignKey(Categorys, models.DO_NOTHING, db_column='CategoryID', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Products'
        verbose_name = "Товар"
        verbose_name_plural = "Товары"
    def __str__(self): return str(self.tovarnameid.tovarname)

    @property
    def total_stock(self):
        return sum(item.count for item in self.tovarnameid.stockitems_set.all())

    @property
    def bg_color(self):
        return "#FF8080" if self.total_stock <= 3 else "white"

    @property
    def count_as_word(self):
        return "Много" if self.total_stock > 5 else "Мало"

    @property
    def sale_price(self):
        prev_month = datetime.now().month - 1 or 12
        month_str = f".{prev_month:02d}."
        for detail in self.tovarnameid.orderdetails_set.all():
            if month_str in detail.orderid.date:
                return None
        return int(self.price * 0.75)

class Stockitems(models.Model):
    stockitemsid = models.AutoField(db_column='StockItemsID', primary_key=True)
    tovarnameid = models.ForeignKey('Tovarnames', models.DO_NOTHING, db_column='TovarNameID', blank=True, null=True)
    sizeid = models.ForeignKey(Sizes, models.DO_NOTHING, db_column='SizeID', blank=True, null=True)
    count = models.IntegerField(db_column='Count', blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'StockItems'
        verbose_name = "Остаток"
        verbose_name_plural = "Остатки"
    def __str__(self): return f"{self.tovarnameid.tovarname} ({self.sizeid.size})"

class Orders(models.Model):
    ordersid = models.AutoField(db_column='OrdersID', primary_key=True)
    number = models.IntegerField(db_column='Number', blank=True, null=True)
    date = models.TextField(db_column='Date', blank=True, null=True)
    userid = models.ForeignKey('Users', models.DO_NOTHING, db_column='UserID', blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'Orders'
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"

    def __str__(self): return f"Заказ № {self.number}"

class Orderdetails(models.Model):
    orderdetailid = models.AutoField(db_column='OrderDetailID', primary_key=True)
    count = models.IntegerField(db_column='Count', blank=True, null=True)
    price = models.IntegerField(db_column='Price', blank=True, null=True)
    orderid = models.ForeignKey('Orders', models.DO_NOTHING, db_column='OrderID', blank=True, null=True)
    tovarnameid = models.ForeignKey('Tovarnames', models.DO_NOTHING, db_column='TovarNameID', blank=True, null=True)
    sizeid = models.ForeignKey('Sizes', models.DO_NOTHING, db_column='SizeID', blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'OrderDetails'
        verbose_name = "Позиция заказа"
        verbose_name_plural = "Позиции заказов"
    def __str__(self): return f"{self.tovarnameid.tovarname} (Размер: {self.sizeid.size})"