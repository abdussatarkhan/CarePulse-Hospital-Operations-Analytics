-- ============================================================================
-- CarePulse Clinical Intelligence & Hospital Operations Data Warehouse
-- Star Schema DDL (PostgreSQL 16 Enterprise Spec)
-- ============================================================================

CREATE SCHEMA IF NOT EXISTS carepulse_dw;
SET search_path TO carepulse_dw, public;

-- ----------------------------------------------------------------------------
-- 1. DIMENSION TABLES
-- ----------------------------------------------------------------------------

-- 1.1 Date Dimension
CREATE TABLE IF NOT EXISTS dim_date (
    date_key INT PRIMARY KEY,
    full_date DATE NOT NULL UNIQUE,
    day_of_week VARCHAR(10) NOT NULL,
    day_name VARCHAR(12) NOT NULL,
    is_weekend BOOLEAN NOT NULL,
    is_holiday BOOLEAN NOT NULL,
    month INT NOT NULL CHECK (month BETWEEN 1 AND 12),
    month_name VARCHAR(12) NOT NULL,
    quarter INT NOT NULL CHECK (quarter BETWEEN 1 AND 4),
    year INT NOT NULL,
    fiscal_quarter VARCHAR(8) NOT NULL,
    fiscal_year INT NOT NULL
);

-- 1.2 Patient Dimension (SCD Type 2)
CREATE TABLE IF NOT EXISTS dim_patients (
    patient_key BIGSERIAL PRIMARY KEY,
    patient_id VARCHAR(32) NOT NULL,
    age INT NOT NULL CHECK (age >= 0),
    age_group VARCHAR(20) NOT NULL,
    gender VARCHAR(10) NOT NULL,
    postal_code VARCHAR(12),
    insurance_payer_type VARCHAR(30) NOT NULL, -- Medicare, Medicaid, Commercial, Self-Pay
    charlson_comorbidity_index INT DEFAULT 0,
    has_chronic_chf BOOLEAN DEFAULT FALSE,
    has_chronic_copd BOOLEAN DEFAULT FALSE,
    has_diabetes BOOLEAN DEFAULT FALSE,
    effective_from TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    effective_to TIMESTAMP DEFAULT '9999-12-31 23:59:59',
    is_current BOOLEAN NOT NULL DEFAULT TRUE
);

-- 1.3 Physician & Clinical Provider Dimension
CREATE TABLE IF NOT EXISTS dim_physicians (
    physician_key SERIAL PRIMARY KEY,
    npi_id VARCHAR(16) NOT NULL UNIQUE,
    physician_name VARCHAR(100) NOT NULL,
    primary_specialty VARCHAR(50) NOT NULL,
    clinical_department VARCHAR(50) NOT NULL,
    credential_level VARCHAR(20) NOT NULL, -- Attending, Fellow, Chief Resident
    years_experience INT NOT NULL CHECK (years_experience >= 0),
    employment_model VARCHAR(30) NOT NULL -- Hospital Employed, Faculty, Independent
);

-- 1.4 Hospital Department & Ward Dimension
CREATE TABLE IF NOT EXISTS dim_departments (
    department_key SERIAL PRIMARY KEY,
    department_code VARCHAR(16) NOT NULL UNIQUE,
    department_name VARCHAR(80) NOT NULL,
    service_line VARCHAR(50) NOT NULL, -- Cardiology, Orthopedics, Oncology, General Med, ICU
    building_wing VARCHAR(30) NOT NULL,
    floor_level INT NOT NULL,
    licensed_bed_capacity INT NOT NULL CHECK (licensed_bed_capacity > 0),
    is_critical_care BOOLEAN DEFAULT FALSE
);

-- 1.5 ICD-10 Clinical Diagnosis Dimension
CREATE TABLE IF NOT EXISTS dim_diagnosis_icd10 (
    diagnosis_key SERIAL PRIMARY KEY,
    icd10_code VARCHAR(10) NOT NULL UNIQUE,
    diagnosis_description VARCHAR(255) NOT NULL,
    major_diagnostic_category VARCHAR(100) NOT NULL,
    cms_readmission_category VARCHAR(60), -- HF, AMI, COPD, PNA, CABG, Elective Hip/Knee
    clinical_severity_tier INT CHECK (clinical_severity_tier BETWEEN 1 AND 4)
);

-- 1.6 Admission & Triage Type Dimension
CREATE TABLE IF NOT EXISTS dim_admission_types (
    admission_type_key SERIAL PRIMARY KEY,
    admission_source_code VARCHAR(20) NOT NULL UNIQUE,
    admission_source_name VARCHAR(60) NOT NULL, -- ED Trauma, Direct Transfer, Elective Scheduled
    esi_acuity_level INT CHECK (esi_acuity_level BETWEEN 1 AND 5), -- 1: Resuscitation to 5: Non-urgent
    target_door_to_doc_mins INT NOT NULL
);

-- ----------------------------------------------------------------------------
-- 2. FACT TABLES
-- ----------------------------------------------------------------------------

