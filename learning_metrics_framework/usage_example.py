"""
Simple Usage Example: Learning Metrics for PromptQuest
=======================================================

This script demonstrates how to use the learning metrics framework
for a single user or multiple users.
"""

import pandas as pd
from learning_metrics import LearningMetrics
import json

def analyze_single_user(filepath: str, user_id: str = None):
    """
    Analyze learning metrics for a single user.
    
    Args:
        filepath: Path to CSV file with user attempts
        user_id: Optional user ID for display (extracted from filename if not provided)
    """
    print("=" * 80)
    print("PROMPTQUEST LEARNING METRICS ANALYSIS")
    print("=" * 80)
    
    # Load data
    df = pd.read_csv(filepath)
    
    # Extract user ID if not provided
    if user_id is None:
        user_id = df['LDAP ID'].iloc[0] if 'LDAP ID' in df.columns else "Unknown"
    
    print(f"\nAnalyzing user: {user_id}")
    print(f"Total attempts: {len(df)}")
    print(f"Date range: {df['Timestamp'].min()} to {df['Timestamp'].max()}")
    
    # Initialize metrics calculator
    metrics_calc = LearningMetrics(df)
    
    # Get comprehensive metrics
    results = metrics_calc.calculate_comprehensive_learning_rate()
    
    # Print detailed summary
    print(metrics_calc.get_learning_summary())
    
    # Additional insights
    print("\nKEY INSIGHTS")
    print("=" * 80)
    
    composite = results['composite_learning_rate']
    if composite >= 80:
        print("✓ EXCEPTIONAL: This user is a rapid learner with strong retention.")
        print("  Recommendation: Provide advanced challenges and mentor role.")
    elif composite >= 60:
        print("✓ ADVANCED: Strong learner with consistent progress.")
        print("  Recommendation: Continue current trajectory, offer stretch goals.")
    elif composite >= 40:
        print("→ MODERATE: Steady improvement but some plateaus.")
        print("  Recommendation: Identify stuck points, provide targeted practice.")
    elif composite >= 20:
        print("! SLOW: Limited progress, needs support.")
        print("  Recommendation: One-on-one coaching, simplified materials.")
    else:
        print("⚠ STRUGGLING: Minimal or negative progress.")
        print("  Recommendation: Immediate intervention required.")
    
    # Check for gaming behavior
    if results['mastery_metrics']['consistency_score'] > 98 and composite > 90:
        print("\n⚠ WARNING: Suspiciously high consistency. Check for gaming behavior.")
    
    velocity = results['learning_velocity_current']
    if abs(velocity) < 0.1:
        print(f"\n→ PLATEAU DETECTED: Current velocity near zero ({velocity:+.2f}).")
        print("  User may need new challenges or is approaching mastery.")
    
    return results


def analyze_cohort(filepaths: dict):
    """
    Compare learning metrics across multiple users.
    
    Args:
        filepaths: Dict mapping user_id -> filepath
    """
    print("\n" + "=" * 80)
    print("COHORT COMPARISON")
    print("=" * 80)
    
    cohort_results = {}
    
    for user_id, filepath in filepaths.items():
        df = pd.read_csv(filepath)
        metrics_calc = LearningMetrics(df)
        results = metrics_calc.calculate_comprehensive_learning_rate()
        cohort_results[user_id] = results['composite_learning_rate']
    
    # Sort by learning rate
    sorted_users = sorted(cohort_results.items(), key=lambda x: x[1], reverse=True)
    
    print(f"\n{'Rank':<6} {'User ID':<15} {'Composite Rate':<18} {'Assessment':<30}")
    print("-" * 80)
    
    for rank, (user_id, rate) in enumerate(sorted_users, 1):
        if rate >= 80:
            assessment = "Exceptional Learner"
        elif rate >= 60:
            assessment = "Advanced Learner"
        elif rate >= 40:
            assessment = "Moderate Learner"
        elif rate >= 20:
            assessment = "Slow Learner"
        else:
            assessment = "Struggling Learner"
        
        print(f"{rank:<6} {user_id:<15} {rate:>6.1f}/100         {assessment:<30}")
    
    # Statistics
    rates = list(cohort_results.values())
    print("\n" + "-" * 80)
    print(f"Cohort Statistics:")
    print(f"  Mean:   {sum(rates)/len(rates):.1f}")
    print(f"  Median: {sorted(rates)[len(rates)//2]:.1f}")
    print(f"  Min:    {min(rates):.1f}")
    print(f"  Max:    {max(rates):.1f}")


def export_to_json(results: dict, output_path: str):
    """Export results to JSON for external use."""
    # Convert to serializable format
    export_data = {
        'composite_learning_rate': float(results['composite_learning_rate']),
        'assessment': results['overall_assessment'],
        'learning_velocity': {
            'mean': float(results['learning_velocity_mean']),
            'current': float(results['learning_velocity_current'])
        },
        'intra_level_rates': {str(k): float(v) for k, v in results['intra_level_rates'].items()},
        'inter_level_metrics': {
            'levels_achieved': int(results['inter_level_metrics']['levels_achieved']),
            'avg_attempts_per_level': float(results['inter_level_metrics']['avg_attempts_per_level']),
            'progression_velocity': float(results['inter_level_metrics']['level_progression_velocity']),
            'time_to_mastery_days': float(results['inter_level_metrics']['time_to_mastery_days'])
        },
        'learning_efficiency': float(results['learning_efficiency']),
        'mastery_metrics': {
            'mastery_score': float(results['mastery_metrics']['mastery_score']),
            'consistency_score': float(results['mastery_metrics']['consistency_score']),
            'ceiling_achievement': float(results['mastery_metrics']['ceiling_achievement']),
            'retention_score': float(results['mastery_metrics']['retention_score'])
        }
    }
    
    with open(output_path, 'w') as f:
        json.dump(export_data, f, indent=2)
    
    print(f"\n✓ Results exported to: {output_path}")


# Main execution
if __name__ == "__main__":
    # Example 1: Single user analysis
    print("\n" + "=" * 80)
    print("EXAMPLE 1: SINGLE USER ANALYSIS")
    print("=" * 80)
    
    results = analyze_single_user(
        filepath='/mnt/user-data/uploads/RBERO02_01192026.csv',
        user_id='RBERO02'
    )
    
    # Export results
    export_to_json(results, '/mnt/user-data/outputs/RBERO02_learning_metrics.json')
    
    # Example 2: Cohort comparison (if you have multiple users)
    # Uncomment and modify with your actual files:
    # print("\n" + "=" * 80)
    # print("EXAMPLE 2: COHORT COMPARISON")
    # print("=" * 80)
    # 
    # cohort_files = {
    #     'RBERO02': '/path/to/RBERO02.csv',
    #     'USER001': '/path/to/USER001.csv',
    #     'USER002': '/path/to/USER002.csv',
    # }
    # 
    # analyze_cohort(cohort_files)
    
    print("\n" + "=" * 80)
    print("ANALYSIS COMPLETE")
    print("=" * 80)
