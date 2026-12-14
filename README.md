# NIS2 Readiness Checker

A small Python tool that scores how ready an organisation is for the EU **NIS2 Directive**, using the six functions of the **NIST Cybersecurity Framework (CSF) 2.0**. It reads a list of security controls, scores each one, and produces a prioritised gap report, the same first step a GRC analyst takes in a readiness assessment.

![Script output](images/output.png)

## How it works

1. `controls.csv` lists 18 controls for a sample company. Each control has:
   - a **NIST CSF 2.0 function**: Govern (GV), Identify (ID), Protect (PR), Detect (DE), Respond (RS) or Recover (RC)
   - the **NIS2 Article 21 area** it supports (e.g. supply chain security, MFA, business continuity)
   - a **status**: Yes, Partial or No
2. `readiness.py` scores each control (Yes = 2, Partial = 1, No = 0) and works out a percentage for each CSF function and overall.
3. Each score gets a rating: **Good** (80%+), **Needs work** (50 to 79%) or **High risk** (under 50%).
4. Every control that isn't fully in place goes into `gap_report.csv`, with "No" items marked **High** priority and "Partial" items **Medium**.

## Results for the sample company

| Function | Score | Rating |
|---|---|---|
| Govern | 50% | Needs work |
| Identify | 75% | Needs work |
| Protect | 58% | Needs work |
| Detect | 100% | Good |
| Respond | 17% | High risk |
| Recover | 25% | High risk |
| **Overall** | **53%** | **Needs work** |

**12 gaps, 5 high priority.** Detection is strong (SIEM logging and brute-force alerting), but the company would struggle once an incident happens. It has no process to send the NIS2 **24-hour early warning** to the CSIRT, no post-incident reviews and no business continuity plan. In a real assessment, Respond and Recover would be fixed first.

## NIS2 incident reporting (Article 23)

For a significant incident, an in-scope organisation must send:
- an **early warning within 24 hours** of becoming aware of it
- an **incident notification within 72 hours**
- a **final report within one month** of the notification

Control C14 checks for this process.

## Run it

```
python readiness.py
```

Python 3 only, no extra libraries. Edit the `status` column in `controls.csv` to assess a different organisation.

## Files

| File | Purpose |
|---|---|
| `controls.csv` | Controls with CSF function, NIS2 area and status |
| `readiness.py` | Scores controls and writes the gap report |
| `gap_report.csv` | Output: gaps sorted by priority |
