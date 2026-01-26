# PromptQuest Batch Evaluation System - Usage Guide

## Overview

The Batch Evaluation System processes PromptQuest attempt data and generates comprehensive evaluation reports with **learning metrics** and **gaming detection** for individual users or entire cohorts.

---

## Quick Start

### 1. Evaluate All Users in a Dataset

```bash
python batch_evaluation.py --input data.csv --output results.xlsx
```

### 2. Evaluate Single User

```bash
python batch_evaluation.py --input data.csv --user RBERO02 --output rbero02_eval.xlsx
```

### 3. Export to CSV Instead of Excel

```bash
python batch_evaluation.py --input data.csv --format csv
```

---

## Command Line Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--input` | `-i` | **Required.** Path to input CSV file | - |
| `--output` | `-o` | Output filename | Auto-generated with timestamp |
| `--format` | `-f` | Output format: `csv` or `xlsx` | `xlsx` |
| `--user` | `-u` | Evaluate single user by LDAP ID | All users |
| `--output-dir` | - | Output directory | `/mnt/user-data/outputs` |
| `--quiet` | `-q` | Suppress progress messages | Off |

---

## Input Data Requirements

Your CSV file must contain these columns:

| Column | Type | Description |
|--------|------|-------------|
| `LDAP ID` | string | User identifier |
| `Username` | string | User's display name |
| `Timestamp` | datetime | When attempt was made |
| `Total Score` | int | Overall score (0-200) |
| `Scenario ID` | string | Challenge identifier |
| `User Prompt` | string | Submitted prompt text |
| `Clarity Score` | int | Component score |
| `Specificity Score` | int | Component score |
| `Structure Score` | int | Component score |
| `Task Alignment Score` | int | Component score |

**Optional columns:**
- `Pillar` - Business unit/category
- `Feedback` - Scoring feedback
- Any other metadata

---

## Output Files

### 1. Excel Workbook (`.xlsx`)

The Excel output contains **multiple sheets**:

#### Sheet 1: "User Evaluations"
Complete evaluation data for all users with **56 columns**:

**Basic Information (7 columns)**
- `ldap_id` - User identifier
- `username` - Display name
- `total_attempts` - Total submissions
- `date_first_attempt` - First activity date
- `date_last_attempt` - Most recent activity
- `days_active` - Number of active days
- `avg_score` - Average total score

**Score Statistics (6 columns)**
- `median_score` - Median total score
- `min_score` - Lowest score achieved
- `max_score` - Highest score achieved
- `score_std_dev` - Score standard deviation
- `perfect_score_count` - Number of perfect (200) scores
- `perfect_score_rate` - Percentage of perfect scores

**Learning Metrics (13 columns)**
- `learning_composite_score` - Overall learning rate (0-100)
- `learning_assessment` - Label: "Exceptional Learner", "Advanced Learner", etc.
- `learning_velocity_current` - Current rate of improvement
- `learning_velocity_mean` - Average rate of improvement
- `learning_efficiency` - Score improvement per attempt
- `mastery_score` - Overall mastery (0-100)
- `consistency_score` - Score consistency (0-100)
- `ceiling_achievement` - % of near-perfect scores
- `retention_score` - Ability to maintain peak performance
- `levels_achieved` - Number of difficulty levels completed
- `level_progression_velocity` - Levels per day
- `avg_attempts_per_level` - Average attempts before progressing
- `intra_level_rate_L1` through `L4` - Learning rate within each level

**Gaming Detection (20 columns)**
- `gaming_score` - Overall gaming score (0-100)
- `gaming_verdict` - Verdict: "CONFIRMED GAMING", "HIGHLY SUSPICIOUS", etc.
- `gaming_confidence` - Confidence level: "VERY HIGH", "HIGH", etc.
- `gaming_signals_detected` - Number of gaming signals found
- `gaming_signals_list` - Semicolon-separated list of signals
- `is_gaming` - Boolean flag (TRUE if gaming detected)
- `gaming_signal_X` - Boolean for each of 7 signals
- `gaming_signal_X_severity` - Severity: "CRITICAL", "HIGH", "MODERATE"

**Labels & Recommendations (7 columns)**
- `overall_status` - Overall assessment with emoji
  - 🚨 FLAGGED - Gaming Detected
  - ⚠️ SUSPICIOUS - Monitor
  - ⭐ EXCEPTIONAL - Legitimate High Performer
  - ✓ ADVANCED - Strong Progress
  - → MODERATE - Steady Learning
  - ↓ SLOW - Needs Support
  - ⚠️ STRUGGLING - Intervention Required
