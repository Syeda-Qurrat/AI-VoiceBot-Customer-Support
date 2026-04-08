import torch
from transformers import BertTokenizer, BertForSequenceClassification

# Load model once
tokenizer = BertTokenizer.from_pretrained("saved_model")
model = BertForSequenceClassification.from_pretrained("saved_model")

model.eval()  # IMPORTANT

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

def predict_intent(text):
    with torch.no_grad():  # IMPORTANT
        inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)
        outputs = model(**inputs)

        probs = torch.nn.functional.softmax(outputs.logits, dim=-1)
        confidence, predicted_class = torch.max(probs, dim=1)

    return LABELS[predicted_class.item()], confidence.item()