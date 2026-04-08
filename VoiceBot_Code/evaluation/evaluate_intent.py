import pandas as pd
import torch
from transformers import BertTokenizer, BertForSequenceClassification
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

# Load model
tokenizer = BertTokenizer.from_pretrained("saved_model")
model = BertForSequenceClassification.from_pretrained("saved_model")
model.eval()

LABELS = [
    "account_help",
    "cancel_order",
    "complaint",
    "delivery_delay",
    "greeting",
    "order_status",
    "payment_issue",
    "product_info",
    "refund_request",
    "subscription_issue"
]

# Load dataset
df = pd.read_csv("data/train.csv")

y_true = []
y_pred = []

for text, label in zip(df["text"], df["label"]):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)

    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.nn.functional.softmax(outputs.logits, dim=-1)
        pred = torch.argmax(probs).item()

    y_true.append(label)
    y_pred.append(LABELS[pred])

# 📊 Classification Report
print("\nClassification Report:\n")
print(classification_report(y_true, y_pred))

# 📉 Confusion Matrix
cm = confusion_matrix(y_true, y_pred, labels=LABELS)

plt.figure(figsize=(10, 7))
sns.heatmap(cm, annot=True, fmt="d", xticklabels=LABELS, yticklabels=LABELS)
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix")
plt.savefig("evaluation/confusion_matrix.png")

print("\n✅ Confusion matrix saved!")