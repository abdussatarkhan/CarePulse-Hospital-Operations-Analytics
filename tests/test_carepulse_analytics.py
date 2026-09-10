"""
CarePulse Hospital Operations Analytics - Automated Test Suite
"""

import pytest
import pandas as pd
import numpy as np

def test_bed_occupancy_rate_calculation():
    staffed_beds = 120
    midnight_census = 104
    occupancy_rate = (midnight_census / staffed_beds) * 100.0
    assert round(occupancy_rate, 2) == 86.67
    assert occupancy_rate >= 85.0  # Surge threshold trigger

def test_readmission_rate_bounds():
    total_discharges = 2500
    readmissions = 180
    readmit_rate = (readmissions / total_discharges) * 100.0
    assert 0.0 <= readmit_rate <= 100.0
    assert round(readmit_rate, 2) == 7.20

def test_ed_door_to_doc_sla_compliance():
    wait_times = [12, 18, 24, 32, 45, 15, 22, 58, 9, 14]
    sla_target = 30
    compliant_count = sum(1 for w in wait_times if w <= sla_target)
    compliance_pct = (compliant_count / len(wait_times)) * 100.0
    assert compliance_pct == 70.0

def test_net_operating_margin_reconciliation():
    allowable_reimbursement = 12500.00
    direct_cost = 8900.00
    net_margin = allowable_reimbursement - direct_cost
    assert net_margin == 3600.00
    assert net_margin > 0
