# Learning Metrics Framework for PromptQuest

## Executive Summary

This document proposes a **comprehensive, multi-dimensional learning rate framework** for measuring user progression in PromptQuest. Rather than relying on a single metric, we recommend a **composite learning rate** that captures:

1. **Intra-level learning**: How fast users improve within the same difficulty
2. **Inter-level progression**: How fast users advance across difficulty levels
3. **Learning velocity**: Rate of score improvement over time
4. **Learning efficiency**: Score improvement per attempt (bang for buck)
5. **Mastery indicators**: Consistency, ceiling achievement, and retention

---

## Why Multiple Metrics Matter

### The Problem with Single Metrics

A single "learning rate" metric can be misleading:

- **Score improvement alone** doesn't capture skill retention or consistency
- **Attempts per level** ignores the quality of improvement
- **Time-based metrics** don't account for practice intensity
- **Final scores** miss the learning journey

### Our Solution: Composite Learning Rate

We propose a **composite score (0-100)** that weights multiple dimensions:

- 25% Learning Velocity (rate of score change)
- 25% Learning Efficiency (improvement per attempt)
- 20% Inter-level Progression (level advancement speed)
- 30% Mastery (consistency + ceiling achievement + retention)

---

## Metric 1: Intra-Level Learning Rate

### Definition
**How fast does a user improve on scenarios of the SAME difficulty level?**

### Calculation
```python
For each difficulty level:
    1. Filter attempts at that level
    2. Number attempts sequentially (1, 2, 3...)
    3. Perform linear regression: Score = Intercept + (Rate × Attempt Number)
    4. The slope (Rate) is the intra-level learning rate
```

### Interpretation
- **Positive rate** (+2.5 points/attempt): User is learning and improving
- **Zero rate** (0 points/attempt): User plateaued at this difficulty
- **Negative rate** (-1.0 points/attempt): Performance degrading (fatigue/disengagement)

### Example Output
```
Level 1 (Beginner):    +2.50 points per attempt  ← Good initial learning
Level 2 (Intermediate): +1.75 points per attempt  ← Still improving
Level 3 (Advanced):     +0.00 points per attempt  ← Plateaued
Level 4 (Expert):       -0.00 points per attempt  ← Mastered or stagnant
```

### Insights
- **Fast learners** show positive rates across all levels
- **Plateau patterns** indicate where users need additional support
- **Negative rates** signal disengagement or difficulty spikes

---

## Metric 2: Inter-Level Progression Rate

### Definition
**How fast does a user progress FROM one difficulty level TO the next?**

### Key Sub-Metrics

#### 2a. Levels per Day
```python
levels_per_day = total_levels_achieved / total_days_active
```
Measures how quickly users advance through the curriculum.

#### 2b. Attempts per Level
```python
attempts_per_level = total_attempts / total_levels
```
Lower is better - indicates efficient mastery before advancing.

#### 2c. Time to Mastery
```python
time_to_mastery = days_to_reach_highest_level
```
Total time investment to reach current proficiency.

### Example Output
```
Levels Achieved: 4
Avg Attempts per Level: 73.8
Progression Velocity: 0.301 levels/day
Time to Current Level: 13.3 days
```

### Interpretation
- **High velocity + low attempts/level** = Fast, efficient learner
- **Low velocity + high attempts/level** = Thorough, methodical learner
- **High velocity + high attempts/level** = Grinding through content

---

## Metric 3: Learning Velocity

### Definition
**Rate of score change over time**, smoothed using a rolling window.

### Calculation
```python
# For each attempt:
score_change[i] = score[i] - score[i-1]

# Smoothed velocity (rolling average)
learning_velocity[i] = mean(score_change[i-9:i])  # 10-attempt window
```

### Interpretation
- **Positive velocity**: Improving
- **Zero velocity**: Plateaued
- **Negative velocity**: Regressing

### Visual Pattern Analysis
```
Early attempts:    High positive velocity (rapid learning phase)
Middle attempts:   Moderate positive velocity (steady improvement)
Late attempts:     Near-zero velocity (approaching mastery)
```

### Use Cases
- **Identify learning phases**: Rapid growth vs. plateau periods
- **Detect disengagement**: Sudden drops in velocity
- **Predict future performance**: Trajectory analysis

