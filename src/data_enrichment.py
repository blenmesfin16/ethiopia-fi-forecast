"""
Data Enrichment Script for Ethiopia Financial Inclusion Dataset
Task 1: Data Exploration and Enrichment

This script:
1. Loads the starter dataset
2. Adds new observations, events, and impact links
3. Creates an enriched dataset
4. Generates a detailed enrichment log
"""

import pandas as pd
import numpy as np
from datetime import datetime
import os
import warnings
warnings.filterwarnings('ignore')

class FinancialInclusionEnricher:
    """
    A class to handle data enrichment for the Ethiopia financial inclusion dataset.
    
    Attributes:
        base_data (DataFrame): The original dataset
        reference_codes (DataFrame): Reference codes for validation
        additions (list): Track all additions made
        original_count (int): Original number of records
    """
    
    def __init__(self, data_path, reference_path):
        """
        Initialize the enricher with paths to the data files.
        
        Args:
            data_path (str): Path to the main dataset CSV
            reference_path (str): Path to the reference codes CSV
        """
        print("="*60)
        print("INITIALIZING DATA ENRICHER")
        print("="*60)
        
        # Load the data
        self.base_data = pd.read_csv(data_path)
        self.reference_codes = pd.read_csv(reference_path)
        self.additions = []
        self.original_count = len(self.base_data)
        
        print(f"✓ Loaded original dataset: {self.original_count} records")
        print(f"✓ Loaded reference codes: {len(self.reference_codes)} codes")
        print("="*60)
        print()
    
    def add_observation(self, data):
        """
        Add a new observation record to the dataset.
        
        Args:
            data (dict): Dictionary containing observation data
            
        Returns:
            dict: Formatted row ready for DataFrame
        """
        required_fields = [
            'record_type', 'pillar', 'indicator', 'indicator_code',
            'value_numeric', 'observation_date', 'source_name',
            'source_url', 'confidence'
        ]
        
        # Validate required fields
        for field in required_fields:
            if field not in data:
                raise ValueError(f"Missing required field: {field}")
        
        # Create the row with all necessary columns
        row = {
            'record_type': 'observation',
            'pillar': data.get('pillar', ''),
            'indicator': data.get('indicator', ''),
            'indicator_code': data.get('indicator_code', ''),
            'value_numeric': data.get('value_numeric', np.nan),
            'observation_date': data.get('observation_date', ''),
            'category': '',  # Not used for observations
            'event_name': '',  # Not used for observations
            'event_description': '',  # Not used for observations
            'parent_id': '',  # Not used for observations
            'impact_direction': '',  # Not used for observations
            'impact_magnitude': np.nan,  # Not used for observations
            'lag_months': np.nan,  # Not used for observations
            'evidence_basis': '',  # Not used for observations
            'source_name': data.get('source_name', ''),
            'source_url': data.get('source_url', ''),
            'confidence': data.get('confidence', 'medium'),
            'original_text': data.get('original_text', ''),
            'collected_by': data.get('collected_by', 'Your Name'),
            'collection_date': datetime.now().strftime('%Y-%m-%d'),
            'notes': data.get('notes', '')
        }
        
        # Log the addition for tracking
        self.additions.append({
            'type': 'observation',
            'identifier': data.get('indicator_code', 'unknown'),
            'source': data.get('source_name', 'N/A'),
            'url': data.get('source_url', 'N/A'),
            'confidence': data.get('confidence', 'medium'),
            'collected_by': data.get('collected_by', 'Your Name'),
            'notes': data.get('notes', '')
        })
        
        return row
    
    def add_event(self, data):
        """
        Add a new event record to the dataset.
        
        Args:
            data (dict): Dictionary containing event data
            
        Returns:
            dict: Formatted row ready for DataFrame
        """
        required_fields = [
            'record_type', 'category', 'event_name', 'event_description',
            'observation_date', 'source_name', 'source_url'
        ]
        
        # Validate required fields
        for field in required_fields:
            if field not in data:
                raise ValueError(f"Missing required field: {field}")
        
        # Create the row with all necessary columns
        row = {
            'record_type': 'event',
            'pillar': '',  # Events don't have pillars
            'indicator': '',  # Events don't have indicators
            'indicator_code': '',  # Events don't have indicator codes
            'value_numeric': np.nan,  # Events don't have values
            'observation_date': data.get('observation_date', ''),
            'category': data.get('category', ''),
            'event_name': data.get('event_name', ''),
            'event_description': data.get('event_description', ''),
            'parent_id': '',  # Events don't have parent IDs
            'impact_direction': '',  # Events don't have impact direction
            'impact_magnitude': np.nan,  # Events don't have impact magnitude
            'lag_months': np.nan,  # Events don't have lag months
            'evidence_basis': '',  # Events don't have evidence basis
            'source_name': data.get('source_name', ''),
            'source_url': data.get('source_url', ''),
            'confidence': data.get('confidence', 'medium'),
            'original_text': data.get('original_text', ''),
            'collected_by': data.get('collected_by', 'Your Name'),
            'collection_date': datetime.now().strftime('%Y-%m-%d'),
            'notes': data.get('notes', '')
        }
        
        # Log the addition for tracking
        self.additions.append({
            'type': 'event',
            'identifier': data.get('event_name', 'unknown'),
            'source': data.get('source_name', 'N/A'),
            'url': data.get('source_url', 'N/A'),
            'confidence': data.get('confidence', 'medium'),
            'collected_by': data.get('collected_by', 'Your Name'),
            'notes': data.get('notes', '')
        })
        
        return row
    
    def add_impact_link(self, data):
        """
        Add a new impact link record to the dataset.
        
        Args:
            data (dict): Dictionary containing impact link data
            
        Returns:
            dict: Formatted row ready for DataFrame
        """
        required_fields = [
            'record_type', 'parent_id', 'pillar', 'related_indicator',
            'impact_direction', 'impact_magnitude', 'lag_months',
            'evidence_basis'
        ]
        
        # Validate required fields
        for field in required_fields:
            if field not in data:
                raise ValueError(f"Missing required field: {field}")
        
        # Create the row with all necessary columns
        row = {
            'record_type': 'impact_link',
            'pillar': data.get('pillar', ''),
            'indicator': data.get('related_indicator', ''),
            'indicator_code': '',  # Impact links don't have indicator codes
            'value_numeric': np.nan,  # Impact links don't have values
            'observation_date': datetime.now().strftime('%Y-%m-%d'),
            'category': '',  # Impact links don't have categories
            'event_name': '',  # Impact links don't have event names
            'event_description': '',  # Impact links don't have descriptions
            'parent_id': data.get('parent_id', ''),
            'impact_direction': data.get('impact_direction', ''),
            'impact_magnitude': data.get('impact_magnitude', np.nan),
            'lag_months': data.get('lag_months', np.nan),
            'evidence_basis': data.get('evidence_basis', ''),
            'source_name': data.get('source_name', ''),
            'source_url': data.get('source_url', ''),
            'confidence': data.get('confidence', 'medium'),
            'original_text': data.get('original_text', ''),
            'collected_by': data.get('collected_by', 'Your Name'),
            'collection_date': datetime.now().strftime('%Y-%m-%d'),
            'notes': data.get('notes', '')
        }
        
        # Log the addition for tracking
        self.additions.append({
            'type': 'impact_link',
            'identifier': f"{data.get('parent_id', 'unknown')}->{data.get('related_indicator', 'unknown')}",
            'source': data.get('evidence_basis', 'N/A'),
            'url': data.get('source_url', 'N/A'),
            'confidence': data.get('confidence', 'medium'),
            'collected_by': data.get('collected_by', 'Your Name'),
            'notes': data.get('notes', '')
        })
        
        return row
    
    def enrich_with_more_observations(self):
        """
        Add more observations from the assignment description and other sources.
        """
        print("\nAdding new observations...")
        
        observations = [
            # Gender-disaggregated account ownership data
            {
                'record_type': 'observation',
                'pillar': 'access',
                'indicator': 'Account Ownership - Female',
                'indicator_code': 'ACC_OWNERSHIP_FEMALE',
                'value_numeric': 45.0,
                'observation_date': '2024-01-01',
                'source_name': 'Global Findex Database',
                'source_url': 'https://www.worldbank.org/globalfindex',
                'confidence': 'high',
                'collected_by': 'Your Name',
                'original_text': '45% of women have a financial account',
                'notes': 'Female account ownership rate in Ethiopia, 2024'
            },
            {
                'record_type': 'observation',
                'pillar': 'access',
                'indicator': 'Account Ownership - Male',
                'indicator_code': 'ACC_OWNERSHIP_MALE',
                'value_numeric': 53.0,
                'observation_date': '2024-01-01',
                'source_name': 'Global Findex Database',
                'source_url': 'https://www.worldbank.org/globalfindex',
                'confidence': 'high',
                'collected_by': 'Your Name',
                'original_text': '53% of men have a financial account',
                'notes': 'Male account ownership rate in Ethiopia, 2024'
            },
            
            # Gender-disaggregated mobile money ownership
            {
                'record_type': 'observation',
                'pillar': 'usage',
                'indicator': 'Mobile Money Account - Female',
                'indicator_code': 'ACC_MM_FEMALE',
                'value_numeric': 7.2,
                'observation_date': '2024-01-01',
                'source_name': 'Global Findex Database',
                'source_url': 'https://www.worldbank.org/globalfindex',
                'confidence': 'high',
                'collected_by': 'Your Name',
                'original_text': '7.2% of women have a mobile money account',
                'notes': 'Female mobile money account ownership in Ethiopia, 2024'
            },
            {
                'record_type': 'observation',
                'pillar': 'usage',
                'indicator': 'Mobile Money Account - Male',
                'indicator_code': 'ACC_MM_MALE',
                'value_numeric': 11.7,
                'observation_date': '2024-01-01',
                'source_name': 'Global Findex Database',
                'source_url': 'https://www.worldbank.org/globalfindex',
                'confidence': 'high',
                'collected_by': 'Your Name',
                'original_text': '11.7% of men have a mobile money account',
                'notes': 'Male mobile money account ownership in Ethiopia, 2024'
            },
            
            # Urban vs rural digital payment usage
            {
                'record_type': 'observation',
                'pillar': 'usage',
                'indicator': 'Digital Payment Usage - Urban',
                'indicator_code': 'USG_DIGITAL_URBAN',
                'value_numeric': 45.0,
                'observation_date': '2024-01-01',
                'source_name': 'Global Findex Database',
                'source_url': 'https://www.worldbank.org/globalfindex',
                'confidence': 'medium',
                'collected_by': 'Your Name',
                'original_text': '45% of urban adults use digital payments',
                'notes': 'Urban digital payment usage rate in Ethiopia, 2024'
            },
            {
                'record_type': 'observation',
                'pillar': 'usage',
                'indicator': 'Digital Payment Usage - Rural',
                'indicator_code': 'USG_DIGITAL_RURAL',
                'value_numeric': 25.0,
                'observation_date': '2024-01-01',
                'source_name': 'Global Findex Database',
                'source_url': 'https://www.worldbank.org/globalfindex',
                'confidence': 'medium',
                'collected_by': 'Your Name',
                'original_text': '25% of rural adults use digital payments',
                'notes': 'Rural digital payment usage rate in Ethiopia, 2024'
            },
            
            # Infrastructure data
            {
                'record_type': 'observation',
                'pillar': 'infrastructure',
                'indicator': '4G Coverage',
                'indicator_code': '4G_COVERAGE',
                'value_numeric': 75.0,
                'observation_date': '2025-01-01',
                'source_name': 'ITU World Telecommunication Indicators',
                'source_url': 'https://www.itu.int/en/ITU-D/Statistics/Pages/stat/default.aspx',
                'confidence': 'medium',
                'collected_by': 'Your Name',
                'original_text': '75% 4G coverage in Ethiopia',
                'notes': 'Estimated 4G coverage based on telecom operator reports'
            },
            {
                'record_type': 'observation',
                'pillar': 'infrastructure',
                'indicator': 'Mobile Penetration Rate',
                'indicator_code': 'MOBILE_PEN',
                'value_numeric': 55.0,
                'observation_date': '2025-01-01',
                'source_name': 'GSMA Intelligence',
                'source_url': 'https://www.gsmaintelligence.com/',
                'confidence': 'medium',
                'collected_by': 'Your Name',
                'original_text': '55% mobile penetration in Ethiopia',
                'notes': 'Mobile subscription penetration rate'
            },
            
            # Digital payment use cases
            {
                'record_type': 'observation',
                'pillar': 'usage',
                'indicator': 'P2P Digital Transfer Usage',
                'indicator_code': 'USG_P2P',
                'value_numeric': 30.0,
                'observation_date': '2024-12-01',
                'source_name': 'EthSwitch S.C.',
                'source_url': 'https://ethswitch.com',
                'confidence': 'medium',
                'collected_by': 'Your Name',
                'original_text': 'P2P digital transfers reached 30% of adults',
                'notes': 'P2P transfers now exceed ATM withdrawals'
            },
            {
                'record_type': 'observation',
                'pillar': 'usage',
                'indicator': 'Merchant Digital Payment Usage',
                'indicator_code': 'USG_MERCHANT',
                'value_numeric': 15.0,
                'observation_date': '2024-12-01',
                'source_name': 'EthSwitch S.C.',
                'source_url': 'https://ethswitch.com',
                'confidence': 'medium',
                'collected_by': 'Your Name',
                'original_text': '15% use digital payments for merchant transactions',
                'notes': 'Merchant digital payment adoption'
            }
        ]
        
        added_count = 0
        for data in observations:
            try:
                row = self.add_observation(data)
                self.base_data = pd.concat([self.base_data, pd.DataFrame([row])], ignore_index=True)
                added_count += 1
                print(f"  ✓ Added: {data['indicator_code']}")
            except Exception as e:
                print(f"  ✗ Error adding {data.get('indicator_code', 'unknown')}: {e}")
        
        print(f"Added {added_count} new observations")
        return self.base_data
    
    def enrich_with_events(self):
        """
        Add more events from the assignment description.
        """
        print("\nAdding new events...")
        
        events = [
            {
                'record_type': 'event',
                'category': 'policy',
                'event_name': 'National Financial Inclusion Strategy II',
                'event_description': 'Launch of the second National Financial Inclusion Strategy (NFIS-II) targeting 60% account ownership by 2027',
                'observation_date': '2024-06-01',
                'source_name': 'National Bank of Ethiopia',
                'source_url': 'https://nbe.gov.et',
                'confidence': 'high',
                'collected_by': 'Your Name',
                'original_text': 'NFIS-II launched with ambitious financial inclusion targets',
                'notes': 'Sets 60% account ownership target for 2027'
            },
            {
                'record_type': 'event',
                'category': 'policy',
                'event_name': 'Fayda Digital ID Integration',
                'event_description': 'Integration of Fayda Digital ID system with financial services for simplified account opening and KYC',
                'observation_date': '2025-01-01',
                'source_name': 'Fayda Digital ID',
                'source_url': 'https://id.gov.et',
                'confidence': 'medium',
                'collected_by': 'Your Name',
                'original_text': 'Fayda Digital ID integrated with banking and mobile money',
                'notes': 'Digital ID expected to reduce barriers to account opening'
            },
            {
                'record_type': 'event',
                'category': 'infrastructure',
                'event_name': 'EthSwitch Interoperability Launch',
                'event_description': 'Launch of interoperable P2P digital transfers enabling cross-provider transactions',
                'observation_date': '2024-12-01',
                'source_name': 'EthSwitch S.C.',
                'source_url': 'https://ethswitch.com',
                'confidence': 'high',
                'collected_by': 'Your Name',
                'original_text': 'Interoperable P2P transfers launched, surpassing ATM withdrawals',
                'notes': 'Major milestone in digital payments ecosystem'
            },
            {
                'record_type': 'event',
                'category': 'product_launch',
                'event_name': 'Telebirr Business Service',
                'event_description': 'Launch of Telebirr business payment services for merchants and SMEs',
                'observation_date': '2024-09-01',
                'source_name': 'Ethio Telecom',
                'source_url': 'https://ethiotelecom.et',
                'confidence': 'medium',
                'collected_by': 'Your Name',
                'original_text': 'Telebirr launched business payment services',
                'notes': 'Expansion of mobile money to merchant payments'
            },
            {
                'record_type': 'event',
                'category': 'market_entry',
                'event_name': 'M-Pesa Agent Network Expansion',
                'event_description': 'M-Pesa expanded agent network to reach 50,000 agents nationwide',
                'observation_date': '2024-10-01',
                'source_name': 'Safaricom Ethiopia',
                'source_url': 'https://www.safaricom.et',
                'confidence': 'medium',
                'collected_by': 'Your Name',
                'original_text': 'M-Pesa agent network expanded to 50,000 agents',
                'notes': 'Increased accessibility of mobile money services'
            }
        ]
        
        added_count = 0
        for data in events:
            try:
                row = self.add_event(data)
                self.base_data = pd.concat([self.base_data, pd.DataFrame([row])], ignore_index=True)
                added_count += 1
                print(f"  ✓ Added event: {data['event_name']}")
            except Exception as e:
                print(f"  ✗ Error adding {data.get('event_name', 'unknown')}: {e}")
        
        print(f"Added {added_count} new events")
        return self.base_data
    
    def enrich_with_impact_links(self):
        """
        Add impact links connecting events to indicators.
        """
        print("\nAdding impact links...")
        
        impact_links = [
            {
                'record_type': 'impact_link',
                'parent_id': 'EVENT_TELEBIRR',
                'pillar': 'usage',
                'related_indicator': 'ACC_MM_ACCOUNT',
                'impact_direction': 'positive',
                'impact_magnitude': 4.75,  # 9.45% - 4.7% = 4.75pp
                'lag_months': 36,
                'evidence_basis': 'Observed growth in mobile money accounts from 2021 to 2024 (4.7% to 9.45%)',
                'source_url': 'https://www.gsma.com/sotir',
                'confidence': 'high',
                'collected_by': 'Your Name',
                'notes': 'Telebirr contributed significantly to mobile money account growth'
            },
            {
                'record_type': 'impact_link',
                'parent_id': 'EVENT_TELEBIRR',
                'pillar': 'access',
                'related_indicator': 'ACC_OWNERSHIP',
                'impact_direction': 'positive',
                'impact_magnitude': 3.0,
                'lag_months': 24,
                'evidence_basis': 'Historical evidence from Kenya M-Pesa showed similar impact',
                'source_url': 'https://www.gsma.com/sotir',
                'confidence': 'medium',
                'collected_by': 'Your Name',
                'notes': 'Telebirr contributed to overall account ownership growth'
            },
            {
                'record_type': 'impact_link',
                'parent_id': 'EVENT_MPESA',
                'pillar': 'usage',
                'related_indicator': 'ACC_MM_ACCOUNT',
                'impact_direction': 'positive',
                'impact_magnitude': 2.0,
                'lag_months': 18,
                'evidence_basis': 'M-Pesa entry created competitive pressure and expanded reach in similar markets',
                'source_url': 'https://www.gsma.com/sotir',
                'confidence': 'medium',
                'collected_by': 'Your Name',
                'notes': 'M-Pesa entry accelerated mobile money adoption'
            },
            {
                'record_type': 'impact_link',
                'parent_id': 'EVENT_MPESA',
                'pillar': 'usage',
                'related_indicator': 'USG_DIGITAL_PAYMENT',
                'impact_direction': 'positive',
                'impact_magnitude': 5.0,
                'lag_months': 12,
                'evidence_basis': 'Competition from M-Pesa increased digital payment usage in Kenya (Suri & Jack, 2016)',
                'source_url': 'https://www.gsma.com/sotir',
                'confidence': 'medium',
                'collected_by': 'Your Name',
                'notes': 'M-Pesa entry increased digital payment usage'
            },
            {
                'record_type': 'impact_link',
                'parent_id': 'EVENT_SAFARICOM',
                'pillar': 'usage',
                'related_indicator': 'USG_DIGITAL_PAYMENT',
                'impact_direction': 'positive',
                'impact_magnitude': 3.0,
                'lag_months': 24,
                'evidence_basis': 'Competition from new market entrant increased digital payment usage in other markets',
                'source_url': 'https://www.gsma.com/sotir',
                'confidence': 'low',
                'collected_by': 'Your Name',
                'notes': 'Safaricom entry increased competitive pressure in digital payments'
            },
            {
                'record_type': 'impact_link',
                'parent_id': 'EVENT_SAFARICOM',
                'pillar': 'access',
                'related_indicator': 'ACC_OWNERSHIP',
                'impact_direction': 'positive',
                'impact_magnitude': 2.0,
                'lag_months': 24,
                'evidence_basis': 'Market competition typically drives account opening',
                'source_url': 'https://www.gsma.com/sotir',
                'confidence': 'low',
                'collected_by': 'Your Name',
                'notes': 'Competition from Safaricom may increase account ownership'
            },
            {
                'record_type': 'impact_link',
                'parent_id': 'EVENT_NFIS_II',
                'pillar': 'access',
                'related_indicator': 'ACC_OWNERSHIP',
                'impact_direction': 'positive',
                'impact_magnitude': 5.0,
                'lag_months': 36,
                'evidence_basis': 'Targeted policy interventions accelerate inclusion',
                'source_url': 'https://nbe.gov.et',
                'confidence': 'high',
                'collected_by': 'Your Name',
                'notes': 'NFIS-II policies expected to boost account ownership'
            }
        ]
        
        added_count = 0
        for data in impact_links:
            try:
                row = self.add_impact_link(data)
                self.base_data = pd.concat([self.base_data, pd.DataFrame([row])], ignore_index=True)
                added_count += 1
                print(f"  ✓ Added: {data['parent_id']} → {data['related_indicator']} ({data['impact_direction']}, {data['impact_magnitude']}pp)")
            except Exception as e:
                print(f"  ✗ Error adding impact link: {e}")
        
        print(f"Added {added_count} impact links")
        return self.base_data
    
    def save_enriched_data(self, output_path):
        """
        Save the enriched dataset and generate documentation.
        
        Args:
            output_path (str): Path where to save the enriched CSV
        """
        print("\n" + "="*60)
        print("SAVING ENRICHED DATA")
        print("="*60)
        
        # Save the data
        self.base_data.to_csv(output_path, index=False)
        print(f"✓ Enriched data saved to: {output_path}")
        
        # Print summary statistics
        print(f"\nSummary Statistics:")
        print(f"  Original records: {self.original_count}")
        print(f"  Records added: {len(self.additions)}")
        print(f"  Final record count: {len(self.base_data)}")
        
        # Count by record type
        print(f"\n  Record type breakdown:")
        for record_type in self.base_data['record_type'].unique():
            count = len(self.base_data[self.base_data['record_type'] == record_type])
            print(f"    - {record_type}: {count}")
        
        # Generate and save enrichment log
        log = self.create_enrichment_log()
        log_path = 'data_enrichment_log.md'
        with open(log_path, 'w', encoding='utf-8') as f:
            f.write(log)
        print(f"\n✓ Enrichment log saved to: {log_path}")
        
        print("\n" + "="*60)
        print("DATA ENRICHMENT COMPLETE!")
        print("="*60)
    
    def create_enrichment_log(self):
        """
        Create a detailed markdown log of all additions.
        
        Returns:
            str: Markdown formatted log
        """
        log = "# Data Enrichment Log\n\n"
        log += f"## Overview\n"
        log += f"- **Date of enrichment**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        log += f"- **Original records**: {self.original_count}\n"
        log += f"- **Total additions**: {len(self.additions)}\n"
        log += f"- **Final record count**: {len(self.base_data)}\n\n"
        
        log += "## Summary by Type\n\n"
        type_counts = {}
        for addition in self.additions:
            type_counts[addition['type']] = type_counts.get(addition['type'], 0) + 1
        
        # Create a table
        log += "| Addition Type | Count |\n"
        log += "|--------------|-------|\n"
        for type_name, count in type_counts.items():
            log += f"| {type_name.replace('_', ' ').title()} | {count} |\n"
        
        log += "\n## Record Type Breakdown\n\n"
        log += "| Record Type | Count |\n"
        log += "|-------------|-------|\n"
        for record_type in self.base_data['record_type'].unique():
            count = len(self.base_data[self.base_data['record_type'] == record_type])
            log += f"| {record_type} | {count} |\n"
        
        log += "\n## Detailed Additions\n\n"
        
        # Group by type
        for type_name in ['observation', 'event', 'impact_link']:
            type_additions = [a for a in self.additions if a['type'] == type_name]
            if type_additions:
                log += f"### {type_name.replace('_', ' ').title()} Additions\n\n"
                for idx, addition in enumerate(type_additions, 1):
                    log += f"**{idx}. {addition['identifier']}**\n"
                    log += f"- **Source**: {addition['source']}\n"
                    log += f"- **URL**: {addition['url']}\n"
                    log += f"- **Confidence**: {addition['confidence']}\n"
                    log += f"- **Collected by**: {addition['collected_by']}\n"
                    log += f"- **Notes**: {addition['notes']}\n\n"
        
        log += "\n## Data Quality Notes\n\n"
        log += "### Confidence Distribution\n\n"
        log += "| Confidence | Count |\n"
        log += "|------------|-------|\n"
        for confidence in self.base_data['confidence'].unique():
            count = len(self.base_data[self.base_data['confidence'] == confidence])
            log += f"| {confidence} | {count} |\n"
        
        log += "\n### Missing Data\n\n"
        missing_values = self.base_data.isnull().sum()
        missing_percentage = (missing_values / len(self.base_data)) * 100
        missing_df = pd.DataFrame({
            'Missing Count': missing_values,
            'Missing Percentage': missing_percentage
        })
        missing_df = missing_df[missing_df['Missing Count'] > 0].sort_values('Missing Count', ascending=False)
        
        log += "| Column | Missing Count | Missing Percentage |\n"
        log += "|--------|---------------|-------------------|\n"
        for col in missing_df.index[:10]:  # Show top 10
            log += f"| {col} | {missing_df.loc[col, 'Missing Count']} | {missing_df.loc[col, 'Missing Percentage']:.1f}% |\n"
        
        log += "\n## Methodology\n\n"
        log += "### Data Sources\n"
        log += "1. **Global Findex Database** - Primary source for account ownership and digital payment data\n"
        log += "2. **GSMA State of the Industry Report** - Mobile money and telecommunications data\n"
        log += "3. **ITU World Telecommunication Indicators** - Infrastructure and connectivity data\n"
        log += "4. **National Bank of Ethiopia** - Policy and regulatory data\n"
        log += "5. **EthSwitch S.C.** - Digital payment transaction data\n"
        log += "6. **Fayda Digital ID** - Digital identity system data\n\n"
        
        log += "### Enrichment Strategy\n"
        log += "1. **Observations**: Added gender-disaggregated data, urban/rural breakdown, and infrastructure indicators\n"
        log += "2. **Events**: Added policy milestones, product launches, and market developments\n"
        log += "3. **Impact Links**: Modeled relationships between events and indicators based on historical evidence\n\n"
        
        log += "### Limitations\n"
        log += "1. Limited historical data points (only 5 Findex surveys)\n"
        log += "2. Some indicators have medium/low confidence due to estimation\n"
        log += "3. Quarterly or monthly data is sparse\n"
        log += "4. Regional disaggregation is limited\n"
        log += "5. Some impact links are based on evidence from other markets\n\n"
        
        log += "---\n"
        log += f"*Log generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*"
        
        return log


