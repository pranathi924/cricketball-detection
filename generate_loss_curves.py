import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\PRANATHI KONA\runs\detect\train4\results.csv")

plt.figure(figsize=(10,6))

plt.plot(df['train/box_loss'], label='Train Box Loss')
plt.plot(df['val/box_loss'], label='Val Box Loss')

plt.plot(df['train/cls_loss'], label='Train Cls Loss')
plt.plot(df['val/cls_loss'], label='Val Cls Loss')

plt.plot(df['train/dfl_loss'], label='Train DFL Loss')
plt.plot(df['val/dfl_loss'], label='Val DFL Loss')

plt.xlabel("Epochs")
plt.ylabel("Loss")
plt.title("Training and Validation Loss Curves")
plt.legend()

plt.savefig(r"C:\Users\PRANATHI KONA\OneDrive\Desktop\Documents\CricketBallDetection\train4\loss_curve.png")

print("✅ loss_curve.png generated!")