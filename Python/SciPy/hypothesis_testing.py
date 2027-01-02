import numpy as np
from scipy import stats
group_a = np.array([78, 85, 90, 88, 76, 95, 89])
group_b = np.array([65, 70, 72, 68, 74, 69, 71])
t_statistic, p_value = stats.ttest_ind(
    group_a,
    group_b
)
print("T-Statistic:", round(t_statistic, 3))
print("P-Value:", round(p_value, 5))
if p_value < 0.05:
    print("Significant difference between groups")
else:
    print("No significant difference between groups")
