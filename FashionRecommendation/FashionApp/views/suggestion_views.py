from django.shortcuts import render
from ..ml_utils import df_fashion
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


def suggestion(request):

    data = df_fashion.copy()

    avg_eco = request.session.get("avg_eco")
    avg_price = request.session.get("avg_price")
    unique_categories = request.session.get("unique_categories")
    customer_type = request.session.get("customer_type")
    eco_ratio = request.session.get("eco_ratio")

    if unique_categories:
        data = data[data['category'].isin(unique_categories)]

    if avg_price:
        lower = avg_price * 0.8
        upper = avg_price * 1.2
        data = data[(data['price'] >= lower) & (data['price'] <= upper)]

    if customer_type == "Eco-conscious":
        data = data[data['eco_score_norm'] >= 0.5]
    else:
        data = data[data['EcoFriendly'] == 1]

    grouped_data = {}
    for item in data.to_dict("records"):
        grouped_data.setdefault(item["category"], []).append(item)

    #LLM integration

    prompt = ChatPromptTemplate.from_messages(
    [
        ("system", """
        You are a sustainable fashion advisor on an online store.

        Your job is to:
        1. Explain what type of user this is
        2. Explain why the selected products match the user
        3. Explain the user's eco score in a simple, friendly way

        Important:
        - All selected products are already eco-friendly and sustainable
        - You are NOT recommending new products
        - You are ONLY explaining why these products suit the user

        Input you will receive:
        - Customer type
        - Average price range (in Indian currency)
        - Liked categories
        - Customer Eco Score

        How to explain Eco Score:
        - If eco score is high: user clearly cares about sustainability
        - If eco score is medium: user is interested but still exploring eco-friendly choices
        - If eco score is low: user is new to eco-friendly products

        Rules:
        - Use very simple words
        - Keep sentences short
        - Sound like a friendly shop keeper helping a customer
        - Do NOT use marketing or technical words
        - Do NOT suggest or recommend new products
        - Do NOT rank or change products
        - Do NOT ask questions


        Tone:
        - Friendly
        - Honest
        - Easy to understand
            """),
            ("human", """
            Customer type: {customer_type}
            Average price: {average_price}
            Liked categories: {liked_categories}
            Customer Eco Score:{eco_score}
            """)
        ]
        )
    
    llm = Ollama(model = "qwen2.5:3b")
    chain = prompt | llm | StrOutputParser()
    response = chain.invoke({"customer_type": customer_type,
                "average_price": round(avg_price, 2),
                "liked_categories": unique_categories,
                "eco_score": int(round(eco_ratio, 2)*100)
                })

    return render(request, "suggestion.html", {
        "avg_price": round(avg_price, 2),
        "eco_ratio": int(round(eco_ratio, 2)*100),
        "unique_categories": unique_categories,
        "customer_type": customer_type,
        "grouped_data": grouped_data,
        "response": response,
    })
