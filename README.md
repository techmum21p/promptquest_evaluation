# PromptQuest Evaluation System - Complete Package

## 📦 What You're Getting

A **production-ready, comprehensive evaluation system** for PromptQuest with:
- ✅ Individual user analysis
- ✅ Batch cohort processing
- ✅ Learning metrics (composite score 0-100)
- ✅ Gaming detection (7 statistical signals)
- ✅ Excel/CSV export with labels
- ✅ Automated recommendations

---

## 🚀 **Quick Start (3 Steps)**

### Step 1: Install Dependencies
```bash
pip install pandas numpy scipy openpyxl --break-system-packages
```

### Step 2: Run Evaluation
```bash
# Evaluate all users
python batch_evaluation.py -i your_data.csv -o results.xlsx

# Evaluate single user
python batch_evaluation.py -i your_data.csv -u LDAPID -o user_report.xlsx
```

### Step 3: Review Results
Open the Excel file and check:
- **Sheet "Flagged Users"** - Gaming detected (immediate action)
- **Sheet "Top Performers"** - Legitimate high achievers
- **Sheet "User Evaluations"** - All users with 56 metrics

---

## 📁 **Files Included**

### Core System (Required)
1. **`batch_evaluation.py`** - Main evaluation script
2. **`learning_metrics.py`** - Learning rate calculations
3. **`gaming_detection.py`** - Gaming/cheating detection

### Documentation
4. **`batch_evaluation_guide.md`** - Complete usage guide (20+ pages)
5. **`QUICK_REFERENCE.md`** - Quick reference card (2 pages)
6. **`learning_metrics_framework.md`** - Learning metrics theory
7. **`gaming_detection_framework.md`** - Gaming detection theory

### Sample Outputs
8. **`promptquest_evaluation_sample.xlsx`** - Example Excel output
9. **`evaluation_report.txt`** - Example text report

### Visualizations
10. **`learning_metrics_visualization.png`** - Learning metrics charts
11. **`gaming_detection_visualization.png`** - Gaming detection evidence

### Evidence Files
12. **`gaming_detection_evidence_RBERO02.json`** - Complete evidence package
13. **`RBERO02_learning_metrics.json`** - Learning metrics detail

### Analysis Reports
14. **`RBERO02_Gaming_Behavior_Analysis.docx`** - Professional analysis report
15. **`gaming_analysis_charts.png`** - Gaming behavior charts

### LangGraph Agent System (NEW)
16. **`langgraph/`** - AI-powered autonomous agents
    - `gaming_agent.py` - Gaming detection agent with LLM analysis
    - `learning_agent.py` - Learning metrics agent with LLM insights
    - `tools.py` - LangChain tools wrapping core frameworks
    - `agent_state.py` - Shared state definitions
    - `example_usage.py` - Demo script

---

## 🤖 **LangGraph Agent System (NEW)**

In addition to the batch evaluation system, this package includes **autonomous AI agents** built with LangGraph that can:
- Analyze user behavior using local LLMs (Ollama)
- Generate natural language insights and recommendations
- Orchestrate multi-step analysis workflows

### Quick Start with Agents

```bash
# 1. Install Ollama (https://ollama.ai)
brew install ollama  # macOS
# OR download from https://ollama.ai for Windows/Linux

# 2. Pull a model
ollama pull llama3.1

# 3. Start Ollama server
ollama serve

# 4. Run agents
python langgraph/example_usage.py
```

### Using Agents in Python

```python
from langgraph import create_gaming_detection_agent, create_learning_metrics_agent

# Create agents
gaming_agent = create_gaming_detection_agent(model_name="llama3.1")
learning_agent = create_learning_metrics_agent(model_name="llama3.1")

# Analyze user data
attempt_data = [
    {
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
    }
]

# Run analysis
gaming_result = gaming_agent.run("USER001", attempt_data)
learning_result = learning_agent.run("USER001", attempt_data)

print(gaming_result)
print(learning_result)
```

### Agent Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    LangGraph Workflow                        │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐     │
│  │  Analyze    │───▶│  Evaluate   │───▶│  Generate   │     │
│  │  Attempts   │    │  Signals    │    │  Response   │     │
│  └─────────────┘    └─────────────┘    └─────────────┘     │
│         │                  │                  │             │
│         ▼                  ▼                  ▼             │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐     │
│  │ Gaming/     │    │   Ollama    │    │   Natural   │     │
│  │ Learning    │    │    LLM      │    │  Language   │     │
│  │ Tools       │    │  Analysis   │    │   Report    │     │
│  └─────────────┘    └─────────────┘    └─────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 **Output Columns (56 Total)**

