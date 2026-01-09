"""
RISK TREND PREDICTION ENGINE v1.0
Plundered from: Advanced Sales Forecasting with Multiple Models
Adapted for: Emerging Risk Pattern Detection & Prediction

Original Purpose: Sales forecasting with trends and seasonality
New Purpose: Risk trend prediction with systemic patterns

Author: Kione Mjigelo
Repository: risk-throne/foundry/forecasting/
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_error, mean_squared_error
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.seasonal import seasonal_decompose
from prophet import Prophet
import warnings
warnings.filterwarnings('ignore')

class RiskTrendPredictor:
    """
    ADVANCED RISK TREND PREDICTION SYSTEM
    
    Adapted Patterns:
    1. Sales trends → Risk exposure trends
    2. Seasonal sales patterns → Cyclical risk patterns
    3. Revenue forecasting → Risk probability forecasting
    4. Inventory planning → Risk mitigation planning
    """
    
    def __init__(self, periods=1095):  # 3 years of daily risk data
        self.periods = periods
        self.risk_data = None
        self.predictions = {}
        self.model_performance = {}
        
        # UURF Risk Categories for prediction
        self.risk_categories = {
            'technical': 'System failures, bugs, outages',
            'adversarial': 'Attacks, exploits, fraud',
            'governance': 'Regulatory violations, compliance failures',
            'information': 'Data breaches, misinformation',
            'coordination': 'System integration failures, partner risks'
        }
    
    def generate_risk_data(self):
        """Generate realistic risk exposure data with systemic patterns."""
        print("Generating synthetic risk exposure data...")
        
        dates = pd.date_range(start='2020-01-01', periods=self.periods, freq='D')
        
        # Base risk level (adapted from sales trend)
        baseline_risk = np.linspace(0.1, 0.4, self.periods)  # Increasing baseline risk over time
        
        # Cyclical risk patterns (adapted from seasonality)
        # Yearly risk cycles (e.g., budget cycles, audit seasons)
        yearly_cycle = 0.15 * np.sin(2 * np.pi * np.arange(self.periods) / 365)
        
        # Quarterly risk spikes (e.g., end-of-quarter pressures)
        quarterly_spikes = 0.1 * np.sin(2 * np.pi * np.arange(self.periods) / 91)
        
        # Weekly patterns (e.g., weekend vs weekday risks)
        weekly_pattern = 0.05 * np.sin(2 * np.pi * np.arange(self.periods) / 7)
        
        # Major risk events (adapted from special events)
        risk_events = np.zeros(self.periods)
        # Simulate major incidents (like data breaches, regulatory announcements)
        incident_indices = [120, 240, 365, 480, 600, 730, 850, 970]  # Irregular intervals
        for idx in incident_indices:
            if idx < self.periods:
                # Risk spikes that decay over time
                decay = np.exp(-np.arange(30) / 10)  # 30-day decay
                event_length = min(30, self.periods - idx)
                risk_events[idx:idx+event_length] += 0.3 * decay[:event_length]
        
        # Random risk fluctuations (adapted from noise)
        random_fluctuations = np.random.normal(0, 0.05, self.periods)
        
        # Combine all components into risk exposure score (0-1 scale)
        risk_exposure = (baseline_risk + yearly_cycle + quarterly_spikes + 
                        weekly_pattern + risk_events + random_fluctuations)
        risk_exposure = np.clip(risk_exposure, 0, 1)  # Bound between 0 and 1
        
        # Generate risk incidents based on exposure
        incident_probability = risk_exposure * 0.3  # 30% max incident probability
        incidents = (incident_probability > np.random.uniform(0, 1, self.periods)).astype(int)
        
        self.risk_data = pd.DataFrame({
            'ds': dates,
            'risk_exposure': risk_exposure,
            'incidents': incidents,
            'baseline_risk': baseline_risk,
            'yearly_cycle': yearly_cycle,
            'risk_events': risk_events,
            'category': self._assign_risk_category(risk_exposure, dates)
        })
        
        print(f"Generated {len(self.risk_data)} days of risk exposure data")
        print(f"Total incidents: {self.risk_data['incidents'].sum()} ({self.risk_data['incidents'].mean():.2%} daily rate)")
        return self.risk_data
    
    def _assign_risk_category(self, risk_exposure, dates):
        """Assign UURF risk categories based on patterns."""
        categories = []
        for i, (risk, date) in enumerate(zip(risk_exposure, dates)):
            month = date.month
            
            # Pattern-based category assignment
            if risk > 0.6:
                categories.append('adversarial')  # High risk usually adversarial
            elif month in [1, 7]:  # January and July often have regulatory changes
                categories.append('governance')
            elif i % 90 < 30:  # First month of quarter
                categories.append('technical')  # System updates often cause issues
            elif i % 30 < 7:  # Weekends
                categories.append('information')  # Weekend monitoring gaps
            else:
                categories.append('coordination')  # Default to coordination risks
        
        return categories
    
    def analyze_risk_patterns(self):
        """Perform risk pattern decomposition and analysis."""
        print("\nPerforming UURF risk pattern decomposition...")
        
        # Seasonal decomposition of risk exposure
        decomposition = seasonal_decompose(
            self.risk_data.set_index('ds')['risk_exposure'], 
            model='additive', 
            period=365
        )
        
        # Plot decomposition
        fig, axes = plt.subplots(4, 1, figsize=(15, 12))
        
        decomposition.observed.plot(ax=axes[0], title='Original Risk Exposure', color='darkred')
        decomposition.trend.plot(ax=axes[1], title='Risk Trend Component', color='orange')
        decomposition.seasonal.plot(ax=axes[2], title='Seasonal Risk Patterns', color='blue')
        decomposition.resid.plot(ax=axes[3], title='Unexplained Risk Variation', color='gray')
        
        axes[0].set_ylabel('Risk Exposure')
        axes[1].set_ylabel('Trend')
        axes[2].set_ylabel('Seasonal')
        axes[3].set_ylabel('Residual')
        
        plt.tight_layout()
        plt.show()
        
        return decomposition
    
    def prophet_risk_forecast(self, forecast_periods=180):
        """Forecast risk exposure using Facebook Prophet."""
        print("\nTraining Prophet model for risk prediction...")
        
        # Prepare data for Prophet (risk exposure as target)
        prophet_data = self.risk_data[['ds', 'risk_exposure']].copy()
        prophet_data.columns = ['ds', 'y']
        
        # Create and fit model with risk-appropriate parameters
        model = Prophet(
            yearly_seasonality=True,
            weekly_seasonality=True,
            daily_seasonality=False,
            changepoint_prior_scale=0.03,  # Lower for more stable risk predictions
            seasonality_prior_scale=8,
            interval_width=0.95  # Wider confidence intervals for risk
        )
        
        model.fit(prophet_data)
        
        # Make future dataframe
        future = model.make_future_dataframe(periods=forecast_periods)
        forecast = model.predict(future)
        
        # Convert back to risk terminology
        forecast.rename(columns={
            'yhat': 'predicted_risk',
            'yhat_lower': 'risk_lower_bound',
            'yhat_upper': 'risk_upper_bound'
        }, inplace=True)
        
        self.predictions['prophet'] = forecast
        return forecast, model
    
    def arima_risk_forecast(self, forecast_periods=180):
        """Forecast risk exposure using ARIMA model."""
        print("\nTraining ARIMA model for risk prediction...")
        
        # Prepare data
        train_data = self.risk_data['risk_exposure'].values
        
        # Fit ARIMA model (adjusted order for risk data)
        model = ARIMA(train_data, order=(1,1,1))
        fitted_model = model.fit()
        
        # Generate forecast
        forecast = fitted_model.forecast(steps=forecast_periods)
        
        # Create forecast dataframe with risk terminology
        last_date = self.risk_data['ds'].iloc[-1]
        forecast_dates = pd.date_range(
            start=last_date + pd.Timedelta(days=1), 
            periods=forecast_periods, 
            freq='D'
        )
        
        # Generate confidence intervals for risk
        forecast_obj = fitted_model.get_forecast(steps=forecast_periods)
        conf_int = forecast_obj.conf_int()
        
        forecast_df = pd.DataFrame({
            'ds': forecast_dates,
            'predicted_risk': forecast,
            'risk_lower_bound': conf_int[:, 0],
            'risk_upper_bound': conf_int[:, 1]
        })
        
        self.predictions['arima'] = forecast_df
        return forecast_df, fitted_model
    
    def evaluate_risk_models(self, test_size=0.2):
        """Evaluate risk prediction model performance."""
        print("\nEvaluating risk prediction performance...")
        
        # Split data
        split_idx = int(len(self.risk_data) * (1 - test_size))
        train_data = self.risk_data.iloc[:split_idx]
        test_data = self.risk_data.iloc[split_idx:]
        
        # Re-train models on training data
        
        # Prophet evaluation
        prophet_model = Prophet(
            yearly_seasonality=True,
            weekly_seasonality=True,
            daily_seasonality=False
        )
        prophet_train_data = train_data[['ds', 'risk_exposure']].copy()
        prophet_train_data.columns = ['ds', 'y']
        prophet_model.fit(prophet_train_data)
        
        # Make predictions for test period
        prophet_forecast = prophet_model.predict(test_data[['ds']])
        prophet_predictions = prophet_forecast['yhat'].values
        
        # ARIMA evaluation
        arima_model = ARIMA(train_data['risk_exposure'], order=(1,1,1))
        arima_fitted = arima_model.fit()
        arima_predictions = arima_fitted.forecast(steps=len(test_data))
        
        # Calculate risk-specific metrics
        actual_risk = test_data['risk_exposure'].values
        
        prophet_mae = mean_absolute_error(actual_risk, prophet_predictions)
        prophet_rmse = np.sqrt(mean_squared_error(actual_risk, prophet_predictions))
        
        arima_mae = mean_absolute_error(actual_risk, arima_predictions)
        arima_rmse = np.sqrt(mean_squared_error(actual_risk, arima_predictions))
        
        # Risk-specific evaluation: Early warning capability
        actual_incidents = test_data['incidents'].values
        prophet_warnings = (prophet_predictions > 0.5).astype(int)
        arima_warnings = (arima_predictions > 0.5).astype(int)
        
        # True Positive Rate for risk warnings
        prophet_tpr = np.sum((prophet_warnings == 1) & (actual_incidents == 1)) / max(np.sum(actual_incidents), 1)
        arima_tpr = np.sum((arima_warnings == 1) & (actual_incidents == 1)) / max(np.sum(actual_incidents), 1)
        
        self.model_performance = {
            'prophet': {
                'MAE': prophet_mae, 
                'RMSE': prophet_rmse,
                'Warning_TPR': prophet_tpr,
                'Warning_Accuracy': np.mean(prophet_warnings == actual_incidents)
            },
            'arima': {
                'MAE': arima_mae, 
                'RMSE': arima_rmse,
                'Warning_TPR': arima_tpr,
                'Warning_Accuracy': np.mean(arima_warnings == actual_incidents)
            }
        }
        
        return self.model_performance
    
    def visualize_risk_predictions(self, forecast_periods=180):
        """Visualize risk prediction results."""
        print("\nGenerating risk prediction visualizations...")
        
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('UURF Risk Trend Prediction Analysis\nPlundered from Sales Forecasting | Adapted for Risk Prediction', 
                    fontsize=16, fontweight='bold')
        
        # Plot 1: Historical risk exposure with incidents
        axes[0, 0].plot(self.risk_data['ds'], self.risk_data['risk_exposure'], 
                       label='Risk Exposure', color='darkred', alpha=0.7)
        incident_dates = self.risk_data[self.risk_data['incidents'] == 1]['ds']
        incident_values = self.risk_data[self.risk_data['incidents'] == 1]['risk_exposure']
        axes[0, 0].scatter(incident_dates, incident_values, 
                          color='red', s=20, label='Actual Incidents', zorder=5)
        axes[0, 0].set_title('Historical Risk Exposure with Incidents')
        axes[0, 0].set_xlabel('Date')
        axes[0, 0].set_ylabel('Risk Exposure (0-1)')
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        
        # Plot 2: Prophet risk forecast
        if 'prophet' in self.predictions:
            prophet_forecast = self.predictions['prophet']
            axes[0, 1].plot(self.risk_data['ds'], self.risk_data['risk_exposure'], 
                           label='Historical Risk', color='darkred', alpha=0.5)
            axes[0, 1].plot(prophet_forecast['ds'], prophet_forecast['predicted_risk'], 
                           label='Prophet Forecast', color='blue', linewidth=2)
            axes[0, 1].fill_between(prophet_forecast['ds'], 
                                  prophet_forecast['risk_lower_bound'], 
                                  prophet_forecast['risk_upper_bound'], 
                                  alpha=0.3, color='blue', label='95% Confidence')
            axes[0, 1].axvline(x=self.risk_data['ds'].iloc[-1], color='gray', linestyle='--', alpha=0.5)
            axes[0, 1].set_title('Prophet Risk Exposure Forecast')
            axes[0, 1].set_xlabel('Date')
            axes[0, 1].set_ylabel('Predicted Risk')
            axes[0, 1].legend()
            axes[0, 1].grid(True, alpha=0.3)
        
        # Plot 3: ARIMA risk forecast
        if 'arima' in self.predictions:
            arima_forecast = self.predictions['arima']
            axes[1, 0].plot(self.risk_data['ds'], self.risk_data['risk_exposure'], 
                           label='Historical Risk', color='darkred', alpha=0.5)
            axes[1, 0].plot(arima_forecast['ds'], arima_forecast['predicted_risk'], 
                           label='ARIMA Forecast', color='green', linewidth=2)
            axes[1, 0].fill_between(arima_forecast['ds'], 
                                  arima_forecast['risk_lower_bound'], 
                                  arima_forecast['risk_upper_bound'], 
                                  alpha=0.3, color='green', label='95% Confidence')
            axes[1, 0].axvline(x=self.risk_data['ds'].iloc[-1], color='gray', linestyle='--', alpha=0.5)
            axes[1, 0].set_title('ARIMA Risk Exposure Forecast')
            axes[1, 0].set_xlabel('Date')
            axes[1, 0].set_ylabel('Predicted Risk')
            axes[1, 0].legend()
            axes[1, 0].grid(True, alpha=0.3)
        
        # Plot 4: Model comparison with risk-specific metrics
        if self.model_performance:
            models = list(self.model_performance.keys())
            
            # Traditional metrics
            mae_scores = [self.model_performance[model]['MAE'] for model in models]
            tpr_scores = [self.model_performance[model]['Warning_TPR'] for model in models]
            
            x = np.arange(len(models))
            width = 0.35
            
            bars1 = axes[1, 1].bar(x - width/2, mae_scores, width, label='MAE (Lower is better)', 
                                  alpha=0.7, color='orange')
            bars2 = axes[1, 1].bar(x + width/2, tpr_scores, width, label='Warning TPR (Higher is better)', 
                                  alpha=0.7, color='purple')
            
            axes[1, 1].set_xlabel('Models')
            axes[1, 1].set_ylabel('Scores')
            axes[1, 1].set_title('Risk Model Performance Comparison')
            axes[1, 1].set_xticks(x)
            axes[1, 1].set_xticklabels(models)
            axes[1, 1].legend()
            axes[1, 1].grid(True, alpha=0.3)
            
            # Add value labels
            for bar in bars1:
                height = bar.get_height()
                axes[1, 1].text(bar.get_x() + bar.get_width()/2., height,
                               f'{height:.3f}', ha='center', va='bottom')
            
            for bar in bars2:
                height = bar.get_height()
                axes[1, 1].text(bar.get_x() + bar.get_width()/2., height,
                               f'{height:.2%}', ha='center', va='bottom')
        
        plt.tight_layout()
        plt.show()
    
    def generate_risk_insights(self, forecast_periods=180):
        """Generate UURF-aligned risk management insights."""
        print("\n" + "="*70)
        print("UURF RISK TREND INSIGHTS & PREDICTIVE ANALYSIS")
        print("="*70)
        
        if 'prophet' in self.predictions:
            prophet_forecast = self.predictions['prophet']
            future_risk = prophet_forecast.tail(forecast_periods)
            
            # Current risk metrics
            current_risk = self.risk_data['risk_exposure'].iloc[-1]
            predicted_risk_30d = future_risk['predicted_risk'].head(30).mean()
            predicted_risk_90d = future_risk['predicted_risk'].head(90).mean()
            
            # Risk trend analysis
            risk_change_30d = ((predicted_risk_30d - current_risk) / current_risk) * 100
            risk_change_90d = ((predicted_risk_90d - current_risk) / current_risk) * 100
            
            print(f"CURRENT RISK LANDSCAPE:")
            print(f"• Current Risk Exposure: {current_risk:.3f}/1.0")
            print(f"• 30-Day Forecast Average: {predicted_risk_30d:.3f} ({risk_change_30d:+.1f}% change)")
            print(f"• 90-Day Forecast Average: {predicted_risk_90d:.3f} ({risk_change_90d:+.1f}% change)")
            
            # Critical period identification
            high_risk_periods = future_risk[future_risk['predicted_risk'] > 0.6]
            if len(high_risk_periods) > 0:
                high_risk_start = high_risk_periods['ds'].iloc[0].strftime('%Y-%m-%d')
                high_risk_end = high_risk_periods['ds'].iloc[-1].strftime('%Y-%m-%d')
                print(f"• High Risk Period Detected: {high_risk_start} to {high_risk_end}")
            
            # Monthly risk patterns
            monthly_risk = future_risk.groupby(future_risk['ds'].dt.month)['predicted_risk'].mean()
            highest_risk_month = monthly_risk.idxmax()
            lowest_risk_month = monthly_risk.idxmin()
            
            print(f"\nCYCLICAL RISK PATTERNS:")
            print(f"• Highest Risk Month: Month {highest_risk_month} (Avg risk: {monthly_risk[highest_risk_month]:.3f})")
            print(f"• Lowest Risk Month: Month {lowest_risk_month} (Avg risk: {monthly_risk[lowest_risk_month]:.3f})")
            
            # Uncertainty analysis
            confidence_width = (future_risk['risk_upper_bound'] - future_risk['risk_lower_bound']).mean()
            prediction_uncertainty = confidence_width / future_risk['predicted_risk'].mean() * 100
            
            print(f"\nPREDICTION UNCERTAINTY:")
            print(f"• Average Confidence Interval Width: ±{confidence_width/2:.3f}")
            print(f"• Relative Uncertainty: {prediction_uncertainty:.1f}%")
            
            # UURF Recommendations
            print(f"\nUURF RISK MANAGEMENT RECOMMENDATIONS:")
            
            if risk_change_30d > 10:
                print(" SIGNIFICANT RISK INCREASE EXPECTED")
                print("   • Increase monitoring frequency")
                print("   • Review and update incident response plans")
                print("   • Consider preemptive security enhancements")
            elif risk_change_30d < -5:
                print(" RISK DECLINE EXPECTED")
                print("   • Opportunity for strategic initiatives")
                print("   • Consider implementing deferred improvements")
                print("   • Maintain baseline vigilance")
            else:
                print(" STABLE RISK ENVIRONMENT")
                print("   • Continue current monitoring levels")
                print("   • Focus on incremental improvements")
                print("   • Prepare contingency plans for identified high-risk periods")
            
            if prediction_uncertainty > 25:
                print("\n HIGH UNCERTAINTY IN PREDICTIONS")
                print("   • Gather additional data for risky periods")
                print("   • Implement scenario planning")
                print("   • Increase stakeholder communication")
    
    def run_uurf_risk_analysis(self, forecast_periods=180):
        """Run complete UURF risk trend analysis pipeline."""
        print("="*70)
        print("UURF RISK TREND PREDICTION ENGINE")
        print("Plundered & Adapted from Sales Forecasting System")
        print("="*70)
        
        # Step 1: Generate risk exposure data
        self.generate_risk_data()
        
        # Step 2: Analyze risk patterns
        self.analyze_risk_patterns()
        
        # Step 3: Train prediction models
        self.prophet_risk_forecast(forecast_periods)
        self.arima_risk_forecast(forecast_periods)
        
        # Step 4: Evaluate models
        self.evaluate_risk_models()
        
        # Step 5: Visualize predictions
        self.visualize_risk_predictions(forecast_periods)
        
        # Step 6: Generate UURF insights
        self.generate_risk_insights(forecast_periods)
        
        print(f"\n" + "="*70)
        print("UURF RISK TREND ANALYSIS COMPLETE")
        print(f"Days analyzed: {len(self.risk_data)}")
        print(f"Forecast horizon: {forecast_periods} days")
        print("="*70)
        
        return self.predictions

# Main execution for UURF risk trend prediction
if __name__ == "__main__":
    print("Initializing UURF Risk Trend Prediction Engine...")
    print("This engine was adapted from sales forecasting patterns.")
    print("Patterns preserved: Trend analysis, seasonality modeling, prediction evaluation.")
    print("")
    
    risk_predictor = RiskTrendPredictor(periods=1095)  # 3 years of data
    predictions = risk_predictor.run_uurf_risk_analysis(forecast_periods=180)  # 6 months forecast