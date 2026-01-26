"""
Learning Metrics Framework for PromptQuest
==========================================

This module implements multiple learning metrics to measure user progression
and mastery in the PromptQuest gamification platform.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from scipy import stats
from typing import Dict, Tuple, List

class LearningMetrics:
    """
    Comprehensive learning metrics calculator for PromptQuest users.
    
    Metrics include:
    1. Intra-Level Learning Rate (how fast they improve within same difficulty)
    2. Inter-Level Learning Rate (how fast they progress across difficulties)
    3. Learning Velocity (rate of score improvement over time)
    4. Mastery Indicators (consistency, ceiling achievement)
    5. Learning Efficiency (score improvement per attempt)
    """
    
    def __init__(self, df: pd.DataFrame):
        """
        Initialize with user attempt data.
        
        Args:
            df: DataFrame with columns: Timestamp, Scenario ID, Total Score, 
                Clarity Score, Specificity Score, Structure Score, Task Alignment Score
        """
        self.df = df.copy()
        self.df['Timestamp'] = pd.to_datetime(self.df['Timestamp'])
        self.df = self.df.sort_values('Timestamp').reset_index(drop=True)
        self.df['Attempt_Number'] = range(1, len(self.df) + 1)
        
        # Infer difficulty from scores (since explicit levels may not exist)
        self._infer_difficulty_levels()
    
    def _infer_difficulty_levels(self):
        """
        Infer difficulty levels based on scenario complexity and initial scores.
        
        Strategy:
        - Standard scenarios (a###, i###) are typically beginner level
        - Custom scenarios with lower initial scores are intermediate
        - Scenarios consistently scoring high are advanced
        """
        # Categorize by scenario type
        self.df['scenario_type'] = self.df['Scenario ID'].apply(
            lambda x: 'standard' if str(x).startswith(('a', 'i')) else 'custom'
        )
        
        # For custom scenarios, infer difficulty from score patterns
        # We'll use a simple heuristic: max score achieved on scenario
        scenario_max_scores = self.df.groupby('Scenario ID')['Total Score'].max()
        
        def assign_difficulty(row):
            scenario_id = row['Scenario ID']
            scenario_type = row['scenario_type']
            max_score = scenario_max_scores.get(scenario_id, 0)
            
            # Standard scenarios are beginner
            if scenario_type == 'standard':
                return 1  # Level 1 (Beginner)
            
            # Custom scenarios by max score achieved
            if max_score < 150:
                return 2  # Level 2 (Intermediate)
            elif max_score < 190:
                return 3  # Level 3 (Advanced)
            else:
                return 4  # Level 4 (Expert)
        
        self.df['difficulty_level'] = self.df.apply(assign_difficulty, axis=1)
        
        # Alternatively, assign based on chronological progression
        # (earlier attempts are easier, later are harder)
        try:
            self.df['chronological_difficulty'] = pd.qcut(
                self.df['Attempt_Number'],
                q=4,
                labels=[1, 2, 3, 4],
                duplicates='drop'
            )
        except ValueError:
            # Fewer unique values than bins; assign bins without labels then map
            self.df['chronological_difficulty'] = pd.qcut(
                self.df['Attempt_Number'],
                q=min(4, self.df['Attempt_Number'].nunique()),
                duplicates='drop'
            ).cat.codes + 1
    
    def calculate_learning_velocity(self, window_size: int = 10) -> pd.Series:
        """
        Calculate learning velocity: rate of score change over attempts.
        
        Uses rolling window to compute score improvement rate.
        
        Args:
            window_size: Number of attempts to include in rolling calculation
            
        Returns:
            Series with learning velocity for each attempt
        """
        # Calculate score change
        self.df['score_change'] = self.df['Total Score'].diff()
        
        # Rolling mean of score changes (smoothed velocity)
        learning_velocity = self.df['score_change'].rolling(
            window=window_size, 
            min_periods=1
        ).mean()
        
        return learning_velocity
    
    def calculate_intra_level_learning_rate(self) -> Dict[int, float]:
        """
        Calculate learning rate WITHIN each difficulty level.
        
        Measures: How quickly does the user improve on scenarios of the same difficulty?
        
        Uses linear regression on (attempt_number_in_level, score) to get slope.
        
        Returns:
            Dict mapping difficulty_level -> learning_rate (points per attempt)
        """
        learning_rates = {}
        
        for level in sorted(self.df['difficulty_level'].unique()):
            level_data = self.df[self.df['difficulty_level'] == level].copy()
            
            if len(level_data) < 2:
                learning_rates[level] = 0.0
                continue
            
            # Number each attempt within this level
            level_data['level_attempt'] = range(1, len(level_data) + 1)
            
            # Linear regression: score = intercept + slope * attempt_number
            X = level_data['level_attempt'].values
            y = level_data['Total Score'].values
            
            if len(X) > 1:
                slope, intercept, r_value, p_value, std_err = stats.linregress(X, y)
                learning_rates[level] = slope
            else:
                learning_rates[level] = 0.0
        
        return learning_rates
    
    def calculate_inter_level_progression_rate(self) -> Dict[str, float]:
        """
        Calculate learning rate ACROSS difficulty levels.
        
        Measures: How quickly does the user progress from one level to the next?
        
        Returns:
            Dict with metrics:
            - avg_attempts_per_level: Average attempts before progressing
            - level_progression_velocity: Levels per day
            - time_to_mastery: Days to reach highest level
        """
        # Group by difficulty level
        level_progression = self.df.groupby('difficulty_level').agg({
            'Attempt_Number': ['min', 'max', 'count'],
            'Timestamp': ['min', 'max']
        }).reset_index()
        
        level_progression.columns = ['level', 'first_attempt', 'last_attempt', 
                                      'attempt_count', 'start_time', 'end_time']
        
        # Calculate metrics
        total_levels = len(level_progression)
        total_attempts = self.df['Attempt_Number'].max()
        
        # Time spent in each level
        level_progression['time_in_level_days'] = (
            level_progression['end_time'] - level_progression['start_time']
        ).dt.total_seconds() / (24 * 3600)
        
        # Overall progression metrics
        total_time_days = (
            self.df['Timestamp'].max() - self.df['Timestamp'].min()
        ).total_seconds() / (24 * 3600)
        
        return {
            'avg_attempts_per_level': total_attempts / total_levels if total_levels > 0 else 0,
            'level_progression_velocity': total_levels / total_time_days if total_time_days > 0 else 0,
            'time_to_mastery_days': total_time_days,
            'levels_achieved': total_levels,
            'level_details': level_progression
        }
    
    def calculate_learning_efficiency(self, window_size: int = 10) -> float:
        """
        Calculate learning efficiency: score improvement per attempt.
        
        This is the "bang for buck" - how much improvement per practice attempt.
        
        Args:
            window_size: Number of recent attempts to consider
            
        Returns:
            Efficiency score (points gained per attempt in recent window)
        """
        if len(self.df) < 2:
            return 0.0
        
        # Use recent attempts
        recent_data = self.df.tail(window_size)
        
        if len(recent_data) < 2:
            return 0.0
        
        # Calculate improvement
        first_score = recent_data.iloc[0]['Total Score']
        last_score = recent_data.iloc[-1]['Total Score']
        attempts = len(recent_data)
        
        efficiency = (last_score - first_score) / attempts
        
        return efficiency
    
    def calculate_mastery_score(self) -> Dict[str, float]:
        """
        Calculate mastery indicators:
        - Consistency: How stable are scores? (inverse of std dev)
        - Ceiling achievement: How close to maximum scores?
        - Retention: Can they maintain high scores over time?
        
        Returns:
            Dict with mastery metrics
        """
        max_possible = 200
        recent_window = 20  # Last 20 attempts
        
        # Get recent data
        recent_data = self.df.tail(recent_window)
        all_data = self.df
        
        # Consistency (lower std dev = higher consistency)
        # Normalize to 0-100 scale
        recent_std = recent_data['Total Score'].std()
        consistency_score = max(0, 100 - (recent_std / max_possible * 100))
        
        # Ceiling achievement (how often hitting high scores)
        high_score_threshold = 0.95 * max_possible  # 190+
        ceiling_achievement = (recent_data['Total Score'] >= high_score_threshold).mean() * 100
        
        # Retention: Compare recent performance to peak performance
        peak_score = all_data['Total Score'].max()
        recent_avg = recent_data['Total Score'].mean()
        retention_score = (recent_avg / peak_score * 100) if peak_score > 0 else 0
        
        # Overall mastery (weighted average)
        mastery_score = (
            0.3 * consistency_score + 
            0.4 * ceiling_achievement + 
            0.3 * retention_score
        )
        
        return {
            'mastery_score': mastery_score,
            'consistency_score': consistency_score,
            'ceiling_achievement': ceiling_achievement,
            'retention_score': retention_score,
            'recent_avg_score': recent_avg,
            'peak_score': peak_score,
            'recent_std_dev': recent_std
        }
    
    def calculate_comprehensive_learning_rate(self) -> Dict[str, any]:
        """
        Calculate a comprehensive learning rate that combines:
        1. Intra-level improvement
        2. Inter-level progression
        3. Overall velocity
        4. Efficiency
        5. Mastery
        
        Returns:
            Comprehensive dict with all learning metrics
        """
        # Calculate all components
        learning_velocity = self.calculate_learning_velocity()
        intra_level_rates = self.calculate_intra_level_learning_rate()
        inter_level_metrics = self.calculate_inter_level_progression_rate()
        efficiency = self.calculate_learning_efficiency()
        mastery = self.calculate_mastery_score()
        
        # Overall learning rate (composite metric)
        # Weight different components
        avg_intra_rate = np.mean(list(intra_level_rates.values()))
        
        # Normalize components to 0-100 scale for composite score
        velocity_score = min(100, abs(learning_velocity.mean()) * 5)  # Scale velocity
        efficiency_score = min(100, max(0, efficiency * 2 + 50))  # Scale efficiency
        progression_score = min(100, inter_level_metrics['level_progression_velocity'] * 20)
        
        # Composite learning rate (0-100)
        composite_learning_rate = (
            0.25 * velocity_score +
            0.25 * efficiency_score +
            0.20 * progression_score +
            0.30 * mastery['mastery_score']
        )
        
        return {
            'composite_learning_rate': composite_learning_rate,
            'learning_velocity_mean': learning_velocity.mean(),
            'learning_velocity_current': learning_velocity.iloc[-1] if len(learning_velocity) > 0 else 0,
            'intra_level_rates': intra_level_rates,
            'inter_level_metrics': inter_level_metrics,
            'learning_efficiency': efficiency,
            'mastery_metrics': mastery,
            'overall_assessment': self._assess_learning_level(composite_learning_rate)
        }
    
    def _assess_learning_level(self, composite_score: float) -> str:
        """Categorize learning rate into qualitative levels."""
        if composite_score >= 80:
            return "Exceptional Learner (Rapid Mastery)"
        elif composite_score >= 60:
            return "Advanced Learner (Strong Progress)"
        elif composite_score >= 40:
            return "Moderate Learner (Steady Improvement)"
        elif composite_score >= 20:
            return "Slow Learner (Gradual Progress)"
        else:
            return "Struggling Learner (Minimal Progress)"
    
    def get_learning_summary(self) -> str:
        """Generate a human-readable summary of learning metrics."""
        metrics = self.calculate_comprehensive_learning_rate()
        
        summary = f"""
LEARNING METRICS SUMMARY
{'=' * 80}

COMPOSITE LEARNING RATE: {metrics['composite_learning_rate']:.1f}/100
Assessment: {metrics['overall_assessment']}

1. INTRA-LEVEL LEARNING (Within Same Difficulty)
   {'-' * 76}
"""
        for level, rate in metrics['intra_level_rates'].items():
            summary += f"   Level {level}: {rate:+.2f} points per attempt\n"
        
        summary += f"""
2. INTER-LEVEL PROGRESSION (Across Difficulties)
   {'-' * 76}
   Levels Achieved: {metrics['inter_level_metrics']['levels_achieved']}
   Avg Attempts per Level: {metrics['inter_level_metrics']['avg_attempts_per_level']:.1f}
   Progression Velocity: {metrics['inter_level_metrics']['level_progression_velocity']:.3f} levels/day
   Time to Current Level: {metrics['inter_level_metrics']['time_to_mastery_days']:.1f} days

3. LEARNING VELOCITY & EFFICIENCY
   {'-' * 76}
   Current Velocity: {metrics['learning_velocity_current']:+.2f} points/attempt
   Average Velocity: {metrics['learning_velocity_mean']:+.2f} points/attempt
   Learning Efficiency: {metrics['learning_efficiency']:+.2f} points/attempt (recent)

4. MASTERY INDICATORS
   {'-' * 76}
   Overall Mastery Score: {metrics['mastery_metrics']['mastery_score']:.1f}/100
   Consistency: {metrics['mastery_metrics']['consistency_score']:.1f}/100
   Ceiling Achievement: {metrics['mastery_metrics']['ceiling_achievement']:.1f}%
   Retention: {metrics['mastery_metrics']['retention_score']:.1f}%
   Peak Score: {metrics['mastery_metrics']['peak_score']:.0f}
   Recent Avg: {metrics['mastery_metrics']['recent_avg_score']:.0f}
"""
        return summary


# Example usage
if __name__ == "__main__":
    # Load the data
    df = pd.read_csv('/mnt/user-data/uploads/RBERO02_01192026.csv')
    
    # Initialize metrics calculator
    metrics_calc = LearningMetrics(df)
    
    # Get comprehensive metrics
    learning_metrics = metrics_calc.calculate_comprehensive_learning_rate()
    
    # Print summary
    print(metrics_calc.get_learning_summary())
    
    # Save detailed metrics to JSON
    import json
    
    # Convert non-serializable objects
    output = {
        'composite_learning_rate': learning_metrics['composite_learning_rate'],
        'learning_velocity_mean': learning_metrics['learning_velocity_mean'],
        'learning_velocity_current': learning_metrics['learning_velocity_current'],
        'intra_level_rates': learning_metrics['intra_level_rates'],
        'learning_efficiency': learning_metrics['learning_efficiency'],
        'mastery_metrics': learning_metrics['mastery_metrics'],
        'overall_assessment': learning_metrics['overall_assessment'],
        'inter_level_summary': {
            'levels_achieved': learning_metrics['inter_level_metrics']['levels_achieved'],
            'avg_attempts_per_level': learning_metrics['inter_level_metrics']['avg_attempts_per_level'],
            'level_progression_velocity': learning_metrics['inter_level_metrics']['level_progression_velocity'],
            'time_to_mastery_days': learning_metrics['inter_level_metrics']['time_to_mastery_days']
        }
    }
    
    with open('/mnt/user-data/outputs/learning_metrics_RBERO02.json', 'w') as f:
        json.dump(output, f, indent=2)
    
    print("\n✓ Detailed metrics saved to learning_metrics_RBERO02.json")
