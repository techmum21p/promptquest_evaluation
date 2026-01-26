"""
Gaming & Cheating Detection Module for PromptQuest
===================================================

This module provides data-driven detection of users who are gaming the system
rather than genuinely learning. Includes statistical tests, behavioral analysis,
and generates evidence-based reports.
"""

import pandas as pd
import numpy as np
from scipy import stats
from datetime import datetime, timedelta
from typing import Dict, List, Tuple
import warnings
warnings.filterwarnings('ignore')


class GamingDetector:
    """
    Detect users who are gaming/cheating the PromptQuest system.
    
    Uses multiple statistical and behavioral signals to identify:
    - Automated/scripted submissions
    - Score manipulation
    - Unnatural learning patterns
    - System exploitation
    """
    
    # Thresholds for detection (tunable based on your data)
    THRESHOLDS = {
        'max_attempts_per_hour': 20,           # Normal humans: <10
        'min_seconds_between_attempts': 30,    # Normal humans: >60
        'max_identical_prompts': 3,            # Normal humans: 1-2
        'max_perfect_score_rate': 0.70,        # Normal humans: <50%
        'min_score_variance': 5.0,             # Normal humans: >10
        'max_same_second_submissions': 2,      # Normal humans: 0-1
        'suspicious_consistency_threshold': 95.0,  # Consistency score >95 is suspicious
        'unnatural_jump_threshold': 50,        # Score jump >50 points in <10 attempts
    }
    
    def __init__(self, df: pd.DataFrame, user_id: str = None):
        """
        Initialize detector with user attempt data.
        
        Args:
            df: DataFrame with attempt data
            user_id: User identifier for reporting
        """
        self.df = df.copy()
        self.df['Timestamp'] = pd.to_datetime(self.df['Timestamp'])
        self.df = self.df.sort_values('Timestamp').reset_index(drop=True)
        self.df['Attempt_Number'] = range(1, len(self.df) + 1)
        self.user_id = user_id or "Unknown"
        
        # Calculate derived features
        self._calculate_features()
        
        # Detection results
        self.gaming_signals = []
        self.gaming_score = 0.0
        self.verdict = ""
        self.evidence = {}
    
    def _calculate_features(self):
        """Calculate features needed for detection."""
        # Time between attempts
        self.df['time_between_sec'] = self.df['Timestamp'].diff().dt.total_seconds()
        
        # Date/hour for temporal analysis
        self.df['date'] = self.df['Timestamp'].dt.date
        self.df['hour'] = self.df['Timestamp'].dt.hour
        self.df['second'] = self.df['Timestamp'].dt.second
        
        # Score changes
        self.df['score_change'] = self.df['Total Score'].diff()
        
        # Rolling statistics
        self.df['rolling_mean_10'] = self.df['Total Score'].rolling(10, min_periods=1).mean()
        self.df['rolling_std_10'] = self.df['Total Score'].rolling(10, min_periods=1).std()
    
    def detect_superhuman_submission_rate(self) -> Dict:
        """
        Signal 1: Submissions faster than humanly possible.
        
        Evidence:
        - Attempts per hour exceeding human typing speed
        - Submissions in same second
        - Median time between attempts < 30 seconds
        """
        # Calculate attempts per hour
        self.df['datetime_hour'] = self.df['Timestamp'].dt.floor('H')
        hourly_attempts = self.df.groupby('datetime_hour').size()
        max_attempts_hour = hourly_attempts.max()
        avg_attempts_hour = hourly_attempts.mean()
        
        # Same-second submissions
        same_second_groups = self.df.groupby([self.df['Timestamp'].dt.floor('S')]).size()
        same_second_submissions = (same_second_groups > 1).sum()
        max_same_second = same_second_groups.max()
        
        # Median time between attempts
        median_time_between = self.df['time_between_sec'].median()
        
        # Fast consecutive bursts (< 10 seconds)
        fast_bursts = (self.df['time_between_sec'] < 10).sum()
        
        is_suspicious = (
            max_attempts_hour > self.THRESHOLDS['max_attempts_per_hour'] or
            median_time_between < self.THRESHOLDS['min_seconds_between_attempts'] or
            max_same_second > self.THRESHOLDS['max_same_second_submissions']
        )
        
        evidence = {
            'is_suspicious': is_suspicious,
            'severity': 'CRITICAL' if max_attempts_hour > 50 else 'HIGH' if max_attempts_hour > 30 else 'MODERATE',
            'max_attempts_per_hour': int(max_attempts_hour),
            'avg_attempts_per_hour': float(avg_attempts_hour),
            'median_seconds_between': float(median_time_between) if not pd.isna(median_time_between) else None,
            'same_second_submissions': int(same_second_submissions),
            'max_same_second': int(max_same_second),
            'fast_bursts_under_10sec': int(fast_bursts),
            'human_benchmark': {
                'typical_attempts_per_hour': '5-10',
                'typical_seconds_between': '60-300',
                'expected_same_second': '0-1'
            }
        }
        
        if is_suspicious:
            self.gaming_signals.append("Superhuman Submission Rate")
            self.gaming_score += 30  # High weight
        
        return evidence
    
    def detect_identical_prompt_spam(self) -> Dict:
        """
        Signal 2: Submitting identical prompts repeatedly.
        
        Evidence:
        - Same prompt used more than threshold times
        - No variation or iteration (hallmark of automation)
        """
        prompt_counts = self.df['User Prompt'].value_counts()
        max_repetitions = prompt_counts.max()
        repeated_prompts = prompt_counts[prompt_counts > self.THRESHOLDS['max_identical_prompts']]
        
        is_suspicious = max_repetitions > self.THRESHOLDS['max_identical_prompts']
        
        # Get the most repeated prompt
        most_repeated_prompt = prompt_counts.idxmax() if len(prompt_counts) > 0 else ""
        
        evidence = {
            'is_suspicious': is_suspicious,
            'severity': 'CRITICAL' if max_repetitions > 100 else 'HIGH' if max_repetitions > 20 else 'MODERATE',
            'max_repetitions': int(max_repetitions),
            'num_unique_prompts': int(self.df['User Prompt'].nunique()),
            'total_attempts': len(self.df),
            'repetition_rate': float(max_repetitions / len(self.df) * 100),
            'repeated_prompt_sample': most_repeated_prompt[:200] + "..." if len(most_repeated_prompt) > 200 else most_repeated_prompt,
            'human_benchmark': {
                'typical_max_repetitions': '1-3',
                'expected_behavior': 'Iterative refinement with variations'
            }
        }
        
        if is_suspicious:
            self.gaming_signals.append("Identical Prompt Spam")
            self.gaming_score += 35  # Very high weight - strongest signal
        
        return evidence
    
    def detect_unnatural_learning_curve(self) -> Dict:
        """
        Signal 3: Learning pattern inconsistent with human learning.
        
        Evidence:
        - Sudden jump to mastery (no gradual improvement)
        - No variance after mastery (no human error)
        - Score improvement doesn't follow power law
        """
        # Analyze first 20% vs last 20% of attempts
        n = len(self.df)
        early_window = max(5, n // 5)
        late_window = max(5, n // 5)
        
        early_scores = self.df.head(early_window)['Total Score']
        late_scores = self.df.tail(late_window)['Total Score']
        
        early_mean = early_scores.mean()
        late_mean = late_scores.mean()
        improvement = late_mean - early_mean
        
        # Check for sudden jumps
        sudden_jumps = []
        for i in range(10, len(self.df)):
            window_before = self.df.iloc[i-10:i]['Total Score'].mean()
            current_score = self.df.iloc[i]['Total Score']
            jump = current_score - window_before
            if jump > self.THRESHOLDS['unnatural_jump_threshold']:
                sudden_jumps.append({
                    'attempt': i+1,
                    'jump': float(jump),
                    'from': float(window_before),
                    'to': float(current_score)
                })
        
        # Natural learning follows power law: rapid early gains, diminishing returns
        # Check if improvement is concentrated in middle (unnatural)
        thirds = np.array_split(self.df['Total Score'], 3)
        first_third_mean = thirds[0].mean()
        second_third_mean = thirds[1].mean()
        third_third_mean = thirds[2].mean()
        
        # Natural: first_third < second_third <= third_third with decreasing gains
        gain_1_to_2 = second_third_mean - first_third_mean
        gain_2_to_3 = third_third_mean - second_third_mean
        
        # Unnatural if second gain is much larger (should be smaller)
        unnatural_acceleration = gain_2_to_3 > gain_1_to_2 * 1.5
        
        is_suspicious = (
            len(sudden_jumps) > 0 or
            unnatural_acceleration or
            (improvement > 100 and early_window < 20)  # Instant mastery
        )
        
        evidence = {
            'is_suspicious': is_suspicious,
            'severity': 'HIGH' if len(sudden_jumps) > 2 else 'MODERATE',
            'early_mean_score': float(early_mean),
            'late_mean_score': float(late_mean),
            'total_improvement': float(improvement),
            'sudden_jumps': sudden_jumps[:3],  # Top 3
            'learning_thirds': {
                'first_third': float(first_third_mean),
                'second_third': float(second_third_mean),
                'third_third': float(third_third_mean),
                'gain_1_to_2': float(gain_1_to_2),
                'gain_2_to_3': float(gain_2_to_3)
            },
            'unnatural_acceleration': unnatural_acceleration,
            'human_benchmark': {
                'expected_pattern': 'Gradual improvement with diminishing returns',
                'natural_curve': 'Power law: steep early gains, flattening later'
            }
        }
        
        if is_suspicious:
            self.gaming_signals.append("Unnatural Learning Curve")
            self.gaming_score += 20
        
        return evidence
    
    def detect_excessive_consistency(self) -> Dict:
        """
        Signal 4: Scores too consistent (no human variance).
        
        Evidence:
        - Standard deviation near zero
        - All scores clustering at maximum
        - No natural errors or experimentation
        """
        recent_window = min(50, len(self.df))
        recent_scores = self.df.tail(recent_window)['Total Score']
        
        score_std = recent_scores.std()
        score_mean = recent_scores.mean()
        max_score = 200
        
        # Coefficient of variation
        cv = (score_std / score_mean * 100) if score_mean > 0 else 0
        
        # Perfect score rate
        perfect_score_rate = (recent_scores == max_score).mean()
        near_perfect_rate = (recent_scores >= 195).mean()
        
        # Calculate consistency score (0-100, higher = more consistent)
        consistency_score = max(0, 100 - (score_std / max_score * 100))
        
        is_suspicious = (
            score_std < self.THRESHOLDS['min_score_variance'] or
            consistency_score > self.THRESHOLDS['suspicious_consistency_threshold'] or
            perfect_score_rate > self.THRESHOLDS['max_perfect_score_rate']
        )
        
        evidence = {
            'is_suspicious': is_suspicious,
            'severity': 'HIGH' if consistency_score > 98 else 'MODERATE',
            'score_std_dev': float(score_std),
            'score_mean': float(score_mean),
            'consistency_score': float(consistency_score),
            'coefficient_of_variation': float(cv),
            'perfect_score_rate': float(perfect_score_rate * 100),
            'near_perfect_rate': float(near_perfect_rate * 100),
            'recent_window_size': recent_window,
            'human_benchmark': {
                'typical_std_dev': '10-30',
                'typical_perfect_rate': '0-30%',
                'expected_consistency': '60-85'
            }
        }
        
        if is_suspicious:
            self.gaming_signals.append("Excessive Consistency")
            self.gaming_score += 25
        
        return evidence
    
    def detect_activity_timing_patterns(self) -> Dict:
        """
        Signal 5: Suspicious timing patterns (bots, scripts).
        
        Evidence:
        - Off-hours activity (2-6 AM)
        - Regular intervals (every X seconds exactly)
        - No weekend/holiday variation (bots don't rest)
        """
        # Hour distribution
        hour_dist = self.df['hour'].value_counts()
        off_hours_attempts = self.df[self.df['hour'].isin([0, 1, 2, 3, 4, 5])].shape[0]
        off_hours_rate = off_hours_attempts / len(self.df)
        
        # Peak activity hour
        peak_hour = hour_dist.idxmax()
        
        # Check for regular intervals (scripted behavior)
        time_diffs = self.df['time_between_sec'].dropna()
        if len(time_diffs) > 10:
            # Look for repeated exact intervals
            rounded_diffs = time_diffs.round(0)
            interval_counts = rounded_diffs.value_counts()
            most_common_interval = interval_counts.idxmax() if len(interval_counts) > 0 else 0
            most_common_interval_freq = interval_counts.max() if len(interval_counts) > 0 else 0
            
            # Suspicious if >30% of intervals are identical
            regular_interval_rate = most_common_interval_freq / len(rounded_diffs)
        else:
            most_common_interval = 0
            regular_interval_rate = 0
        
        # Day of week distribution (bots work 24/7)
        self.df['day_of_week'] = self.df['Timestamp'].dt.dayofweek
        weekend_attempts = self.df[self.df['day_of_week'].isin([5, 6])].shape[0]
        weekday_attempts = len(self.df) - weekend_attempts
        
        # Suspicious if weekend activity equals weekday (no human variation)
        if weekday_attempts > 0:
            weekend_to_weekday_ratio = weekend_attempts / weekday_attempts
        else:
            weekend_to_weekday_ratio = 0
        
        is_suspicious = (
            off_hours_rate > 0.3 or  # >30% at 2-6 AM
            regular_interval_rate > 0.3 or  # >30% identical intervals
            (weekend_to_weekday_ratio > 0.4 and len(self.df) > 50)  # Equal weekend/weekday
        )
        
        evidence = {
            'is_suspicious': is_suspicious,
            'severity': 'MODERATE',
            'off_hours_rate': float(off_hours_rate * 100),
            'peak_activity_hour': int(peak_hour),
            'most_common_interval_sec': float(most_common_interval),
            'regular_interval_rate': float(regular_interval_rate * 100),
            'weekend_to_weekday_ratio': float(weekend_to_weekday_ratio),
            'human_benchmark': {
                'typical_off_hours_rate': '0-10%',
                'typical_interval_variation': 'High variance (30-300+ seconds)',
                'expected_weekend_ratio': '0.1-0.3 (less weekend activity)'
            }
        }
        
        if is_suspicious:
            self.gaming_signals.append("Suspicious Timing Patterns")
            self.gaming_score += 15
        
        return evidence
    
    def detect_score_exploitation(self) -> Dict:
        """
        Signal 6: Evidence of exploiting scoring algorithm.
        
        Evidence:
        - Same scenario scoring perfectly every time
        - No experimentation (all attempts identical)
        - Found "magic prompt" and farming it
        """
        # Analyze score by scenario
        scenario_stats = self.df.groupby('Scenario ID').agg({
            'Total Score': ['count', 'mean', 'std', 'min', 'max']
        }).round(2)
        
        scenario_stats.columns = ['count', 'mean', 'std', 'min', 'max']
        
        # Find scenarios with perfect exploitation
        exploited_scenarios = scenario_stats[
            (scenario_stats['count'] > 5) & 
            (scenario_stats['std'] < 3) & 
            (scenario_stats['mean'] > 195)
        ]
        
        # Check if user found a pattern and exploited it
        is_exploitation = len(exploited_scenarios) > 0
        
        evidence = {
            'is_suspicious': is_exploitation,
            'severity': 'HIGH' if len(exploited_scenarios) > 3 else 'MODERATE',
            'num_exploited_scenarios': len(exploited_scenarios),
            'exploited_scenarios': exploited_scenarios.head(5).to_dict('index') if is_exploitation else {},
            'total_scenarios': len(scenario_stats),
            'human_benchmark': {
                'expected_behavior': 'Score variance across attempts as user experiments',
                'natural_std_dev': '>5 even on mastered scenarios'
            }
        }
        
        if is_exploitation:
            self.gaming_signals.append("Score Exploitation")
            self.gaming_score += 20
        
        return evidence
    
    def statistical_outlier_test(self) -> Dict:
        """
        Signal 7: Statistical outlier compared to typical users.
        
        Uses z-score to compare against expected distributions.
        """
        # Compare key metrics to expected norms
        # (In production, these would come from historical cohort data)
        
        # Expected norms (based on legitimate users)
        expected_norms = {
            'perfect_score_rate': {'mean': 0.20, 'std': 0.15},  # 20% ± 15%
            'score_std': {'mean': 20, 'std': 10},
            'attempts_per_day': {'mean': 15, 'std': 10},
            'median_time_between': {'mean': 180, 'std': 120}  # 3 min ± 2 min
        }
        
        # Calculate user's metrics
        user_metrics = {
            'perfect_score_rate': (self.df['Total Score'] == 200).mean(),
            'score_std': self.df['Total Score'].std(),
            'attempts_per_day': len(self.df) / self.df['date'].nunique(),
            'median_time_between': self.df['time_between_sec'].median()
        }
        
        # Calculate z-scores
        z_scores = {}
        outliers = []
        
        for metric, value in user_metrics.items():
            if metric in expected_norms and expected_norms[metric]['std'] > 0:
                z = (value - expected_norms[metric]['mean']) / expected_norms[metric]['std']
                z_scores[metric] = float(z)
                
                if abs(z) > 2.5:  # >2.5 standard deviations = outlier
                    outliers.append(metric)
        
        is_suspicious = len(outliers) >= 2  # Multiple outlier metrics
        
        evidence = {
            'is_suspicious': is_suspicious,
            'severity': 'MODERATE',
            'z_scores': z_scores,
            'outlier_metrics': outliers,
            'user_metrics': {k: float(v) if not pd.isna(v) else None for k, v in user_metrics.items()},
            'expected_norms': expected_norms
        }
        
        if is_suspicious:
            self.gaming_signals.append("Statistical Outlier")
            self.gaming_score += 10
        
        return evidence
    
    def run_full_analysis(self) -> Dict:
        """
        Run all detection tests and generate comprehensive report.
        
        Returns:
            Complete evidence package with verdict
        """
        print(f"\n{'='*80}")
        print(f"GAMING DETECTION ANALYSIS - {self.user_id}")
        print(f"{'='*80}\n")
        
        # Run all detection tests
        self.evidence = {
            'user_id': self.user_id,
            'analysis_date': datetime.now().isoformat(),
            'total_attempts': len(self.df),
            'date_range': {
                'start': str(self.df['Timestamp'].min()),
                'end': str(self.df['Timestamp'].max()),
                'days_active': int(self.df['date'].nunique())
            },
            'signals': {
                '1_superhuman_submission_rate': self.detect_superhuman_submission_rate(),
                '2_identical_prompt_spam': self.detect_identical_prompt_spam(),
                '3_unnatural_learning_curve': self.detect_unnatural_learning_curve(),
                '4_excessive_consistency': self.detect_excessive_consistency(),
                '5_activity_timing_patterns': self.detect_activity_timing_patterns(),
                '6_score_exploitation': self.detect_score_exploitation(),
                '7_statistical_outlier': self.statistical_outlier_test()
            }
        }
        
        # Calculate final verdict
        self._determine_verdict()
        
        self.evidence['gaming_score'] = float(self.gaming_score)
        self.evidence['max_possible_score'] = 155.0  # Sum of all weights
        self.evidence['gaming_score_normalized'] = float(self.gaming_score / 155.0 * 100)
        self.evidence['detected_signals'] = self.gaming_signals
        self.evidence['verdict'] = self.verdict
        self.evidence['confidence'] = self._calculate_confidence()
        
        return self.evidence
    
    def _determine_verdict(self):
        """Determine final verdict based on gaming score."""
        normalized_score = self.gaming_score / 155.0 * 100  # Normalize to 0-100
        
        if normalized_score >= 70:
            self.verdict = "CONFIRMED GAMING - Ban/Flag Immediately"
        elif normalized_score >= 50:
            self.verdict = "HIGHLY SUSPICIOUS - Manual Review Required"
        elif normalized_score >= 30:
            self.verdict = "SUSPICIOUS - Monitor Closely"
        elif normalized_score >= 15:
            self.verdict = "BORDERLINE - Some Concerning Patterns"
        else:
            self.verdict = "LEGITIMATE - Normal Learning Behavior"
    
    def _calculate_confidence(self) -> str:
        """Calculate confidence level in verdict."""
        num_signals = len(self.gaming_signals)
        
        if num_signals >= 5:
            return "VERY HIGH (5+ signals detected)"
        elif num_signals >= 3:
            return "HIGH (3-4 signals detected)"
        elif num_signals >= 2:
            return "MODERATE (2 signals detected)"
        elif num_signals == 1:
            return "LOW (1 signal detected)"
        else:
            return "N/A (no signals detected)"
    
    def generate_evidence_report(self, output_format='text') -> str:
        """
        Generate human-readable evidence report.
        
        Args:
            output_format: 'text' or 'markdown'
        """
        if not self.evidence:
            self.run_full_analysis()
        
        report = []
        
        # Header
        report.append("=" * 80)
        report.append(f"GAMING DETECTION EVIDENCE REPORT")
        report.append(f"User: {self.user_id}")
        report.append(f"Analysis Date: {self.evidence['analysis_date']}")
        report.append("=" * 80)
        
        # Verdict
        report.append(f"\n🔍 VERDICT: {self.verdict}")
        report.append(f"📊 Gaming Score: {self.evidence['gaming_score_normalized']:.1f}/100")
        report.append(f"✅ Confidence: {self.evidence['confidence']}")
        report.append(f"🚨 Detected Signals: {len(self.gaming_signals)}")
        
        if self.gaming_signals:
            report.append(f"\n{'─' * 80}")
            report.append("DETECTED GAMING SIGNALS:")
            for i, signal in enumerate(self.gaming_signals, 1):
                report.append(f"  {i}. {signal}")
        
        # Detailed evidence for each signal
        report.append(f"\n{'=' * 80}")
        report.append("DETAILED EVIDENCE BY SIGNAL")
        report.append("=" * 80)
        
        for signal_key, signal_data in self.evidence['signals'].items():
            if signal_data['is_suspicious']:
                signal_name = signal_key.split('_', 1)[1].replace('_', ' ').title()
                report.append(f"\n⚠️  SIGNAL: {signal_name}")
                report.append(f"    Severity: {signal_data['severity']}")
                report.append(f"    {'─' * 76}")
                
                # Print key evidence
                for key, value in signal_data.items():
                    if key not in ['is_suspicious', 'severity', 'human_benchmark']:
                        if isinstance(value, dict):
                            report.append(f"    {key}:")
                            for k, v in value.items():
                                report.append(f"      • {k}: {v}")
                        elif isinstance(value, list):
                            if value:  # Only show if not empty
                                report.append(f"    {key}:")
                                for item in value[:3]:  # Show first 3
                                    report.append(f"      • {item}")
                        else:
                            report.append(f"    {key}: {value}")
                
                # Human benchmark for comparison
                if 'human_benchmark' in signal_data:
                    report.append(f"    Human Benchmark:")
                    for k, v in signal_data['human_benchmark'].items():
                        report.append(f"      • {k}: {v}")
        
        # Summary statistics
        report.append(f"\n{'=' * 80}")
        report.append("SUMMARY STATISTICS")
        report.append("=" * 80)
        report.append(f"Total Attempts: {self.evidence['total_attempts']}")
        report.append(f"Date Range: {self.evidence['date_range']['start']} to {self.evidence['date_range']['end']}")
        report.append(f"Days Active: {self.evidence['date_range']['days_active']}")
        
        # Recommendations
        report.append(f"\n{'=' * 80}")
        report.append("RECOMMENDATIONS")
        report.append("=" * 80)
        
        normalized_score = self.evidence['gaming_score_normalized']
        if normalized_score >= 70:
            report.append("🚫 IMMEDIATE ACTION REQUIRED:")
            report.append("   1. Suspend user account pending investigation")
            report.append("   2. Flag all submissions for manual review")
            report.append("   3. Remove from leaderboards/rankings")
            report.append("   4. Contact user for explanation")
        elif normalized_score >= 50:
            report.append("⚠️  HIGH PRIORITY ACTION:")
            report.append("   1. Manual review of submission patterns")
            report.append("   2. Temporary rate limiting")
            report.append("   3. Monitor for continued behavior")
            report.append("   4. Consider warning notice")
        elif normalized_score >= 30:
            report.append("👀 MONITORING RECOMMENDED:")
            report.append("   1. Flag for automated monitoring")
            report.append("   2. Watch for escalation")
            report.append("   3. Review if pattern continues")
        else:
            report.append("✅ NO ACTION REQUIRED:")
            report.append("   User appears to be learning legitimately")
        
        return "\n".join(report)


# Example usage
if __name__ == "__main__":
    # Load the RBERO02 data (known gamer from previous analysis)
    df = pd.read_csv('/mnt/user-data/uploads/RBERO02_01192026.csv')
    
    # Run gaming detection
    detector = GamingDetector(df, user_id='RBERO02')
    evidence = detector.run_full_analysis()
    
    # Generate report
    report = detector.generate_evidence_report()
    print(report)
    
    # Save evidence to JSON
    import json
    
    # Convert to serializable format
    def make_serializable(obj):
        if isinstance(obj, (np.integer, np.floating)):
            return float(obj)
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        elif isinstance(obj, dict):
            return {k: make_serializable(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [make_serializable(i) for i in obj]
        else:
            return obj
    
    evidence_serializable = make_serializable(evidence)
    
    with open('/mnt/user-data/outputs/gaming_detection_evidence_RBERO02.json', 'w') as f:
        json.dump(evidence_serializable, f, indent=2)
    
    print("\n✓ Evidence saved to gaming_detection_evidence_RBERO02.json")
