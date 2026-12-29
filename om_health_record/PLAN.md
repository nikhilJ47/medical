# Plan of om_health_record

The clinical entries of a visit. The heart of the suite for doctors and nurses, and the base of most other apps.

| | |
|---|---|
| Issue, and who builds it | [#11](https://github.com/odoomates/medical/issues/11) |
| Depends on | `om_health`; `om_health_code` later, with the first model that needs a code |
| Stage | alpha: notes and allergies are ready, conditions and measurements are planned |

This is a starting point, not a law. Change it in the issue, with the people who
will use the app, before you write the code. Then keep this file up to date.

## Who uses it

- Practitioner: writes notes, diagnoses, signs
- Nurse: measurements, allergies

## Models and main fields

Ready:

| Model | Fields |
|---|---|
| `om.health.entry.mixin` (abstract) | patient, visit (optional), company, author, state (draft, signed, replaced), signed on, signed by, replaces, replaced by, reason of the correction |
| `om.health.entry.line.mixin` (abstract) | for the lines of an entry, as fixed as the entry |
| `om.health.note` | entry of a visit: text, started from a template |
| `om.health.note.template` | name, specialty, text, company |
| `om.health.allergy` | entry of a patient: substance, reaction, severity, status (active, resolved) |

Planned:

| Model | Fields |
|---|---|
| `om.health.condition` | code or text, status (active, resolved), since, until |
| `om.health.observation` | code, value (number, text or choice), unit, time, method. Used by vital signs and by the laboratory |

## Screens

- On the visit: the allergies at the top, *Write a Note*, *Add an Allergy*, the page Notes. Planned: Vital Signs, Diagnoses
- On the patient: the allergies at the top, the pages Allergies and Notes. Planned: Conditions
- *Health > Notes*: the notes I still have to sign

## What each role sees

- Practitioner: writes and signs notes and allergies, for the patients in their care
- Nurse: writes and signs allergies, reads the notes, for the patients in their care
- Health manager: the note templates, no clinical entry
- A patient file shared by several companies shows the allergies written in all of them. A note stays in its company
- Reception and billing: nothing

## In the first version

- A signed entry cannot be edited or deleted, also not by code that writes on it
- *Correct* makes a new version, the old one stays readable
- Vital signs in one line: temperature, pulse, blood pressure, oxygen, weight, height

## Left out

- No alerts, no scores, no interpretation of a value
- No electronic certificate on the signature in the first version
- No way yet to say that an entry was written in the file of the wrong patient: a correction stays with the same patient

## How it fits with the rest

- Other apps inherit `om.health.entry.mixin` to get the signature and the correction. `README.rst` shows how
- When two patient files are merged, the signed entries move to the file that is kept. It is the only change they allow
- Every model uses `om.health.audit.mixin` of `om_health`

## It is done when

- Tests prove that a signed entry resists write, unlink and a changed line
- Correcting twice keeps the three versions in order
- Each role has a test for what it sees and what it does not
- It installs, upgrades and uninstalls cleanly

## Questions for health professionals

- "No allergy recorded" does not tell whether somebody asked. Do you need to record "asked, none known"?
- An allergy that nobody signed yet is shown at the top, marked *not signed*. Is that right for you?
- Do nurses write notes of their own in your clinic?
- Who may sign for whom (a resident, a student)? For now, whoever may write the entry may sign it, and the author stays visible
