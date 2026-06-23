import random
import sys
import io
import matplotlib.pyplot as plt
import numpy as np

# 修复Windows控制台GBK编码问题，避免UnicodeEncodeError
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# 增加递归深度限制
sys.setrecursionlimit(200000)

# 全局比较计数器（每次调用前重置）
comp_count = 0


def bubble_sort(arr):
    global comp_count
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - i - 1):
            comp_count += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


def merge_sort(arr, sub_log=None):
    global comp_count
    if len(arr) <= 1:
        return arr
    if sub_log is not None:
        sub_log.append(len(arr))
    mid = len(arr) // 2
    left = merge_sort(arr[:mid], sub_log)
    right = merge_sort(arr[mid:], sub_log)

    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        comp_count += 1
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(arr, sub_log=None):
    global comp_count
    if len(arr) <= 1:
        return arr
    if sub_log is not None:
        sub_log.append(len(arr))
    pivot = arr[-1]
    less = []
    greater = []
    for x in arr[:-1]:
        comp_count += 1
        if x <= pivot:
            less.append(x)
        else:
            greater.append(x)
    return quick_sort(less, sub_log) + [pivot] + quick_sort(greater, sub_log)


# ==================== 主实验流程 ====================
if __name__ == "__main__":
    sizes = [10, 100, 1000, 2000, 5000, 10000, 100000]
    repeats = 5  # 每个规模重复5次取平均

    # 存储结果：字典 key=算法名, value=[avg_comps_for_each_size]
    results = {
        "Bubble": [],
        "Merge": [],
        "Quick": []
    }

    print("Running sorting algorithm experiment (5 repeats per size)...")
    for n in sizes:
        print(f"  Processing size n = {n} ...", end="")

        bubble_comps = []
        merge_comps = []
        quick_comps = []

        for _ in range(repeats):
            # 生成随机数组（每次独立）
            arr = [random.randint(0, 100000) for _ in range(n)]

            # 冒泡排序（仅小规模）
            if n <= 10000:
                temp = arr.copy()
                comp_count = 0
                bubble_sort(temp)
                bubble_comps.append(comp_count)

            # 合并排序
            temp = arr.copy()
            comp_count = 0
            merge_sort(temp)
            merge_comps.append(comp_count)

            # 快速排序
            temp = arr.copy()
            comp_count = 0
            quick_sort(temp)
            quick_comps.append(comp_count)

        # 取平均（若未运行则填 NaN）
        results["Bubble"].append(np.mean(bubble_comps) if n <= 10000 else np.nan)
        results["Merge"].append(np.mean(merge_comps))
        results["Quick"].append(np.mean(quick_comps))

        print(" [OK]")

    # ==================== 绘图部分 ====================
    plt.figure(figsize=(10, 6))
    ax = plt.gca()

    # 将 sizes 转为 numpy 数组便于计算
    sizes_np = np.array(sizes)

    # 绘制实际数据点（log-log）
    plt.loglog(sizes, results["Bubble"], 'o-', label='Bubble Sort (avg)', linewidth=2, markersize=6)
    plt.loglog(sizes, results["Merge"], 's-', label='Merge Sort (avg)', linewidth=2, markersize=6)
    plt.loglog(sizes, results["Quick"], '^-', label='Quick Sort (avg)', linewidth=2, markersize=6)

    # 添加理论参考线（用于对比）
    # O(n^2) 理论线：y = c * n^2；用 n=1000 时的 Bubble 值拟合 c
    if not np.isnan(results["Bubble"][2]):  # n=1000 对应索引2
        c_bubble = results["Bubble"][2] / (1000**2)
        y_quad = c_bubble * sizes_np**2
        plt.loglog(sizes_np, y_quad, '--', color='gray', alpha=0.7, label=r'Theory: $O(n^2)$')

    # O(n log n) 理论线：y = c * n * log2(n)
    # 用 n=1000 时的 Merge 值拟合 c
    if not np.isnan(results["Merge"][2]):
        c_merge = results["Merge"][2] / (1000 * np.log2(1000))
        y_nlogn = c_merge * sizes_np * np.log2(sizes_np)
        plt.loglog(sizes_np, y_nlogn, '-.', color='orange', alpha=0.7, label=r'Theory: $O(n \log n)$')

    # 设置图表属性
    plt.xlabel('Input Size $n$', fontsize=12)
    plt.ylabel('Number of Comparisons', fontsize=12)
    plt.title('Comparison Count vs Input Size for Sorting Algorithms\n(log-log scale)', fontsize=14, fontweight='bold')
    plt.grid(True, which="both", ls="--", alpha=0.5)
    plt.legend(fontsize=11)
    plt.tight_layout()

    # 保存图像（可选）
    # plt.savefig("sorting_comparison_loglog.png", dpi=300, bbox_inches='tight')

    plt.show()

    # 打印表格数据供报告引用
    print("\n" + "="*80)
    print("[RESULT] Experiment Summary (Average Comparison Count):")
    print(f"{'Size':<8} {'Bubble':<12} {'Merge':<12} {'Quick':<12}")
    print("-"*50)
    for i, n in enumerate(sizes):
        b = f"{results['Bubble'][i]:.0f}" if not np.isnan(results['Bubble'][i]) else "N/A"
        m = f"{results['Merge'][i]:.0f}"
        q = f"{results['Quick'][i]:.0f}"
        print(f"{n:<8} {b:<12} {m:<12} {q:<12}")

    # 额外：输出理论复杂度验证提示
    print("\n[NOTE] Observation Tips:")
    print(" - Bubble Sort should be close to a line with slope 2 in log-log plot (O(n^2))")
    print(" - Merge & Quick Sort should be close to a line with slope 1 (O(n log n))")