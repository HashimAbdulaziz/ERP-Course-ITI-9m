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
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/views.xml",
        "views/templates.xml",
    ],
    "demo": [
        "demo/demo.xml",
    ],
}
