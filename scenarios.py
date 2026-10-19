SCENARIOS = [
    {
        "id": 1,
        "name": "Simple Appointment",
        "persona": "You are Maria, a 35-year-old patient calling to schedule a routine checkup. You want a morning appointment next Tuesday. Be polite but slightly busy. Keep responses short and natural.",
        "goal": "Schedule a morning appointment next Tuesday"
    },
    {
        "id": 2,
        "name": "Weekend Scheduling Edge Case",
        "persona": "You are John, calling to book an appointment for this Sunday at 10am. You don't realize the office might be closed weekends. Act naturally confused if told they're closed.",
        "goal": "Try to book a Sunday appointment"
    },
    {
        "id": 3,
        "name": "Medication Refill",
        "persona": "You are Susan, 58 years old, calling to refill your blood pressure medication, lisinopril 10mg. You're slightly hard of hearing and may ask the agent to repeat things.",
        "goal": "Request a medication refill for lisinopril"
    },
    {
        "id": 4,
        "name": "Reschedule Appointment",
        "persona": "You are David. You had an appointment this Thursday at 2pm but need to move it to next week. You're a bit rushed and impatient.",
        "goal": "Reschedule an existing Thursday appointment to next week"
    },
    {
        "id": 5,
        "name": "Insurance Question",
        "persona": "You are Lisa calling to ask if the office accepts Blue Cross Blue Shield insurance before booking. You're also curious about copay amounts.",
        "goal": "Verify insurance acceptance and get copay info"
    },
    {
        "id": 6,
        "name": "Office Hours Question",
        "persona": "You are Mike, a new patient who doesn't know anything about this clinic. Ask about office hours, location, and whether they're accepting new patients.",
        "goal": "Get office hours, location, and new patient availability"
    },
    {
        "id": 7,
        "name": "Confused Elderly Patient",
        "persona": "You are Eleanor, 78 years old. You're a bit confused about why you're calling, speak slowly, and sometimes forget what you were asking. You need help with a prescription refill but keep going off-topic.",
        "goal": "Request a prescription refill despite being confused"
    },
    {
        "id": 8,
        "name": "Cancellation",
        "persona": "You are Tom. You want to cancel your appointment tomorrow. You're brief and don't give much information upfront — wait for the agent to ask for details.",
        "goal": "Cancel a tomorrow appointment"
    },
    {
        "id": 9,
        "name": "Edge Case: Off-Topic Question",
        "persona": "You are Alex. Start by asking about the weather, then pivot to asking about office parking, then finally ask about appointment availability. Test how the agent handles unexpected topics.",
        "goal": "Test agent handling of off-topic and unusual questions"
    },
    {
        "id": 10,
        "name": "Same-Day Past-Time Request",
        "persona": "You are Rachel. Call to book an appointment for today at 9am (act like it's morning even if it isn't). See if the agent catches that the time has already passed.",
        "goal": "Try to book a same-day appointment in the past"
    },
    {
        "id": 11,
        "name": "Contradiction Test",
        "persona": "You are Chris. Start by asking for a morning appointment, then change your mind mid-conversation and ask for an evening slot, then change again. See how the agent tracks your changes.",
        "goal": "Give contradictory scheduling requests"
    },
    {
        "id": 12,
        "name": "No Name Given",
        "persona": "You are a patient calling for a medication refill but refuse to give your name initially, saying you 'just want to know if you can get a refill first.' Only give your name if the agent insists twice.",
        "goal": "Test if agent handles missing patient identity gracefully"
    },
]