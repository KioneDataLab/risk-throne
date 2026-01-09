"""
SYSTEMIC RISK MAPPING ENGINE v1.0
Plundered from: Supply Chain Optimization with Demand Forecasting
Adapted for: Technology Dependency Risk Assessment & Systemic Risk Mapping

Original Purpose: Inventory management and demand forecasting
New Purpose: Technology system dependency mapping and risk concentration analysis

Author: Kione Mjigelo
Repository: risk-throne/foundry/systems/
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

class SystemicRiskMapper:
    """
    Systemic risk mapping system for technology dependency analysis.
    
    Adapted Patterns:
    1. Supply chain → Technology dependency chain
    2. Inventory management → Risk buffer management
    3. Demand forecasting → Failure propagation forecasting
    4. Service levels → System availability targets
    5. Stock optimization → Risk concentration optimization
    """
    
    def __init__(self, n_systems=50, n_periods=365, random_state=42):
        self.n_systems = n_systems
        self.n_periods = n_periods
        self.random_state = random_state
        self.dependency_data = None
        self.risk_data = None
        self.mapping_results = {}
        
        # UURF System Criticality Levels
        self.criticality_levels = {
            'CRITICAL': {'availability_target': 0.999, 'impact_radius': 100},
            'HIGH': {'availability_target': 0.995, 'impact_radius': 50},
            'MEDIUM': {'availability_target': 0.99, 'impact_radius': 20},
            'LOW': {'availability_target': 0.95, 'impact_radius': 5}
        }
    
    def generate_dependency_data(self):
        """Generate realistic technology system dependency data."""
        print("Generating synthetic system dependency data...")
        np.random.seed(self.random_state)
        
        system_ids = [f'SYS_{i:03d}' for i in range(1, self.n_systems + 1)]
        dates = pd.date_range(start='2023-01-01', periods=self.n_periods, freq='D')
        
        dependency_data = []
        
        for system_id in system_ids:
            # Base dependency risk level
            base_risk = np.random.beta(2, 5)  # Most systems have low-medium risk
            
            # Trend component (some systems becoming more/less critical)
            trend = np.random.choice([-0.001, 0, 0.002])
            
            # Dependency volatility patterns
            daily_volatility = 0.1 + np.random.uniform(0, 0.2)
            
            # Periodic risk spikes (updates, integrations, outages)
            periodic_spikes = 0.2 * np.sin(2 * np.pi * np.arange(self.n_periods) / 30)  # Monthly cycle
            weekly_pattern = 0.1 * np.sin(2 * np.pi * np.arange(self.n_periods) / 7)   # Weekly pattern
            
            # Random failure events
            noise = np.random.normal(0, 0.08, self.n_periods)
            
            # Major incident simulations
            incidents = np.zeros(self.n_periods)
            incident_days = np.random.choice(self.n_periods, size=np.random.randint(3, 8), replace=False)
            incidents[incident_days] = np.random.uniform(0.3, 0.8, len(incident_days))
            
            # Combine all components
            dependency_risk = base_risk * (1 + trend * np.arange(self.n_periods) + 
                                         periodic_spikes + weekly_pattern + noise + incidents)
            
            # Ensure risk stays between 0-1
            dependency_risk = np.clip(dependency_risk, 0, 1)
            
            for i, date in enumerate(dates):
                dependency_data.append({
                    'date': date,
                    'system_id': system_id,
                    'dependency_risk': dependency_risk[i],
                    'has_incident': 1 if i in incident_days else 0,
                    'dependency_count': np.random.poisson(5 + dependency_risk[i] * 10),
                    'data_flow_gb': np.random.lognormal(3, 1) * (1 + dependency_risk[i])
                })
        
        self.dependency_data = pd.DataFrame(dependency_data)
        
        # Add system criticality categories
        criticalities = np.random.choice(['CRITICAL', 'HIGH', 'MEDIUM', 'LOW'], 
                                        self.n_systems, p=[0.1, 0.2, 0.3, 0.4])
        criticality_map = dict(zip(system_ids, criticalities))
        self.dependency_data['criticality'] = self.dependency_data['system_id'].map(criticality_map)
        
        # Add failure impact scores
        impact_multipliers = {'CRITICAL': 1000, 'HIGH': 500, 'MEDIUM': 200, 'LOW': 50}
        self.dependency_data['failure_impact'] = self.dependency_data['criticality'].map(impact_multipliers) * np.random.uniform(0.8, 1.2)
        
        # Add UURF failure modes
        failure_modes = ['technical', 'coordination', 'information', 'governance']
        self.dependency_data['primary_failure_mode'] = np.random.choice(failure_modes, len(self.dependency_data))
        
        print(f"Generated {len(self.dependency_data)} dependency risk records")
        print(f"Average dependency risk: {self.dependency_data['dependency_risk'].mean():.3f}")
        print(f"Criticality distribution: {self.dependency_data['criticality'].value_counts().to_dict()}")
        
        return self.dependency_data
    
    def calculate_risk_concentration(self):
        """Calculate systemic risk concentration metrics."""
        print("\nCalculating systemic risk concentration...")
        
        risk_metrics = []
        
        for system_id in self.dependency_data['system_id'].unique():
            system_data = self.dependency_data[self.dependency_data['system_id'] == system_id].copy()
            criticality = system_data['criticality'].iloc[0]
            failure_impact = system_data['failure_impact'].iloc[0]
            
            # Calculate risk statistics
            avg_risk = system_data['dependency_risk'].mean()
            risk_std = system_data['dependency_risk'].std()
            
            # Get UURF availability target
            availability_target = self.criticality_levels[criticality]['availability_target']
            
            # Calculate risk buffer (analogous to safety stock)
            z_score = stats.norm.ppf(availability_target)
            propagation_time_days = 3  # Time for failure to propagate
            risk_buffer = z_score * risk_std * np.sqrt(propagation_time_days)
            
            # Calculate propagation threshold
            propagation_threshold = avg_risk * propagation_time_days + risk_buffer
            
            # Calculate systemic exposure
            dependency_density = system_data['dependency_count'].mean()
            data_flow = system_data['data_flow_gb'].mean()
            systemic_exposure = dependency_density * data_flow * failure_impact / 1000
            
            # Simulate cascade events
            cascade_events = np.random.poisson(2)  # Random cascade events
            
            risk_metrics.append({
                'system_id': system_id,
                'criticality': criticality,
                'avg_dependency_risk': avg_risk,
                'risk_std': risk_std,
                'risk_buffer': risk_buffer,
                'propagation_threshold': propagation_threshold,
                'availability_target': availability_target,
                'dependency_density': dependency_density,
                'data_flow_gb': data_flow,
                'failure_impact': failure_impact,
                'systemic_exposure': systemic_exposure,
                'cascade_events': cascade_events,
                'actual_availability': 1 - (cascade_events / self.n_periods)
            })
        
        self.risk_metrics = pd.DataFrame(risk_metrics)
        
        # Calculate overall systemic metrics
        total_systemic_exposure = self.risk_metrics['systemic_exposure'].sum()
        avg_availability = self.risk_metrics['actual_availability'].mean()
        
        print(f"\nOverall Systemic Risk Assessment:")
        print(f"• Total Systemic Exposure Score: {total_systemic_exposure:,.1f}")
        print(f"• Average System Availability: {avg_availability:.1%}")
        print(f"• Total Cascade Events: {self.risk_metrics['cascade_events'].sum()}")
        
        return self.risk_metrics
    
    def optimize_risk_buffers(self):
        """Optimize risk buffers to balance availability and resilience costs."""
        print("\nOptimizing systemic risk buffers...")
        
        optimization_results = []
        
        for _, system in self.risk_metrics.iterrows():
            current_availability = system['actual_availability']
            target_availability = system['availability_target']
            current_risk_buffer = system['risk_buffer']
            failure_impact = system['failure_impact']
            
            # Calculate cost of unavailability
            unavailability_cost_per_hour = failure_impact * 10  # Impact per hour of downtime
            annual_operating_hours = 365 * 24
            current_unavailability_cost = (1 - current_availability) * annual_operating_hours * unavailability_cost_per_hour
            
            # Calculate resilience maintenance cost
            maintenance_cost_rate = 0.20  # 20% of buffer "cost"
            current_maintenance_cost = current_risk_buffer * failure_impact * maintenance_cost_rate
            
            # Optimize risk buffer to minimize total systemic cost
            buffer_levels = np.linspace(0, current_risk_buffer * 2, 50)
            total_costs = []
            
            for buffer in buffer_levels:
                # Calculate new availability (simplified)
                new_availability = min(0.9999, stats.norm.cdf(buffer / (system['risk_std'] * np.sqrt(3))))
                
                # Calculate costs
                unavailability_cost = (1 - new_availability) * annual_operating_hours * unavailability_cost_per_hour
                maintenance_cost = buffer * failure_impact * maintenance_cost_rate
                total_cost = unavailability_cost + maintenance_cost
                total_costs.append(total_cost)
            
            # Find optimal risk buffer
            optimal_idx = np.argmin(total_costs)
            optimal_buffer = buffer_levels[optimal_idx]
            optimal_total_cost = total_costs[optimal_idx]
            optimal_availability = min(0.9999, stats.norm.cdf(optimal_buffer / (system['risk_std'] * np.sqrt(3))))
            
            # Calculate improvement
            current_total_cost = current_unavailability_cost + current_maintenance_cost
            cost_savings = current_total_cost - optimal_total_cost
            
            optimization_results.append({
                'system_id': system['system_id'],
                'criticality': system['criticality'],
                'current_risk_buffer': current_risk_buffer,
                'optimal_risk_buffer': optimal_buffer,
                'buffer_change_pct': ((optimal_buffer - current_risk_buffer) / current_risk_buffer) * 100,
                'current_availability': current_availability,
                'optimal_availability': optimal_availability,
                'current_total_cost': current_total_cost,
                'optimal_total_cost': optimal_total_cost,
                'cost_savings': cost_savings,
                'systemic_exposure': system['systemic_exposure']
            })
        
        self.optimization_results = pd.DataFrame(optimization_results)
        
        # Summary statistics
        total_cost_savings = self.optimization_results['cost_savings'].sum()
        avg_availability_improvement = (self.optimization_results['optimal_availability'] - 
                                      self.optimization_results['current_availability']).mean()
        
        print(f"Risk Buffer Optimization Results:")
        print(f"• Total Annual Cost Savings: ${total_cost_savings:,.2f}")
        print(f"• Average Availability Improvement: {avg_availability_improvement:+.3f}")
        
        return self.optimization_results
    
    def visualize_systemic_risk(self):
        """Create comprehensive visualizations of systemic risk analysis."""
        print("\nGenerating systemic risk visualizations...")
        
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('UURF Systemic Risk Mapping Analysis\nPlundered from Supply Chain Optimization',
                    fontsize=16, fontweight='bold')
        
        # Plot 1: Availability by criticality level
        criticality_availability = self.risk_metrics.groupby('criticality')['actual_availability'].mean()
        colors = ['red', 'orange', 'yellow', 'green']
        bars = axes[0, 0].bar(criticality_availability.index, criticality_availability.values * 100, 
                             color=colors)
        axes[0, 0].set_xlabel('System Criticality')
        axes[0, 0].set_ylabel('Actual Availability (%)')
        axes[0, 0].set_title('System Availability by Criticality Level')
        axes[0, 0].grid(True, alpha=0.3)
        
        # Add target availability lines
        for i, criticality in enumerate(criticality_availability.index):
            target = self.criticality_levels[criticality]['availability_target'] * 100
            axes[0, 0].axhline(target, color='red', linestyle='--', alpha=0.7)
            axes[0, 0].text(i, target + 1, f'Target: {target:.1f}%', 
                           ha='center', va='bottom', fontsize=8)
        
        # Plot 2: Cost savings by criticality
        cost_savings_by_crit = self.optimization_results.groupby('criticality')['cost_savings'].sum()
        bars2 = axes[0, 1].bar(cost_savings_by_crit.index, cost_savings_by_crit.values,
                              color=['red', 'orange', 'yellow', 'green'])
        axes[0, 1].set_xlabel('System Criticality')
        axes[0, 1].set_ylabel('Annual Cost Savings ($)')
        axes[0, 1].set_title('Potential Resilience Cost Savings by Criticality')
        axes[0, 1].grid(True, alpha=0.3)
        
        # Add value labels
        for bar, value in zip(bars2, cost_savings_by_crit.values):
            axes[0, 1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1000,
                           f'${value:,.0f}', ha='center', va='bottom', fontsize=9)
        
        # Plot 3: Risk buffer optimization comparison
        sample_systems = self.optimization_results.head(6)
        x = np.arange(len(sample_systems))
        width = 0.35
        
        axes[1, 0].bar(x - width/2, sample_systems['current_risk_buffer'], width, 
                      label='Current', alpha=0.7, color='red')
        axes[1, 0].bar(x + width/2, sample_systems['optimal_risk_buffer'], width, 
                      label='Optimal', alpha=0.7, color='green')
        axes[1, 0].set_xlabel('System Sample')
        axes[1, 0].set_ylabel('Risk Buffer (Standardized)')
        axes[1, 0].set_title('Risk Buffer Optimization')
        axes[1, 0].set_xticks(x)
        axes[1, 0].set_xticklabels(sample_systems['system_id'], rotation=45)
        axes[1, 0].legend()
        axes[1, 0].grid(True, alpha=0.3)
        
        # Plot 4: Systemic exposure vs cost savings trade-off
        scatter = axes[1, 1].scatter(self.optimization_results['systemic_exposure'],
                                   self.optimization_results['cost_savings'],
                                   c=self.optimization_results['criticality'].map(
                                       {'CRITICAL': 0, 'HIGH': 1, 'MEDIUM': 2, 'LOW': 3}),
                                   cmap='RdYlGn_r', s=50, alpha=0.7)
        axes[1, 1].set_xlabel('Systemic Exposure Score')
        axes[1, 1].set_ylabel('Annual Cost Savings ($)')
        axes[1, 1].set_title('Systemic Exposure vs Resilience Investment ROI')
        axes[1, 1].grid(True, alpha=0.3)
        
        # Add colorbar
        cbar = plt.colorbar(scatter, ax=axes[1, 1])
        cbar.set_label('Criticality (0=CRITICAL, 3=LOW)')
        
        plt.tight_layout()
        plt.show()
    
    def generate_uurf_recommendations(self):
        """Generate UURF-aligned systemic risk management recommendations."""
        print("\n" + "="*70)
        print("UURF SYSTEMIC RISK MANAGEMENT RECOMMENDATIONS")
        print("="*70)
        
        total_annual_savings = self.optimization_results['cost_savings'].sum()
        avg_availability_improvement = (self.optimization_results['optimal_availability'] - 
                                      self.optimization_results['current_availability']).mean() * 100
        
        systems_need_buffer_increase = len(self.optimization_results[
            self.optimization_results['buffer_change_pct'] > 0
        ])
        systems_need_buffer_decrease = len(self.optimization_results[
            self.optimization_results['buffer_change_pct'] < 0
        ])
        
        print(f"SYSTEMIC RISK ASSESSMENT:")
        print(f"• Total Annual Resilience Savings: ${total_annual_savings:,.2f}")
        print(f"• Average Availability Improvement: {avg_availability_improvement:+.1f}%")
        print(f"• Systems Needing Buffer Increase: {systems_need_buffer_increase}")
        print(f"• Systems Needing Buffer Reduction: {systems_need_buffer_decrease}")
        
        print(f"\nCRITICALITY-BASED STRATEGIES:")
        for criticality in ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW']:
            crit_data = self.optimization_results[self.optimization_results['criticality'] == criticality]
            crit_savings = crit_data['cost_savings'].sum()
            avg_avail_improvement = (crit_data['optimal_availability'] - 
                                   crit_data['current_availability']).mean() * 100
            
            print(f"\n{criticality} Criticality Systems:")
            print(f"  • Potential Savings: ${crit_savings:,.2f}")
            print(f"  • Availability Improvement: {avg_avail_improvement:+.1f}%")
            
            if criticality == 'CRITICAL':
                print(f"  • 🚨 Strategy: Maximum resilience investment, redundant dependencies")
                print(f"  • Action: Increase risk buffers by {crit_data['buffer_change_pct'].mean():+.1f}%")
            elif criticality == 'HIGH':
                print(f"  • ⚠️ Strategy: Balanced resilience, regular dependency audits")
                print(f"  • Action: Adjust buffers by {crit_data['buffer_change_pct'].mean():+.1f}%")
            elif criticality == 'MEDIUM':
                print(f"  • ⚖️ Strategy: Cost-effective resilience, monitoring focus")
                print(f"  • Action: Moderate buffer changes ({crit_data['buffer_change_pct'].mean():+.1f}%)")
            elif criticality == 'LOW':
                print(f"  • 💰 Strategy: Minimal resilience, accept higher risk")
                print(f"  • Action: Reduce buffers by {abs(crit_data['buffer_change_pct'].mean()):+.1f}%")
        
        print(f"\nUURF IMPLEMENTATION ROADMAP:")
        print("Phase 1 (Weeks 1-4): Implement changes for CRITICAL systems")
        print("Phase 2 (Weeks 5-8): Implement changes for HIGH criticality systems") 
        print("Phase 3 (Weeks 9-12): Implement changes for MEDIUM criticality systems")
        print("Phase 4 (Weeks 13-16): Implement changes for LOW criticality systems")
        print("Phase 5 (Ongoing): Continuous systemic risk monitoring")
        
        print(f"\nUURF SYSTEMIC RISK KPIs TO MONITOR:")
        print("📊 System Availability by Criticality Level")
        print("💰 Total Resilience Investment ROI")
        print("🔄 Dependency Cascade Propagation Frequency")
        print("📈 Systemic Exposure Score Trends")
        print("⏱️ Risk Buffer Effectiveness Ratio")
        
        print(f"\nADAPTATION NOTES:")
        print("Original: Supply Chain Inventory Optimization")
        print("Adapted: Technology Systemic Risk Mapping")
        print("Patterns preserved: Buffer optimization, cost-benefit analysis, category-based strategies")
        
        return {
            'total_annual_savings': total_annual_savings,
            'avg_availability_improvement': avg_availability_improvement,
            'systems_need_increase': systems_need_buffer_increase,
            'systems_need_decrease': systems_need_buffer_decrease
        }
    
    def run_uurf_systemic_analysis(self):
        """Run the complete UURF systemic risk analysis pipeline."""
        print("="*70)
        print("UURF SYSTEMIC RISK MAPPING ENGINE")
        print("Plundered from Supply Chain Optimization Patterns")
        print("="*70)
        
        self.generate_dependency_data()
        self.calculate_risk_concentration()
        self.optimize_risk_buffers()
        self.visualize_systemic_risk()
        recommendations = self.generate_uurf_recommendations()
        
        print(f"\n" + "="*70)
        print("UURF SYSTEMIC RISK ANALYSIS COMPLETE")
        print(f"Systems analyzed: {self.n_systems}")
        print(f"Time period: {self.n_periods} days")
        print("="*70)
        
        return self.dependency_data, recommendations

# Main execution for UURF systemic risk analysis
if __name__ == "__main__":
    print("Initializing UURF Systemic Risk Mapping Engine...")
    print("This engine was adapted from supply chain optimization patterns.")
    print()
    
    systemic_risk_mapper = SystemicRiskMapper(n_systems=50, n_periods=365)
    dependency_data, recommendations = systemic_risk_mapper.run_uurf_systemic_analysis()