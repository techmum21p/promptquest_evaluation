# PromptQuest Visualization Guide

## Overview

The evaluation system now includes **automatic visualization generation** for each user! You can generate beautiful, comprehensive dashboards showing:

- Score progression over time
- Learning metrics breakdown  
- Gaming detection indicators
- Activity patterns
- Component score analysis
- And much more!

---

## 🎨 Visualization Features

### What's Included in Each User Dashboard

**8-Panel Dashboard (20x12 inches, 200 DPI):**

1. **Learning & Gaming Scores Gauge** - Side-by-side comparison
2. **Score Progression Timeline** - Full attempt history with color-coding
3. **Status Badge** - Overall assessment with risk level color-coding
4. **Score Distribution** - Histogram showing score patterns
5. **Mastery Indicators** - Consistency, ceiling achievement, retention
6. **Daily Activity** - Attempts per day bar chart
7. **Gaming Signals Pie Chart** - How many signals detected (X/7)
8. **Comprehensive Stats Summary** - All key metrics in table format

**File Format:** High-resolution PNG (200 DPI, suitable for reports/presentations)

**File Naming:** `{LDAP_ID}_visualization.png`

---

## 🚀 Usage

### Option 1: Generate During Evaluation

Add `--visualize` or `-v` flag to any evaluation command:

```bash
# Single user with visualization
python batch_evaluation.py -i data.csv -u RBERO02 --visualize

# All users with visualizations
python batch_evaluation.py -i data.csv --visualize

# Output:
# - Excel/CSV report
# - Text summary
# - PNG visualization for each user
```

### Option 2: Visualization Only (Skip Re-evaluation)

Generate visualizations without re-running evaluation:

```bash
# Visualize specific users
python batch_evaluation.py -i data.csv --visualize-only RBERO02 JDOE01 MSMITH

# This:
# ✓ Skips evaluation calculations
# ✓ Just generates visualization PNGs
# ✓ Faster for users already evaluated
```

### Option 3: Programmatic API

```python
from batch_evaluation import BatchUserEvaluator

# Initialize
evaluator = BatchUserEvaluator('data.csv')

# Single user visualization
user_data = evaluator.df[evaluator.df['LDAP ID'] == 'RBERO02']
evaluation = evaluator.evaluate_single_user('RBERO02')
viz_path = evaluator.generate_user_visualization(
    ldap_id='RBERO02',
    user_data=user_data,
    evaluation=evaluation
)
print(f"Saved to: {viz_path}")

# Batch visualizations
results_df = evaluator.evaluate_all_users()
viz_paths = evaluator.generate_visualizations(results_df=results_df)
print(f"Generated {len(viz_paths)} visualizations")
```

---

## 📊 Example Output

### RBERO02 Visualization Example

**What You Get:**

```
File: RBERO02_visualization.png
Size: ~2-3 MB
Dimensions: 4000x2400 pixels (20x12 inches @ 200 DPI)
```

**Dashboard Layout:**

```
┌─────────────────────────────────────────────────────────────┐
│  Learning/Gaming Scores  │  Score Progression  │  Status    │
│        Gauge             │      Timeline       │   Badge    │
├─────────────────────────────────────────────────────────────┤
│   Score Distribution     │  Mastery Components │  Activity  │
│      Histogram           │    Bar Chart        │  Calendar  │
├─────────────────────────────────────────────────────────────┤
│                  Comprehensive Stats Table                   │
│  (All metrics: learning, gaming, basic info, scores)        │
└─────────────────────────────────────────────────────────────┘
```

**Key Visual Indicators:**

- 🟢 **Green** = Good performance, legitimate behavior
- 🔴 **Red** = Gaming detected, poor performance
- 🟡 **Orange** = Borderline, needs monitoring
- 🔵 **Blue** = Neutral data points

**Color-Coded Status Badge:**
- **Red background** = CRITICAL risk
- **Orange background** = HIGH risk  
- **Yellow background** = MEDIUM risk
- **Green background** = LOW risk

---

## 💡 Use Cases

### 1. Weekly Management Review

```bash
# Generate evaluation + visualizations for all users
python batch_evaluation.py -i weekly_data.csv -o weekly_report.xlsx --visualize

# Result:
# - weekly_report.xlsx (Excel with 4 sheets)
# - evaluation_report.txt (text summary)
# - {user1}_visualization.png
# - {user2}_visualization.png
# - ... (one per user)
```

**Use the visualizations for:**
- Quick visual review of each user
- Management presentations  
- 1-on-1 coaching sessions
- Performance discussions

### 2. Individual User Investigation

```bash
# Deep dive on suspected gamer
python batch_evaluation.py -i data.csv -u SUSPECT123 --visualize -o suspect_report.xlsx

# Result:
# - suspect_report.xlsx (detailed metrics)
# - SUSPECT123_visualization.png (visual evidence)
# - evaluation_report.txt (written summary)
```

**Use the visualization as:**
- Evidence for disciplinary action
- Visual proof of gaming behavior  
- Basis for user conversation
- Audit documentation

### 3. Bulk Visualization Generation