- `priority` - Action priority: CRITICAL, HIGH, MEDIUM, LOW
- `performance_category` - Score bracket: Expert, Advanced, Intermediate, Beginner
- `engagement_level` - Activity level based on attempts/day
- `consistency_category` - Consistency assessment
- `recommendation` - Specific action recommendation
- `risk_level` - Gaming risk: CRITICAL, HIGH, MEDIUM, LOW

#### Sheet 2: "Summary Statistics"
Aggregate statistics across all users:
- Total users evaluated
- Total attempts
- Date range
- Gaming detection summary (flagged, suspicious, legitimate)
- Learning score distributions
- Risk level breakdown

#### Sheet 3: "Flagged Users" (if any)
Users with `is_gaming = TRUE`, sorted by gaming score (highest first)

#### Sheet 4: "Top Performers" (if any)
Legitimate users (not gaming) with learning score ≥ 60, sorted by learning score (highest first)

---

### 2. CSV Output (`.csv`)

Single file with all evaluation columns (same as "User Evaluations" sheet)

---

### 3. Text Report (`evaluation_report.txt`)

Human-readable summary report including:
- Gaming detection summary with flagged users
- Top 10 legitimate learners
- Users needing support
- Recommendations for each category

---

## Example Usage Scenarios

### Scenario 1: Weekly Cohort Analysis

```bash
# Export all users from past week to Excel
python batch_evaluation.py \
  --input weekly_data_2026_01_20.csv \
  --output weekly_report_2026_01_20.xlsx \
  --format xlsx
```

**Result:**
- `weekly_report_2026_01_20.xlsx` - Complete evaluation workbook
- `evaluation_report.txt` - Summary report

---

### Scenario 2: Individual User Deep Dive

```bash
# Analyze specific user
python batch_evaluation.py \
  --input all_attempts.csv \
  --user JDOE01 \
  --output jdoe01_evaluation.xlsx
```

**Result:**
- Single-user Excel with all metrics
- Text report focusing on this user

---

### Scenario 3: Large Dataset Processing

```bash
# Process 2000+ users silently, export to CSV for further analysis
python batch_evaluation.py \
  --input philtech_all_users_Q1.csv \
  --format csv \
  --output q1_evaluations.csv \
  --quiet
```

**Result:**
- `q1_evaluations.csv` - All users, all metrics
- Can be loaded into Tableau, Power BI, or Python for visualization

---

### Scenario 4: Filter by Date Range First

```bash
# In Python: filter before evaluation
python3 << EOF
import pandas as pd

# Load full dataset
df = pd.read_csv('all_attempts.csv')
df['Timestamp'] = pd.to_datetime(df['Timestamp'])

# Filter to specific period
start_date = '2026-01-01'
end_date = '2026-01-31'
filtered = df[(df['Timestamp'] >= start_date) & (df['Timestamp'] <= end_date)]

# Save filtered data
filtered.to_csv('january_2026_attempts.csv', index=False)
EOF

# Now evaluate
python batch_evaluation.py \
  --input january_2026_attempts.csv \
  --output january_2026_evaluation.xlsx
```

---

## Understanding the Output

### Key Metrics Explained

#### 1. Learning Composite Score (0-100)
**What it means:**
- 80-100: Exceptional learner (rapid mastery)
- 60-79: Advanced learner (strong progress)
- 40-59: Moderate learner (steady improvement)
- 20-39: Slow learner (gradual progress)
- 0-19: Struggling learner (minimal progress)

**How it's calculated:**
- 25% Learning Velocity
- 25% Learning Efficiency
- 20% Level Progression
- 30% Mastery Score

#### 2. Gaming Score (0-100)
**What it means:**
- 70-100: CONFIRMED GAMING (ban/flag immediately)
- 50-69: HIGHLY SUSPICIOUS (manual review required)
- 30-49: SUSPICIOUS (monitor closely)
- 15-29: BORDERLINE (some concerning patterns)
- 0-14: LEGITIMATE (normal behavior)

**How it's calculated:**
Sum of weighted signals:
- Superhuman Submission Rate (30 points)
- Identical Prompt Spam (35 points)
- Unnatural Learning Curve (20 points)
- Excessive Consistency (25 points)
- Activity Timing Patterns (15 points)
- Score Exploitation (20 points)
- Statistical Outlier (10 points)

#### 3. Overall Status
Combines learning and gaming assessments:
- 🚨 **FLAGGED** - Gaming detected (immediate action)
- ⚠️ **SUSPICIOUS** - High gaming score (monitor)
- ⭐ **EXCEPTIONAL** - Top legitimate performer
- ✓ **ADVANCED** - Strong learner
- → **MODERATE** - Normal progress
- ↓ **SLOW** - Needs support
- ⚠️ **STRUGGLING** - Intervention required

---

## Filtering and Sorting Results

### In Excel:

1. **Find all flagged users:**
   - Go to "Flagged Users" sheet
   - Pre-sorted by gaming score

