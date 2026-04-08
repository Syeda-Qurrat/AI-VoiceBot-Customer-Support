from sklearn.metrics import classification_report, confusion_matrix
from jiwer import wer

def evaluate_classification(y_true, y_pred):
    print(classification_report(y_true, y_pred))
    print("Confusion Matrix:\n", confusion_matrix(y_true, y_pred))

def compute_wer(reference, prediction):
    return wer(reference, prediction)