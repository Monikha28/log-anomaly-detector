import pickle
from sklearn.ensemble import IsolationForest
from sklearn.feature_extraction.text import TfidfVectorizer

# Sample normal logs (realistic)
log_data = [
    "GET 200 /api/data",
    "POST 201 /user/login",
    "GET 200 /home",
    "POST 200 /api/upload",
    "PUT 204 /user/profile",
    "DELETE 200 /api/remove",
    "GET 302 /redirect",
    "GET 200 /status",
    "GET 200 /api/product/list",
    "GET 200 /dashboard",
    "GET 200 /api/items",
    "POST 200 /api/orders",
    "GET 200 /products",
    "POST 200 /api/cart",
    "PUT 200 /api/cart/update"
]

# Vectorize the log data
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(log_data)

# Train Isolation Forest model
model = IsolationForest(contamination=0.1, random_state=42)
model.fit(X)

# Save the model and vectorizer
with open('model.pkl', 'wb') as model_file:
    pickle.dump(model, model_file)

with open('vectorizer.pkl', 'wb') as vec_file:
    pickle.dump(vectorizer, vec_file)

print("✅ Model and vectorizer saved successfully.")
