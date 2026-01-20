import re

import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

# Data preparation
quarters = ['FY23 Q1', 'FY23 Q2', 'FY23 Q3', 'FY23 Q4',
            'FY24 Q1', 'FY24 Q2', 'FY24 Q3', 'FY24 Q4',
            'FY25 Q1', 'FY25 Q2', 'FY25 Q3', 'FY25 Q4',
            'FY26 Q1', 'FY26 Q2 (Est)']
margins = [22.9, -31.4, -16.1, -9.1,
           0.8, 20.0, 28.1, 36.5,
           39.5, 36.0, 39.0, 45.7,
           56.0, 67.0]


def parse_year_quarter(label: str) -> tuple[int, int]:
    """Extract fiscal year and quarter number from a label like 'FY24 Q2'."""
    year_match = re.search(r'FY(\d+)', label)
    quarter_match = re.search(r'Q(\d+)', label)
    year = int(year_match.group(1)) if year_match else 0
    quarter = int(quarter_match.group(1)) if quarter_match else 0
    return year, quarter


years, quarter_nums = zip(*(parse_year_quarter(q) for q in quarters))

# Create 3D figure
fig = plt.figure(figsize=(14, 7))
ax = fig.add_subplot(111, projection='3d')

# Plot the main 3D line (up to FY26 Q1)
ax.plot(years[:-1], quarter_nums[:-1], margins[:-1],
        marker='o', color='#0052cc', linewidth=2.5, label='Historical Actuals')

# Plot the projection line (FY26 Q1 to Q2)
ax.plot(years[-2:], quarter_nums[-2:], margins[-2:],
        marker='o', color='#ff6600', linestyle='--', linewidth=2.5, label='Guidance / Est')

# Add a zero line for breakeven reference on the same trajectory
ax.plot(years, quarter_nums, [0] * len(quarters),
        color='gray', linestyle='--', linewidth=1, alpha=0.6)

# Annotations for key points
ax.text(years[1], quarter_nums[1] + 0.2, margins[1] - 5,
        'Cycle Bottom\n(-31.4%)', ha='center', va='top', color='red', weight='bold')

ax.text(years[12], quarter_nums[12] - 0.25, margins[12] + 4,
        'AI Driven\nExplosion', ha='center', va='bottom', color='green', weight='bold')

# Formatting
ax.set_title('Micron (MU) Gross Margin Trend: From "Valley of Death" to "AI Supercycle"',
             fontsize=14, weight='bold')
ax.set_xlabel('Fiscal Year', fontsize=12)
ax.set_ylabel('Quarter', fontsize=12)
ax.set_zlabel('Gross Margin (%)', fontsize=12)

ax.set_xticks(sorted(set(years)))
ax.set_xticklabels([f'FY{yr}' for yr in sorted(set(years))])
ax.set_yticks([1, 2, 3, 4])
ax.set_yticklabels(['Q1', 'Q2', 'Q3', 'Q4'])
ax.zaxis.set_major_formatter(mtick.PercentFormatter())

ax.view_init(elev=20, azim=-45)
plt.legend()
plt.tight_layout()
plt.show()
