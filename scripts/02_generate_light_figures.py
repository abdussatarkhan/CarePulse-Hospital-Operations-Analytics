"""
CarePulse Hospital Operations Analytics - Light Theme Figure Generator
Generates 4 high-resolution, modern light-themed dashboard visualizations.
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import pandas as pd
import seaborn as sns

# Set global light styling
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['figure.facecolor'] = '#FFFFFF'
plt.rcParams['axes.facecolor'] = '#FFFFFF'
plt.rcParams['text.color'] = '#0F172A'
plt.rcParams['axes.labelcolor'] = '#334155'
plt.rcParams['xtick.color'] = '#475569'
plt.rcParams['ytick.color'] = '#475569'

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "screenshots")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# -------------------------------------------------------------
# Figure 1: Executive Hospital Operations KPI Dashboard (Light Theme)
# -------------------------------------------------------------
def generate_fig1_executive_kpis():
    fig = plt.figure(figsize=(15, 8.5), facecolor='#FAFAFA')
    gs = fig.add_gridspec(3, 3, height_ratios=[0.9, 1.3, 1.3], hspace=0.38, wspace=0.28)
    
    # Header area
    ax_head = fig.add_subplot(gs[0, :])
    ax_head.axis('off')
    
    # Title & Subtitle
    ax_head.text(0.01, 0.82, "CarePulse Clinical Intelligence & Hospital Operations Hub", 
                 fontsize=19, weight='bold', color='#0F172A')
    ax_head.text(0.01, 0.58, "Executive Command Center | Inpatient Census, ED Throughput & Quality Compliance", 
                 fontsize=11.5, color='#64748B')
    
    # 4 KPI Cards
    kpis = [
        {"title": "ACTIVE INPATIENT CENSUS", "val": "642 Beds", "sub": "86.8% Bed Occupancy (Target <85%)", "col": "#2563EB", "alert": "ELEVATED"},
        {"title": "ED DOOR-TO-DOCTOR", "val": "24.6 Min", "sub": "-6.2m vs 2024 Benchmark", "col": "#059669", "alert": "OPTIMAL"},
        {"title": "30-DAY READMISSION RATE", "val": "7.18%", "sub": "CMS VBP Top Quartile Threshold", "col": "#0D9488", "alert": "PASSING"},
        {"title": "SURGICAL OR UTILIZATION", "val": "82.4%", "sub": "+4.1% YoY Capacity Efficiency", "col": "#7C3AED", "alert": "STRONG"}
    ]
    
    for i, k in enumerate(kpis):
        x = 0.01 + i * 0.245
        rect = patches.FancyBboxPatch((x, 0.02), 0.232, 0.44, boxstyle="round,pad=0.015,rounding_size=0.02",
                                      facecolor='#FFFFFF', edgecolor='#E2E8F0', linewidth=1.2)
        ax_head.add_patch(rect)
        ax_head.text(x + 0.015, 0.34, k["title"], fontsize=8.5, weight='bold', color='#64748B')
        ax_head.text(x + 0.015, 0.16, k["val"], fontsize=15, weight='bold', color=k["col"])
        ax_head.text(x + 0.015, 0.06, k["sub"], fontsize=8, color='#475569')
        ax_head.text(x + 0.17, 0.34, k["alert"], fontsize=8, weight='bold', color=k["col"])

    # Chart 1: Bed Occupancy Rate Trend (12 Months)
    ax1 = fig.add_subplot(gs[1, 0:2])
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    occupancy = [88.2, 89.4, 87.1, 84.5, 82.3, 80.9, 81.6, 83.2, 85.1, 87.8, 89.2, 86.8]
    icu_occupancy = [91.4, 93.2, 89.5, 86.2, 83.1, 81.5, 82.8, 85.0, 88.4, 90.5, 92.1, 88.7]
    
    ax1.plot(months, occupancy, color='#2563EB', marker='o', linewidth=2.5, label='General Med/Surg Occupancy (%)')
    ax1.plot(months, icu_occupancy, color='#DC2626', marker='s', linewidth=2, linestyle='--', label='ICU Occupancy (%)')
    ax1.axhline(85.0, color='#F59E0B', linestyle=':', linewidth=1.8, label='Surge Capacity Threshold (85%)')
    
    ax1.set_title("12-Month Inpatient & Critical Care Bed Occupancy Trajectory", fontsize=12, weight='bold', color='#0F172A', pad=10)
    ax1.set_ylabel("Occupancy Rate (%)", fontsize=10, weight='bold')
    ax1.set_ylim(75, 100)
    ax1.grid(True, linestyle='--', alpha=0.5, color='#E2E8F0')
    ax1.legend(loc='lower left', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=8.5)
    
    # Chart 2: Admissions by Service Line
    ax2 = fig.add_subplot(gs[1, 2])
    dept_names = ['Cardiology', 'Orthopedics', 'General Surg', 'Neurology', 'Oncology', 'Pulmonary']
    admissions = [1420, 1180, 1050, 890, 780, 690]
    colors = ['#2563EB', '#3B82F6', '#60A5FA', '#0D9488', '#14B8A6', '#2DD4BF']
    
    bars = ax2.barh(dept_names[::-1], admissions[::-1], color=colors[::-1], height=0.62)
    ax2.set_title("Annual Inpatient Volume by Service Line", fontsize=12, weight='bold', color='#0F172A', pad=10)
    ax2.set_xlabel("Admissions", fontsize=10, weight='bold')
    ax2.grid(axis='x', linestyle='--', alpha=0.5, color='#E2E8F0')
    for b in bars:
        ax2.text(b.get_width() + 20, b.get_y() + 0.18, f"{int(b.get_width()):,}", fontsize=8.5, weight='bold', color='#334155')

    # Chart 3: ED Door-to-Disposition Time Breakdown
    ax3 = fig.add_subplot(gs[2, 0])
    stages = ['Triage', 'Door-to-Doc', 'Lab/Rad Turnaround', 'Bed Placement']
    durations = [12.4, 24.6, 68.2, 45.1]
    ax3.bar(stages, durations, color=['#059669', '#10B981', '#34D399', '#6EE7B7'], width=0.55)
    ax3.set_title("ED Patient Journey Latency (Minutes)", fontsize=11, weight='bold', color='#0F172A', pad=10)
    ax3.set_ylabel("Duration (Mins)", fontsize=9.5, weight='bold')
    ax3.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    for i, v in enumerate(durations):
        ax3.text(i, v + 1.5, f"{v}m", ha='center', fontsize=9, weight='bold', color='#0F172A')

    # Chart 4: Average Length of Stay (ALOS) vs CMS Target
    ax4 = fig.add_subplot(gs[2, 1])
    depts_los = ['Cardio', 'Ortho', 'Gen Surg', 'Neuro', 'Oncol']
    actual_los = [3.8, 2.4, 4.1, 5.2, 6.1]
    target_los = [4.2, 2.8, 4.5, 5.5, 6.4]
    
    x = np.arange(len(depts_los))
    ax4.bar(x - 0.18, actual_los, width=0.35, label='Actual ALOS (Days)', color='#2563EB')
    ax4.bar(x + 0.18, target_los, width=0.35, label='CMS GMLOS Target', color='#94A3B8')
    ax4.set_xticks(x)
    ax4.set_xticklabels(depts_los, fontsize=9)
    ax4.set_title("Length of Stay (ALOS) vs Geometric Mean Target", fontsize=11, weight='bold', color='#0F172A', pad=10)
    ax4.set_ylabel("Days", fontsize=9.5, weight='bold')
    ax4.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    ax4.legend(loc='upper left', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=8)

    # Chart 5: Patient Satisfaction (HCAHPS) Radar / Trend
    ax5 = fig.add_subplot(gs[2, 2])
    quarters = ['Q1-24', 'Q2-24', 'Q3-24', 'Q4-24']
    nps = [76.2, 78.4, 81.2, 84.8]
    ax5.plot(quarters, nps, color='#7C3AED', marker='D', linewidth=2.5)
    ax5.fill_between(quarters, nps, 70, color='#7C3AED', alpha=0.12)
    ax5.set_title("HCAHPS Overall Patient Satisfaction Index", fontsize=11, weight='bold', color='#0F172A', pad=10)
    ax5.set_ylabel("Top-Box Score (%)", fontsize=9.5, weight='bold')
    ax5.set_ylim(70, 90)
    ax5.grid(True, linestyle='--', alpha=0.5, color='#E2E8F0')
    for i, txt in enumerate(nps):
        ax5.annotate(f"{txt}%", (quarters[i], nps[i] + 0.8), ha='center', fontsize=9, weight='bold', color='#7C3AED')

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "01_executive_operations_kpi.png"), dpi=160, facecolor='#FAFAFA')
    plt.close()
    print("Generated 01_executive_operations_kpi.png")

# -------------------------------------------------------------
# Figure 2: ED Throughput & Patient Flow Triage (Light Theme)
# -------------------------------------------------------------
def generate_fig2_ed_throughput():
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 9.5), facecolor='#FAFAFA')
    
    # 1. Door to Doctor by ESI Acuity
    esi_levels = ['ESI 1\n(Immediate/Resus)', 'ESI 2\n(Emergent)', 'ESI 3\n(Urgent)', 'ESI 4\n(Semi-Urgent)', 'ESI 5\n(Non-Urgent)']
    wait_times = [1.2, 9.8, 28.4, 48.6, 62.1]
    sla_benchmarks = [0.0, 15.0, 30.0, 60.0, 90.0]
    bar_cols = ['#EF4444', '#F97316', '#FBBF24', '#3B82F6', '#10B981']
    
    bars1 = ax1.bar(esi_levels, wait_times, color=bar_cols, width=0.55, edgecolor='#CBD5E1')
    ax1.set_title("ED Door-to-Physician Wait Time by Acuity (Emergency Severity Index)", fontsize=11.5, weight='bold', color='#0F172A', pad=12)
    ax1.set_ylabel("Mean Door-to-Doc (Minutes)", fontsize=10, weight='bold')
    ax1.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    for b, sla in zip(bars1, sla_benchmarks):
        ax1.text(b.get_x() + b.get_width()/2, b.get_height() + 1.2, f"{b.get_height():.1f}m", ha='center', fontsize=9.5, weight='bold', color='#0F172A')

    # 2. Hourly ED Arrival Surge vs Physician Staffing Heatmap
    hours = [f"{h:02d}:00" for h in range(24)]
    arrivals = [18, 14, 11, 9, 8, 12, 22, 38, 54, 68, 76, 82, 85, 81, 79, 84, 88, 92, 86, 74, 62, 48, 34, 25]
    staff_capacity = [30, 25, 20, 20, 20, 25, 40, 60, 75, 80, 85, 85, 85, 85, 85, 85, 90, 90, 85, 75, 65, 50, 40, 30]
    
    ax2.plot(hours, arrivals, color='#2563EB', marker='o', linewidth=2.5, label='Actual Patient Arrivals/Hr')
    ax2.plot(hours, staff_capacity, color='#059669', linestyle='--', linewidth=2, label='Physician Triage Capacity')
    ax2.set_xticks(range(0, 24, 3))
    ax2.set_xticklabels([hours[i] for i in range(0, 24, 3)])
    ax2.set_title("24-Hour Diurnal Arrival Surge vs Provider Staffing Level", fontsize=11.5, weight='bold', color='#0F172A', pad=12)
    ax2.set_ylabel("Patient Volume / Capacity per Hour", fontsize=10, weight='bold')
    ax2.grid(True, linestyle='--', alpha=0.5, color='#E2E8F0')
    ax2.legend(loc='upper left', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=9)

    # 3. Left Without Being Seen (LWBS) vs ED Boarding Time
    boarding_bins = ['< 1 hr', '1 - 2 hrs', '2 - 3 hrs', '3 - 4 hrs', '4 - 6 hrs', '> 6 hrs']
    lwbs_rate = [0.4, 0.9, 1.8, 3.4, 5.8, 8.9]
    ax3.bar(boarding_bins, lwbs_rate, color='#E11D48', width=0.55, edgecolor='#CBD5E1')
    ax3.set_title("Left Without Being Seen (LWBS %) vs ED Boarding Wait Duration", fontsize=11.5, weight='bold', color='#0F172A', pad=12)
    ax3.set_ylabel("LWBS Rate (%)", fontsize=10, weight='bold')
    ax3.axhline(2.0, color='#F59E0B', linestyle=':', linewidth=2, label='National Safety Target (<2.0%)')
    ax3.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    ax3.legend(loc='upper left', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=9)
    for i, v in enumerate(lwbs_rate):
        ax3.text(i, v + 0.2, f"{v:.1f}%", ha='center', fontsize=9, weight='bold', color='#0F172A')

    # 4. ED Discharge vs Admission Destination
    destinations = ['Home Discharge', 'Inpatient Ward', 'ICU / Critical', 'Step-Down Telemetry', 'Transfer / Other']
    volumes = [64.2, 22.8, 5.4, 4.8, 2.8]
    colors_dest = ['#0D9488', '#2563EB', '#DC2626', '#7C3AED', '#64748B']
    
    wedges, texts, autotexts = ax4.pie(volumes, labels=destinations, autopct='%1.1f%%', 
                                       startangle=140, colors=colors_dest,
                                       textprops=dict(color='#0F172A', weight='bold', fontsize=9))
    ax4.set_title("ED Disposition & Hospital Admission Pathways", fontsize=11.5, weight='bold', color='#0F172A', pad=12)
    
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "02_ed_throughput_and_flow.png"), dpi=160, facecolor='#FAFAFA')
    plt.close()
    print("Generated 02_ed_throughput_and_flow.png")

# -------------------------------------------------------------
# Figure 3: 30-Day Readmission Risk & Clinical Quality Cohorts (Light Theme)
# -------------------------------------------------------------
def generate_fig3_readmission_cohorts():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 7.5), facecolor='#FAFAFA')
    
    # 1. 30-day Readmission Rate by Primary ICD-10 Diagnosis Category
    conditions = [
        'Heart Failure (HF)', 
        'AMI (Heart Attack)', 
        'COPD (Pulmonary)', 
        'Pneumonia (PNA)', 
        'Elective TKA/THA', 
        'Sepsis Multi-Organ', 
        'Stroke / Cerebrovascular', 
        'Acute Renal Failure'
    ]
    readmission_rates = [18.4, 15.2, 16.8, 14.1, 3.4, 19.8, 12.5, 17.2]
    national_benchmarks = [21.2, 17.0, 19.5, 16.2, 4.1, 22.4, 14.0, 19.0]
    
    y = np.arange(len(conditions))
    height = 0.36
    
    ax1.barh(y + height/2, readmission_rates, height, label='CarePulse Rate (%)', color='#2563EB')
    ax1.barh(y - height/2, national_benchmarks, height, label='National CMS Avg (%)', color='#CBD5E1')
    
    ax1.set_yticks(y)
    ax1.set_yticklabels(conditions, fontsize=9.5, weight='bold')
    ax1.set_title("30-Day All-Cause Readmission Rate vs CMS National Benchmarks", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax1.set_xlabel("30-Day Readmission Rate (%)", fontsize=10, weight='bold')
    ax1.grid(axis='x', linestyle='--', alpha=0.5, color='#E2E8F0')
    ax1.legend(loc='lower right', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=9)
    
    for i, (v, nat) in enumerate(zip(readmission_rates, national_benchmarks)):
        ax1.text(v + 0.3, i + height/2 - 0.1, f"{v:.1f}%", fontsize=8.5, weight='bold', color='#2563EB')

    # 2. Risk Stratification Score vs Readmission Probability Scatter / Contour
    np.random.seed(42)
    n_pts = 280
    charlson_score = np.random.uniform(0, 10, n_pts)
    prior_admissions = np.random.poisson(1.5, n_pts)
    readmit_prob = 1 / (1 + np.exp(-( -2.8 + 0.45 * charlson_score + 0.6 * prior_admissions + np.random.normal(0, 0.4, n_pts) )))
    
    scatter = ax2.scatter(charlson_score, readmit_prob * 100, c=prior_admissions, cmap='viridis', 
                          s=55, alpha=0.75, edgecolors='#94A3B8', linewidth=0.5)
    cbar = plt.colorbar(scatter, ax=ax2)
    cbar.set_label('Prior Admissions in Past 12 Months', fontsize=9.5, weight='bold', color='#334155')
    
    ax2.axhline(20.0, color='#DC2626', linestyle='--', linewidth=1.5, label='High Risk Threshold (>20%)')
    ax2.set_title("Clinical Risk Score (Charlson Index) vs Predicted Readmission %", fontsize=12, weight='bold', color='#0F172A', pad=12)
    ax2.set_xlabel("Charlson Comorbidity Index (CCI)", fontsize=10, weight='bold')
    ax2.set_ylabel("Predicted 30-Day Readmission Probability (%)", fontsize=10, weight='bold')
    ax2.grid(True, linestyle='--', alpha=0.5, color='#E2E8F0')
    ax2.legend(loc='upper left', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=9)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "03_readmission_risk_cohorts.png"), dpi=160, facecolor='#FAFAFA')
    plt.close()
    print("Generated 03_readmission_risk_cohorts.png")

# -------------------------------------------------------------
# Figure 4: Surgical Theater & Operating Room (OR) Utilization (Light Theme)
# -------------------------------------------------------------
def generate_fig4_surgical_utilization():
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 9.5), facecolor='#FAFAFA')
    
    # 1. OR Suite Block Utilization Rate (%)
    or_suites = [f"OR Suite {i:02d}" for i in range(1, 9)]
    utilization = [86.4, 84.2, 88.9, 81.5, 79.2, 85.1, 76.8, 83.0]
    bar_colors = ['#2563EB' if u >= 80 else '#F59E0B' for u in utilization]
    
    bars = ax1.bar(or_suites, utilization, color=bar_colors, width=0.58, edgecolor='#CBD5E1')
    ax1.set_title("Operating Room Prime Time Block Utilization (Target: 80-85%)", fontsize=11.5, weight='bold', color='#0F172A', pad=12)
    ax1.set_ylabel("Utilization (%)", fontsize=10, weight='bold')
    ax1.axhline(80.0, color='#059669', linestyle='--', linewidth=1.8, label='Optimal Efficiency Lower Bound (80%)')
    ax1.set_ylim(60, 100)
    ax1.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    ax1.legend(loc='lower right', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=8.5)
    for b in bars:
        ax1.text(b.get_x() + b.get_width()/2, b.get_height() + 0.8, f"{b.get_height():.1f}%", ha='center', fontsize=9, weight='bold', color='#0F172A')

    # 2. Case Turnover Time Distribution
    specialties = ['Orthopedic', 'Cardiothoracic', 'Neurosurgery', 'General Surg', 'Urology', 'ENT']
    turnover_mins = [26.4, 42.1, 38.5, 24.8, 21.2, 19.6]
    ax2.barh(specialties[::-1], turnover_mins[::-1], color='#0D9488', height=0.55, edgecolor='#CBD5E1')
    ax2.set_title("Average Room Turnover Duration by Surgical Specialty", fontsize=11.5, weight='bold', color='#0F172A', pad=12)
    ax2.set_xlabel("Mean Turnover (Minutes)", fontsize=10, weight='bold')
    ax2.axvline(30.0, color='#F59E0B', linestyle=':', linewidth=1.8, label='Target Benchmark (30m)')
    ax2.grid(axis='x', linestyle='--', alpha=0.5, color='#E2E8F0')
    ax2.legend(loc='lower right', frameon=True, facecolor='#FFFFFF', edgecolor='#CBD5E1', fontsize=8.5)

    # 3. Delayed First-Case Start Root Cause Pareto Chart
    delays = ['Surgeon Late Arrival', 'Pre-Op Consent/Workup', 'Patient Transport', 'Sterile Supply/Tray', 'Anesthesia Delay', 'Other']
    counts = [142, 98, 64, 42, 28, 16]
    cum_pct = np.cumsum(counts) / sum(counts) * 100
    
    ax3.bar(delays, counts, color='#3B82F6', width=0.55, edgecolor='#CBD5E1')
    ax3.set_xticks(range(len(delays)))
    ax3.set_xticklabels(delays, rotation=22, ha='right', fontsize=8.5)
    ax3.set_title("First-Case Start Delay Root Causes (Pareto Analysis)", fontsize=11.5, weight='bold', color='#0F172A', pad=12)
    ax3.set_ylabel("Incident Count", fontsize=10, weight='bold')
    ax3.grid(axis='y', linestyle='--', alpha=0.5, color='#E2E8F0')
    
    ax3_twin = ax3.twinx()
    ax3_twin.plot(delays, cum_pct, color='#DC2626', marker='o', linewidth=2)
    ax3_twin.set_ylabel("Cumulative Percentage (%)", fontsize=10, weight='bold', color='#DC2626')
    ax3_twin.set_ylim(0, 110)

    # 4. Procedure Volume vs Revenue Margin Matrix
    proc_types = ['Spinal Fusion', 'Joint Replace', 'CABG Bypass', 'Appendectomy', 'Cholecystectomy', 'Hernia Repair']
    volumes = [340, 580, 210, 480, 520, 390]
    margins = [14200, 9800, 18400, 4200, 5100, 3600]
    
    scatter2 = ax4.scatter(volumes, margins, s=180, color='#7C3AED', alpha=0.8, edgecolors='#4C1D95', linewidth=1.5)
    for i, name in enumerate(proc_types):
        ax4.annotate(name, (volumes[i] + 8, margins[i] + 250), fontsize=9, weight='bold', color='#1E293B')
    ax4.set_title("Surgical Case Volume vs Net Contribution Margin ($)", fontsize=11.5, weight='bold', color='#0F172A', pad=12)
    ax4.set_xlabel("Annual Case Volume", fontsize=10, weight='bold')
    ax4.set_ylabel("Contribution Margin / Case ($)", fontsize=10, weight='bold')
    ax4.grid(True, linestyle='--', alpha=0.5, color='#E2E8F0')

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "04_surgical_theater_utilization.png"), dpi=160, facecolor='#FAFAFA')
    plt.close()
    print("Generated 04_surgical_theater_utilization.png")

if __name__ == "__main__":
    generate_fig1_executive_kpis()
    generate_fig2_ed_throughput()
    generate_fig3_readmission_cohorts()
    generate_fig4_surgical_utilization()
    print("All 4 CarePulse light-themed figures created successfully.")
