"""
Rule-based HSE control and PPE recommendations.

These recommendations are transparent and based on hazard categories,
not generated as fake incident outcomes.
"""

from __future__ import annotations


RECOMMENDATION_LIBRARY = {
    "Machinery / caught-in / crushing": {
        "preventive_controls": [
            "Install and verify machine guarding at all nip, pinch, and rotating points.",
            "Apply lockout/tagout before maintenance, clearing jams, cleaning, or adjustment.",
            "Use fixed tools or push sticks instead of hands near moving parts.",
            "Add pre-start inspection checklist and supervisor verification for high-energy equipment."
        ],
        "ppe": [
            "Cut-resistant gloves where appropriate and safe for the task",
            "Safety glasses or face shield",
            "Safety shoes",
            "Close-fitting clothing; avoid loose gloves near rotating machinery"
        ],
        "training": [
            "Machine guarding awareness",
            "Lockout/tagout",
            "Job Safety Analysis for maintenance and cleaning tasks"
        ],
        "emergency_response": [
            "Stop equipment immediately using emergency stop.",
            "Call emergency medical services for amputation/crush injury.",
            "Preserve amputated part correctly and control bleeding."
        ],
        "management_action": [
            "Review guarding compliance.",
            "Conduct root-cause analysis.",
            "Update SOP and verify corrective action closure."
        ],
    },
    "Falls / slips / trips": {
        "preventive_controls": [
            "Maintain housekeeping and clear walking surfaces.",
            "Use fall protection for work at height.",
            "Inspect ladders, scaffolds, stairs, and platforms before use.",
            "Apply anti-slip flooring or mats in wet/high-traffic areas."
        ],
        "ppe": [
            "Slip-resistant safety footwear",
            "Fall arrest harness and lanyard where required",
            "Hard hat for elevated work areas"
        ],
        "training": [
            "Working at heights",
            "Ladder safety",
            "Slip, trip, and fall prevention"
        ],
        "emergency_response": [
            "Do not move the injured worker if spinal/head injury is suspected.",
            "Call emergency services.",
            "Barricade the fall area."
        ],
        "management_action": [
            "Review fall protection plan.",
            "Inspect walking-working surfaces.",
            "Trend fall locations and schedule corrective maintenance."
        ],
    },
    "Thermal / chemical / electrical": {
        "preventive_controls": [
            "Use chemical risk assessment and Safety Data Sheets.",
            "Apply hot-work permit and gas testing where needed.",
            "Verify electrical isolation before work.",
            "Install ventilation and emergency eyewash/shower where required."
        ],
        "ppe": [
            "Chemical-resistant gloves",
            "Goggles or face shield",
            "Flame-resistant clothing for hot work",
            "Electrical-rated PPE for energized tasks"
        ],
        "training": [
            "HazCom/SDS awareness",
            "Hot work safety",
            "Electrical safety and isolation"
        ],
        "emergency_response": [
            "Use eyewash/shower for chemical exposure.",
            "Cool burns with clean water.",
            "Call emergency services for serious burns, shock, or inhalation exposure."
        ],
        "management_action": [
            "Audit permit-to-work system.",
            "Review chemical storage and labeling.",
            "Verify emergency response equipment readiness."
        ],
    },
    "Vehicle / struck-by": {
        "preventive_controls": [
            "Separate pedestrians and mobile equipment with physical barriers.",
            "Use spotters, speed limits, and traffic management plans.",
            "Maintain forklift and vehicle inspection logs.",
            "Improve lighting, reversing alarms, and blind-spot controls."
        ],
        "ppe": [
            "High-visibility vest",
            "Safety shoes",
            "Hard hat in material handling zones"
        ],
        "training": [
            "Forklift/powered industrial truck safety",
            "Pedestrian safety",
            "Loading dock and traffic management"
        ],
        "emergency_response": [
            "Stop traffic and secure the area.",
            "Call emergency services for crush/impact injuries.",
            "Preserve scene for investigation."
        ],
        "management_action": [
            "Review traffic routes and near-miss reports.",
            "Verify operator certification.",
            "Install engineering controls in high-risk zones."
        ],
    },
    "Ergonomic / overexertion": {
        "preventive_controls": [
            "Use mechanical aids for lifting and material handling.",
            "Redesign tasks to reduce force, repetition, and awkward posture.",
            "Set team-lift rules for heavy or bulky loads."
        ],
        "ppe": [
            "Task-appropriate gloves",
            "Safety footwear"
        ],
        "training": [
            "Manual handling",
            "Ergonomic risk awareness"
        ],
        "emergency_response": [
            "Stop the task.",
            "Report pain/injury early.",
            "Refer for medical evaluation when needed."
        ],
        "management_action": [
            "Conduct ergonomic assessment.",
            "Track injury trends by task and department.",
            "Prioritize engineering controls over behavior-only controls."
        ],
    },
    "People / animal / violence": {
        "preventive_controls": [
            "Apply de-escalation procedures and staffing controls.",
            "Use barriers or safe rooms where needed.",
            "Implement animal handling or patient/inmate handling procedures."
        ],
        "ppe": [
            "Task-specific protective gloves",
            "Eye/face protection where bodily fluids or bites are possible"
        ],
        "training": [
            "Workplace violence prevention",
            "De-escalation",
            "Incident reporting"
        ],
        "emergency_response": [
            "Move to a safe location.",
            "Call security/emergency services.",
            "Provide first aid and document the incident."
        ],
        "management_action": [
            "Review staffing and security controls.",
            "Investigate triggers and update site-specific risk assessment."
        ],
    },
    "Other / uncategorized": {
        "preventive_controls": [
            "Complete a Job Safety Analysis before work.",
            "Identify energy sources, exposure, and task-specific hazards.",
            "Apply hierarchy of controls before relying on PPE."
        ],
        "ppe": [
            "Safety glasses",
            "Safety shoes",
            "Task-specific gloves"
        ],
        "training": [
            "Hazard identification",
            "Incident reporting",
            "Toolbox talk based on task hazards"
        ],
        "emergency_response": [
            "Stop work and secure the area.",
            "Provide first aid and escalate based on severity."
        ],
        "management_action": [
            "Review incident narrative manually.",
            "Assign corrective actions and verify closure."
        ],
    },
}


def recommend_controls(hazard_category: str, risk_level: str = "Medium Risk") -> dict:
    """Return controls and management actions for a hazard category."""
    rec = RECOMMENDATION_LIBRARY.get(hazard_category, RECOMMENDATION_LIBRARY["Other / uncategorized"]).copy()

    # Escalate management action for high/critical risk.
    if risk_level in ["High Risk", "Critical Risk"]:
        rec["management_action"] = rec["management_action"] + [
            "Escalate to HSE manager and line management.",
            "Set corrective action due date and verify effectiveness."
        ]

    return rec