---

## Metric 4: Learning Efficiency

### Definition
**Score improvement per attempt** in recent history (last 10-20 attempts).

### Calculation
```python
recent_attempts = last_10_attempts
efficiency = (latest_score - first_score_in_window) / num_attempts
```

### Interpretation
- **High efficiency** (+5 points/attempt): Each practice session yields significant gains
- **Low efficiency** (+0.1 points/attempt): Diminishing returns, may need new challenges
- **Negative efficiency** (-2 points/attempt): Fatigue or inappropriate difficulty

### Strategic Use
This metric helps answer: **"Is the user getting good ROI on their practice time?"**

---

## Metric 5: Mastery Indicators

### 5a. Consistency Score
**How stable are the user's scores?** (Inverse of standard deviation)

```python
recent_std = std_dev(last_20_scores)
consistency = max(0, 100 - (recent_std / max_score * 100))
```

- **High consistency** (90+): Reliable performance, true mastery
- **Low consistency** (<50): Variable performance, still learning

### 5b. Ceiling Achievement
**How often does the user hit near-perfect scores?**

```python
threshold = 95% of max_score  # e.g., 190/200
ceiling_achievement = percentage_of_scores_above_threshold
```

- **100%**: Consistently hitting top scores
- **0%**: Never reaching high performance

### 5c. Retention Score
**Can the user maintain peak performance over time?**

```python
peak_score = all_time_max_score
recent_avg = average(last_20_scores)
retention = (recent_avg / peak_score) * 100
```

- **100%**: Sustained excellence
- **<80%**: Skills may be degrading

### Composite Mastery Score
```python
mastery = 0.3 × consistency + 0.4 × ceiling + 0.3 × retention
```

---

## Composite Learning Rate: Putting It All Together

### Formula
```python
composite_learning_rate = (
    0.25 × velocity_score +
    0.25 × efficiency_score +
    0.20 × progression_score +
    0.30 × mastery_score
)
```

### Scoring Bands
| Score | Assessment | Characteristics |
|-------|-----------|----------------|
| 80-100 | Exceptional Learner | Rapid mastery, high retention, efficient practice |
| 60-79 | Advanced Learner | Strong steady progress across levels |
| 40-59 | Moderate Learner | Gradual improvement, some plateaus |
| 20-39 | Slow Learner | Minimal velocity, needs support |
| 0-19 | Struggling Learner | No progress or regression |

---

## Implementation Guide

### Step 1: Data Requirements
Your dataset needs:
- `user_id`: User identifier
- `timestamp`: When attempt was made
- `scenario_id`: What challenge was attempted
- `total_score`: Overall score (0-200)
- `component_scores`: Clarity, Specificity, Structure, Task Alignment
- *(Optional)* `difficulty_level`: If explicitly tracked

### Step 2: Preprocessing

```python
import pandas as pd
from learning_metrics import LearningMetrics

# Load data
df = pd.read_csv('user_attempts.csv')

# Ensure proper data types
df['timestamp'] = pd.to_datetime(df['timestamp'])
df = df.sort_values('timestamp').reset_index(drop=True)

# Initialize calculator
metrics = LearningMetrics(df)
```

### Step 3: Calculate Metrics

```python
# Get comprehensive metrics
results = metrics.calculate_comprehensive_learning_rate()

# Print human-readable summary
print(metrics.get_learning_summary())

# Access individual metrics
intra_level_rates = results['intra_level_rates']
inter_level_metrics = results['inter_level_metrics']
composite_score = results['composite_learning_rate']
```

### Step 4: Interpret & Act

Use the metrics for:

1. **Personalized feedback**: "You're improving at +2.5 points/attempt in Level 2!"
2. **Adaptive difficulty**: Promote users with high mastery scores
3. **Intervention triggers**: Flag users with negative velocity or low efficiency
4. **Leaderboards**: Rank by composite learning rate, not just scores
5. **Curriculum design**: Identify where users plateau most often

---

## Handling Edge Cases

### Insufficient Data
- **< 5 attempts**: Return "Not enough data"
- **Single level only**: Skip inter-level metrics
- **All perfect scores**: Flag as potential gaming (see RBERO02 case)

