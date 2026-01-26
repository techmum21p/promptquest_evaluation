# 🚀 PromptQuest Evaluation System - START HERE

## Welcome! 👋

This is your complete evaluation system for PromptQuest. Everything you need is included.

---

## ⚡ **Quick Start (3 Steps)**

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt --break-system-packages
```

### 2️⃣ Run Evaluation
```bash
# Evaluate all users with visualizations
python batch_evaluation.py -i your_data.csv -o results.xlsx --visualize

# OR evaluate single user
python batch_evaluation.py -i your_data.csv -u LDAPID -o report.xlsx --visualize
```

### 3️⃣ Review Results
Open the Excel file:
- Sheet "User Evaluations" - All users (56 metrics each)
- Sheet "Flagged Users" - Gaming detected
- Sheet "Top Performers" - High achievers
- Plus: PNG visualization for each user!

**Done!** 🎉

---

## 📁 **What's Included (20 Files)**

### 🔧 **Core System (Must Have)**
1. ✅ `batch_evaluation.py` - Main evaluation script
2. ✅ `learning_metrics.py` - Learning calculations
3. ✅ `gaming_detection.py` - Gaming detection
4. ✅ `requirements.txt` - Python dependencies
5. ✅ `user_visualizations.py` - Visualization module

### 📖 **Documentation (Read These)**
6. ✅ **`START_HERE.md`** ← YOU ARE HERE
7. ✅ **`README.md`** - Complete system overview
8. ✅ **`INSTALLATION_GUIDE.md`** - Step-by-step install
9. ✅ **`QUICK_REFERENCE.md`** - 2-page cheat sheet
10. ✅ **`batch_evaluation_guide.md`** - Full usage guide (20+ pages)
11. ✅ **`VISUALIZATION_GUIDE.md`** - Visualization features
12. ✅ `learning_metrics_framework.md` - Learning theory
13. ✅ `gaming_detection_framework.md` - Gaming detection theory

### 📊 **Sample Outputs (See What You'll Get)**
14. ✅ `promptquest_evaluation_sample.xlsx` - Example Excel (4 sheets)
15. ✅ `evaluation_report.txt` - Example text report
16. ✅ `RBERO02_visualization.png` - Example user dashboard
17. ✅ `learning_metrics_visualization.png` - Example metrics chart
18. ✅ `gaming_detection_visualization.png` - Example gaming evidence

### 📦 **Evidence Files (Examples)**
19. ✅ `RBERO02_Gaming_Behavior_Analysis.docx` - Professional report
20. ✅ `gaming_detection_evidence_RBERO02.json` - JSON evidence

---

## 🎯 **What This System Does**

### Evaluates Every User On:

**Learning Metrics (13 dimensions):**
- Learning Composite Score (0-100)
- Learning Velocity & Efficiency
- Mastery Score (Consistency, Ceiling, Retention)
- Level Progression Rate
- Intra-level learning rates

**Gaming Detection (7 signals):**
- Superhuman submission rate
- Identical prompt spam
- Unnatural learning curve
- Excessive consistency
- Suspicious timing patterns
- Score exploitation
- Statistical outlier

**Labels & Recommendations:**
- Overall Status (🚨 Flagged, ⭐ Exceptional, ✓ Advanced, etc.)
- Priority (CRITICAL, HIGH, MEDIUM, LOW)
- Risk Level assessment
- Specific action recommendations

**Output:** 56 columns per user in Excel + Beautiful PNG visualizations

---

## 📚 **Which Document Should I Read?**

### Just Getting Started?
1. **Read this file** (START_HERE.md) ← You're doing it!
2. **Install** → `INSTALLATION_GUIDE.md`
3. **Run first evaluation** → `QUICK_REFERENCE.md`

### Need Daily Reference?
- **`QUICK_REFERENCE.md`** (2 pages) - Commands, filters, action matrix

### Want Complete Details?
- **`batch_evaluation_guide.md`** (20+ pages) - Every feature explained
- **`VISUALIZATION_GUIDE.md`** - All about the PNG dashboards
- **`README.md`** - System overview

### Curious About Methodology?
- **`learning_metrics_framework.md`** - How learning scores are calculated
- **`gaming_detection_framework.md`** - How gaming is detected

### Installation Issues?
- **`INSTALLATION_GUIDE.md`** - Comprehensive troubleshooting

---

## 💡 **Common Commands**

```bash
# Install dependencies
pip install -r requirements.txt --break-system-packages

# Evaluate all users → Excel + Visualizations
python batch_evaluation.py -i data.csv --visualize

# Evaluate single user → Excel + Visualization
python batch_evaluation.py -i data.csv -u RBERO02 --visualize

# Export to CSV instead of Excel
python batch_evaluation.py -i data.csv -f csv

# Visualizations only (skip evaluation)
python batch_evaluation.py -i data.csv --visualize-only USER1 USER2

# Silent mode (no progress messages)
python batch_evaluation.py -i data.csv -q

