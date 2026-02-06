# PromptQuest Evaluation System - Quick Reference Card

## 🚀 **Quick Start Commands**

```bash
# Evaluate all users → Excel
python batch_evaluation.py -i data.csv -o results.xlsx

# Evaluate all users → Excel + Visualizations ✨
python batch_evaluation.py -i data.csv -o results.xlsx --visualize

# Evaluate single user → Excel + Visualization
python batch_evaluation.py -i data.csv -u LDAPID -o report.xlsx --visualize

# Evaluate all users → CSV
python batch_evaluation.py -i data.csv -f csv

# Generate visualizations only (skip evaluation)
python batch_evaluation.py -i data.csv --visualize-only USER1 USER2 USER3

# Silent mode (no progress)
python batch_evaluation.py -i data.csv -q
```

---

## 📊 **Key Output Columns**

| Column | What It Means | Good Range | Red Flag |
|--------|---------------|------------|----------|
| `learning_composite_score` | Overall learning rate | 60-100 | <30 |
| `gaming_score` | Cheating probability | 0-29 | 50+ |
| `overall_status` | Combined assessment | ✓/⭐ | 🚨/⚠️ |
| `is_gaming` | Flagged for gaming | FALSE | TRUE |
| `mastery_score` | Skill mastery level | 60-85 | >95 suspicious |
| `consistency_score` | Score stability | 60-85 | >95 suspicious |
| `perfect_score_rate` | % of perfect scores | 0-30% | >50% |

---

## 🎯 **Interpretation Guide**

### Learning Composite Score
- **80-100**: Exceptional Learner ⭐
- **60-79**: Advanced Learner ✓
- **40-59**: Moderate Learner →
- **20-39**: Slow Learner ↓
- **0-19**: Struggling Learner ⚠️

### Gaming Score
- **70-100**: CONFIRMED GAMING 🚨 → Ban immediately
- **50-69**: HIGHLY SUSPICIOUS ⚠️ → Manual review
- **30-49**: SUSPICIOUS 👁️ → Monitor closely
- **15-29**: BORDERLINE 📋 → Watch
- **0-14**: LEGITIMATE ✅ → Normal

### Overall Status Emojis
- 🚨 **FLAGGED** = Gaming detected
- ⚠️ **SUSPICIOUS** = High gaming score
- ⭐ **EXCEPTIONAL** = Top performer (legitimate)
- ✓ **ADVANCED** = Strong learner
- → **MODERATE** = Normal progress
- ↓ **SLOW** = Needs support
- ⚠️ **STRUGGLING** = Intervention needed

---

## 🚨 **Gaming Detection: The 7 Signals**

| Signal | What It Detects | RBERO02 |
|--------|----------------|---------|
| **1. Superhuman Rate** | >20 attempts/hour | ✗ 107/hr |
| **2. Prompt Spam** | Same prompt >3 times | ✗ 261 times |
| **3. Unnatural Curve** | Sudden mastery | ✗ +50pts jump |
| **4. Excessive Consistency** | >95% consistency | ✗ 98.9% |
| **5. Timing Patterns** | Bot-like timing | ✗ 79.7% off-hours |
| **6. Score Exploitation** | Farming prompts | ✗ Yes |
| **7. Statistical Outlier** | >2.5 std devs | ✗ Multiple |

---

## 📁 **Output Files**

### Excel Format (`.xlsx`)
- **Sheet 1:** User Evaluations (all users, 56 columns)
- **Sheet 2:** Summary Statistics (aggregate metrics)
- **Sheet 3:** Flagged Users (gaming detected, sorted by score)
- **Sheet 4:** Top Performers (legitimate high achievers)

### CSV Format (`.csv`)
- Single file with all 56 evaluation columns

### Text Report (`.txt`)
- Human-readable summary
- Flagged users list
- Top performers list
- Support needed list

---

## 🎬 **Action Matrix**

| Status | Priority | Immediate Action |
|--------|----------|-----------------|
| 🚨 FLAGGED | CRITICAL | Suspend account, flag submissions, remove from leaderboard |
| ⚠️ SUSPICIOUS (Gaming 50+) | HIGH | Manual review, temporary rate limit, send warning |
| ⚠️ SUSPICIOUS (Gaming 30-49) | MEDIUM | Automated monitoring, watch for escalation |
| ⚠️ STRUGGLING (Learning <20) | MEDIUM | Coaching, additional resources, check-in |
| ⭐ EXCEPTIONAL | LOW | Recognition, mentorship opportunities |
| ✓ ADVANCED | LOW | Continue current path, offer challenges |

---

## 💻 **Python API Usage**

