<div align="center">

# 🏥 CarePulse: Clinical Intelligence & Hospital Operations Analytics

**Enterprise Hospital Throughput, Inpatient Bed Census & Value-Based Care Quality Data Warehouse**

[![CI Analytics Pipeline](https://github.com/abdussatarkhan/CarePulse-Hospital-Operations-Analytics/actions/workflows/ci.yml/badge.svg)](https://github.com/abdussatarkhan/CarePulse-Hospital-Operations-Analytics/actions)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16.0-4169E1?style=flat-square&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Power BI](https://img.shields.io/badge/Power_BI-Semantic_Model-F2C811?style=flat-square&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=flat-square)](LICENSE)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-brightgreen.svg?style=flat-square)](https://github.com/abdussatarkhan/CarePulse-Hospital-Operations-Analytics)

[Executive Summary](#-executive-summary) • [Architecture & Warehouse](#-star-schema-data-warehouse) • [Visual Analytics Suite](#-visual-analytics-suite-light-edition) • [Advanced SQL Queries](#-advanced-sql-analytics-suite) • [Quickstart & Tests](#-quickstart--reproduction)

</div>

<div align="center">

[![Daily Streak](https://img.shields.io/badge/Daily%20Streak-Active%20%F0%9F%94%A5-brightgreen?style=flat-square&logo=github)](https://github.com/abdussatarkhan)
[![Master Portfolio](https://img.shields.io/badge/Portfolio-50%2B%20Enterprise%20Projects-0e75b6?style=flat-square&logo=github)](https://github.com/abdussatarkhan/abdussatarkhan)
[![Author: Abdussatar](https://img.shields.io/badge/Author-Abdussatar-24292e?style=flat-square&logo=github)](https://github.com/abdussatarkhan)

</div>


---

## 📋 Executive Summary

Modern hospital systems operate under dual pressures: maximizing clinical throughput while strictly adhering to Centers for Medicare & Medicaid Services (CMS) Value-Based Purchasing (VBP) quality standards and Hospital Readmissions Reduction Program (HRRP) penalties.

**CarePulse** is an enterprise-grade clinical operations data warehouse and business intelligence suite designed to monitor:
1. **Inpatient Bed Capacity & Census Surges**: Real-time tracking of staffed vs. licensed bed occupancy rates (BOR) across Med/Surg and Critical Care (ICU) units.
2. **Emergency Department (ED) Throughput**: Door-to-Doctor wait times, triage acuity compliance (ESI Levels 1–5), and Left Without Being Seen (LWBS) rate mitigation.
3. **CMS 30-Day All-Cause Readmission Risk**: Risk stratification across major diagnostic cohorts (Heart Failure, AMI, COPD, Pneumonia, Sepsis, Joint Replacement).
4. **Surgical Theater & OR Suite Efficiency**: Prime-time block utilization (80–85% target), room turnover latency, and first-case delay root-cause analysis.

---

## 📊 Visual Analytics Suite (Light Edition)

### 1️⃣ Executive Clinical Operations Command Center
Comprehensive executive scorecard displaying active inpatient census (642 beds / 86.8% occupancy), 12-month bed occupancy trajectories against surge thresholds, annual inpatient volumes by service line, ED journey latency breakdown, and HCAHPS patient satisfaction trends.

<p align="center">
  <img src="screenshots/01_executive_operations_kpi.png" alt="Executive Hospital Operations KPI Dashboard" width="95%" />
</p>

---

### 2️⃣ Emergency Department (ED) Throughput & Patient Flow Triage
Door-to-doctor wait times analyzed by Emergency Severity Index (ESI 1–5), 24-hour diurnal arrival surges mapped against physician triage capacity, Left Without Being Seen (LWBS %) risk vs. boarding wait times, and emergency disposition pathways.

<p align="center">
  <img src="screenshots/02_ed_throughput_and_flow.png" alt="ED Throughput & Patient Flow Triage" width="95%" />
</p>

---

### 3️⃣ 30-Day All-Cause Readmission Risk & Clinical Quality Cohorts
Benchmarking hospital 30-day readmission rates against CMS national averages across target diagnostic categories (HF, AMI, COPD, PNA, Sepsis, TKA/THA) alongside Charlson Comorbidity Index (CCI) risk stratification modeling.

<p align="center">
  <img src="screenshots/03_readmission_risk_cohorts.png" alt="30-Day Readmission Risk & Clinical Quality Cohorts" width="95%" />
</p>

---

### 4️⃣ Operating Room (OR) Suite Block Utilization & Turnover Efficiency
Prime-time OR block utilization across 8 surgical suites, room turnover durations by surgical specialty (Orthopedic, Cardiothoracic, Neurosurgery), Pareto analysis of first-case delay root causes, and case volume vs. contribution margin matrix.

<p align="center">
  <img src="screenshots/04_surgical_theater_utilization.png" alt="Surgical Theater & OR Block Utilization" width="95%" />
</p>

---

## 🗄️ Star Schema Data Warehouse

The CarePulse dimensional model is architected in PostgreSQL 16 to support high-throughput analytical querying across clinical encounters, daily bed census snapshots, and surgical procedures.

```
                    ┌─────────────────────────┐
                    │       dim_date          │
                    └────────────┬────────────┘
                                 │
                                 ▼
┌──────────────────────┐   ┌─────────────────────────┐   ┌─────────────────────────┐
│     dim_patients     ├──►│     fact_encounters     │◄──┤     dim_physicians      │
└──────────────────────┘   └─────────────┬───────────┘   └─────────────────────────┘
                                         │
       ┌─────────────────────────────────┼─────────────────────────────────┐
       ▼                                 ▼                                 ▼
┌──────────────────────┐   ┌─────────────────────────┐   ┌─────────────────────────┐
│   dim_departments    │   │   dim_diagnosis_icd10   │   │   dim_admission_types   │
└──────────────────────┘   └─────────────────────────┘   └─────────────────────────┘
       ▲                                 ▲                                 ▲
       │                                 │                                 │
┌──────┴──────────────────────┐   ┌──────┴──────────────────────┐   ┌──────┴──────────────────────┐
│  fact_bed_occupancy_daily   │   │  fact_surgical_procedures   │   │      fact_readmissions      │
└─────────────────────────────┘   └─────────────────────────────┘   └─────────────────────────────┘
```

### Table Dictionary

| Table Name | Type | Granularity | Key Metrics / Attributes |
|---|---|---|---|
| `dim_patients` | Dimension (SCD2) | 1 row per patient version | Age, gender, payer type, Charlson Comorbidity Index, chronic flags |
| `dim_physicians` | Dimension | 1 row per clinical provider | NPI, specialty, department, credential level, employment model |
| `dim_departments` | Dimension | 1 row per hospital ward | Department code, service line, floor level, licensed bed capacity |
| `dim_diagnosis_icd10` | Dimension | 1 row per ICD-10 clinical code | ICD-10 code, diagnostic category, CMS readmission group |
| `dim_admission_types` | Dimension | 1 row per admission category | Source code, ESI acuity level (1–5), target door-to-doc SLA mins |
| `dim_date` | Dimension | 1 row per calendar day | Date key, day of week, month, quarter, fiscal quarter, holiday flag |
| `fact_encounters` | Fact | 1 row per inpatient encounter | LOS (days), billed amount, reimbursement, direct cost, net margin |
| `fact_bed_occupancy_daily` | Periodic Snapshot | 1 row per dept per day | Staffed beds, midnight census, occupancy rate %, ED boarders |
| `fact_surgical_procedures` | Fact | 1 row per surgical case | Wheel-in/out times, incision/closure, turnover mins, delay cause |
| `fact_readmissions` | Accumulating Fact | 1 row per index discharge | Days to readmit, readmit diagnosis, CMS penalty eligibility |

---

## 💻 Advanced SQL Analytics Suite

### 1. 30-Day Readmission Rates by CMS Diagnostic Category
```sql
WITH index_admissions AS (
    SELECT 
        e.encounter_id,
        d.cms_readmission_category,
        e.is_30day_readmitted,
        e.net_operating_margin
    FROM carepulse_dw.fact_encounters e
    JOIN carepulse_dw.dim_diagnosis_icd10 d ON e.primary_diagnosis_key = d.diagnosis_key
    WHERE d.cms_readmission_category IS NOT NULL
)
SELECT 
    cms_readmission_category,
    COUNT(encounter_id) AS total_index_discharges,
    SUM(CASE WHEN is_30day_readmitted THEN 1 ELSE 0 END) AS readmitted_count,
    ROUND((SUM(CASE WHEN is_30day_readmitted THEN 1 ELSE 0 END)::NUMERIC / COUNT(encounter_id)) * 100.0, 2) AS readmission_rate_pct,
    ROUND(AVG(net_operating_margin), 2) AS avg_case_margin
FROM index_admissions
GROUP BY cms_readmission_category
ORDER BY readmission_rate_pct DESC;
```

### 2. Daily Bed Census Rolling 7-Day Average & Surge Alert
```sql
SELECT 
    dt.full_date,
    dp.department_name,
    f.bed_occupancy_rate,
    ROUND(AVG(f.bed_occupancy_rate) OVER (
        PARTITION BY f.department_key 
        ORDER BY dt.full_date 
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ), 2) AS rolling_7day_avg_occupancy_pct,
    CASE 
        WHEN f.bed_occupancy_rate >= 90.0 THEN 'CRITICAL_SURGE_CODE_RED'
        WHEN f.bed_occupancy_rate >= 85.0 THEN 'ELEVATED_SURGE_YELLOW'
        ELSE 'NORMAL_CAPACITY_GREEN'
    END AS capacity_status
FROM carepulse_dw.fact_bed_occupancy_daily f
JOIN carepulse_dw.dim_date dt ON f.date_key = dt.date_key
JOIN carepulse_dw.dim_departments dp ON f.department_key = dp.department_key;
```

---

## 🚀 Quickstart & Reproduction

### 1. Environment Setup
```bash
git clone https://github.com/abdussatarkhan/CarePulse-Hospital-Operations-Analytics.git
cd CarePulse-Hospital-Operations-Analytics
pip install -r requirements.txt
```

### 2. Generate Synthetic Clinical Operations Data
```bash
python scripts/01_generate_synthetic_data.py --patients 5000 --encounters 12000 --out data
```

### 3. Generate Visual Analytics Screenshots
```bash
python scripts/02_generate_light_figures.py
```

### 4. Run Automated Test Suite
```bash
pytest tests/ -v
```

---

## 👨‍💻 Author & Connect

**Abdussatar** — AI Engineer & Data Analytics Specialist  
- GitHub: [@abdussatarkhan](https://github.com/abdussatarkhan)  
- LinkedIn: [linkedin.com/in/abdus-satar-5150813b5](https://www.linkedin.com/in/abdus-satar-5150813b5/)  
- Email: [satarabdus692@gmail.com](mailto:satarabdus692@gmail.com)


---

<div align="center">

### 👨‍💻 Maintained by [Abdussatar (@abdussatarkhan)](https://github.com/abdussatarkhan)
Part of the **[Master Enterprise Data Analytics & AI Portfolio](https://github.com/abdussatarkhan/abdussatarkhan)**.

⭐ If you find this repository valuable, consider dropping a star! ⭐

</div>