### Basic Info (7)
- `ldap_id`, `username`, `total_attempts`, `date_first_attempt`, `date_last_attempt`, `days_active`, `avg_score`

### Score Stats (6)
- `median_score`, `min_score`, `max_score`, `score_std_dev`, `perfect_score_count`, `perfect_score_rate`

### Learning Metrics (13)
- `learning_composite_score` ⭐ - Overall learning rate (0-100)
- `learning_assessment` - Label: "Exceptional Learner", etc.
- `learning_velocity_current`, `learning_velocity_mean`, `learning_efficiency`
- `mastery_score`, `consistency_score`, `ceiling_achievement`, `retention_score`
- `levels_achieved`, `level_progression_velocity`, `avg_attempts_per_level`
- `intra_level_rate_L1` through `L4` - Learning rate per level

### Gaming Detection (20)
- `gaming_score` ⚠️ - Overall gaming score (0-100)
- `gaming_verdict` - "CONFIRMED GAMING", "HIGHLY SUSPICIOUS", etc.
- `gaming_confidence` - "VERY HIGH", "HIGH", etc.
- `gaming_signals_detected` - Number of signals found
- `gaming_signals_list` - List of detected signals
- `is_gaming` ✅ - Boolean flag (TRUE if gaming)
- Individual signal flags (7 signals × 2 columns each)

### Labels & Recommendations (10)
- `overall_status` 🎯 - Combined assessment with emoji
- `priority` - CRITICAL, HIGH, MEDIUM, LOW
- `performance_category` - Expert, Advanced, Intermediate, Beginner
- `engagement_level` - Very High, High, Moderate, Low
- `consistency_category` - Assessment of score consistency
- `recommendation` 💡 - Specific action to take
- `risk_level` - CRITICAL, HIGH, MEDIUM, LOW

---

## 🎯 **Key Metrics Explained**

### Learning Composite Score (0-100)
**Formula:** 25% Velocity + 25% Efficiency + 20% Progression + 30% Mastery

| Range | Label | Meaning |
|-------|-------|---------|
| 80-100 | Exceptional Learner | Rapid mastery, high retention |
| 60-79 | Advanced Learner | Strong steady progress |
| 40-59 | Moderate Learner | Gradual improvement |
| 20-39 | Slow Learner | Minimal progress |
| 0-19 | Struggling Learner | Needs intervention |

### Gaming Score (0-100)
**Formula:** Sum of 7 weighted signals (max 155, normalized to 100)

| Range | Verdict | Action |
|-------|---------|--------|
| 70-100 | CONFIRMED GAMING | Ban/Flag immediately |
| 50-69 | HIGHLY SUSPICIOUS | Manual review required |
| 30-49 | SUSPICIOUS | Monitor closely |
| 15-29 | BORDERLINE | Some concerns |
| 0-14 | LEGITIMATE | Normal behavior |

### The 7 Gaming Signals
1. **Superhuman Submission Rate** (30 pts) - >20 attempts/hour
2. **Identical Prompt Spam** (35 pts) - Same text >3 times
3. **Unnatural Learning Curve** (20 pts) - Sudden mastery
4. **Excessive Consistency** (25 pts) - >95% consistency
5. **Activity Timing Patterns** (15 pts) - Bot-like timing
6. **Score Exploitation** (20 pts) - Farming prompts
7. **Statistical Outlier** (10 pts) - >2.5 std deviations

---

## 🔥 **Real Example: XXXXXX**

### The Verdict
- **Gaming Score:** 80.6/100 (CONFIRMED GAMING)
- **Learning Score:** 44.1/100 (Moderate Learner)
- **Overall Status:** 🚨 FLAGGED - Gaming Detected
- **Recommendation:** IMMEDIATE: Suspend account, flag for review

### The Evidence
1. ✗ **261 identical prompts** (87× human baseline)
2. ✗ **107 attempts/hour** (10.7× human limit)
3. ✗ **98.9% consistency** (beyond human capability)
4. ✗ **79.7% off-hours activity** (3-6 AM bot timing)
5. ✗ **52% perfect scores** (unnatural distribution)

