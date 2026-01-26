"""
PromptQuest Batch User Evaluation System
=========================================

This script processes PromptQuest attempt data and generates comprehensive
evaluation reports for individual users or entire cohorts.

Features:
- Filter by LDAP ID for individual analysis
- Process all users in a dataset
- Export results to CSV or Excel
- Include learning metrics and gaming detection
- Generate labeled assessments and recommendations

Usage:
    python batch_evaluation.py --input data.csv --output results.xlsx
    python batch_evaluation.py --input data.csv --user RBERO02
"""

import pandas as pd
import numpy as np
import argparse
import sys
from datetime import datetime
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Import our custom modules
from learning_metrics import LearningMetrics
from gaming_detection import GamingDetector


class BatchUserEvaluator:
    """
    Batch evaluation system for PromptQuest users.
    
    Processes individual users or entire datasets and generates
    comprehensive evaluation reports with learning metrics and
    gaming detection.
    """
    
    def __init__(self, input_file: str, output_dir: str = '/mnt/user-data/outputs'):
        """
        Initialize batch evaluator.
        
        Args:
            input_file: Path to CSV file with attempt data
            output_dir: Directory for output files
        """
        self.input_file = input_file
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Load data
        print(f"\n{'='*80}")
        print(f"LOADING DATA: {input_file}")
        print(f"{'='*80}\n")
        
        self.df = pd.read_csv(input_file)
        self.df['Timestamp'] = pd.to_datetime(self.df['Timestamp'])
        
        # Validate required columns
        required_cols = ['LDAP ID', 'Username', 'Timestamp', 'Total Score', 
                        'Scenario ID', 'User Prompt']
        missing_cols = [col for col in required_cols if col not in self.df.columns]
        
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")
        
        print(f"✓ Loaded {len(self.df)} attempts")
        print(f"✓ Date range: {self.df['Timestamp'].min()} to {self.df['Timestamp'].max()}")
        print(f"✓ Unique users: {self.df['LDAP ID'].nunique()}")
    
    def evaluate_single_user(self, ldap_id: str) -> dict:
        """
        Evaluate a single user and return comprehensive metrics.
        
        Args:
            ldap_id: User's LDAP ID
            
        Returns:
            Dict with all evaluation metrics
        """
        # Filter data for this user
        user_data = self.df[self.df['LDAP ID'] == ldap_id].copy()
        
        if len(user_data) == 0:
            print(f"⚠ Warning: No data found for user {ldap_id}")
            return None
        
        # Get username
        username = user_data['Username'].iloc[0] if 'Username' in user_data.columns else ldap_id
        
        # Calculate learning metrics
        try:
            learning_calc = LearningMetrics(user_data)
            learning_results = learning_calc.calculate_comprehensive_learning_rate()
        except Exception as e:
            print(f"⚠ Error calculating learning metrics for {ldap_id}: {e}")
            learning_results = None
        
        # Calculate gaming detection
        try:
            gaming_detector = GamingDetector(user_data, user_id=ldap_id)
            gaming_results = gaming_detector.run_full_analysis()
        except Exception as e:
            print(f"⚠ Error running gaming detection for {ldap_id}: {e}")
            gaming_results = None
        
        # Compile results
        evaluation = {
            # Basic Info
            'ldap_id': ldap_id,
            'username': username,
            'total_attempts': len(user_data),
            'date_first_attempt': user_data['Timestamp'].min(),
            'date_last_attempt': user_data['Timestamp'].max(),
            'days_active': user_data['Timestamp'].dt.date.nunique(),
            
            # Score Statistics
            'avg_score': user_data['Total Score'].mean(),
            'median_score': user_data['Total Score'].median(),
            'min_score': user_data['Total Score'].min(),
            'max_score': user_data['Total Score'].max(),
            'score_std_dev': user_data['Total Score'].std(),
            'perfect_score_count': (user_data['Total Score'] == 200).sum(),
            'perfect_score_rate': (user_data['Total Score'] == 200).mean() * 100,
        }
        
        # Add learning metrics if available
        if learning_results:
            evaluation.update({
                'learning_composite_score': learning_results['composite_learning_rate'],
                'learning_assessment': learning_results['overall_assessment'],
                'learning_velocity_current': learning_results['learning_velocity_current'],
                'learning_velocity_mean': learning_results['learning_velocity_mean'],
                'learning_efficiency': learning_results['learning_efficiency'],
                'mastery_score': learning_results['mastery_metrics']['mastery_score'],
                'consistency_score': learning_results['mastery_metrics']['consistency_score'],
                'ceiling_achievement': learning_results['mastery_metrics']['ceiling_achievement'],
                'retention_score': learning_results['mastery_metrics']['retention_score'],
                'levels_achieved': learning_results['inter_level_metrics']['levels_achieved'],
                'level_progression_velocity': learning_results['inter_level_metrics']['level_progression_velocity'],
                'avg_attempts_per_level': learning_results['inter_level_metrics']['avg_attempts_per_level'],
            })
            
            # Add intra-level rates
            for level, rate in learning_results['intra_level_rates'].items():
                evaluation[f'intra_level_rate_L{level}'] = rate
        else:
            evaluation.update({
                'learning_composite_score': None,
                'learning_assessment': 'Error',
                'learning_velocity_current': None,
                'learning_velocity_mean': None,
                'learning_efficiency': None,
                'mastery_score': None,
                'consistency_score': None,
                'ceiling_achievement': None,
                'retention_score': None,
                'levels_achieved': None,
                'level_progression_velocity': None,
                'avg_attempts_per_level': None,
            })
        
        # Add gaming detection if available
        if gaming_results:
            evaluation.update({
                'gaming_score': gaming_results['gaming_score_normalized'],
                'gaming_verdict': gaming_results['verdict'],
                'gaming_confidence': gaming_results['confidence'],
                'gaming_signals_detected': len(gaming_results['detected_signals']),
                'gaming_signals_list': '; '.join(gaming_results['detected_signals']),
                'is_gaming': gaming_results['gaming_score_normalized'] >= 50,  # Threshold for flagging
            })
            
            # Add individual signal flags
            for signal_key, signal_data in gaming_results['signals'].items():
                signal_name = signal_key.split('_', 1)[1]
                evaluation[f'gaming_signal_{signal_name}'] = signal_data['is_suspicious']
                evaluation[f'gaming_signal_{signal_name}_severity'] = signal_data['severity'] if signal_data['is_suspicious'] else 'N/A'
        else:
            evaluation.update({
                'gaming_score': None,
                'gaming_verdict': 'Error',
                'gaming_confidence': 'N/A',
                'gaming_signals_detected': None,
                'gaming_signals_list': '',
                'is_gaming': False,
            })
        
        # Add overall labels and recommendations
        evaluation.update(self._generate_labels_and_recommendations(evaluation))
        
        return evaluation
    
    def _generate_labels_and_recommendations(self, evaluation: dict) -> dict:
        """Generate human-readable labels and recommendations."""
        labels = {}
        
        # Overall Status Label
        if evaluation.get('is_gaming', False):
            labels['overall_status'] = '🚨 FLAGGED - Gaming Detected'
            labels['priority'] = 'CRITICAL'
        elif evaluation.get('gaming_score', 0) >= 30:
            labels['overall_status'] = '⚠️ SUSPICIOUS - Monitor'
            labels['priority'] = 'HIGH'
        elif evaluation.get('learning_composite_score', 0) >= 80:
            labels['overall_status'] = '⭐ EXCEPTIONAL - Legitimate High Performer'
            labels['priority'] = 'LOW'
        elif evaluation.get('learning_composite_score', 0) >= 60:
            labels['overall_status'] = '✓ ADVANCED - Strong Progress'
            labels['priority'] = 'LOW'
        elif evaluation.get('learning_composite_score', 0) >= 40:
            labels['overall_status'] = '→ MODERATE - Steady Learning'
            labels['priority'] = 'MEDIUM'
        elif evaluation.get('learning_composite_score', 0) >= 20:
            labels['overall_status'] = '↓ SLOW - Needs Support'
            labels['priority'] = 'MEDIUM'
        else:
            labels['overall_status'] = '⚠️ STRUGGLING - Intervention Required'
            labels['priority'] = 'HIGH'
        
        # Performance Category
        avg_score = evaluation.get('avg_score', 0)
        if avg_score >= 190:
            labels['performance_category'] = 'Expert (190+)'
        elif avg_score >= 160:
            labels['performance_category'] = 'Advanced (160-189)'
        elif avg_score >= 120:
            labels['performance_category'] = 'Intermediate (120-159)'
        else:
            labels['performance_category'] = 'Beginner (<120)'
        
        # Engagement Level
        attempts = evaluation.get('total_attempts', 0)
        days = evaluation.get('days_active', 1)
        attempts_per_day = attempts / days if days > 0 else 0
        
        if attempts_per_day >= 30:
            labels['engagement_level'] = 'Very High (30+ attempts/day)'
        elif attempts_per_day >= 15:
            labels['engagement_level'] = 'High (15-29 attempts/day)'
        elif attempts_per_day >= 5:
            labels['engagement_level'] = 'Moderate (5-14 attempts/day)'
        else:
            labels['engagement_level'] = 'Low (<5 attempts/day)'
        
        # Consistency Category
        consistency = evaluation.get('consistency_score', 50)
        if consistency >= 95:
            labels['consistency_category'] = '⚠️ Suspiciously Perfect (>95%)'
        elif consistency >= 80:
            labels['consistency_category'] = 'Excellent (80-95%)'
        elif consistency >= 60:
            labels['consistency_category'] = 'Good (60-79%)'
        else:
            labels['consistency_category'] = 'Variable (<60%)'
        
        # Recommendation
        if evaluation.get('is_gaming', False):
            labels['recommendation'] = 'IMMEDIATE: Suspend account, flag for review'
        elif evaluation.get('gaming_score', 0) >= 30:
            labels['recommendation'] = 'MONITOR: Watch for continued suspicious behavior'
        elif evaluation.get('learning_composite_score', 0) >= 80:
            labels['recommendation'] = 'RECOGNIZE: Highlight as top performer, offer mentorship role'
        elif evaluation.get('learning_composite_score', 0) < 30:
            labels['recommendation'] = 'SUPPORT: Provide coaching, additional resources'
        else:
            labels['recommendation'] = 'CONTINUE: Normal progression, no action needed'
        
        # Risk Level
        gaming_score = evaluation.get('gaming_score', 0)
        if gaming_score >= 70:
            labels['risk_level'] = 'CRITICAL'
        elif gaming_score >= 50:
            labels['risk_level'] = 'HIGH'
        elif gaming_score >= 30:
            labels['risk_level'] = 'MEDIUM'
        else:
            labels['risk_level'] = 'LOW'
        
        return labels
    
    def evaluate_all_users(self, progress=True) -> pd.DataFrame:
        """
        Evaluate all users in the dataset.
        
        Args:
            progress: Show progress during evaluation
            
        Returns:
            DataFrame with evaluation results for all users
        """
        unique_users = self.df['LDAP ID'].unique()
        total_users = len(unique_users)
        
        print(f"\n{'='*80}")
        print(f"EVALUATING {total_users} USERS")
        print(f"{'='*80}\n")
        
        results = []
        
        for idx, ldap_id in enumerate(unique_users, 1):
            if progress:
                print(f"Processing [{idx}/{total_users}] {ldap_id}...", end=' ')
            
            try:
                evaluation = self.evaluate_single_user(ldap_id)
                if evaluation:
                    results.append(evaluation)
                    if progress:
                        status = evaluation.get('overall_status', 'Unknown')
                        print(f"✓ {status}")
                else:
                    if progress:
                        print(f"⚠ No data")
            except Exception as e:
                if progress:
                    print(f"✗ Error: {e}")
                continue
        
        results_df = pd.DataFrame(results)
        
        print(f"\n{'='*80}")
        print(f"EVALUATION COMPLETE")
        print(f"{'='*80}")
        print(f"✓ Successfully evaluated: {len(results)}/{total_users} users")
        
        return results_df
    
    def export_results(self, results_df: pd.DataFrame, 
                      format: str = 'xlsx', 
                      filename: str = None) -> str:
        """
        Export results to CSV or Excel.
        
        Args:
            results_df: DataFrame with evaluation results
            format: 'csv' or 'xlsx'
            filename: Optional custom filename
            
        Returns:
            Path to exported file
        """
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'promptquest_evaluation_{timestamp}.{format}'
        
        output_path = self.output_dir / filename
        
        print(f"\n{'='*80}")
        print(f"EXPORTING RESULTS")
        print(f"{'='*80}\n")
        
        if format == 'xlsx':
            # Create Excel with formatting
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                # Main results sheet
                results_df.to_excel(writer, sheet_name='User Evaluations', index=False)
                
                # Summary statistics sheet
                summary = self._create_summary_stats(results_df)
                summary.to_excel(writer, sheet_name='Summary Statistics', index=True)
                
                # Flagged users sheet
                flagged = results_df[results_df['is_gaming'] == True].copy()
                if len(flagged) > 0:
                    flagged = flagged.sort_values('gaming_score', ascending=False)
                    flagged.to_excel(writer, sheet_name='Flagged Users', index=False)
                
                # Top performers sheet
                top_performers = results_df[
                    (results_df['is_gaming'] == False) & 
                    (results_df['learning_composite_score'] >= 60)
                ].copy()
                if len(top_performers) > 0:
                    top_performers = top_performers.sort_values('learning_composite_score', ascending=False)
                    top_performers.to_excel(writer, sheet_name='Top Performers', index=False)
                
                print(f"✓ Created Excel workbook with {len(writer.sheets)} sheets")
        
        elif format == 'csv':
            results_df.to_csv(output_path, index=False)
            print(f"✓ Created CSV file")
        
        else:
            raise ValueError(f"Unsupported format: {format}")
        
        print(f"✓ Exported to: {output_path}")
        print(f"✓ Total records: {len(results_df)}")
        
        return str(output_path)
    
    def _create_summary_stats(self, results_df: pd.DataFrame) -> pd.DataFrame:
        """Create summary statistics from results."""
        summary = pd.DataFrame({
            'Metric': [
                'Total Users Evaluated',
                'Total Attempts',
                'Date Range Start',
                'Date Range End',
                '',
                'Users Flagged for Gaming',
                'Users Suspicious (Gaming 30+)',
                'Users Legitimate',
                '',
                'Avg Learning Composite Score',
                'Avg Gaming Score',
                'Avg Total Score',
                '',
                'Exceptional Learners (80+)',
                'Advanced Learners (60-79)',
                'Moderate Learners (40-59)',
                'Slow Learners (20-39)',
                'Struggling Learners (<20)',
                '',
                'Critical Risk Users',
                'High Risk Users',
                'Medium Risk Users',
                'Low Risk Users',
            ],
            'Value': [
                len(results_df),
                results_df['total_attempts'].sum(),
                results_df['date_first_attempt'].min(),
                results_df['date_last_attempt'].max(),
                '',
                (results_df['is_gaming'] == True).sum(),
                (results_df['gaming_score'] >= 30).sum(),
                (results_df['is_gaming'] == False).sum(),
                '',
                results_df['learning_composite_score'].mean(),
                results_df['gaming_score'].mean(),
                results_df['avg_score'].mean(),
                '',
                (results_df['learning_composite_score'] >= 80).sum(),
                ((results_df['learning_composite_score'] >= 60) & (results_df['learning_composite_score'] < 80)).sum(),
                ((results_df['learning_composite_score'] >= 40) & (results_df['learning_composite_score'] < 60)).sum(),
                ((results_df['learning_composite_score'] >= 20) & (results_df['learning_composite_score'] < 40)).sum(),
                (results_df['learning_composite_score'] < 20).sum(),
                '',
                (results_df['risk_level'] == 'CRITICAL').sum(),
                (results_df['risk_level'] == 'HIGH').sum(),
                (results_df['risk_level'] == 'MEDIUM').sum(),
                (results_df['risk_level'] == 'LOW').sum(),
            ]
        })
        
        return summary
    
    def generate_detailed_report(self, results_df: pd.DataFrame) -> str:
        """Generate a detailed text report."""
        report_lines = []
        
        report_lines.append("=" * 80)
        report_lines.append("PROMPTQUEST USER EVALUATION REPORT")
        report_lines.append("=" * 80)
        report_lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report_lines.append(f"Total Users: {len(results_df)}")
        report_lines.append("")
        
        # Gaming Detection Summary
        report_lines.append("GAMING DETECTION SUMMARY")
        report_lines.append("-" * 80)
        flagged = results_df[results_df['is_gaming'] == True]
        report_lines.append(f"Users Flagged for Gaming: {len(flagged)}")
        
        if len(flagged) > 0:
            report_lines.append("\nFlagged Users:")
            for _, user in flagged.sort_values('gaming_score', ascending=False).iterrows():
                report_lines.append(f"  • {user['ldap_id']} ({user['username']})")
                report_lines.append(f"    Gaming Score: {user['gaming_score']:.1f}/100")
                report_lines.append(f"    Verdict: {user['gaming_verdict']}")
                report_lines.append(f"    Signals: {user['gaming_signals_list']}")
                report_lines.append("")
        
        # Learning Performance Summary
        report_lines.append("\nLEARNING PERFORMANCE SUMMARY")
        report_lines.append("-" * 80)
        
        # Top performers (legitimate)
        top_performers = results_df[
            (results_df['is_gaming'] == False) & 
            (results_df['learning_composite_score'] >= 60)
        ].sort_values('learning_composite_score', ascending=False).head(10)
        
        report_lines.append(f"\nTop 10 Legitimate Learners:")
        for idx, (_, user) in enumerate(top_performers.iterrows(), 1):
            report_lines.append(f"  {idx}. {user['ldap_id']} ({user['username']})")
            report_lines.append(f"     Learning Score: {user['learning_composite_score']:.1f}/100")
            report_lines.append(f"     Assessment: {user['learning_assessment']}")
            report_lines.append(f"     Avg Score: {user['avg_score']:.1f}")
            report_lines.append("")
        
        # Users needing support
        struggling = results_df[
            results_df['learning_composite_score'] < 30
        ].sort_values('learning_composite_score').head(10)
        
        if len(struggling) > 0:
            report_lines.append(f"\nUsers Needing Support (Low Learning Scores):")
            for _, user in struggling.iterrows():
                report_lines.append(f"  • {user['ldap_id']} ({user['username']})")
                report_lines.append(f"    Learning Score: {user['learning_composite_score']:.1f}/100")
                report_lines.append(f"    Recommendation: {user['recommendation']}")
                report_lines.append("")
        
        return "\n".join(report_lines)


