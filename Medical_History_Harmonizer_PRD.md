# Product Requirements Document (PRD): Medical History Harmonizer

## 1. Context & Problem Statement

**The Medical History Harmonizer** is a Gemini-powered "Universal Bridge" designed to parse, standardize, and verify life-saving medical data.

**Problem:** Patients in crisis, experiencing cognitive overload, or navigating physical disabilities often cannot effectively use complex digital health portals or convey their medical history accurately.
**Solution:** A multimodal application that acts as an intercept layer. It ingests messy human inputs—visual, auditory, and digital—and converts them into clinical-grade structured insights for emergency responders and physicians.

### Inputs to Solve For
- **Visual:** Blurry photos of pill bottles, handwritten doctor's scribbles, poorly formatted paper lab results.
- **Auditory:** Fragmented voice memos, high-stress verbal reports, slur-affected speech (e.g., resulting from Dysarthria).
- **Digital:** Unstructured PDFs and fragmented, disparate health portal exports.

---

## 2. Technical Requirements (The "Bridge")

### A. Multimodal Processing (Gemini 3 Flash)
The application leverages **Gemini 3 Flash** for low-latency reasoning across multimodal inputs, optimized for rapid inference during emergencies.

* **Audio & Visual Parsing:** Gemini 3 Flash instantly transcribes garbled/dysarthric speech via its native audio-understanding capabilities and extracts entities from poorly lit photos of medications or documents without requiring intermediate OCR steps.
* **The Verification Layer:** Extracted data does not go straight to the physician. A deterministic pipeline cross-references all AI-identified entities against gold-standard terminology sets:
  * **RxNorm:** To verify drug names, dosages, and formulations.
  * **SNOMED-CT:** To verify conditions, diagnoses, and allergies.
  * *Logic:* If Gemini infers "Amlodipine 5mg", the system queried RxNorm. Only exact/high-confidence matches are structurally tagged as "Verified". Ambiguous matches are flagged for Human-in-the-loop review.

### B. Data Standardization (HL7 FHIR)
All validated records are mapped to **HL7 FHIR (Fast Healthcare Interoperability Resources)**, guaranteeing seamless ingestion into existing Electronic Health Record (EHR) systems (like Epic or Cerner).

* **Task Example:** Translating unstructured text to FHIR.
  * *Input Phase:* "I take that red heart pill every morning" (Contextually resolved by Gemini to 'Metoprolol Tartrate 50 MG Oral Tablet' based on previous input).
  * *Structured Output (JSON):*

```json
{
  "resourceType": "MedicationStatement",
  "status": "active",
  "medicationCodeableConcept": {
    "coding": [
      {
        "system": "http://www.nlm.nih.gov/research/umls/rxnorm",
        "code": "866814",
        "display": "Metoprolol Tartrate 50 MG Oral Tablet"
      }
    ],
    "text": "red heart pill"
  },
  "subject": {
    "reference": "Patient/example-patient-id"
  },
  "dosage": [
    {
      "text": "every morning",
      "timing": {
        "repeat": {
          "frequency": 1,
          "period": 1,
          "periodUnit": "d",
          "when": ["MORN"]
        }
      }
    }
  ]
}
```

---

## 3. Accessibility & Usability (The "Human" Layer)

### A. Inclusive Design (WCAG 2.2 Level AAA)
A critical requirement is that the frontend removes barriers for users under duress or with disabilities.

* **Visual Requirements:** High-contrast minimums (7:1 ratio for text). Typography set to a base minimum of **18pt**. Interactive elements use **"Jumbo" touch targets** (min 48x48dp) to accommodate users with essential tremors.
* **Cognitive Requirements:** **"One Task per Screen"** philosophy. Workflows are aggressively broken down to minimize cognitive load, preventing executive function burnout. Forms are conversational and guided.
* **Physical Requirements:** Implement a **"Voice-First" navigation mode**. Every UI interaction is fully mapped to verbal commands, allowing a user with limited dexterity to complete full workflows (e.g., "Add my new pill bottle photo") entirely hands-free.

### B. The "Emergency Snapshot"
A dedicated "Critical Care" dashboard (built using Ant Design) allowing instant, zero-click access for paramedics and ER personnel.
**Contents:**
1. **Active Allergies:** Pinned to the top in high-contrast threat colors.
2. **Current Medications:** A clean list mapped by active components and FHIR verification status.
3. **Emergency Contact "One-Tap" Dialing:** Oversized action buttons to immediately dial proxies.
4. **Blood Type & Major Diagnoses:** Readily readable vital stats for triage.

---

## 4. Privacy & Ethical Guardrails

### A. HIPAA/GDPR Compliance
* **Data Retention & Inference:** Calls to the Gemini API are executed under a strict enterprise BAA (Business Associate Agreement) with zero data retention policies—inputs are exclusively used for inference, not model training.
* **Storage & Transit:** Data is encrypted at rest (AES-256) inside PostgreSQL and in-transit (TLS 1.3). No multimodal file inputs (images/audio) are persistently stored once their structured entities are safely extracted.

### B. The "Human-in-the-Loop" (HITL) Mechanism
AI outputs are legally and medically treated as "Drafts" until confirmed.
A human—either the patient, a designated caregiver proxy, or a triage nurse—must explicitly hit "Approve" to commit the harmonized data to the permanent health record, preventing automated hallucinations from altering medical history.

---

## 5. Technical Architecture (Mermaid.js)

```mermaid
graph TD
    %% Frontend / Client Layer (React + Ant Design)
    subgraph Frontend ["Frontend UI (React + Ant Design)"]
        CLIENT[User / Caregiver App]
        VOICE[Voice-First Nav Layer]
        EMERGENCY[Emergency Snapshot Dashboard]
        CLIENT --> VOICE
        CLIENT --> EMERGENCY
    end

    %% Backend API (FastAPI - Clean Architecture)
    subgraph Backend ["Backend (FastAPI - Clean Architecture)"]
        API[app/api: API Routers]
        SERVICE[app/service: Business Logic]
        CORE[app/core: Interfaces & DTOs]
        INFRA[app/infra: Concrete Impl]
        
        API --> SERVICE
        SERVICE --> CORE
        INFRA -. Implements .-> CORE
        SERVICE --> INFRA
    end

    %% External Resources & Verification
    subgraph ExternalServices ["External Providers & Verification Layer"]
        GEMINI[Gemini 3 Flash API]
        RXNORM[RxNorm / SNOMED-CT API]
        DB[(PostgreSQL + pgvector)]
    end

    %% Workflow Connections
    Frontend -- "REST / JSON" --> API
    INFRA -- "Multimodal Prompts" --> GEMINI
    GEMINI -. "Raw Unstructured Entities" .-> INFRA
    SERVICE -- "Verify Extracted Data" --> RXNORM
    RXNORM -. "Verified Clinical Standards" .-> SERVICE
    SERVICE -- "HL7 FHIR Write" --> DB
```