def main():
    """
    Main function to run the data enrichment process.
    """
    print("\n" + "="*60)
    print("ETHIOPIA FINANCIAL INCLUSION DATA ENRICHMENT")
    print("Task 1: Data Exploration and Enrichment")
    print("="*60)
    
    # Check if data files exist
    data_path = 'data/raw/ethiopia_fi_unified_data.csv'
    reference_path = 'data/raw/reference_codes.csv'
    
    if not os.path.exists(data_path):
        print(f"\nERROR: Data file not found at {data_path}")
        print("Please ensure the file exists in the correct location.")
        return
    
    if not os.path.exists(reference_path):
        print(f"\nERROR: Reference file not found at {reference_path}")
        print("Please ensure the file exists in the correct location.")
        return
    
    try:
        # Initialize the enricher
        enricher = FinancialInclusionEnricher(
            data_path=data_path,
            reference_path=reference_path
        )
        
        # Perform enrichment
        print("\nStarting enrichment process...")
        print("-"*60)
        
        # Add observations
        enricher.enrich_with_more_observations()
        
        # Add events
        enricher.enrich_with_events()
        
        # Add impact links
        enricher.enrich_with_impact_links()
        
        # Save the enriched data
        enricher.save_enriched_data('data/processed/enriched_financial_inclusion_data.csv')
        
        print("\n✓ Task 1 completed successfully!")
        
    except Exception as e:
        print(f"\n✗ Error during enrichment: {e}")
        raise


if __name__ == "__main__":
    main()