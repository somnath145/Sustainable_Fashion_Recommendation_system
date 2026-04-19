from django.shortcuts import render
from django.core.paginator import Paginator
from ..ml_utils import df_fashion


def recommend(request):

    data = df_fashion.copy()
    categories = data['category'].unique().tolist()

    if request.method == "POST":
        persona = request.POST.get("persona")
        price_range = request.POST.get("price_range")
        rating = request.POST.get("rating")
        category = request.POST.get("category")

        request.session['persona'] = persona
        request.session['price_range'] = price_range
        request.session['rating'] = rating
        request.session['category'] = category

    else:
        persona = request.GET.get('persona') or request.session.get('persona')
        price_range = request.GET.get('price_range') or request.session.get('price_range')
        rating = request.GET.get('rating') or request.session.get('rating')
        category = request.GET.get('category') or request.session.get('category')

    # persona filtering
    if persona == "Eco-conscious":
        data = data[data['eco_score_norm'] >= 0.5]
    elif persona == "Price-sensitive":
        data = data.sort_values('price')
    elif persona == "Trend-driven":
        data = data.sample(frac=1).reset_index(drop=True)

    # price filtering
    if price_range == "<100":
        data = data[data['price'] < 100]
    elif price_range == "<500":
        data = data[(data['price'] > 100) & (data['price'] < 500)]
    elif price_range == "<1000":
        data = data[(data['price'] > 500) & (data['price'] < 1000)]
    elif price_range == ">1000":
        data = data[data['price'] > 1000]

    # rating
    if rating == "High":
        data = data[data['rating'] >= 4]
    elif rating == "Medium":
        data = data[(data['rating'] >= 3) & (data['rating'] < 4)]
    elif rating == "Low":
        data = data[data['rating'] < 3]

    # category
    if category != "all":
        data = data[data['category'] == category]

    data = data[['title','price','eco_score','rating','url','img_url','EcoFriendly','product_id']]

    paginator = Paginator(data.to_dict("records"), 40)
    page_obj = paginator.get_page(request.GET.get("page", 1))

    return render(request, "recommendation.html", {
        "recommendations": page_obj.object_list,
        "page_obj": page_obj,
        "persona": persona,
        "price_range": price_range,
        "rating": rating,
        "categories": categories,
        "category": category
    })