def main():
    """Main execution function."""
    parser = argparse.ArgumentParser(
        description='PromptQuest Batch User Evaluation System'
    )
    parser.add_argument(
        '--input', '-i',
        required=True,
        help='Path to input CSV file with attempt data'
    )
    parser.add_argument(
        '--output', '-o',
        help='Output filename (default: auto-generated with timestamp)'
    )
    parser.add_argument(
        '--format', '-f',
        choices=['csv', 'xlsx'],
        default='xlsx',
        help='Output format (default: xlsx)'
    )
    parser.add_argument(
        '--user', '-u',
        help='Evaluate single user by LDAP ID'
    )
    parser.add_argument(
        '--output-dir',
        default='/mnt/user-data/outputs',
        help='Output directory (default: /mnt/user-data/outputs)'
    )
    parser.add_argument(
        '--quiet', '-q',
        action='store_true',
        help='Suppress progress messages'
    )
    
    args = parser.parse_args()
    
    try:
        # Initialize evaluator
        evaluator = BatchUserEvaluator(args.input, args.output_dir)
        
        # Single user or batch evaluation
        if args.user:
            print(f"\nEvaluating single user: {args.user}")
            evaluation = evaluator.evaluate_single_user(args.user)
            
            if evaluation:
                results_df = pd.DataFrame([evaluation])
                
                # Print summary
                print(f"\n{'='*80}")
                print(f"EVALUATION RESULTS - {args.user}")
                print(f"{'='*80}")
                print(f"Overall Status: {evaluation['overall_status']}")
                print(f"Learning Score: {evaluation['learning_composite_score']:.1f}/100")
                print(f"Gaming Score: {evaluation['gaming_score']:.1f}/100")
                print(f"Risk Level: {evaluation['risk_level']}")
                print(f"Recommendation: {evaluation['recommendation']}")
            else:
                print(f"✗ No data found for user {args.user}")
                return 1
        else:
            # Batch evaluation
            results_df = evaluator.evaluate_all_users(progress=not args.quiet)
        
        # Export results
        output_file = evaluator.export_results(
            results_df, 
            format=args.format,
            filename=args.output
        )
        
        # Generate and save text report
        report = evaluator.generate_detailed_report(results_df)
        report_path = Path(args.output_dir) / 'evaluation_report.txt'
        with open(report_path, 'w') as f:
            f.write(report)
        
        print(f"\n✓ Text report saved to: {report_path}")
        
        print(f"\n{'='*80}")
        print("EVALUATION COMPLETE!")
        print(f"{'='*80}")
        print(f"Results exported to: {output_file}")
        
        return 0
    
    except Exception as e:
        print(f"\n✗ Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
