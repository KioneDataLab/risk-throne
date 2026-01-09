"""
SYSTEM FAILURE PREDICTION ENGINE v1.0
Plundered from: Customer Churn Prediction with Survival Analysis
Adapted for: Technology System Reliability & Failure Prediction

Original Purpose: Customer churn prediction
New Purpose: System failure prediction with reliability analytics

Author: Kione Mjigelo
Repository: risk-throne/foundry/reliability/
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

class SystemFailurePredictor:
    """
    SYSTEM FAILURE PREDICTION ENGINE
    
    Adapted Patterns:
    1. Customer churn → System failure
    2. Customer tenure → System uptime
    3. Support calls → Incident reports
    4. Contract types → Deployment environments
    5. Revenue loss → Business impact
    """
    
    def __init__(self, n_systems=2000, random_state=42):
        self.n_systems = n_systems
        self.random_state = random_state
        self.system_data = None
        self.models = {}
        self.model_performance = {}
        self.scaler = StandardScaler()
        
        # UURF System Types for classification
        self.uurf_system_types = {
            'production': 'Live production systems',
            'staging': 'Pre-production testing environments',
            'development': 'Development and testing systems',
            'legacy': 'Older systems with technical debt',
            'experimental': 'New technology prototypes'
        }
    
    def generate_system_data(self):
        """Generate realistic system data for failure prediction."""
        print("Generating synthetic system reliability data...")
        np.random.seed(self.random_state)
        
        system_ids = [f'SYS_{i:05d}' for i in range(1, self.n_systems + 1)]
        
        # System reliability features (adapted from customer features)
        data = {
            'system_id': system_ids,
            'uptime_days': np.random.exponential(180, self.n_systems).astype(int),  # was: tenure
            'monthly_cost': np.random.normal(2500, 800, self.n_systems).round(2),  # was: monthly_charges
            'total_investment': np.random.lognormal(10, 1.5, self.n_systems).round(2),  # was: total_charges
            'deployment_env': np.random.choice(['Production', 'Staging', 'Development'], 
                                            self.n_systems, p=[0.5, 0.3, 0.2]),  # was: contract_type
            'architecture': np.random.choice(['Microservices', 'Monolithic', 'Serverless'], 
                                          self.n_systems, p=[0.4, 0.4, 0.2]),  # was: internet_service
            'monitoring_enabled': np.random.choice(['Yes', 'No'], self.n_systems, p=[0.7, 0.3]),  # was: online_security
            'auto_scaling': np.random.choice(['Yes', 'No'], self.n_systems, p=[0.4, 0.6]),  # was: tech_support
            'load_balancing': np.random.choice(['Yes', 'No'], self.n_systems, p=[0.5, 0.5]),  # was: streaming_tv
            'daily_transactions': np.random.gamma(2, 50000, self.n_systems).round(2),  # was: monthly_usage_gb
            'incident_reports': np.random.poisson(2, self.n_systems),  # was: customer_support_calls
            'downtime_minutes': np.random.poisson(120, self.n_systems)  # was: payment_delays
        }
        
        self.system_data = pd.DataFrame(data)
        
        # Ensure realistic constraints for systems
        self.system_data['uptime_days'] = np.clip(self.system_data['uptime_days'], 1, 365*3)
        self.system_data['monthly_cost'] = np.clip(self.system_data['monthly_cost'], 100, 10000)
        self.system_data['total_investment'] = np.clip(self.system_data['total_investment'], 0, 500000)
        self.system_data['daily_transactions'] = np.clip(self.system_data['daily_transactions'], 0, 1000000)
        self.system_data['incident_reports'] = np.clip(self.system_data['incident_reports'], 0, 20)
        self.system_data['downtime_minutes'] = np.clip(self.system_data['downtime_minutes'], 0, 1440)
        
        # Map to UURF System Types
        self.system_data['uurf_type'] = self._map_to_uurf_type(self.system_data)
        
        # Generate failure probability based on system characteristics
        failure_probability = (
            0.10 +  # Base failure rate for technology systems
            (self.system_data['uptime_days'] < 30) * 0.25 +  # New systems higher risk
            (self.system_data['monthly_cost'] > 4000) * 0.15 +  # Complex systems
            (self.system_data['deployment_env'] == 'Development') * 0.12 +  # Dev environment risk
            (self.system_data['architecture'] == 'Monolithic') * 0.08 +  # Architecture risk
            (self.system_data['monitoring_enabled'] == 'No') * 0.20 +  # Monitoring gap
            (self.system_data['auto_scaling'] == 'No') * 0.10 +  # Scalability risk
            (self.system_data['incident_reports'] > 5) * 0.25 +  # History of issues
            (self.system_data['downtime_minutes'] > 240) * 0.18 +  # Previous downtime
            np.random.normal(0, 0.08, self.n_systems)
        )
        
        # Convert to binary failure indicator
        self.system_data['system_failure'] = (failure_probability > np.random.uniform(0, 1, self.n_systems)).astype(int)
        
        print(f"Generated data for {len(self.system_data)} technology systems")
        print(f"System Types: {self.system_data['uurf_type'].value_counts().to_dict()}")
        print(f"Failure rate: {self.system_data['system_failure'].mean():.2%}")
        return self.system_data
    
    def _map_to_uurf_type(self, system_data):
        """Map system characteristics to UURF system types."""
        uurf_types = []
        
        for _, row in system_data.iterrows():
            if row['deployment_env'] == 'Production' and row['daily_transactions'] > 100000:
                uurf_types.append('production')
            elif row['deployment_env'] == 'Staging':
                uurf_types.append('staging')
            elif row['architecture'] == 'Monolithic' and row['uptime_days'] > 365:
                uurf_types.append('legacy')
            elif row['architecture'] == 'Serverless' and row['uptime_days'] < 90:
                uurf_types.append('experimental')
            else:
                uurf_types.append('development')
        
        return uurf_types
    
    def prepare_uurf_features(self):
        """Prepare UURF-aligned features for failure prediction."""
        print("\nPreparing UURF features for system failure modeling...")
        
        # System reliability features
        feature_columns = [
            'uptime_days', 'monthly_cost', 'total_investment',
            'daily_transactions', 'incident_reports', 'downtime_minutes'
        ]
        
        # One-hot encode categorical system characteristics
        categorical_columns = [
            'deployment_env', 'architecture', 'monitoring_enabled',
            'auto_scaling', 'load_balancing'
        ]
        
        encoded_data = pd.get_dummies(self.system_data[categorical_columns], drop_first=True)
        
        # Combine numerical and encoded categorical features
        X = pd.concat([self.system_data[feature_columns], encoded_data], axis=1)
        y = self.system_data['system_failure']
        
        # Split the data
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=0.3, random_state=self.random_state, stratify=y
        )
        
        # Scale features
        self.X_train_scaled = self.scaler.fit_transform(self.X_train)
        self.X_test_scaled = self.scaler.transform(self.X_test)
        
        print(f"Feature matrix shape: {X.shape}")
        print(f"Training samples: {len(self.X_train)}, Test samples: {len(self.X_test)}")
        return X, y
    
    def train_failure_models(self):
        """Train multiple system failure prediction models."""
        print("\nTraining UURF system failure prediction models...")
        
        # Define models with UURF-appropriate naming
        self.models = {
            'UURF Logistic Regression': LogisticRegression(random_state=self.random_state),
            'UURF Random Forest': RandomForestClassifier(n_estimators=100, random_state=self.random_state),
            'UURF Gradient Boosting': GradientBoostingClassifier(n_estimators=100, random_state=self.random_state)
        }
        
        # Train each model
        for name, model in self.models.items():
            if 'Logistic Regression' in name:
                model.fit(self.X_train_scaled, self.y_train)
            else:
                model.fit(self.X_train, self.y_train)
            print(f"✓ {name} trained on system reliability data")
        
        return self.models
    
    def evaluate_failure_models(self):
        """Evaluate system failure prediction performance."""
        print("\nEvaluating system failure prediction performance...")
        
        for name, model in self.models.items():
            if 'Logistic Regression' in name:
                X_test = self.X_test_scaled
            else:
                X_test = self.X_test
            
            # Predictions
            y_pred = model.predict(X_test)
            y_pred_proba = model.predict_proba(X_test)[:, 1]
            
            # Calculate UURF-aligned metrics
            auc_score = roc_auc_score(self.y_test, y_pred_proba)
            accuracy = (y_pred == self.y_test).mean()
            
            # System-specific metrics: Early detection rate
            # Systems with recent incidents that were correctly flagged
            recent_incidents_mask = self.system_data.loc[self.X_test.index, 'incident_reports'] > 3
            if recent_incidents_mask.any():
                early_detection_rate = ((y_pred == 1) & recent_incidents_mask).sum() / recent_incidents_mask.sum()
            else:
                early_detection_rate = 0.5  # Default if no recent incidents
            
            self.model_performance[name] = {
                'accuracy': accuracy,
                'auc_score': auc_score,
                'early_detection_rate': early_detection_rate,
                'false_positive_rate': ((y_pred == 1) & (self.y_test == 0)).sum() / (self.y_test == 0).sum(),
                'predictions': y_pred,
                'probabilities': y_pred_proba
            }
            
            print(f"\n{name} Performance:")
            print(f"  Accuracy: {accuracy:.4f}")
            print(f"  AUC Score: {auc_score:.4f}")
            print(f"  Early Detection Rate: {early_detection_rate:.4f}")
        
        return self.model_performance
    
    def analyze_failure_drivers(self):
        """Analyze key drivers of system failure through UURF lens."""
        print("\nAnalyzing UURF system failure drivers...")
        
        # Use Random Forest for feature importance
        rf_model = self.models['UURF Random Forest']
        feature_names = self.X_train.columns.tolist()
        
        importance_scores = rf_model.feature_importances_
        feature_importance = pd.DataFrame({
            'feature': feature_names,
            'importance': importance_scores,
            'uurf_category': self._categorize_features(feature_names)
        }).sort_values('importance', ascending=False)
        
        print("\nTop UURF Failure Drivers:")
        for _, row in feature_importance.head(5).iterrows():
            print(f"  {row['feature']}: {row['importance']:.4f} ({row['uurf_category']})")
        
        return feature_importance
    
    def _categorize_features(self, features):
        """Categorize features into UURF failure modes."""
        categories = []
        category_mapping = {
            'uptime': 'System Age & Stability',
            'cost': 'Resource & Complexity',
            'investment': 'Business Criticality',
            'transactions': 'Scale & Load',
            'incident': 'Historical Performance',
            'downtime': 'Reliability History',
            'monitoring': 'Observability',
            'scaling': 'Resilience Design',
            'load': 'Architecture',
            'env': 'Deployment Risk',
            'architecture': 'Technical Design'
        }
        
        for feature in features:
            feature_lower = feature.lower()
            assigned = False
            for key, category in category_mapping.items():
                if key in feature_lower:
                    categories.append(category)
                    assigned = True
                    break
            if not assigned:
                categories.append('Uncategorized')
        
        return categories
    
    def visualize_system_reliability(self):
        """Create UURF-aligned system reliability visualizations."""
        print("\nGenerating system reliability visualizations...")
        
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('UURF System Failure Prediction Analysis\nPlundered from Customer Churn Prediction', 
                    fontsize=16, fontweight='bold')
        
        # Plot 1: Failure rate by UURF system type
        failure_by_type = self.system_data.groupby('uurf_type')['system_failure'].mean() * 100
        colors = plt.cm.Set3(np.linspace(0, 1, len(failure_by_type)))
        bars = axes[0, 0].bar(failure_by_type.index, failure_by_type.values, color=colors)
        axes[0, 0].set_xlabel('UURF System Type')
        axes[0, 0].set_ylabel('Failure Rate (%)')
        axes[0, 0].set_title('Failure Rate by UURF System Type')
        axes[0, 0].tick_params(axis='x', rotation=45)
        axes[0, 0].grid(True, alpha=0.3)
        
        # Add value labels
        for bar in bars:
            height = bar.get_height()
            axes[0, 0].text(bar.get_x() + bar.get_width()/2., height,
                           f'{height:.1f}%', ha='center', va='bottom')
        
        # Plot 2: ROC curves for failure prediction models
        for name, performance in self.model_performance.items():
            fpr, tpr, _ = roc_curve(self.y_test, performance['probabilities'])
            axes[0, 1].plot(fpr, tpr, label=f'{name} (AUC = {performance["auc_score"]:.3f})')
        
        axes[0, 1].plot([0, 1], [0, 1], 'k--', label='Random Classifier')
        axes[0, 1].set_xlabel('False Positive Rate')
        axes[0, 1].set_ylabel('True Positive Rate')
        axes[0, 1].set_title('ROC Curves: System Failure Prediction')
        axes[0, 1].legend()
        axes[0, 1].grid(True, alpha=0.3)
        
        # Plot 3: Feature importance for failure drivers
        feature_importance = self.analyze_failure_drivers()
        top_features = feature_importance.head(8)
        y_pos = np.arange(len(top_features))
        bars = axes[0, 2].barh(y_pos, top_features['importance'])
        axes[0, 2].set_yticks(y_pos)
        axes[0, 2].set_yticklabels(top_features['feature'])
        axes[0, 2].set_xlabel('Importance Score')
        axes[0, 2].set_title('Top System Failure Drivers')
        axes[0, 2].invert_yaxis()
        
        # Color bars by UURF category
        category_colors = {
            'System Age & Stability': '#FF9999',
            'Resource & Complexity': '#66B2FF',
            'Business Criticality': '#99FF99',
            'Scale & Load': '#FFCC99',
            'Historical Performance': '#FF99CC',
            'Reliability History': '#99FFFF',
            'Observability': '#CC99FF',
            'Resilience Design': '#FFFF99'
        }
        
        for i, (_, row) in enumerate(top_features.iterrows()):
            bars[i].set_color(category_colors.get(row['uurf_category'], '#CCCCCC'))
        
        # Plot 4: Confusion matrix for best model
        best_model_name = max(self.model_performance, key=lambda x: self.model_performance[x]['auc_score'])
        best_predictions = self.model_performance[best_model_name]['predictions']
        cm = confusion_matrix(self.y_test, best_predictions)
        sns.heatmap(cm, annot=True, fmt='d', cmap='Reds', ax=axes[1, 0])
        axes[1, 0].set_xlabel('Predicted Failure')
        axes[1, 0].set_ylabel('Actual Failure')
        axes[1, 0].set_title(f'Confusion Matrix - {best_model_name}')
        
        # Plot 5: Uptime vs Incidents by failure status
        failed = self.system_data[self.system_data['system_failure'] == 1]
        stable = self.system_data[self.system_data['system_failure'] == 0]
        
        scatter1 = axes[1, 1].scatter(failed['uptime_days'], failed['incident_reports'], 
                                     c='red', alpha=0.6, s=30, label='Failed Systems')
        scatter2 = axes[1, 1].scatter(stable['uptime_days'], stable['incident_reports'], 
                                     c='green', alpha=0.3, s=20, label='Stable Systems')
        axes[1, 1].set_xlabel('Uptime (Days)')
        axes[1, 1].set_ylabel('Incident Reports')
        axes[1, 1].set_title('Uptime vs Incident History')
        axes[1, 1].legend()
        axes[1, 1].grid(True, alpha=0.3)
        
        # Plot 6: Cost vs Transactions with failure status
        scatter3 = axes[1, 2].scatter(self.system_data['monthly_cost'], 
                                     self.system_data['daily_transactions'],
                                     c=self.system_data['system_failure'], 
                                     cmap='coolwarm', alpha=0.6, s=20)
        axes[1, 2].set_xlabel('Monthly Cost ($)')
        axes[1, 2].set_ylabel('Daily Transactions')
        axes[1, 2].set_title('Cost vs Transaction Volume by Failure Risk')
        axes[1, 2].set_xscale('log')
        axes[1, 2].set_yscale('log')
        plt.colorbar(scatter3, ax=axes[1, 2])
        axes[1, 2].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def generate_uurf_reliability_insights(self):
        """Generate UURF-aligned system reliability insights."""
        print("\n" + "="*70)
        print("UURF SYSTEM RELIABILITY ANALYSIS & FAILURE PREDICTION")
        print("="*70)
        
        # Basic reliability metrics
        total_systems = len(self.system_data)
        failed_systems = self.system_data['system_failure'].sum()
        failure_rate = (failed_systems / total_systems) * 100
        
        print(f"SYSTEM RELIABILITY OVERVIEW:")
        print(f"• Total Systems Monitored: {total_systems}")
        print(f"• Systems with Failures: {failed_systems}")
        print(f"• Overall Failure Rate: {failure_rate:.1f}%")
        
        # Business impact analysis
        avg_monthly_cost = self.system_data['monthly_cost'].mean()
        avg_downtime_cost_per_hour = 1000  # Estimated business impact per hour
        total_downtime_hours = self.system_data['downtime_minutes'].sum() / 60
        estimated_business_impact = total_downtime_hours * avg_downtime_cost_per_hour
        
        print(f"\nBUSINESS IMPACT ANALYSIS:")
        print(f"• Average Monthly System Cost: ${avg_monthly_cost:,.2f}")
        print(f"• Total System Downtime: {total_downtime_hours:.1f} hours")
        print(f"• Estimated Business Impact: ${estimated_business_impact:,.2f}")
        
        # High-risk system profile
        high_risk_systems = self.system_data[
            (self.system_data['uptime_days'] < 90) &  # New systems
            (self.system_data['monitoring_enabled'] == 'No') &  # Poor observability
            (self.system_data['incident_reports'] > 2)  # History of issues
        ]
        
        high_risk_failure_rate = high_risk_systems['system_failure'].mean() * 100 if len(high_risk_systems) > 0 else 0
        
        print(f"\nHIGH-RISK SYSTEM PROFILE (UURF CRITICAL):")
        print(f"• New systems (<90 days) without monitoring and >2 incidents")
        print(f"• Number of High-Risk Systems: {len(high_risk_systems)}")
        print(f"• Failure Rate in this Segment: {high_risk_failure_rate:.1f}%")
        
        # UURF System Type Analysis
        print(f"\nUURF SYSTEM TYPE ANALYSIS:")
        for uurf_type in self.system_data['uurf_type'].unique():
            type_data = self.system_data[self.system_data['uurf_type'] == uurf_type]
            type_failure_rate = type_data['system_failure'].mean() * 100
            print(f"• {uurf_type.title()}: {len(type_data)} systems ({type_failure_rate:.1f}% failure rate)")
        
        # Feature importance insights
        feature_importance = self.analyze_failure_drivers()
        top_drivers = feature_importance.head(3)
        
        print(f"\nTOP UURF FAILURE DRIVERS:")
        for _, row in top_drivers.iterrows():
            print(f"• {row['uurf_category']}: Importance = {row['importance']:.3f}")
        
        print(f"\nUURF RELIABILITY RECOMMENDATIONS:")
        print("🔧 IMPLEMENTATION PRIORITIES:")
        print("  1. Enable monitoring on all high-risk systems immediately")
        print("  2. Focus reliability efforts on 'legacy' and 'experimental' systems")
        print("  3. Implement automated health checks for systems with >2 incidents")
        
        print("\n📊 MONITORING & ALERTING:")
        print("  • Create UURF failure risk score dashboard")
        print("  • Set up predictive alerts for systems with rising risk scores")
        print("  • Implement weekly reliability reviews for high-risk segments")
        
        print("\n🔄 CONTINUOUS IMPROVEMENT:")
        print("  • Retrain failure prediction models monthly with new incident data")
        print("  • Establish reliability metrics for each UURF system type")
        print("  • Conduct post-mortems for all predicted failures to improve model")
        
        print(f"\nADAPTATION NOTES:")
        print("Original: Customer Churn Prediction")
        print("Adapted: System Failure Prediction")
        print("Patterns preserved: Feature engineering, model evaluation, business impact analysis")
        
        return {
            'total_systems': total_systems,
            'failed_systems': failed_systems,
            'failure_rate': failure_rate,
            'business_impact': estimated_business_impact,
            'high_risk_count': len(high_risk_systems)
        }
    
    def run_uurf_reliability_analysis(self):
        """Run complete UURF system reliability analysis pipeline."""
        print("="*70)
        print("UURF SYSTEM FAILURE PREDICTION ENGINE")
        print("Plundered & Adapted from Customer Churn Prediction")
        print("="*70)
        
        self.generate_system_data()
        self.prepare_uurf_features()
        self.train_failure_models()
        self.evaluate_failure_models()
        self.visualize_system_reliability()
        insights = self.generate_uurf_reliability_insights()
        
        print(f"\n" + "="*70)
        print("UURF RELIABILITY ANALYSIS COMPLETE")
        print(f"Systems analyzed: {insights['total_systems']}")
        print(f"Prediction models trained: {len(self.models)}")
        print("="*70)
        
        return self.system_data, insights

# Main execution for UURF system reliability analysis
if __name__ == "__main__":
    print("Initializing UURF System Failure Prediction Engine...")
    print("This engine was adapted from customer churn prediction patterns.")
    print("")
    
    reliability_engine = SystemFailurePredictor(n_systems=2000)
    system_data, insights = reliability_engine.run_uurf_reliability_analysis()