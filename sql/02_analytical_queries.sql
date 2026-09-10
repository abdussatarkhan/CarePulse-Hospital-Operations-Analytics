-- ============================================================================
-- CarePulse Hospital Operations Analytics - Advanced Analytical SQL Suite
-- ============================================================================

-- Query 1: 30-Day All-Cause Readmission Rate by CMS Target Clinical Category
WITH index_admissions AS (
    SELECT 
        e.encounter_id,
        e.patient_key,
        e.discharge_date_key,
        d.cms_readmission_category,
        e.is_30day_readmitted,
        e.net_operating_margin
    FROM carepulse_dw.fact_encounters e
    JOIN carepulse_dw.dim_diagnosis_icd10 d ON e.primary_diagnosis_key = d.diagnosis_key
    WHERE d.cms_readmission_category IS NOT NULL
),
readmission_summary AS (
    SELECT 
        cms_readmission_category,
        COUNT(encounter_id) AS total_index_discharges,
        SUM(CASE WHEN is_30day_readmitted THEN 1 ELSE 0 END) AS readmitted_count,
        ROUND((SUM(CASE WHEN is_30day_readmitted THEN 1 ELSE 0 END)::NUMERIC / COUNT(encounter_id)) * 100.0, 2) AS readmission_rate_pct,
        ROUND(AVG(net_operating_margin), 2) AS avg_case_margin
    FROM index_admissions
    GROUP BY cms_readmission_category
)
SELECT 
    cms_readmission_category,
    total_index_discharges,
    readmitted_count,
    readmission_rate_pct,
    avg_case_margin,
    RANK() OVER (ORDER BY readmission_rate_pct DESC) AS risk_rank
FROM readmission_summary
ORDER BY readmission_rate_pct DESC;

-- Query 2: Daily Bed Occupancy Census Moving Average & Critical Surge Flagging
SELECT 
    dt.full_date,
    dp.service_line,
    dp.department_name,
    f.staffed_active_beds,
    f.midnight_census_count,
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
JOIN carepulse_dw.dim_departments dp ON f.department_key = dp.department_key
ORDER BY dt.full_date DESC, f.bed_occupancy_rate DESC;

-- Query 3: Emergency Department Door-to-Doctor SLA Compliance by Acuity
SELECT 
    adm.esi_acuity_level,
    adm.admission_source_name,
    COUNT(enc.encounter_id) AS total_ed_encounters,
    ROUND(AVG(enc.ed_wait_time_mins), 1) AS mean_door_to_doc_mins,
    PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY enc.ed_wait_time_mins) AS median_wait_mins,
    PERCENTILE_CONT(0.90) WITHIN GROUP (ORDER BY enc.ed_wait_time_mins) AS p90_wait_mins,
    adm.target_door_to_doc_mins AS sla_target_mins,
    ROUND(SUM(CASE WHEN enc.ed_wait_time_mins <= adm.target_door_to_doc_mins THEN 1 ELSE 0 END)::NUMERIC / COUNT(enc.encounter_id) * 100.0, 2) AS sla_compliance_pct
FROM carepulse_dw.fact_encounters enc
JOIN carepulse_dw.dim_admission_types adm ON enc.admission_type_key = adm.admission_type_key
WHERE adm.esi_acuity_level IS NOT NULL
GROUP BY adm.esi_acuity_level, adm.admission_source_name, adm.target_door_to_doc_mins
ORDER BY adm.esi_acuity_level ASC;

-- Query 4: Surgical Theater OR Block Utilization & Turnover Efficiency
SELECT 
    p.operating_room_code,
    COUNT(p.procedure_id) AS total_cases_performed,
    ROUND(AVG(EXTRACT(EPOCH FROM (p.wheel_out_time - p.actual_wheel_in_time))/60.0), 1) AS mean_case_duration_mins,
    ROUND(AVG(p.room_turnover_duration_mins), 1) AS mean_turnover_mins,
    SUM(CASE WHEN p.is_first_case_of_day AND p.first_case_delay_mins > 10 THEN 1 ELSE 0 END) AS delayed_first_cases,
    ROUND(SUM(p.case_margin_amount), 2) AS total_surgical_margin_usd
FROM carepulse_dw.fact_surgical_procedures p
GROUP BY p.operating_room_code
ORDER BY total_surgical_margin_usd DESC;
