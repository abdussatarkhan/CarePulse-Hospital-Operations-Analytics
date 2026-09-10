"""
CarePulse Synthetic Clinical Operations Data Generator
Generates realistic inpatient encounters, ED wait times, and bed census snapshots.
"""

import argparse
import datetime
import os
import random
import pandas as pd
import numpy as np

def generate_carepulse_dataset(n_patients=5000, n_encounters=12000, output_dir="data"):
    os.makedirs(output_dir, exist_ok=True)
    random.seed(42)
    np.random.seed(42)
    
    print(f"Generating CarePulse clinical data: {n_patients} patients, {n_encounters} encounters...")
    
    # 1. Patients
    payers = ['Medicare', 'Medicaid', 'Commercial', 'Self-Pay']
    patients = []
    for i in range(1, n_patients + 1):
        age = int(np.clip(np.random.normal(62, 18), 18, 98))
        cci = int(np.random.exponential(1.8))
        patients.append({
            "patient_key": i,
            "patient_id": f"PAT-{i:06d}",
            "age": age,
            "gender": random.choice(["Male", "Female"]),
            "insurance_payer_type": random.choices(payers, weights=[0.45, 0.15, 0.35, 0.05])[0],
            "charlson_comorbidity_index": cci,
            "has_chronic_chf": bool(cci >= 3 and random.random() < 0.4),
            "has_chronic_copd": bool(cci >= 2 and random.random() < 0.3),
            "has_diabetes": bool(random.random() < 0.28)
        })
    df_patients = pd.DataFrame(patients)
    df_patients.to_csv(os.path.join(output_dir, "dim_patients.csv"), index=False)
    
    # 2. Encounters
    diagnoses = [
        ("I50.9", "Heart Failure Unspecified", "HF", 4.2),
        ("I21.9", "Acute Myocardial Infarction", "AMI", 3.8),
        ("J44.1", "COPD with Acute Exacerbation", "COPD", 4.5),
        ("J18.9", "Pneumonia Organism Unspecified", "PNA", 5.1),
        ("Z96.651", "Elective Total Knee Arthroplasty", "TKA", 2.1),
        ("A41.9", "Sepsis Unspecified Organism", "SEPSIS", 6.8),
        ("I63.9", "Cerebral Infarction Stroke", "STROKE", 5.4),
        ("K35.80", "Unspecified Acute Appendicitis", "GENSURG", 2.2)
    ]
    
    encounters = []
    base_date = datetime.date(2024, 1, 1)
    
    for i in range(1, n_encounters + 1):
        pat = random.choice(patients)
        diag = random.choice(diagnoses)
        admit_date = base_date + datetime.timedelta(days=random.randint(0, 364))
        
        # Calculate LOS
        actual_los = max(0.8, np.random.lognormal(mean=np.log(diag[3]), sigma=0.4))
        discharge_date = admit_date + datetime.timedelta(days=int(np.ceil(actual_los)))
        
        # 30-day readmission risk based on CCI and diagnosis
        base_readmit_risk = 0.05 + (0.025 * pat["charlson_comorbidity_index"])
        if diag[2] in ["HF", "AMI", "COPD", "SEPSIS"]:
            base_readmit_risk += 0.08
        is_readmitted = bool(random.random() < min(base_readmit_risk, 0.45))
        
        billed = round(actual_los * np.random.uniform(4500, 8500), 2)
        allowable = round(billed * np.random.uniform(0.35, 0.55), 2)
        direct_cost = round(allowable * np.random.uniform(0.65, 0.88), 2)
        
        encounters.append({
            "encounter_id": i,
            "patient_key": pat["patient_key"],
            "admit_date": admit_date.strftime("%Y-%m-%d"),
            "discharge_date": discharge_date.strftime("%Y-%m-%d"),
            "icd10_code": diag[0],
            "cms_readmission_category": diag[2],
            "length_of_stay_days": round(actual_los, 2),
            "geometric_mean_target_los": diag[3],
            "ed_wait_time_mins": int(np.clip(np.random.exponential(25), 5, 180)),
            "billed_amount": billed,
            "allowable_reimbursement": allowable,
            "direct_cost_amount": direct_cost,
            "net_margin": round(allowable - direct_cost, 2),
            "is_30day_readmitted": is_readmitted
        })
        
    df_encounters = pd.DataFrame(encounters)
    df_encounters.to_csv(os.path.join(output_dir, "fact_encounters.csv"), index=False)
    
    print(f"Dataset generated successfully in {output_dir}/")
    print(f"  • Patients: {len(df_patients):,}")
    print(f"  • Encounters: {len(df_encounters):,}")
    print(f"  • Readmission Rate: {df_encounters['is_30day_readmitted'].mean()*100:.2f}%")
    print(f"  • Total Net Margin: ${df_encounters['net_margin'].sum():,.2f}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CarePulse Clinical Operations Data Generator")
    parser.add_argument("--patients", type=int, default=5000)
    parser.add_argument("--encounters", type=int, default=12000)
    parser.add_argument("--out", type=str, default="data")
    args = parser.parse_args()
    
    generate_carepulse_dataset(args.patients, args.encounters, args.out)