```bash
# You already have evaluation results from yesterday
# Just generate updated visualizations for flagged users

python batch_evaluation.py -i data.csv --visualize-only USER1 USER2 USER3

# Fast! Skips evaluation, just makes charts
```

### 4. PowerPoint Presentation

1. Run evaluation with visualizations
2. Open PowerPoint
3. Insert → Pictures → Select user PNG files
4. Add titles and commentary
5. Present to leadership!

**Pro tip:** Visualizations are sized perfectly for full-slide images (16:9 aspect ratio)

---

## 🎯 What Each Panel Shows

### Panel 1: Learning & Gaming Scores Gauge

**Shows:** Side-by-side horizontal bar chart
- Learning score (green) on top
- Gaming score (red) on bottom  
- Vertical line at 50 (threshold)

**Interpretation:**
- Learning >60 = Advanced/Exceptional
- Gaming >50 = Suspicious/Confirmed Gaming
- If both high = Gaming to inflate scores

**Example RBERO02:**
- Learning: 44.1 (Moderate) 
- Gaming: 80.6 (CONFIRMED GAMING)
- Verdict: Gaming but not learning effectively

### Panel 2: Score Progression Timeline

**Shows:** Line + scatter plot of all attempts
- X-axis: Attempt number
- Y-axis: Total score (0-200)
- Color gradient: Green (high) to Red (low)
- Dashed lines: Perfect (200) and Average

**Interpretation:**
- **Gradual upward slope** = Natural learning
- **Sudden jump then plateau** = Gaming/exploitation
- **High variance** = Experimentation (good)
- **No variance** = Automated/gaming (bad)

**Example RBERO02:**
- Sudden jump at attempt 44
- Perfect consistency after (no variance)
- Red flag for gaming

### Panel 3: Status Badge

**Shows:** Large status text with colored background

**Badges:**
- 🚨 **FLAGGED** (Red) = Gaming detected  
- ⚠️ **SUSPICIOUS** (Orange) = High gaming score
- ⭐ **EXCEPTIONAL** (Green) = Top performer
- ✓ **ADVANCED** (Light green) = Strong learner
- → **MODERATE** (Yellow) = Normal progress

**Plus:** Risk level and Priority underneath

### Panel 4: Score Distribution

**Shows:** Histogram of all scores
- Bars = Frequency of each score
- Red dashed line = Average

**Interpretation:**
- **Left-skewed** = Mostly high scores (good or gaming?)
- **Right-skewed** = Mostly low scores (struggling)
- **Bimodal** = Two distinct performance levels
- **Very narrow** = Suspiciously consistent (gaming?)

**Example RBERO02:**
- Extremely narrow distribution around 195-200
- Red flag for excessive consistency

### Panel 5: Mastery Indicators

**Shows:** 3 bars for mastery components
- Consistency (0-100)
- Ceiling Achievement (0-100)  
- Retention (0-100)

**Interpretation:**
- All >80 = Excellent mastery
- All >95 = Suspiciously perfect (gaming?)
- Mixed = Normal learning pattern

**Example RBERO02:**
- All near 100 (99.4 mastery score)
- Red flag for gaming

### Panel 6: Daily Activity

**Shows:** Bar chart of attempts per day

**Interpretation:**
- **Consistent daily use** = Engaged learner
- **One massive spike** = Gaming session (RBERO02!)
- **Sporadic** = Low engagement
- **Weekend activity** = Dedicated or bot?

### Panel 7: Gaming Signals Pie Chart

**Shows:** Detected vs Not Detected signals (X/7)

**Interpretation:**
- 0-1 signals = Legitimate
- 2-3 signals = Borderline suspicious  
- 4-5 signals = Highly suspicious
- 6-7 signals = Confirmed gaming

**Example RBERO02:**
- 5/7 signals detected
- Very high confidence in gaming verdict

### Panel 8: Stats Summary

**Shows:** Comprehensive table with ALL metrics

**Sections:**
1. **Basic Information** - Attempts, dates, activity
2. **Score Statistics** - Avg, median, std dev, perfect scores
3. **Learning Metrics** - Learning score, assessment, mastery
4. **Gaming Detection** - Gaming score, verdict, signals
5. **Labels** - Status, performance category, engagement
6. **Recommendation** - Specific action to take

**Purpose:** Quick reference for all key numbers

---

## 📁 File Organization

```
/mnt/user-data/outputs/
├── evaluation_results.xlsx          # Excel report (4 sheets)
├── evaluation_report.txt            # Text summary
├── RBERO02_visualization.png        # User 1 chart
├── JDOE01_visualization.png         # User 2 chart
├── MSMITH_visualization.png         # User 3 chart
└── ... (one PNG per user)
```

**File Size:** ~2-3 MB per visualization

**Naming Convention:** `{LDAP_ID}_visualization.png`

---

## 🔧 Performance Notes

**Generation Speed:**
- Single user: ~2-5 seconds
- 10 users: ~30-60 seconds
- 100 users: ~5-10 minutes
- 500 users: ~30-50 minutes

**Recommendations:**
- Use `--visualize` for <100 users
- For >100 users, consider generating only for flagged/top users
- Use `--quiet` to suppress progress messages for faster processing