-- 2.1 Inpatient Encounters Fact
CREATE TABLE IF NOT EXISTS fact_encounters (
    encounter_id BIGSERIAL PRIMARY KEY,
    patient_key BIGINT NOT NULL REFERENCES dim_patients(patient_key),
    admit_date_key INT NOT NULL REFERENCES dim_date(date_key),
    discharge_date_key INT REFERENCES dim_date(date_key),
    attending_physician_key INT NOT NULL REFERENCES dim_physicians(physician_key),
    primary_diagnosis_key INT NOT NULL REFERENCES dim_diagnosis_icd10(diagnosis_key),
    department_key INT NOT NULL REFERENCES dim_departments(department_key),
    admission_type_key INT NOT NULL REFERENCES dim_admission_types(admission_type_key),
    
    length_of_stay_days NUMERIC(6, 2) NOT NULL DEFAULT 0.0,
    geometric_mean_target_los NUMERIC(6, 2) NOT NULL,
    ed_wait_time_mins INT DEFAULT 0,
    icu_hours NUMERIC(6, 2) DEFAULT 0.0,
    total_billed_amount NUMERIC(12, 2) NOT NULL,
    allowable_reimbursement NUMERIC(12, 2) NOT NULL,
    direct_cost_amount NUMERIC(12, 2) NOT NULL,
    net_operating_margin NUMERIC(12, 2) GENERATED ALWAYS AS (allowable_reimbursement - direct_cost_amount) STORED,
    discharge_disposition VARCHAR(50) NOT NULL, -- Home, Skilled Nursing Facility (SNF), Hospice, Expired
    is_30day_readmitted BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2.2 Daily Bed Occupancy Census Fact (Periodic Snapshot)
CREATE TABLE IF NOT EXISTS fact_bed_occupancy_daily (
    census_snapshot_id BIGSERIAL PRIMARY KEY,
    date_key INT NOT NULL REFERENCES dim_date(date_key),
    department_key INT NOT NULL REFERENCES dim_departments(department_key),
    total_licensed_beds INT NOT NULL,
    staffed_active_beds INT NOT NULL,
    midnight_census_count INT NOT NULL,
    bed_occupancy_rate NUMERIC(5, 2) GENERATED ALWAYS AS (
        CASE WHEN staffed_active_beds > 0 THEN (midnight_census_count::NUMERIC / staffed_active_beds) * 100.0 ELSE 0 END
    ) STORED,
    admissions_count INT NOT NULL DEFAULT 0,
    discharges_count INT NOT NULL DEFAULT 0,
    internal_transfers_in INT NOT NULL DEFAULT 0,
    internal_transfers_out INT NOT NULL DEFAULT 0,
    pending_ed_boarders INT NOT NULL DEFAULT 0
);

-- 2.3 Surgical Theater & OR Block Utilization Fact
CREATE TABLE IF NOT EXISTS fact_surgical_procedures (
    procedure_id BIGSERIAL PRIMARY KEY,
    date_key INT NOT NULL REFERENCES dim_date(date_key),
    patient_key BIGINT NOT NULL REFERENCES dim_patients(patient_key),
    lead_surgeon_key INT NOT NULL REFERENCES dim_physicians(physician_key),
    operating_room_code VARCHAR(16) NOT NULL,
    cpt_procedure_code VARCHAR(16) NOT NULL,
    procedure_name VARCHAR(150) NOT NULL,
    scheduled_start_time TIMESTAMP NOT NULL,
    actual_wheel_in_time TIMESTAMP NOT NULL,
    incision_time TIMESTAMP NOT NULL,
    closure_time TIMESTAMP NOT NULL,
    wheel_out_time TIMESTAMP NOT NULL,
    room_turnover_duration_mins INT NOT NULL,
    is_first_case_of_day BOOLEAN DEFAULT FALSE,
    first_case_delay_mins INT DEFAULT 0,
    delay_root_cause VARCHAR(60),
    is_emergency_add_on BOOLEAN DEFAULT FALSE,
    case_margin_amount NUMERIC(10, 2) NOT NULL
);

-- 2.4 30-Day Readmissions Fact (Accumulating Snapshot)
CREATE TABLE IF NOT EXISTS fact_readmissions (
    readmission_event_id BIGSERIAL PRIMARY KEY,
    index_encounter_id BIGINT NOT NULL REFERENCES fact_encounters(encounter_id),
    readmit_encounter_id BIGINT REFERENCES fact_encounters(encounter_id),
    patient_key BIGINT NOT NULL REFERENCES dim_patients(patient_key),
    index_discharge_date_key INT NOT NULL REFERENCES dim_date(date_key),
    readmit_date_key INT REFERENCES dim_date(date_key),
    days_to_readmission INT,
    readmit_diagnosis_key INT REFERENCES dim_diagnosis_icd10(diagnosis_key),
    is_planned_readmission BOOLEAN DEFAULT FALSE,
    is_cms_penalty_eligible BOOLEAN DEFAULT TRUE,
    estimated_penalty_cost NUMERIC(10, 2) DEFAULT 0.00
);

-- ----------------------------------------------------------------------------
-- 3. INDEXES FOR PERFORMANCE
-- ----------------------------------------------------------------------------
CREATE INDEX IF NOT EXISTS idx_enc_patient ON fact_encounters(patient_key);
CREATE INDEX IF NOT EXISTS idx_enc_admit_date ON fact_encounters(admit_date_key);
CREATE INDEX IF NOT EXISTS idx_enc_dept ON fact_encounters(department_key);
CREATE INDEX IF NOT EXISTS idx_census_date_dept ON fact_bed_occupancy_daily(date_key, department_key);
CREATE INDEX IF NOT EXISTS idx_surg_date_room ON fact_surgical_procedures(date_key, operating_room_code);
CREATE INDEX IF NOT EXISTS idx_readmit_index ON fact_readmissions(index_encounter_id);
