{
    "name": "Job Manager",
    "version": "1.0",
    "summary": "Simple module for managing job applications",
    "description": """
        Job Manager
        Simple module for tracking vacancies and job applications.
    """,
    "author": "Andrii Stashenko",
    "category": "Human Resources",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/search_area_views.xml",
        "views/job_application_views.xml",
        "views/job_application_message_views.xml",
    ],
    "installable": True,
    "application": True,
    "license": "LGPL-3",
}