**Disk Space:**
- Each visualization: ~2-3 MB
- 100 users = ~250 MB
- 500 users = ~1.2 GB

---

## 🎨 Customization Options

Want to customize the visualizations? Edit these parameters in `batch_evaluation.py`:

### Change Figure Size

```python
# Line ~900 in batch_evaluation.py
fig = plt.figure(figsize=(20, 12))  # Change to (16, 10) for smaller

# Or (24, 14) for larger, more detailed
```

### Change DPI (Resolution)

```python
# Line ~1050 in batch_evaluation.py
plt.savefig(save_path, dpi=200, bbox_inches='tight')

# Change to dpi=150 for smaller files
# Change to dpi=300 for higher quality (larger files)
```

### Change Color Scheme

```python
# Various lines throughout the function
colors = ['#2ecc71', '#e74c3c']  # Green, Red

# Change to your brand colors
colors = ['#4A90E2', '#E94B3C']  # Example: Blue, Red
```

---

## 💻 API Examples

### Example 1: Custom Visualization Workflow

```python
from batch_evaluation import BatchUserEvaluator
import pandas as pd

# Load data
evaluator = BatchUserEvaluator('monthly_data.csv')

# Evaluate all users
results_df = evaluator.evaluate_all_users(progress=True)

# Generate visualizations ONLY for flagged users
flagged_users = results_df[results_df['is_gaming'] == True]['ldap_id'].tolist()
print(f"Generating visualizations for {len(flagged_users)} flagged users...")

viz_paths = evaluator.generate_visualizations(
    results_df=results_df,
    ldap_ids=flagged_users,
    progress=True
)

print(f"✓ Generated {len(viz_paths)} visualizations for review")
```

### Example 2: Export to PDF Instead of PNG

```python
# After generating visualization
from PIL import Image
import img2pdf

# Convert PNG to PDF
png_path = '/mnt/user-data/outputs/RBERO02_visualization.png'
pdf_path = '/mnt/user-data/outputs/RBERO02_visualization.pdf'

with open(pdf_path, 'wb') as f:
    f.write(img2pdf.convert(png_path))

print(f"✓ Converted to PDF: {pdf_path}")
```

### Example 3: Batch Generate and Email

```python
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.image import MIMEImage
from email.mime.text import MIMEText

# Generate visualizations
evaluator = BatchUserEvaluator('data.csv')
results_df = evaluator.evaluate_all_users()
viz_paths = evaluator.generate_visualizations(results_df=results_df)

# Email each manager their team's visualizations
for manager_email, team_members in team_assignments.items():
    msg = MIMEMultipart()
    msg['Subject'] = 'Weekly PromptQuest Team Report'
    msg['From'] = 'promptquest@company.com'
    msg['To'] = manager_email
    
    # Attach visualizations for team members
    for member in team_members:
        if member in viz_paths:
            with open(viz_paths[member], 'rb') as f:
                img = MIMEImage(f.read())
                img.add_header('Content-Disposition', 'attachment', 
                              filename=f'{member}_dashboard.png')
                msg.attach(img)
    
    # Send email
    # ... (SMTP code here)
```

---

## ❓ FAQ

**Q: Can I generate visualizations without re-running evaluation?**  
A: Yes! Use `--visualize-only` with specific user IDs.

**Q: What if I only want visualizations for top/bottom performers?**  
A: Run full evaluation first, then use Python API to filter and generate only for specific users.

**Q: Can I customize the chart types or layout?**  
A: Yes, edit the `generate_user_visualization()` function in `batch_evaluation.py`. It uses matplotlib, so you have full control.

**Q: Can I generate a cohort comparison chart?**  
A: Coming soon! The `user_visualizations.py` module has a `generate_cohort_comparison()` function for this.

**Q: How do I include visualizations in PowerPoint automatically?**  
A: Use python-pptx library to programmatically create presentations with the PNG files.

**Q: Can I change the file format to PDF or SVG?**  
A: Yes, just change the file extension in the save path:
```python
plt.savefig('output.pdf')  # PDF
plt.savefig('output.svg')  # SVG (vector graphics)
```

---

## 🎓 Best Practices

1. **Always generate visualizations for flagged users** - Visual evidence is powerful
2. **Include in weekly reports** - Makes data accessible to non-technical stakeholders  
3. **Use for 1-on-1 discussions** - Show users their own progress visually
4. **Archive historical visualizations** - Track changes over time
5. **Customize colors to match your brand** - Professional appearance matters

---

## ✅ Summary

**With one flag, you get:**
- ✅ All evaluation metrics (56 columns)
- ✅ Excel report with 4 sheets
- ✅ Text summary report
- ✅ **Beautiful PNG visualization per user**

**Command:**
```bash
python batch_evaluation.py -i data.csv --visualize
```

**Output:**
```
✓ Excel: evaluation_results.xlsx
✓ Text: evaluation_report.txt  
✓ Charts: {user1}.png, {user2}.png, {user3}.png, ...
```

**It's that easy!** 🎉

---

**Version:** 1.0  
**Last Updated:** January 2026  
**Author:** AI Engineering Team, Philtech Inc.
