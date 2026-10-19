# bot.py - PGAI Voice Bot Evaluator
# Fill in all values marked with ← YOUR VALUE HERE


import os
import time
import json
import threading
from datetime import datetime
from flask import Flask, request, Response
from twilio.rest import Client
from twilio.twiml.voice_response import VoiceResponse, Gather
from openai import OpenAI

# ─── CONFIG ──────────────────────────────────────────────────────────────────
TWILIO_ACCOUNT_SID = "1234"  # ← YOUR VALUE HERE
TWILIO_AUTH_TOKEN  = "1234"    # ← YOUR VALUE HERE
TWILIO_NUMBER      = "1234"                        # ← YOUR Twilio number (Active Numbers)
TO_NUMBER          = "1234"                        # PGAI test line - do not change

OPENAI_API_KEY     = "aaaa" # ← YOUR VALUE HERE

NGROK_URL          = "aaaa"  # ← YOUR ngrok URL (see below)

# ─── PATIENT SCENARIOS ───────────────────────────────────────────────────────
SCENARIOS = [
    "You are a patient calling to schedule a new appointment. Your name is Sarah Johnson, DOB March 15 1985. You need to see a doctor about persistent headaches for the past week.",
    "You are a patient calling to request a medication refill. Your name is John Smith, DOB July 4 1970. You need a refill for lisinopril 10mg.",
    "You are a patient calling to reschedule an existing appointment. Your name is Maria Garcia, DOB November 22 1990. You have an appointment tomorrow but need to move it to next week.",
    "You are a patient asking about office hours and whether the clinic accepts Blue Cross Blue Shield insurance.",
    "You are a patient calling to cancel an appointment. Your name is David Lee, DOB January 8 1965. You want to cancel your appointment this Friday.",
    "You are a patient with an urgent question. Your name is Emily Brown. You took the wrong dosage of your medication and want advice.",
    "You are a patient who is hard of hearing and keeps asking the agent to repeat themselves. Frequently say 'Sorry, can you repeat that?' and 'I didn't catch that.'",
    "You are a patient who is confused and gives inconsistent information - first says one date of birth then corrects yourself. Test how the agent handles corrections.",
    "You are a patient who interrupts frequently mid-sentence and changes topics abruptly.",
    "You are a patient calling after hours, expecting a voicemail or on-call nurse. Be surprised if a live agent answers.",
]

# ─── GLOBALS ─────────────────────────────────────────────────────────────────
app = Flask(__name__)
openai_client = OpenAI(api_key=OPENAI_API_KEY)
twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

call_logs = {}   # call_sid -> {scenario, transcript, recording_url}
current_scenario_index = 0

# ─── FLASK ROUTES ─────────────────────────────────────────────────────────────

@app.route("/voice", methods=["POST"])
def voice():
    """Called by Twilio when the call connects."""
    call_sid = request.form.get("CallSid")
    scenario = call_logs.get(call_sid, {}).get("scenario", SCENARIOS[0])

    response = VoiceResponse()
    gather = Gather(
        input="speech",
        action=f"{NGROK_URL}/gather",
        method="POST",
        speech_timeout="auto",
        language="en-US"
    )
    gather.say("Hello?", voice="Polly.Joanna")
    response.append(gather)
    return Response(str(response), mimetype="text/xml")