### Gaming Detection
Watch for:
- **Zero variance in scores**: All 200/200 (impossible naturally)
- **Zero learning velocity**: Instant mastery without progression
- **Superhuman efficiency**: +20 points/attempt consistently
- **Identical prompt repetition**: Same text submitted multiple times

### Missing Difficulty Levels
If explicit levels aren't tracked, use heuristics:
1. **Score-based bucketing**: <150 = beginner, 150-189 = intermediate, 190+ = advanced
2. **Chronological progression**: Earlier attempts = easier, later = harder
3. **Scenario complexity**: Analyze prompt length, required tools, etc.

---

## Recommended Dashboards

### User Progress Dashboard
```
┌─────────────────────────────────────────┐
│ Composite Learning Rate: 44.1/100      │
│ Assessment: Moderate Learner           │
├─────────────────────────────────────────┤
│ [████████████░░░░░░░░] 60% Complete    │
│                                         │
│ Current Level: 4 (Expert)              │
│ Progression: 0.3 levels/day            │
│ Recent Efficiency: +0.0 pts/attempt    │
│ Mastery Score: 99.4/100 ⭐             │
└─────────────────────────────────────────┘
```

### Instructor Analytics Dashboard
```
Class Statistics:
- Avg Composite Learning Rate: 52.3
- Students with high mastery (>80): 12/30 (40%)
- Students needing intervention (<30): 3/30 (10%)
- Most common plateau: Level 3 (Advanced)
```

---

## Comparison to Alternatives

### Alternative: Simple Score Improvement
```python
learning_rate = (final_score - initial_score) / total_attempts
```
**Limitations**:
- Ignores temporal patterns (could be all improvement at start)
- Doesn't capture consistency or retention
- Sensitive to outliers

### Alternative: Time-to-Proficiency
```python
learning_rate = days_to_reach_threshold
```
**Limitations**:
- Doesn't account for practice intensity
- Ignores post-threshold maintenance
- Arbitrary threshold selection

### Our Approach: Multi-Dimensional
✅ Captures within-level and across-level learning  
✅ Accounts for both speed and quality  
✅ Measures retention and consistency  
✅ Robust to gaming and outliers  
✅ Actionable for interventions  

---

## Future Enhancements

1. **Adaptive weighting**: Adjust composite formula based on learning stage
2. **Skill-specific metrics**: Separate rates for Clarity, Structure, etc.
3. **Peer comparison**: Normalize rates against cohort performance
4. **Predictive modeling**: Forecast when user will reach mastery
5. **Learning style detection**: Identify "grinders" vs. "sprinters" vs. "plateau-breakers"

---

## Summary: Best Measure of Learning

**Question**: What's the best single measure of learning?

**Answer**: There isn't one. Use the **Composite Learning Rate** (0-100) which integrates:

1. ✅ **Intra-level improvement** (how fast they learn at each difficulty)
2. ✅ **Inter-level progression** (how fast they advance through levels)
3. ✅ **Learning velocity** (rate of score improvement)
4. ✅ **Learning efficiency** (improvement per attempt)
5. ✅ **Mastery indicators** (consistency, ceiling, retention)

This composite metric provides a holistic view of learning that:
- **Rewards** both speed AND quality
- **Detects** plateaus and regressions early
- **Identifies** gaming behavior (like RBERO02)
- **Enables** personalized interventions
- **Predicts** future performance

**For PromptQuest specifically**, the composite approach is essential because:
- Users may excel at one level but plateau at another (intra-level varies)
- Speed isn't everything - retention matters (mastery component)
- Efficiency reveals if practice time is well-spent
- Gaming detection requires multiple signals (one metric easily gamed)

---

## Code Repository Structure

```
learning_metrics/
├── learning_metrics.py       # Main calculator class
├── visualization.py           # Plotting functions
├── gaming_detection.py        # Anomaly detection
├── tests/
│   ├── test_metrics.py
│   └── test_edge_cases.py
└── examples/
    ├── single_user_analysis.py
    └── cohort_comparison.py
```

---

## Questions?

Contact the AI Engineering team or refer to the implementation in `learning_metrics.py`.

**Last Updated**: January 2026  
**Version**: 1.0  
**Author**: AI Engineering Team, Philtech Inc.