# Get help
python batch_evaluation.py --help
```

---

## 🎨 **Visualization Features** ✨

**NEW!** Every user gets an 8-panel dashboard PNG:

1. Learning/Gaming scores gauge
2. Score progression timeline
3. Status badge (color-coded by risk)
4. Score distribution histogram
5. Mastery components breakdown
6. Daily activity calendar
7. Gaming signals pie chart (X/7 detected)
8. Comprehensive stats table

**Add `--visualize` to any command!**

See `VISUALIZATION_GUIDE.md` for complete details.

---

## 📊 **Output Files Explained**

### Excel Workbook (`.xlsx`)
**4 Sheets:**
1. **User Evaluations** - All users, 56 columns each
2. **Summary Statistics** - Cohort-wide metrics
3. **Flagged Users** - Gaming detected (sorted by gaming score)
4. **Top Performers** - Legitimate high achievers (sorted by learning score)

### Text Report (`.txt`)
- Gaming detection summary
- Top 10 legitimate learners
- Users needing support
- Recommendations

### Visualizations (`.png`)
- One per user: `{LDAP_ID}_visualization.png`
- 20x12 inches, 200 DPI (high resolution)
- ~2-3 MB per file
- Perfect for PowerPoint/reports

---

## 🔑 **Key Metrics Explained**

### Learning Composite Score (0-100)
- **80-100:** Exceptional Learner ⭐
- **60-79:** Advanced Learner ✓
- **40-59:** Moderate Learner →
- **20-39:** Slow Learner ↓
- **0-19:** Struggling Learner ⚠️

### Gaming Score (0-100)
- **70-100:** CONFIRMED GAMING 🚨 → Ban immediately
- **50-69:** HIGHLY SUSPICIOUS ⚠️ → Manual review
- **30-49:** SUSPICIOUS 👁️ → Monitor closely
- **0-29:** LEGITIMATE ✅ → Normal behavior

### Overall Status
Combines learning + gaming assessment:
- 🚨 **FLAGGED** - Gaming detected
- ⚠️ **SUSPICIOUS** - High gaming score
- ⭐ **EXCEPTIONAL** - Top legitimate performer
- ✓ **ADVANCED** - Strong learner
- → **MODERATE** - Normal progress
- ↓ **SLOW** - Needs support
- ⚠️ **STRUGGLING** - Intervention required

---

## 🎓 **Learning Path**

### Day 1: Installation & First Run
1. Install dependencies (`INSTALLATION_GUIDE.md`)
2. Run sample evaluation (`QUICK_REFERENCE.md`)
3. Review Excel output

### Day 2: Understand Outputs
1. Study the 4 Excel sheets
2. Review visualizations
3. Understand key metrics (`README.md`)

### Day 3: Production Use
1. Run on full dataset
2. Review flagged users
3. Take actions based on recommendations

### Week 2+: Advanced Features
1. Customize thresholds
2. Integrate with dashboards
3. Automate weekly reports

---

## ✅ **Checklist: Before Running**

- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] CSV file with required columns:
  - LDAP ID
  - Username
  - Timestamp
  - Total Score
  - Scenario ID
  - User Prompt
  - Component scores (Clarity, Specificity, Structure, Task Alignment)
- [ ] At least 500 MB free disk space
- [ ] Read `QUICK_REFERENCE.md`

---

## 🆘 **Getting Help**

### Installation Issues?
→ See `INSTALLATION_GUIDE.md` (comprehensive troubleshooting)

### Usage Questions?
→ See `batch_evaluation_guide.md` (complete usage guide)

### Understanding Metrics?
→ See `learning_metrics_framework.md` and `gaming_detection_framework.md`

### Quick Answer?
→ See `QUICK_REFERENCE.md` (2-page cheat sheet)

### Need Examples?
→ Look at the sample files:
  - `promptquest_evaluation_sample.xlsx`
  - `RBERO02_visualization.png`
  - `evaluation_report.txt`

---

## 🎯 **Real Example: RBERO02**

**Verdict:**
- Gaming Score: **80.6/100** (CONFIRMED GAMING)
- Learning Score: 44.1/100 (Moderate)
- Status: 🚨 FLAGGED - Gaming Detected
- Risk: CRITICAL
- Action: IMMEDIATE - Suspend account, flag for review

**Evidence:**
- 261 identical prompts (87× human baseline)
- 107 attempts/hour (10.7× human limit)
- 98.9% consistency (beyond human capability)
- 79.7% off-hours activity (3-6 AM)
- 5/7 gaming signals detected (VERY HIGH confidence)

**See:** `RBERO02_Gaming_Behavior_Analysis.docx` for full report

---

## 🚀 **Next Steps**

1. ✅ Install dependencies
2. ✅ Run your first evaluation
3. ✅ Review the Excel output
4. ✅ Check visualizations
5. ✅ Take actions on flagged users
6. ✅ Recognize top performers
7. ✅ Support struggling learners

**You're all set!** 🎉

---

## 📞 **Support**

**Questions?** Contact:
- AI Engineering Team, Philtech Inc.
- Your internal support channel

**Documentation:**
- `QUICK_REFERENCE.md` - Fast answers
- `batch_evaluation_guide.md` - Complete guide
- `INSTALLATION_GUIDE.md` - Install help

---

**Version:** 1.0  
**Last Updated:** January 2026  
**Author:** AI Engineering Team, Philtech Inc.

**Ready to evaluate? Let's go!** 🚀
