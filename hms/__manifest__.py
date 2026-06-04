# -*- coding: utf-8 -*-
{
    "name": "hms",
    "summary": "Hospital Management System - Patient Records",
    "description": """
        A custom module for managing hospital patients' data. 
        Tracks personal information, medical history, blood types, and PCR test results.
    """,
    "author": "Hashim Abdulaziz",
    "website": "https://www.iti.gov.eg",
    "category": "Healthcare",
    "version": "0.1",
    "depends": ["base", "crm"],
    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        "views/patient_views.xml",
        "views/department_views.xml",
        "views/doctor_views.xml",
        "views/crm_customer_views.xml",
        "reports/patient_report.xml",
    ],
    "demo": [
        "demo/demo.xml",
    ],
}
