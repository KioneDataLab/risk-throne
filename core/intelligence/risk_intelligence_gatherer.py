"""
RISK INTELLIGENCE GATHERING ENGINE v1.0
Plundered from: Stock Data Analysis Toolkit
Adapted for: Emerging Technology Risk Data Collection & Analysis

Original Purpose: Stock market data downloader with technical analysis
New Purpose: Technology risk intelligence collector with UURF analysis

Author: Kione Mjigelo
Repository: risk-throne/core/intelligence/
"""

import pandas as pd
import numpy as np
import time
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import matplotlib.pyplot as plt
import seaborn as sns
from dataclasses import dataclass
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('risk_intelligence.log'),
        logging.StreamHandler()
    ]
)

@dataclass
class RiskMetrics:
    """Data class to store technology risk intelligence metrics"""
    risk_domain: str
    current_risk_score: float
    risk_change_pct: float
    incident_count: int
    volatility: float
    moving_average: float
    exposure_index: float
    support_level: float
    resistance_level: float
    uur_failure_mode: str

class RiskIntelligenceGatherer:
    """
    Enhanced risk intelligence gatherer with caching, rate limiting, and UURF analysis
    """
    
    def __init__(self, cache_dir: str = "risk_intelligence_cache", max_cache_age_hours: int = 24):
        self.cache_dir = cache_dir
        self.max_cache_age_hours = max_cache_age_hours
        self.cache = {}
        self.gathering_attempts = {}
        self.rate_limit_delay = 3  # seconds between requests
        
        # Create cache directory if it doesn't exist
        os.makedirs(self.cache_dir, exist_ok=True)
        
        # UURF Technology Domains with base risk scores
        self.uurf_domains = {
            'ai_governance': {
                'base_risk': 0.4,
                'failure_modes': ['governance', 'technical', 'information'],
                'data_sources': ['ai-incidents.org', 'arxiv.org', 'openai.com/research']
            },
            'crypto_security': {
                'base_risk': 0.6,
                'failure_modes': ['adversarial', 'incentive', 'technical'],
                'data_sources': ['rekt.news', 'certik.org', 'defillama.com']
            },
            'quantum_crypto': {
                'base_risk': 0.3,
                'failure_modes': ['technical', 'governance', 'coordination'],
                'data_sources': ['nist.gov', 'quantum.gov', 'nature.com']
            },
            'iot_security': {
                'base_risk': 0.5,
                'failure_modes': ['technical', 'adversarial', 'coordination'],
                'data_sources': ['cisa.gov', 'iotsecurityfoundation.org']
            },
            'supply_chain': {
                'base_risk': 0.45,
                'failure_modes': ['coordination', 'information', 'governance'],
                'data_sources': ['mit.edu/scm', 'supplychaindigital.com']
            }
        }
        
        logging.info("RiskIntelligenceGatherer initialized for UURF domains")

    def get_cache_file_path(self, domain: str, period: str) -> str:
        """Generate cache file path for a risk domain and period"""
        return os.path.join(self.cache_dir, f"{domain}_{period}.json")

    def is_cache_valid(self, file_path: str) -> bool:
        """Check if cache file is still valid"""
        if not os.path.exists(file_path):
            return False
        
        file_time = datetime.fromtimestamp(os.path.getmtime(file_path))
        return (datetime.now() - file_time) < timedelta(hours=self.max_cache_age_hours)

    def save_to_cache(self, domain: str, period: str, data: pd.DataFrame):
        """Save data to cache file"""
        try:
            cache_file = self.get_cache_file_path(domain, period)
            # Convert DataFrame to JSON-serializable format
            cache_data = {
                'index': data.index.strftime('%Y-%m-%d').tolist(),
                'data': data.to_dict('list')
            }
            with open(cache_file, 'w') as f:
                json.dump(cache_data, f)
            logging.info(f"Risk data cached for {domain} ({period})")
        except Exception as e:
            logging.warning(f"Failed to cache risk data for {domain}: {e}")

    def load_from_cache(self, domain: str, period: str) -> Optional[pd.DataFrame]:
        """Load data from cache file"""
        try:
            cache_file = self.get_cache_file_path(domain, period)
            if self.is_cache_valid(cache_file):
                with open(cache_file, 'r') as f:
                    cache_data = json.load(f)
                
                # Reconstruct DataFrame
                data = pd.DataFrame(cache_data['data'])
                data.index = pd.to_datetime(cache_data['index'])
                logging.info(f"Loaded cached risk data for {domain} ({period})")
                return data
        except Exception as e:
            logging.warning(f"Failed to load cached risk data for {domain}: {e}")
        return None

    def calculate_uurf_indicators(self, data: pd.DataFrame) -> pd.DataFrame:
        """Calculate UURF-aligned risk indicators"""
        df = data.copy()
        
        # Risk Trend Moving Averages
        df['RISK_SMA_20'] = df['risk_score'].rolling(window=20).mean()
        df['RISK_SMA_50'] = df['risk_score'].rolling(window=50).mean()
        
        # Risk Exposure Index (adapted from RSI)
        delta = df['risk_score'].diff()
        increase = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        decrease = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        exposure_ratio = increase / decrease
        df['EXPOSURE_INDEX'] = 100 - (100 / (1 + exposure_ratio))
        
        # Risk Bands (adapted from Bollinger Bands)
        df['RISK_BAND_MIDDLE'] = df['risk_score'].rolling(window=20).mean()
        risk_std = df['risk_score'].rolling(window=20).std()
        df['RISK_BAND_UPPER'] = df['RISK_BAND_MIDDLE'] + (risk_std * 2)
        df['RISK_BAND_LOWER'] = df['RISK_BAND_MIDDLE'] - (risk_std * 2)
        
        # Incident Volume Moving Average
        df['INCIDENT_VOLUME_SMA'] = df['incident_count'].rolling(window=20).mean()
        
        # UURF Failure Mode Concentration
        if 'failure_mode_dist' in df.columns:
            df['GOVERNANCE_CONCENTRATION'] = df['failure_mode_dist'].apply(
                lambda x: x.get('governance', 0) if isinstance(x, dict) else 0
            )
            df['TECHNICAL_CONCENTRATION'] = df['failure_mode_dist'].apply(
                lambda x: x.get('technical', 0) if isinstance(x, dict) else 0
            )
            df['ADVERSARIAL_CONCENTRATION'] = df['failure_mode_dist'].apply(
                lambda x: x.get('adversarial', 0) if isinstance(x, dict) else 0
            )
        
        return df

    def get_risk_intelligence(self, domain: str, period: str = '1mo', use_cache: bool = True, 
                             wait_time: int = None) -> pd.DataFrame:
        """
        Get risk intelligence data with caching and rate limiting
        
        Args:
            domain: UURF risk domain (ai_governance, crypto_security, quantum_crypto, etc.)
            period: Data period ('1d', '5d', '1mo', '3mo', '6mo', '1y', '2y')
            use_cache: Whether to use cached data
            wait_time: Custom wait time between requests
            
        Returns:
            pandas.DataFrame with risk intelligence data
        """
        if wait_time is None:
            wait_time = self.rate_limit_delay

        # Check memory cache first
        cache_key = f"{domain}_{period}"
        if use_cache and cache_key in self.cache:
            logging.info(f"Using memory cache for {domain} risk data")
            return self.cache[cache_key]

        # Check file cache
        if use_cache:
            cached_data = self.load_from_cache(domain, period)
            if cached_data is not None:
                self.cache[cache_key] = cached_data
                return cached_data

        try:
            logging.info(f"Gathering risk intelligence for {domain} domain ({period})...")
            
            # Track gathering attempts for rate limiting
            if domain in self.gathering_attempts:
                time_since_last = time.time() - self.gathering_attempts[domain]
                if time_since_last < wait_time:
                    sleep_time = wait_time - time_since_last
                    logging.info(f"Rate limiting: waiting {sleep_time:.1f} seconds")
                    time.sleep(sleep_time)
            
            self.gathering_attempts[domain] = time.time()

            # Generate synthetic risk intelligence data (in production, this would call APIs)
            data = self._generate_risk_data(domain, period)
            
            if not data.empty:
                # Calculate UURF indicators
                data = self.calculate_uurf_indicators(data)
                
                # Cache the data
                self.cache[cache_key] = data
                self.save_to_cache(domain, period, data)
                
                logging.info(f"Successfully gathered and processed risk data for {domain}")
                return data
            else:
                logging.warning(f"No data generated for {domain}, using fallback")
                return self._create_fallback_data(domain, period)
                
        except Exception as e:
            logging.error(f"Risk intelligence gathering failed for {domain}: {e}")
            return self._create_fallback_data(domain, period)

    def _generate_risk_data(self, domain: str, period: str) -> pd.DataFrame:
        """Generate realistic risk intelligence data for a domain"""
        # Determine number of days based on period
        period_map = {'1d': 1, '5d': 5, '1mo': 30, '3mo': 90, '6mo': 180, 
                     '1y': 365, '2y': 730}
        days = period_map.get(period, 30)
        
        domain_info = self.uurf_domains.get(domain, {'base_risk': 0.5})
        base_risk = domain_info['base_risk']
        failure_modes = domain_info.get('failure_modes', ['technical'])
        
        # Generate realistic risk data with trends and volatility
        dates = pd.date_range(end=datetime.now(), periods=days, freq='D')
        risk_scores = [base_risk]
        incident_counts = [np.random.poisson(0.5)]
        volatility = 0.1  # Daily risk volatility
        
        for i in range(1, days):
            # Domain-specific risk patterns
            trend = np.random.normal(0.002, 0.003)  # Small daily trend
            
            # Add periodic spikes (simulating incidents)
            incident_spike = 0
            if np.random.random() < 0.05:  # 5% chance of incident spike
                incident_spike = np.random.uniform(0.1, 0.3)
                incident_counts[-1] += np.random.randint(1, 5)
            
            # Weekly patterns (e.g., weekend effect)
            day_of_week = dates[i].weekday()
            weekly_pattern = 0.02 if day_of_week >= 5 else 0.0  # Higher risk on weekends
            
            random_walk = np.random.normal(0, volatility)
            new_risk = max(0.0, min(1.0, risk_scores[-1] * (1 + trend + weekly_pattern + random_walk + incident_spike)))
            risk_scores.append(new_risk)
            
            # Incident count follows Poisson distribution
            incident_counts.append(np.random.poisson(0.5 + new_risk * 2))
        
        # Create DataFrame
        df = pd.DataFrame(index=dates)
        df['risk_score'] = risk_scores
        df['incident_count'] = incident_counts
        
        # Simulate failure mode distribution
        for mode in failure_modes:
            df[f'failure_mode_{mode}'] = np.random.beta(2, 5, days) * df['risk_score']
        
        # Calculate composite failure mode distribution
        df['failure_mode_dist'] = df.apply(
            lambda row: {mode: row[f'failure_mode_{mode}'] for mode in failure_modes 
                        if f'failure_mode_{mode}' in df.columns}, axis=1
        )
        
        # Domain metadata
        df['uurf_domain'] = domain
        df['primary_failure_mode'] = np.random.choice(failure_modes, days)
        df['confidence_score'] = np.random.beta(8, 2, days)  # Generally high confidence
        
        return df

    def _create_fallback_data(self, domain: str, period: str) -> pd.DataFrame:
        """Create fallback risk data when gathering fails"""
        period_map = {'1d': 1, '5d': 5, '1mo': 30, '3mo': 90, '6mo': 180, 
                     '1y': 365, '2y': 730}
        days = period_map.get(period, 30)
        
        base_risk = self.uurf_domains.get(domain, {'base_risk': 0.5})['base_risk']
        
        # Generate simple risk data
        dates = pd.date_range(end=datetime.now(), periods=days, freq='D')
        risk_scores = np.clip(base_risk + np.random.normal(0, 0.1, days), 0, 1)
        
        df = pd.DataFrame(index=dates)
        df['risk_score'] = risk_scores
        df['incident_count'] = np.random.poisson(1, days)
        df['uurf_domain'] = domain
        df['primary_failure_mode'] = 'technical'
        df['confidence_score'] = 0.6
        
        # Calculate UURF indicators
        df = self.calculate_uurf_indicators(df)
        
        logging.info(f"Created fallback risk data for {domain} ({days} days)")
        return df

    def analyze_risk_domain(self, domain: str, period: str = '1mo') -> RiskMetrics:
        """Comprehensive risk domain analysis"""
        data = self.get_risk_intelligence(domain, period)
        
        if len(data) < 2:
            raise ValueError(f"Insufficient data for analysis of {domain}")
        
        current_risk = data['risk_score'].iloc[-1]
        risk_change_pct = ((current_risk / data['risk_score'].iloc[0]) - 1) * 100
        incident_count = data['incident_count'].iloc[-1]
        
        # Calculate risk volatility (standard deviation of risk changes)
        risk_changes = data['risk_score'].pct_change().dropna()
        volatility = risk_changes.std() * np.sqrt(252) * 100  # Annualized
        
        # Risk moving average
        moving_average = data['RISK_SMA_20'].iloc[-1] if 'RISK_SMA_20' in data and not pd.isna(data['RISK_SMA_20'].iloc[-1]) else current_risk
        
        # Exposure index
        exposure_index = data['EXPOSURE_INDEX'].iloc[-1] if 'EXPOSURE_INDEX' in data and not pd.isna(data['EXPOSURE_INDEX'].iloc[-1]) else 50
        
        # Support and resistance levels
        support = data['risk_score'].tail(20).min()
        resistance = data['risk_score'].tail(20).max()
        
        # Determine dominant failure mode
        failure_mode_counts = {}
        for mode in ['governance', 'technical', 'adversarial', 'incentive', 'information', 'coordination']:
            col_name = f'failure_mode_{mode}'
            if col_name in data.columns:
                failure_mode_counts[mode] = data[col_name].iloc[-1]
        
        primary_failure_mode = max(failure_mode_counts, key=failure_mode_counts.get) if failure_mode_counts else 'technical'
        
        return RiskMetrics(
            risk_domain=domain,
            current_risk_score=current_risk,
            risk_change_pct=risk_change_pct,
            incident_count=incident_count,
            volatility=volatility,
            moving_average=moving_average,
            exposure_index=exposure_index,
            support_level=support,
            resistance_level=resistance,
            uur_failure_mode=primary_failure_mode
        )

    def generate_uurf_report(self, domains: List[str], period: str = '1mo') -> str:
        """Generate a comprehensive UURF risk intelligence report"""
        report = []
        report.append("=" * 80)
        report.append("UURF RISK INTELLIGENCE REPORT")
        report.append("=" * 80)
        report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"Analysis Period: {period}")
        report.append(f"UURF Domains Analyzed: {len(domains)}")
        report.append("=" * 80)
        
        all_metrics = []
        
        for i, domain in enumerate(domains):
            try:
                metrics = self.analyze_risk_domain(domain, period)
                all_metrics.append(metrics)
                
                report.append(f"\n[{domain.upper()}] UURF Risk Analysis:")
                report.append(f"  Current Risk Score: {metrics.current_risk_score:.3f}/1.0")
                report.append(f"  Risk Trend: {metrics.risk_change_pct:+.2f}%")
                report.append(f"  Recent Incidents: {metrics.incident_count}")
                report.append(f"  Risk Volatility: {metrics.volatility:.2f}%")
                report.append(f"  20-Day Risk MA: {metrics.moving_average:.3f}")
                report.append(f"  Exposure Index: {metrics.exposure_index:.1f}")
                report.append(f"  Risk Support Level: {metrics.support_level:.3f}")
                report.append(f"  Risk Resistance Level: {metrics.resistance_level:.3f}")
                report.append(f"  Primary Failure Mode: {metrics.uur_failure_mode.upper()}")
                
                # UURF Risk Signals
                if metrics.exposure_index > 70:
                    report.append("  🚨 SIGNAL: HIGH EXPOSURE (Exposure Index > 70)")
                elif metrics.exposure_index < 30:
                    report.append("  ✅ SIGNAL: LOW EXPOSURE (Exposure Index < 30)")
                
                if metrics.current_risk_score > metrics.moving_average * 1.05:
                    report.append("  📈 TREND: RISING RISK (Above 20-Day MA)")
                elif metrics.current_risk_score < metrics.moving_average * 0.95:
                    report.append("  📉 TREND: DECLINING RISK (Below 20-Day MA)")
                    
            except Exception as e:
                report.append(f"\n[{domain.upper()}] Analysis: ERROR - {e}")
            
            # Rate limiting between domains
            if i < len(domains) - 1:
                time.sleep(self.rate_limit_delay)
        
        # UURF Portfolio Summary
        if all_metrics:
            report.append("\n" + "=" * 80)
            report.append("UURF PORTFOLIO RISK SUMMARY")
            report.append("=" * 80)
            
            avg_risk = np.mean([m.current_risk_score for m in all_metrics])
            highest_risk = max(all_metrics, key=lambda x: x.current_risk_score)
            lowest_risk = min(all_metrics, key=lambda x: x.current_risk_score)
            
            # Failure mode distribution
            failure_modes = [m.uur_failure_mode for m in all_metrics]
            mode_counts = pd.Series(failure_modes).value_counts()
            
            report.append(f"Average Portfolio Risk: {avg_risk:.3f}/1.0")
            report.append(f"Highest Risk Domain: {highest_risk.risk_domain} ({highest_risk.current_risk_score:.3f})")
            report.append(f"Lowest Risk Domain: {lowest_risk.risk_domain} ({lowest_risk.current_risk_score:.3f})")
            report.append(f"\nFailure Mode Distribution:")
            for mode, count in mode_counts.items():
                percentage = (count / len(all_metrics)) * 100
                report.append(f"  • {mode.upper()}: {count} domains ({percentage:.1f}%)")
        
        # UURF Recommendations
        report.append("\n" + "=" * 80)
        report.append("UURF RISK MANAGEMENT RECOMMENDATIONS")
        report.append("=" * 80)
        
        if all_metrics:
            high_risk_domains = [m for m in all_metrics if m.current_risk_score > 0.6]
            rising_risk_domains = [m for m in all_metrics if m.risk_change_pct > 10]
            
            if high_risk_domains:
                report.append("🔴 HIGH-PRIORITY ACTIONS:")
                for m in high_risk_domains[:3]:
                    report.append(f"  • Immediate assessment needed for {m.risk_domain}")
                    report.append(f"    (Risk score: {m.current_risk_score:.3f}, Failure mode: {m.uur_failure_mode})")
            
            if rising_risk_domains:
                report.append("\n🟡 MONITORING PRIORITIES:")
                for m in rising_risk_domains[:3]:
                    report.append(f"  • Enhanced monitoring for {m.risk_domain}")
                    report.append(f"    (Risk increased by {m.risk_change_pct:+.1f}%)")
        
        report.append("=" * 80)
        return "\n".join(report)

    def plot_risk_intelligence(self, domain: str, period: str = '1mo', save_path: str = None):
        """Create a professional UURF risk intelligence chart"""
        data = self.get_risk_intelligence(domain, period)
        
        plt.style.use('seaborn-v0_8')
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle(f'UURF Risk Intelligence: {domain.upper()} Domain', 
                    fontsize=16, fontweight='bold')
        
        # Risk Score chart
        ax1.plot(data.index, data['risk_score'], label='Risk Score', linewidth=2, color='darkred')
        if 'RISK_SMA_20' in data:
            ax1.plot(data.index, data['RISK_SMA_20'], label='20-Day MA', linewidth=1, color='orange', alpha=0.7)
        if 'RISK_BAND_UPPER' in data and 'RISK_BAND_LOWER' in data:
            ax1.fill_between(data.index, data['RISK_BAND_LOWER'], data['RISK_BAND_UPPER'], 
                           alpha=0.2, color='gray', label='Risk Bands')
        
        ax1.set_title(f'Risk Score Trend - {period}', fontsize=14)
        ax1.set_ylabel('Risk Score (0-1)', fontsize=12)
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Incident Count chart
        ax2.bar(data.index, data['incident_count'], color='red', alpha=0.7, label='Daily Incidents')
        if 'INCIDENT_VOLUME_SMA' in data:
            ax2.plot(data.index, data['INCIDENT_VOLUME_SMA'], color='darkred', 
                    linewidth=2, label='20-Day MA')
        
        ax2.set_title('Incident Frequency', fontsize=14)
        ax2.set_ylabel('Incident Count', fontsize=12)
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # Exposure Index chart
        if 'EXPOSURE_INDEX' in data:
            ax3.plot(data.index, data['EXPOSURE_INDEX'], label='Exposure Index', 
                    linewidth=2, color='purple')
            ax3.axhline(y=70, color='red', linestyle='--', alpha=0.5, label='Overexposed (70)')
            ax3.axhline(y=30, color='green', linestyle='--', alpha=0.5, label='Underexposed (30)')
            ax3.set_title('Risk Exposure Index', fontsize=14)
            ax3.set_ylabel('Exposure Index', fontsize=12)
            ax3.legend()
            ax3.grid(True, alpha=0.3)
        
        # Failure Mode Distribution (if available)
        failure_mode_cols = [col for col in data.columns if col.startswith('failure_mode_')]
        if failure_mode_cols:
            latest_values = data[failure_mode_cols].iloc[-1]
            colors = plt.cm.Set3(np.linspace(0, 1, len(failure_mode_cols)))
            
            mode_names = [col.replace('failure_mode_', '').title() for col in failure_mode_cols]
            ax4.barh(mode_names, latest_values, color=colors)
            ax4.set_title('Current Failure Mode Distribution', fontsize=14)
            ax4.set_xlabel('Concentration', fontsize=12)
            ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logging.info(f"Risk chart saved to {save_path}")
        
        plt.show()

def main():
    """Main demonstration function for UURF risk intelligence"""
    gatherer = RiskIntelligenceGatherer()
    
    # UURF risk domains for demonstration
    domains = ['ai_governance', 'crypto_security', 'quantum_crypto', 'iot_security', 'supply_chain']
    
    print("UURF Risk Intelligence Gathering Engine")
    print("=" * 60)
    print(f"Analyzing {len(domains)} technology risk domains...")
    print("=" * 60)
    
    try:
        # Generate comprehensive UURF report
        report = gatherer.generate_uurf_report(domains, '1mo')
        print(report)
        
        # Save report to file
        with open('uurf_risk_intelligence_report.txt', 'w') as f:
            f.write(report)
        print("\nUURF report saved to 'uurf_risk_intelligence_report.txt'")
        
        # Create chart for first domain
        print(f"\nGenerating UURF risk chart for {domains[0]}...")
        gatherer.plot_risk_intelligence(domains[0], '1mo', f"{domains[0]}_risk_chart.png")
        
    except Exception as e:
        logging.error(f"Error in UURF risk intelligence gathering: {e}")
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()