```python
from batch_evaluation import BatchUserEvaluator

# Initialize
evaluator = BatchUserEvaluator('data.csv')

# Single user with visualization
result = evaluator.evaluate_single_user('RBERO02')
user_data = evaluator.df[evaluator.df['LDAP ID'] == 'RBERO02']
viz_path = evaluator.generate_user_visualization('RBERO02', user_data, result)

# All users with visualizations
results_df = evaluator.evaluate_all_users()
viz_paths = evaluator.generate_visualizations(results_df=results_df)

# Export
evaluator.export_results(results_df, format='xlsx')
```

---

## 🎨 **Visualization Features** ✨

### What's Generated
- **8-panel dashboard per user** (20x12 inches, 200 DPI PNG)
- Learning/Gaming scores gauge
- Score progression timeline  
- Status badge with risk level
- Score distribution histogram
- Mastery indicators breakdown
- Daily activity calendar
- Gaming signals detection
- Comprehensive stats table

### Usage
```bash
# Generate during evaluation
python batch_evaluation.py -i data.csv --visualize

# Visualization only (skip evaluation)
python batch_evaluation.py -i data.csv --visualize-only USER1 USER2

# Output: {LDAP_ID}_visualization.png for each user
```

### File Output
```
outputs/
├── results.xlsx                    # Excel report
├── evaluation_report.txt           # Text summary
├── RBERO02_visualization.png       # User chart 1
├── JDOE01_visualization.png        # User chart 2
└── ...
```

**See `VISUALIZATION_GUIDE.md` for complete details**

---

## 📋 **Checklist: After Running Evaluation**

- [ ] Review "Flagged Users" sheet → Take immediate action
- [ ] Check "Summary Statistics" → Understand cohort health
- [ ] Review "Top Performers" → Recognition opportunities
- [ ] Scan for users with Priority = CRITICAL or HIGH
- [ ] Look for users with `is_gaming = TRUE`
- [ ] Identify users with learning score <30 (need support)
- [ ] Archive report with timestamp
- [ ] Update tracking dashboard/database
- [ ] Schedule follow-up for borderline cases

---

## 🔍 **Quick Filters (Excel)**

**Find gamers:**
```
Filter: is_gaming = TRUE
Sort: gaming_score (High to Low)
```

**Find exceptional learners (not gaming):**
```
Filter: is_gaming = FALSE AND learning_composite_score >= 80
Sort: learning_composite_score (High to Low)
```

**Find users needing support:**
```
Filter: learning_composite_score < 30
Sort: learning_composite_score (Low to High)
```

**Find highly engaged but struggling:**
```
Filter: total_attempts > 50 AND learning_composite_score < 40
```

---

## ⚡ **Pro Tips**

1. **Always use Excel format** for rich reporting (multiple sheets, easy filtering)
2. **Use CSV format** for programmatic analysis or large datasets (>1000 users)
3. **Run weekly** to catch gaming behavior early
4. **Archive reports** to track improvement over time
5. **Cross-reference** gaming flags with manual review before taking action
6. **Celebrate** top performers publicly (motivation!)
7. **Support** struggling users proactively (retention!)

---

---

## 🤖 **LangGraph Agents (AI-Powered Analysis)**

### Setup
```bash
# Install Ollama
brew install ollama  # macOS
# OR download from https://ollama.ai

# Pull model and start server
ollama pull llama3.1
ollama serve
```

### Quick Commands
```bash
# Run example agents
python langgraph/example_usage.py
```

### Python API
```python
from langgraph import create_gaming_detection_agent, create_learning_metrics_agent

# Create agents
gaming_agent = create_gaming_detection_agent(model_name="llama3.1")
learning_agent = create_learning_metrics_agent(model_name="llama3.1")

# Analyze user
gaming_result = gaming_agent.run("USER_ID", attempt_data_list)
learning_result = learning_agent.run("USER_ID", attempt_data_list)
```

### Agent Data Format
```python
attempt_data = [{
    "ldap_id": "USER001",
    "username": "testuser",
    "timestamp": "2026-01-15 10:30:00",
    "total_score": 85.0,
    "clarity_score": 20.0,
    "specificity_score": 25.0,
    "structure_score": 25.0,
    "task_alignment_score": 15.0,
    "scenario_id": "a001",
    "user_prompt": "Write a short essay",
    "feedback": "Good",
    "strengths": "Clear structure",
    "improvements": "More specific"
}]
```

### Available Models (Ollama)
| Model | Size | Speed | Quality |
|-------|------|-------|---------|
| `llama3.1` | 4.7GB | Medium | Best |
| `llama3.2:3b` | 2GB | Fast | Good |
| `mistral` | 4.1GB | Fast | Good |
| `phi3` | 2.2GB | Very Fast | Moderate |

---

**Need Help?** See full documentation in `batch_evaluation_guide.md`

**Files:**
- `batch_evaluation.py` - Main script
- `learning_metrics.py` - Learning calculations
- `gaming_detection.py` - Gaming detection
- `langgraph/` - AI-powered agents (NEW)
- `batch_evaluation_guide.md` - Full documentation
- This card - Quick reference

**Version:** 1.1 | **Date:** February 2026
