"""
TECHNOLOGY RISK ASSESSMENT ENGINE v1.0
Plundered from: Credit Risk Prediction using Machine Learning.py
Adapted for: Emerging Technology Risk Classification

Original Purpose: Binary classification for credit risk assessment
New Purpose: Multi-dimensional risk scoring for technology systems

Author: Kione Mjigelo
Repository: risk-throne/foundry/risk-scorer/
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

class TechnologyRiskAssessment:
    """
    TECHNOLOGY RISK PREDICTION ENGINE
    
    Adapted Patterns:
    1. Credit scoring → Technology risk scoring
    2. Financial features → Technology system features  
    3. Default probability → System failure probability
    4. Loan approval → Risk mitigation recommendation
    """
    
    def __init__(self, n_systems=200, random_state=42):
        self.n_systems = n_systems
        self.random_state = random_state
        self.system_data = None
        self.models = {}
        self.model_performance = {}
        self.scaler = StandardScaler()
        
        # UURF Taxonomy Mapping
        self.uurf_categories = {
            'system_types': ['Digital', 'Hybrid', 'Autonomous', 'Socio-Technical', 'Embedded/IoT'],
            'failure_modes': ['Technical', 'Incentive', 'Information', 'Coordination', 'Governance', 'Adversarial'],
            'impact_domains': ['Financial', 'Safety', 'Legal', 'Reputational', 'Strategic']
        }
    
    def generate_system_data(self):
        """Generate realistic technology system data for risk assessment."""
        print("Generating synthetic technology system data...")
        np.random.seed(self.random_state)
        
        system_ids = [f'SYS_{i:04d}' for i in range(1, self.n_systems + 1)]
        
        # Technology-specific features (adapted from credit features)
        data = {
            'system_id': system_ids,
            'system_age_months': np.random.exponential(24, self.n_systems).astype(int),  # was: age
            'user_count': np.random.lognormal(8.5, 1.5, self.n_systems).astype(int),  # was: income
            'code_complexity': np.random.normal(65, 15, self.n_systems).astype(int),  # was: credit_score
            'dependency_count': np.random.beta(2, 5, self.n_systems) * 100,  # was: debt_to_income
            'team_experience_years': np.random.exponential(3, self.n_systems).round(1),  # was: employment_years
            'security_budget': np.random.exponential(50000, self.n_systems).round(2),  # was: savings_balance
            'data_volume_gb': np.random.lognormal(7, 1.2, self.n_systems).round(2),  # was: loan_amount
            'external_integrations': np.random.poisson(2.5, self.n_systems),  # was: existing_loans
            'previous_incidents': np.random.poisson(0.8, self.n_systems)  # was: missed_payments
        }
        
        self.system_data = pd.DataFrame(data)
        
        # Ensure realistic constraints for technology systems
        self.system_data['system_age_months'] = np.clip(self.system_data['system_age_months'], 1, 120)
        self.system_data['user_count'] = np.clip(self.system_data['user_count'], 10, 10000000)
        self.system_data['code_complexity'] = np.clip(self.system_data['code_complexity'], 10, 100)
        self.system_data['dependency_count'] = np.clip(self.system_data['dependency_count'], 0, 100)
        self.system_data['team_experience_years'] = np.clip(self.system_data['team_experience_years'], 0.1, 20)
        self.system_data['security_budget'] = np.clip(self.system_data['security_budget'], 0, 1000000)
        self.system_data['data_volume_gb'] = np.clip(self.system_data['data_volume_gb'], 0.1, 100000)
        self.system_data['external_integrations'] = np.clip(self.system_data['external_integrations'], 0, 20)
        self.system_data['previous_incidents'] = np.clip(self.system_data['previous_incidents'], 0, 10)
        
        # Assign system types based on features
        system_type_conditions = [
            (self.system_data['user_count'] > 100000) & (self.system_data['external_integrations'] > 5),
            (self.system_data['dependency_count'] > 60) & (self.system_data['code_complexity'] > 70),
            (self.system_data['team_experience_years'] < 1) & (self.system_data['security_budget'] < 10000),
            (self.system_data['data_volume_gb'] > 10000) & (self.system_data['previous_incidents'] > 3),
            (self.system_data['external_integrations'] > 10) & (self.system_data['user_count'] > 50000)
        ]
        
        system_type_choices = ['Socio-Technical', 'Hybrid', 'Digital', 'Autonomous', 'Embedded/IoT']
        self.system_data['system_type'] = np.select(system_type_conditions, system_type_choices, default='Digital')
        
        # Generate failure risk based on UURF categories (adapted from credit default probability)
        failure_probability = (
            0.15 +  # Base technology risk
            (self.system_data['user_count'] > 100000) * 0.15 +  # Scale risk
            (self.system_data['code_complexity'] > 75) * 0.20 +  # Complexity risk
            (self.system_data['dependency_count'] > 50) * 0.25 +  # Dependency risk
            (self.system_data['team_experience_years'] < 2) * 0.15 +  # Team risk
            (self.system_data['security_budget'] < 25000) * 0.10 +  # Resource risk
            (self.system_data['previous_incidents'] > 2) * 0.20 +  # History risk
            np.random.normal(0, 0.08, self.n_systems)  # Random noise
        )
        
        # Convert to binary failure risk indicator
        self.system_data['failure_risk'] = (failure_probability > np.random.uniform(0, 1, self.n_systems)).astype(int)
        
        print(f"Generated data for {len(self.system_data)} technology systems")
        print(f"System Types Distribution: {self.system_data['system_type'].value_counts().to_dict()}")
        print(f"Failure risk rate: {self.system_data['failure_risk'].mean():.2%}")
        return self.system_data
    
    def prepare_features(self):
        """Prepare UURF-aligned features for risk modeling."""
        print("\nPreparing UURF features for risk modeling...")
        
        # UURF-aligned feature columns
        feature_columns = [
            'user_count', 'code_complexity', 'dependency_count', 
            'team_experience_years', 'security_budget', 'data_volume_gb',
            'external_integrations', 'previous_incidents'
        ]
        
        X = self.system_data[feature_columns]
        y = self.system_data['failure_risk']
        
        # Split the data
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=0.3, random_state=self.random_state, stratify=y
        )
        
        # Scale features
        self.X_train_scaled = self.scaler.fit_transform(self.X_train)
        self.X_test_scaled = self.scaler.transform(self.X_test)
        
        print(f"Training samples: {len(self.X_train)}, Test samples: {len(self.X_test)}")
        return X, y
    
    def train_uurf_models(self):
        """Train multiple UURF risk classification models."""
        print("\nTraining UURF risk assessment models...")
        
        # Define models (same algorithms, different purpose)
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
            print(f"✓ {name} trained on UURF features")
        
        return self.models
    
    def evaluate_uurf_models(self):
        """Evaluate UURF model performance comprehensively."""
        print("\nEvaluating UURF model performance...")
        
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
            
            # Cross-validation scores
            if 'Logistic Regression' in name:
                cv_scores = cross_val_score(model, self.X_train_scaled, self.y_train, cv=5, scoring='roc_auc')
            else:
                cv_scores = cross_val_score(model, self.X_train, self.y_train, cv=5, scoring='roc_auc')
            
            # Store UURF-specific performance metrics
            self.model_performance[name] = {
                'accuracy': accuracy,
                'auc_score': auc_score,
                'cv_mean': cv_scores.mean(),
                'cv_std': cv_scores.std(),
                'predictions': y_pred,
                'probabilities': y_pred_proba,
                'uurf_alignment_score': self._calculate_uurf_alignment(y_pred, self.y_test)
            }
            
            print(f"\n{name} Performance:")
            print(f"  Accuracy: {accuracy:.4f}")
            print(f"  AUC Score: {auc_score:.4f}")
            print(f"  Cross-validation AUC: {cv_scores.mean():.4f} (±{cv_scores.std():.4f})")
            print(f"  UURF Alignment: {self.model_performance[name]['uurf_alignment_score']:.4f}")
        
        return self.model_performance
    
    def _calculate_uurf_alignment(self, predictions, actuals):
        """Calculate how well predictions align with UURF risk principles."""
        # Higher scores for systems with high complexity/history being flagged
        complexity_mask = self.system_data.loc[self.X_test.index, 'code_complexity'] > 70
        history_mask = self.system_data.loc[self.X_test.index, 'previous_incidents'] > 2
        
        # Systems that should be high risk
        should_be_high_risk = complexity_mask | history_mask
        
        # How many of these were correctly predicted as high risk
        correct_high_risk = (predictions == 1) & should_be_high_risk
        alignment_score = correct_high_risk.sum() / should_be_high_risk.sum() if should_be_high_risk.sum() > 0 else 0.5
        
        return alignment_score
    
    def analyze_uurf_feature_importance(self):
        """Analyze feature importance through UURF lens."""
        print("\nAnalyzing UURF feature importance...")
        
        # Use Random Forest for feature importance
        rf_model = self.models['UURF Random Forest']
        
        feature_columns = [
            'user_count', 'code_complexity', 'dependency_count', 
            'team_experience_years', 'security_budget', 'data_volume_gb',
            'external_integrations', 'previous_incidents'
        ]
        
        importance_scores = rf_model.feature_importances_
        feature_importance = pd.DataFrame({
            'feature': feature_columns,
            'importance': importance_scores,
            'uurf_category': self._map_to_uurf_category(feature_columns)
        }).sort_values('importance', ascending=False)
        
        print("\nUURF Risk Drivers:")
        for _, row in feature_importance.iterrows():
            print(f"  {row['feature']}: {row['importance']:.4f} ({row['uurf_category']})")
        
        return feature_importance
    
    def _map_to_uurf_category(self, features):
        """Map technical features to UURF failure modes."""
        category_mapping = {
            'user_count': 'Scale Risk',
            'code_complexity': 'Technical Complexity', 
            'dependency_count': 'Systemic Risk',
            'team_experience_years': 'Governance Capability',
            'security_budget': 'Resource Allocation',
            'data_volume_gb': 'Information Risk',
            'external_integrations': 'Coordination Risk',
            'previous_incidents': 'Historical Performance'
        }
        return [category_mapping.get(f, 'Uncategorized') for f in features]
    
    def visualize_uurf_insights(self):
        """Create UURF-aligned visualizations."""
        print("\nGenerating UURF insights visualizations...")
        
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('UURF Technology Risk Assessment\nPlundered from Credit Risk Model | Adapted for Technology Risk', 
                    fontsize=16, fontweight='bold')
        
        # Plot 1: UURF Feature Importance
        feature_importance = self.analyze_uurf_feature_importance()
        y_pos = np.arange(len(feature_importance))
        bars = axes[0, 0].barh(y_pos, feature_importance['importance'])
        axes[0, 0].set_yticks(y_pos)
        axes[0, 0].set_yticklabels(feature_importance['feature'])
        axes[0, 0].set_xlabel('Importance Score')
        axes[0, 0].set_title('UURF Risk Driver Importance')
        
        # Color bars by UURF category
        category_colors = {
            'Scale Risk': '#FF6B6B',
            'Technical Complexity': '#4ECDC4',
            'Systemic Risk': '#45B7D1',
            'Governance Capability': '#96CEB4',
            'Resource Allocation': '#FFEAA7',
            'Information Risk': '#DDA0DD',
            'Coordination Risk': '#98D8C8',
            'Historical Performance': '#F7DC6F'
        }
        
        for i, (_, row) in enumerate(feature_importance.iterrows()):
            bars[i].set_color(category_colors.get(row['uurf_category'], '#999999'))
        
        # Plot 2: UURF ROC curves
        for name, performance in self.model_performance.items():
            fpr, tpr, _ = roc_curve(self.y_test, performance['probabilities'])
            axes[0, 1].plot(fpr, tpr, label=f'{name} (AUC = {performance["auc_score"]:.3f})')
        
        axes[0, 1].plot([0, 1], [0, 1], 'k--', label='Random Classifier')
        axes[0, 1].set_xlabel('False Positive Rate')
        axes[0, 1].set_ylabel('True Positive Rate')
        axes[0, 1].set_title('UURF Model ROC Curves')
        axes[0, 1].legend()
        axes[0, 1].grid(True, alpha=0.3)
        
        # Plot 3: System Type Risk Distribution
        system_types = self.system_data['system_type'].unique()
        risk_by_type = []
        for st in system_types:
            mask = self.system_data['system_type'] == st
            risk_by_type.append(self.system_data.loc[mask, 'failure_risk'].mean())
        
        colors = plt.cm.Set3(np.linspace(0, 1, len(system_types)))
        axes[0, 2].bar(system_types, risk_by_type, color=colors)
        axes[0, 2].set_xlabel('System Type')
        axes[0, 2].set_ylabel('Failure Risk Rate')
        axes[0, 2].set_title('Risk Distribution by System Type')
        axes[0, 2].tick_params(axis='x', rotation=45)
        axes[0, 2].grid(True, alpha=0.3)
        
        # Plot 4: UURF Confusion Matrix
        best_model_name = max(self.model_performance, key=lambda x: self.model_performance[x]['auc_score'])
        best_predictions = self.model_performance[best_model_name]['predictions']
        cm = confusion_matrix(self.y_test, best_predictions)
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[1, 0])
        axes[1, 0].set_xlabel('Predicted Risk')
        axes[1, 0].set_ylabel('Actual Risk')
        axes[1, 0].set_title(f'UURF Confusion Matrix - {best_model_name}')
        
        # Plot 5: Complexity vs Incidents by Risk
        risk_0 = self.system_data[self.system_data['failure_risk'] == 0]
        risk_1 = self.system_data[self.system_data['failure_risk'] == 1]
        axes[1, 1].hist([risk_0['code_complexity'], risk_1['code_complexity']], 
                       bins=15, alpha=0.7, label=['Low Risk', 'High Risk'])
        axes[1, 1].set_xlabel('Code Complexity Score')
        axes[1, 1].set_ylabel('Frequency')
        axes[1, 1].set_title('Complexity Distribution by Risk Level')
        axes[1, 1].legend()
        axes[1, 1].grid(True, alpha=0.3)
        
        # Plot 6: User Scale vs Dependencies
        scatter = axes[1, 2].scatter(self.system_data['user_count'], 
                                   self.system_data['dependency_count'],
                                   c=self.system_data['failure_risk'], 
                                   cmap='coolwarm', alpha=0.6, s=50)
        axes[1, 2].set_xlabel('User Count (log scale)')
        axes[1, 2].set_ylabel('Dependency Count')
        axes[1, 2].set_title('Scale vs Dependencies by Risk')
        axes[1, 2].set_xscale('log')
        plt.colorbar(scatter, ax=axes[1, 2])
        axes[1, 2].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def generate_uurf_recommendations(self):
        """Generate UURF-aligned risk management recommendations."""
        print("\n" + "="*70)
        print("UURF RISK ASSESSMENT & STRATEGIC RECOMMENDATIONS")
        print("="*70)
        
        # Best model performance
        best_model_name = max(self.model_performance, key=lambda x: self.model_performance[x]['auc_score'])
        best_performance = self.model_performance[best_model_name]
        
        print(f"OPTIMAL UURF MODEL: {best_model_name}")
        print(f"• AUC Score: {best_performance['auc_score']:.4f}")
        print(f"• UURF Alignment: {best_performance['uurf_alignment_score']:.4f}")
        
        # UURF Risk Analysis
        total_systems = len(self.system_data)
        high_risk_systems = self.system_data['failure_risk'].sum()
        high_risk_percentage = (high_risk_systems / total_systems) * 100
        
        print(f"\nUURF PORTFOLIO ANALYSIS:")
        print(f"• Total Systems Assessed: {total_systems}")
        print(f"• High-Risk Systems: {high_risk_systems} ({high_risk_percentage:.1f}%)")
        
        # System Type Analysis
        print(f"\nSYSTEM TYPE DISTRIBUTION:")
        for sys_type in self.system_data['system_type'].unique():
            count = (self.system_data['system_type'] == sys_type).sum()
            risk_rate = self.system_data[self.system_data['system_type'] == sys_type]['failure_risk'].mean()
            print(f"• {sys_type}: {count} systems ({risk_rate:.1%} risk rate)")
        
        # UURF Feature Insights
        feature_importance = self.analyze_uurf_feature_importance()
        top_features = feature_importance.head(3)
        
        print(f"\nTOP UURF RISK DRIVERS:")
        for _, row in top_features.iterrows():
            print(f"• {row['uurf_category']}: {row['importance']:.3f}")
        
        # Business Impact (adapted from financial impact)
        avg_data_value = self.system_data['data_volume_gb'].mean() * 100  # $100 per GB
        potential_impact = high_risk_systems * avg_data_value * 0.3  # 30% impact assumption
        
        print(f"\nIMPACT ASSESSMENT:")
        print(f"• Average Data Value: ${avg_data_value:,.2f}")
        print(f"• Potential Risk Impact: ${potential_impact:,.2f}")
        
        print(f"\nUURF RISK MANAGEMENT RECOMMENDATIONS:")
        print("✅ Implement automated UURF risk scoring for all technology systems")
        print("✅ Focus mitigation efforts on Socio-Technical and Autonomous systems")
        print("✅ Enhance monitoring for systems with >50 dependencies")
        print("⚠️  Conduct deep-dive assessments for systems with previous incidents")
        print("📊 Establish UURF risk dashboard with real-time monitoring")
        print("🔄 Retrain models quarterly with new incident data")
        
        print(f"\nORIGINAL ADAPTATION:")
        print("Plundered from: Credit Risk Prediction using Machine Learning.py")
        print("Adaptation: Financial risk → Technology risk")
        print("Patterns preserved: Feature engineering, model evaluation, business insights")
    
    def run_uurf_assessment(self):
        """Run the complete UURF technology risk assessment pipeline."""
        print("="*70)
        print("UURF TECHNOLOGY RISK ASSESSMENT ENGINE")
        print("Plundered & Adapted from Credit Risk Model")
        print("="*70)
        
        self.generate_system_data()
        self.prepare_features()
        self.train_uurf_models()
        self.evaluate_uurf_models()
        self.visualize_uurf_insights()
        self.generate_uurf_recommendations()
        
        print(f"\n" + "="*70)
        print("UURF ASSESSMENT COMPLETE")
        print(f"Systems analyzed: {len(self.system_data)}")
        print("="*70)
        
        return self.system_data, self.model_performance

# Main execution for UURF risk assessment
if __name__ == "__main__":
    print("Initializing UURF Technology Risk Assessment Engine...")
    print("This engine was adapted from financial credit risk modeling patterns.")
    print("")
    
    tech_risk_assessor = TechnologyRiskAssessment(n_systems=200)
    system_data, model_performance = tech_risk_assessor.run_uurf_assessment()