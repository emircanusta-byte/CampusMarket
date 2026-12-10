from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///campusmarket.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)


class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False)
    icon = db.Column(db.String(10), nullable=False, default="📦")


class Sale(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(120), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    amount = db.Column(db.Float, nullable=False)


def product_dict(product):
    return {
        "id": product.id,
        "name": product.name,
        "price": product.price,
        "stock": product.stock,
        "icon": product.icon,
    }


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/products", methods=["GET", "POST"])
def products():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        name = str(data.get("name", "")).strip()
        try:
            price = float(data.get("price", 0))
            stock = int(data.get("stock", 0))
        except (TypeError, ValueError):
            return jsonify({"error": "Geçersiz fiyat veya stok."}), 400
        if not name or price < 0 or stock < 0:
            return jsonify({"error": "Ürün bilgileri geçerli değil."}), 400
        product = Product(name=name, price=price, stock=stock, icon=str(data.get("icon", "📦")))
        db.session.add(product)
        db.session.commit()
        return jsonify(product_dict(product)), 201

    return jsonify([product_dict(product) for product in Product.query.order_by(Product.id).all()])


@app.route("/api/products/<int:product_id>", methods=["PUT", "DELETE"])
def product_detail(product_id):
    product = db.session.get(Product, product_id)
    if not product:
        return jsonify({"error": "Ürün bulunamadı."}), 404

    if request.method == "DELETE":
        db.session.delete(product)
        db.session.commit()
        return jsonify({"success": True})

    data = request.get_json(silent=True) or {}
    name = str(data.get("name", product.name)).strip()
    try:
        price = float(data.get("price", product.price))
        stock = int(data.get("stock", product.stock))
    except (TypeError, ValueError):
        return jsonify({"error": "Geçersiz fiyat veya stok."}), 400
    if not name or price < 0 or stock < 0:
        return jsonify({"error": "Ürün bilgileri geçerli değil."}), 400

    product.name = name
    product.price = price
    product.stock = stock
    product.icon = str(data.get("icon", product.icon))
    db.session.commit()
    return jsonify(product_dict(product))


@app.route("/api/sales", methods=["GET", "POST"])
def sales():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        product = db.session.get(Product, data.get("product_id"))
        try:
            quantity = int(data.get("quantity", 0))
        except (TypeError, ValueError):
            return jsonify({"error": "Geçersiz adet."}), 400
        if not product:
            return jsonify({"error": "Ürün bulunamadı."}), 404
        if quantity < 1:
            return jsonify({"error": "Adet en az 1 olmalı."}), 400
        if quantity > product.stock:
            return jsonify({"error": "Yetersiz stok."}), 400

        amount = product.price * quantity
        product.stock -= quantity
        sale = Sale(product_name=product.name, quantity=quantity, amount=amount)
        db.session.add(sale)
        db.session.commit()
        return jsonify({"sale": {"name": sale.product_name, "quantity": quantity, "amount": amount}, "product": product_dict(product)}), 201

    sales_query = Sale.query.order_by(Sale.id.desc()).limit(20).all()
    revenue = db.session.query(db.func.coalesce(db.func.sum(Sale.amount), 0)).scalar()
    return jsonify({
        "revenue": revenue,
        "sales": [{"name": sale.product_name, "quantity": sale.quantity, "amount": sale.amount} for sale in sales_query],
    })


@app.route("/api/report")
def report():
    products = Product.query.order_by(Product.name).all()
    revenue = db.session.query(db.func.coalesce(db.func.sum(Sale.amount), 0)).scalar()
    lines = ["MARKET SATIŞ RAPORU", ""]
    lines.extend(f"{product.name}: {product.stock} adet kaldı" for product in products)
    lines.extend(["", f"Toplam gelir: {revenue:.2f} TL"])
    return "\n".join(lines), 200, {"Content-Type": "text/plain; charset=utf-8", "Content-Disposition": "attachment; filename=rapor.txt"}


with app.app_context():
    db.create_all()
    if Product.query.count() == 0:
        db.session.add_all([
            Product(name="Kahve", price=45, stock=20, icon="☕"),
            Product(name="Sandviç", price=75, stock=15, icon="🥪"),
            Product(name="Su", price=10, stock=50, icon="💧"),
            Product(name="Çikolata", price=30, stock=4, icon="🍫"),
        ])
        db.session.commit()


if __name__ == "__main__":
    app.run(debug=True)
