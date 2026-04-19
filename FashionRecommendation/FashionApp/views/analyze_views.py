import uuid
import numpy as np
from django.shortcuts import render
from ..ml_utils import df_fashion, kmeans, scaler
from ..models import UserSummary


def analyze_user(request):

    # 1. Create / reuse user_id
    if "user_id" not in request.session:
        request.session["user_id"] = str(uuid.uuid4())
    
    user_id = request.session["user_id"]

    # 2. Get liked products
    liked = request.session.get("liked_products", [])

    if not liked:
        return render(request, "analysis.html", {
            "persona": None,
            "message": "No liked products yet!"
        })

    liked_df = df_fashion[df_fashion["product_id"].isin(liked)]

    # 3. Feature calculation
    avg_eco = liked_df['eco_score_norm'].mean()
    avg_price = liked_df['price'].mean()
    variety = liked_df['category'].nunique()
    unique_categories = liked_df['category'].unique().tolist()
    eco_ratio = liked_df['EcoFriendly'].mean()
    all_categories = liked_df['category'].tolist()

    request.session.update({
        "avg_eco": avg_eco,
        "avg_price": avg_price,
        "unique_categories": unique_categories,
        "eco_ratio" : eco_ratio,
    })

    # 4. Persona prediction
    features = scaler.transform([[avg_eco, avg_price, variety, eco_ratio]])
    cluster_id = kmeans.predict(features)[0]

    persona = (
        "Eco-conscious" if cluster_id == 0
        else "Price-sensitive" if cluster_id == 1
        else "Trend-driven"
    )

    request.session["customer_type"] = persona

    # 5. SAVE or UPDATE user summary
    UserSummary.objects.update_or_create(
        user_id = user_id,
        defaults={
            "customer_type": persona,
            "avg_price": avg_price,
            "avg_eco": avg_eco,
            "eco_ratio": eco_ratio,
            "variety": variety,
            "liked_categories": all_categories, 
        }
    )

    return render(request, "analysis.html", {
        "liked_products": liked_df.to_dict("records"),
        "persona": persona,
        "liked_count": len(liked),
        "cluster_id": cluster_id,
        "avg_price": round(avg_price),
        "variety": variety,
        "unique_categories": unique_categories,
        "eco_ratio": int(round(eco_ratio, 2)*100),
    })