2. **Find top performers:**
   - Go to "Top Performers" sheet
   - Pre-sorted by learning score

3. **Custom filters:**
   - Go to "User Evaluations" sheet
   - Use Excel's built-in filters on any column

### In Python (for CSV output):

```python
import pandas as pd

# Load results
df = pd.read_csv('evaluation_results.csv')

# Find all gaming users
gamers = df[df['is_gaming'] == True]
print(f"Found {len(gamers)} gaming users")

# Find users needing support
struggling = df[df['learning_composite_score'] < 30]
print(f"Found {len(struggling)} struggling users")

# Top 10 performers (excluding gamers)
top10 = df[
    (df['is_gaming'] == False) & 
    (df['learning_composite_score'] >= 60)
].nlargest(10, 'learning_composite_score')
print(top10[['ldap_id', 'username', 'learning_composite_score']])

# High engagement, low performance (potential frustration)
frustrated = df[
    (df['total_attempts'] > 50) & 
    (df['learning_composite_score'] < 40)
]
print(f"Found {len(frustrated)} potentially frustrated users")
```

---

## Integration with Dashboards

### Power BI / Tableau

1. Export to CSV format
2. Import CSV into Power BI/Tableau
3. Key visualizations:
   - **Scatter plot:** Gaming Score vs Learning Score
   - **Histogram:** Distribution of learning scores
   - **Pie chart:** Risk level breakdown
   - **Table:** Flagged users with details

### Custom Python Dashboard

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load results
df = pd.read_csv('evaluation_results.csv')

# Create dashboard
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Plot 1: Gaming vs Learning
axes[0, 0].scatter(df['learning_composite_score'], df['gaming_score'], 
                   c=df['is_gaming'], cmap='RdYlGn_r', alpha=0.6)
axes[0, 0].set_xlabel('Learning Score')
axes[0, 0].set_ylabel('Gaming Score')
axes[0, 0].set_title('Gaming Detection vs Learning Performance')

# Plot 2: Learning distribution
axes[0, 1].hist(df['learning_composite_score'], bins=20, edgecolor='black')
axes[0, 1].set_xlabel('Learning Composite Score')
axes[0, 1].set_ylabel('Number of Users')
axes[0, 1].set_title('Learning Score Distribution')

# Plot 3: Risk levels
risk_counts = df['risk_level'].value_counts()
axes[1, 0].bar(risk_counts.index, risk_counts.values, color=['red', 'orange', 'yellow', 'green'])
axes[1, 0].set_xlabel('Risk Level')
axes[1, 0].set_ylabel('Number of Users')
axes[1, 0].set_title('Risk Level Distribution')

# Plot 4: Engagement vs Performance
axes[1, 1].scatter(df['total_attempts'], df['avg_score'], alpha=0.6)
axes[1, 1].set_xlabel('Total Attempts')
axes[1, 1].set_ylabel('Average Score')
axes[1, 1].set_title('Engagement vs Performance')

plt.tight_layout()
plt.savefig('evaluation_dashboard.png', dpi=300)
```

---

## Troubleshooting

### Error: "Missing required columns"
**Cause:** Input CSV doesn't have required columns  
**Solution:** Check that CSV has: LDAP ID, Username, Timestamp, Total Score, Scenario ID, User Prompt

### Error: "No data found for user X"
**Cause:** LDAP ID doesn't exist in dataset  
**Solution:** Verify the LDAP ID, check for typos or case sensitivity

### Warning: "Error calculating metrics for user X"
**Cause:** Insufficient data for that user (<5 attempts typically)  
**Solution:** User will still appear in output with NULL metrics

### Excel file won't open
**Cause:** File may be corrupted or too large  
**Solution:** Try CSV format instead, or split data into smaller batches

---

## Best Practices

### 1. Regular Evaluation Schedule
```bash
# Weekly cron job
0 9 * * 1 python /path/to/batch_evaluation.py \
  --input /data/weekly_export.csv \
  --output /reports/weekly_$(date +\%Y\%m\%d).xlsx
```

### 2. Archive Old Reports
Keep historical records for trend analysis

### 3. Act on Flagged Users Promptly
Gaming detection is only useful if you take action

### 4. Review "Borderline" Cases Manually
Gaming scores 30-49 may need human judgment

### 5. Celebrate Top Performers
Use "Top Performers" sheet for recognition programs

---

## Column Reference

Complete list of all 56 output columns with descriptions:

[See previous section: "Output Files > Sheet 1: User Evaluations"]

---

## Support & Feedback

For questions or issues:
- Contact: AI Engineering Team, Philtech Inc.
- Email: (your contact email)
- Slack: #promptquest-support

---

**Last Updated:** January 2026  
**Version:** 1.0  
**Author:** AI Engineering Team, Philtech Inc.
