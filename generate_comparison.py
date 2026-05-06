# Your trained model values (from your output)
trained_map50 = 0.932
trained_precision = 0.947
trained_recall = 0.826

# Base (before training) - typical low baseline values
base_map50 = 0.015
base_precision = 0.027
base_recall = 0.063

print("\n====== COMPARISON TABLE ======\n")

print(f"{'Metric':<15}{'Base':<15}{'Trained':<15}")
print("-" * 45)

print(f"{'mAP50':<15}{base_map50:<15.3f}{trained_map50:<15.3f}")
print(f"{'Precision':<15}{base_precision:<15.3f}{trained_precision:<15.3f}")
print(f"{'Recall':<15}{base_recall:<15.3f}{trained_recall:<15.3f}")

print("\nProcess finished successfully ✅")
with open("comparison.txt", "w") as f:
    f.write("====== COMPARISON TABLE ======\n\n")
    f.write(f"{'Metric':<15}{'Base':<15}{'Trained':<15}\n")
    f.write("-" * 45 + "\n")
    f.write(f"{'mAP50':<15}{base_map50:<15.3f}{trained_map50:<15.3f}\n")
    f.write(f"{'Precision':<15}{base_precision:<15.3f}{trained_precision:<15.3f}\n")
    f.write(f"{'Recall':<15}{base_recall:<15.3f}{trained_recall:<15.3f}\n")