@app.route("/gather", methods=["POST"])
def gather():
    """Handles speech input and generates AI response."""
    call_sid = request.form.get("CallSid")
    speech_result = request.form.get("SpeechResult", "")
    
    if call_sid not in call_logs:
        call_logs[call_sid] = {"scenario": SCENARIOS[0], "transcript": [], "recording_url": None}

    log = call_logs[call_sid]
    
    # Log what the agent said
    if speech_result:
        log["transcript"].append({"role": "agent", "text": speech_result, "time": datetime.now().isoformat()})
        print(f"\n[AGENT]: {speech_result}")

    # Build conversation history for OpenAI
    messages = [
        {"role": "system", "content": f"""
{log['scenario']}

You are having a REAL phone conversation. Keep responses SHORT (1-3 sentences max).
Speak naturally as a patient would on the phone. Stay in character.
If the conversation feels complete (appointment booked, question answered), 
say a natural goodbye and end the call.
Do NOT use markdown, lists, or special characters - speak plainly.
"""}
    ]
    
    for entry in log["transcript"]:
        role = "user" if entry["role"] == "agent" else "assistant"
        messages.append({"role": role, "content": entry["text"]})

    # Get AI response
    try:
        completion = openai_client.chat.completions.create(
            model="gpt-4o",
            messages=messages,
            max_tokens=150,
            temperature=0.8
        )
        bot_reply = completion.choices[0].message.content.strip()
    except Exception as e:
        bot_reply = "Sorry, I'm having trouble hearing you. Could you repeat that?"
        print(f"OpenAI error: {e}")

    log["transcript"].append({"role": "patient", "text": bot_reply, "time": datetime.now().isoformat()})
    print(f"[PATIENT BOT]: {bot_reply}")

    # Check if we should end the call
    end_phrases = ["goodbye", "bye", "thank you, goodbye", "have a good day", "take care"]
    should_end = any(phrase in bot_reply.lower() for phrase in end_phrases)

    response = VoiceResponse()
    
    if should_end:
        response.say(bot_reply, voice="Polly.Joanna")
        response.hangup()
        save_transcript(call_sid)
    else:
        gather = Gather(
            input="speech",
            action=f"{NGROK_URL}/gather",
            method="POST",
            speech_timeout="auto",
            language="en-US"
        )
        gather.say(bot_reply, voice="Polly.Joanna")
        response.append(gather)
        # Fallback if no speech detected
        response.redirect(f"{NGROK_URL}/gather", method="POST")

    return Response(str(response), mimetype="text/xml")


@app.route("/recording", methods=["POST"])
def recording():
    """Called by Twilio when recording is ready."""
    call_sid = request.form.get("CallSid")
    recording_url = request.form.get("RecordingUrl")
    if call_sid in call_logs:
        call_logs[call_sid]["recording_url"] = recording_url + ".mp3"
        print(f"Recording ready for {call_sid}: {recording_url}.mp3")
    return Response("OK", status=200)


@app.route("/status", methods=["POST"])
def status():
    """Called by Twilio on call status changes."""
    call_sid = request.form.get("CallSid")
    call_status = request.form.get("CallStatus")
    print(f"Call {call_sid} status: {call_status}")
    if call_status in ["completed", "failed", "no-answer", "busy"]:
        save_transcript(call_sid)
    return Response("OK", status=200)


# ─── HELPERS ─────────────────────────────────────────────────────────────────

def save_transcript(call_sid):
    if call_sid not in call_logs:
        return
    log = call_logs[call_sid]
    filename = f"transcript_{call_sid}.json"
    with open(filename, "w") as f:
        json.dump(log, f, indent=2)
    print(f"Transcript saved: {filename}")


def make_call(scenario_index=0):
    global current_scenario_index
    current_scenario_index = scenario_index
    scenario = SCENARIOS[scenario_index]
    print(f"\n{'='*60}")
    print(f"Making call #{scenario_index + 1}")
    print(f"Scenario: {scenario[:80]}...")
    print(f"{'='*60}")

    call = twilio_client.calls.create(
        to=TO_NUMBER,
        from_=TWILIO_NUMBER,
        url=f"{NGROK_URL}/voice",
        status_callback=f"{NGROK_URL}/status",
        status_callback_event=["completed", "failed"],
        record=True,
        recording_status_callback=f"{NGROK_URL}/recording"
    )
    
    call_logs[call.sid] = {
        "scenario": scenario,
        "transcript": [],
        "recording_url": None
    }
    print(f"Call SID: {call.sid}")
    return call.sid


def run_all_calls(delay_seconds=120):
    """Run all 10 scenarios with a delay between calls."""
    for i in range(len(SCENARIOS)):
        make_call(i)
        if i < len(SCENARIOS) - 1:
            print(f"\nWaiting {delay_seconds}s before next call...")
            time.sleep(delay_seconds)
    print("\n✅ All calls completed!")


# ─── MAIN ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import sys
    
    # Start Flask in a background thread
    flask_thread = threading.Thread(
        target=lambda: app.run(host="0.0.0.0", port=5000, debug=False, use_reloader=False)
    )
    flask_thread.daemon = True
    flask_thread.start()
    print("Flask server running on port 5000")
    time.sleep(2)

    if len(sys.argv) > 1 and sys.argv[1] == "all":
        # python bot.py all  → runs all 10 calls automatically
        run_all_calls(delay_seconds=120)
    elif len(sys.argv) > 1:
        # python bot.py 3  → runs scenario #3 (0-indexed)
        make_call(int(sys.argv[1]))
    else:
        # python bot.py  → runs scenario #0 (single test call)
        make_call(0)
    
    # Keep alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down.")