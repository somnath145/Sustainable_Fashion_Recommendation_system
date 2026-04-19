
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from django.shortcuts import render
from django.conf import settings
from django.db.models import Avg, Count
from collections import Counter
from ..models import UserSummary
import os
import json   # ✅ NEW


def brand_dashboard(request):
    users = UserSummary.objects.all()

    # -----------------------
    # 1. Market Segmentation
    # -----------------------
    user_data = users.values("customer_type").annotate(count=Count("id"))
    labels = [u["customer_type"] for u in user_data]
    counts = [u["count"] for u in user_data]

    plt.figure()
    plt.pie(counts, labels=labels, autopct='%1.1f%%')
    plt.title("Market Segmentation by User Type")
    seg_path = os.path.join(settings.MEDIA_ROOT, "segmentation.png")
    plt.savefig(seg_path)
    plt.close()

    # -----------------------
    # 2. Sustainability Awareness
    # -----------------------
    eco_data = users.values("customer_type").annotate(avg_eco=Avg("eco_ratio"))
    eco_labels = [u["customer_type"] for u in eco_data]
    eco_values = [u["avg_eco"] for u in eco_data]

    plt.figure()
    plt.bar(eco_labels, eco_values)
    plt.title("Average Eco Ratio by User Type")
    plt.ylabel("Eco Ratio")
    plt.xticks(rotation=20)
    eco_path = os.path.join(settings.MEDIA_ROOT, "eco_ratio.png")
    plt.savefig(eco_path)
    plt.close()

    # -----------------------
    # 3. Average Price
    # -----------------------
    price_data = users.values("customer_type").annotate(avg_price=Avg("avg_price"))
    price_labels = [u["customer_type"] for u in price_data]
    price_values = [u["avg_price"] for u in price_data]

    plt.figure()
    plt.bar(price_labels, price_values)
    plt.title("Average Price Preference by User Type")
    plt.ylabel("Price (₹)")
    plt.xticks(rotation=20)
    price_path = os.path.join(settings.MEDIA_ROOT, "avg_price.png")
    plt.savefig(price_path)
    plt.close()

    # -----------------------
    # 4. Trending Categories (FIXED FOR CHART.JS ✅)
    # -----------------------
    all_categories = []

    for user in users:
        if user.liked_categories:
            all_categories.extend(user.liked_categories)

    category_count = Counter(all_categories)
    top_categories = category_count.most_common(5)

    trend_labels = [item[0] for item in top_categories]
    trend_counts = [item[1] for item in top_categories]

    # -----------------------
    # Render
    # -----------------------
    return render(request, "brand_dashboard.html", {
        "seg_img": "segmentation.png",
        "eco_img": "eco_ratio.png",
        "price_img": "avg_price.png",

        # ✅ IMPORTANT: Convert to JSON
        "trend_labels": json.dumps(trend_labels),
        "trend_counts": json.dumps(trend_counts),

        "users": users,
        "user_count": users.count()
    })