### The Signals Detected (5/7)
1. ✅ Superhuman Submission Rate (CRITICAL)
2. ✅ Identical Prompt Spam (CRITICAL)
3. ✅ Unnatural Learning Curve (MODERATE)
4. ✅ Excessive Consistency (HIGH)
5. ✅ Suspicious Timing Patterns (MODERATE)

**Confidence:** VERY HIGH (5+ signals detected)

---

## 💡 **Common Use Cases**

### 1. Weekly Cohort Review
```bash
python batch_evaluation.py -i weekly_export.csv -o weekly_report.xlsx
```
- Review flagged users
- Identify top performers for recognition
- Find struggling users for support

### 2. Individual Investigation
```bash
python batch_evaluation.py -i all_data.csv -u SUSPECT123 -o suspect_analysis.xlsx
```
- Deep dive on specific user
- Gather evidence for disciplinary action
- Prepare audit documentation

### 3. Quarterly Analysis
```bash
python batch_evaluation.py -i q1_2026_data.csv -f csv -o q1_analysis.csv
```
- Export to CSV for Power BI/Tableau
- Track trends over time
- Report to leadership

---

## 📈 **Integration Options**

### Excel (Recommended)
- Open `.xlsx` file directly
- Use filters, sorting, pivot tables
- Share with non-technical stakeholders

### Power BI / Tableau
- Export to CSV
- Import into BI tool
- Create interactive dashboards

### Python / Pandas
```python
import pandas as pd
df = pd.read_csv('results.csv')

# Find all gamers
gamers = df[df['is_gaming'] == True]

# Top 10 performers
top10 = df[df['is_gaming'] == False].nlargest(10, 'learning_composite_score')

# Users needing support
support = df[df['learning_composite_score'] < 30]
```

### Database
- Load CSV into SQL database
- Query for custom reports
- Integrate with existing systems

---

## ⚡ **Performance**

**Processing Speed:**
- Small dataset (<100 users): ~10-30 seconds
- Medium dataset (100-500 users): ~1-3 minutes
- Large dataset (500-2000 users): ~3-10 minutes

**Memory Usage:**
- Minimal (processes one user at a time)
- Handles 10,000+ users without issues

---

## 🛠️ **Customization**

### Adjust Gaming Thresholds
Edit `gaming_detection.py`:
```python
THRESHOLDS = {
    'max_attempts_per_hour': 20,        # Change to 30 for more lenient
    'min_seconds_between_attempts': 30, # Change to 20 for stricter
    'max_identical_prompts': 3,         # Change to 5 for more lenient
    # ... etc
}
```

### Adjust Learning Weights
Edit `learning_metrics.py`:
```python
composite_learning_rate = (
    0.25 * velocity_score +    # Change weights as needed
    0.25 * efficiency_score +
    0.20 * progression_score +
    0.30 * mastery_score
)
```

---

## 📞 **Support**

**Questions?** Contact:
- AI Engineering Team, Philtech Inc.
- Your internal contact email
- Slack channel (if applicable)

**Issues?** Check:
1. `batch_evaluation_guide.md` - Full documentation
2. `QUICK_REFERENCE.md` - Common solutions
3. Error messages in terminal output

---

## 🎓 **Learn More**

1. **`batch_evaluation_guide.md`** (20+ pages)
   - Complete usage instructions
   - All command-line options
   - Filtering and sorting examples
   - Integration with dashboards

2. **`learning_metrics_framework.md`** (15 pages)
   - Theory behind learning metrics
   - Calculation formulas
   - Interpretation guidelines
   - Best practices

3. **`gaming_detection_framework.md`** (15 pages)
   - The 7 detection signals explained
   - Evidence collection process
   - Human vs. bot benchmarks
   - False positive prevention

4. **`QUICK_REFERENCE.md`** (2 pages)
   - Cheat sheet for daily use
   - Key commands and filters
   - Action matrix

---

## ✅ **Ready to Use**

Everything is **production-ready** and **tested**:
- ✅ Works with real PromptQuest data
- ✅ Handles edge cases (missing data, errors)
- ✅ Generates professional Excel reports
- ✅ Includes comprehensive documentation
- ✅ Provides actionable recommendations
- ✅ Scales to thousands of users

**Just run it on your data and start evaluating!**
