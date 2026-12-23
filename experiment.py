"""用三次模拟实验的准确率练习 Python 和 GitHub。"""

from statistics import mean

accuracies = [0.82, 0.86, 0.91]
print(f"实验次数：{len(accuracies)}")
print(f"平均准确率：{mean(accuracies):.2%}")
print(f"最高准确率：{max(accuracies):.2%}")
