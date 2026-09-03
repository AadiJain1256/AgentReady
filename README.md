# AgentReady 🤖

**AgentReady** is an AI-agent readiness and merchant-data validation system designed to ensure that product data is reliable, complete, and safe for AI-powered shopping agents.

Instead of allowing an AI shopping agent to blindly use merchant data, AgentReady validates the data, identifies defects, diagnoses failures, applies recoverable fixes, and retests the result before the data is considered ready.

---

## 🚀 Problem

AI shopping agents depend heavily on merchant-provided product data.

Real-world merchant data can contain problems such as:

* Missing selling prices
* Invalid or incomplete product information
* Constraint violations
* Incorrect or inconsistent fields
* Products that do not satisfy customer requirements

If these issues reach an AI agent, the agent may return incorrect recommendations or fail to complete a customer journey.

**AgentReady acts as a validation layer between merchant data and the AI shopping agent.**

---

## 💡 Solution

AgentReady provides a merchant-readiness workflow:

```text
Merchant Data
      ↓
Product Retrieval
      ↓
Requirement Parsing
      ↓
Constraint Validation
      ↓
Failure Diagnosis
      ↓
Automatic Fix (when recoverable)
      ↓
Retest
      ↓
READY / NOT READY
```

The system can distinguish between valid journeys and recoverable data defects.

---

## 🧠 Core Capabilities

### 1. Requirement Parsing

Understands customer requirements such as:

> "I want wireless headphones under ₹3000 with rating above 4."

The requirements are converted into constraints that can be evaluated against product data.

### 2. Product Retrieval

Retrieves candidate products from the available merchant/product dataset.

### 3. Constraint Validation

Checks whether retrieved products satisfy the customer's requirements.

Examples:

* Price limits
* Product attributes
* Ratings
* Required fields
* Availability of critical information

### 4. Defect Detection

Identifies why a customer journey failed.

Example:

```text
FAILURE:
CONSTRAINT_VALIDATION_FAILURE
```

### 5. Automated Recovery

When a failure is caused by a recoverable merchant-data defect, AgentReady can apply a fix and rerun the validation.

### 6. Retesting

After a fix is applied, the same scenario is executed again to verify whether the problem has actually been resolved.

Example:

```text
FINAL: PASS
FAILURE: CONSTRAINT_VALIDATION_FAILURE
FIX: True
RETEST: PASS
```

### 7. Audit / Readiness Evaluation

The validation results provide evidence that can be used to determine whether merchant data is ready for use by an AI shopping agent.

---

## 🧪 Testing Scenarios

AgentReady includes merchant defect scenarios to simulate real-world data problems.

### Scenario 1 — Valid Journey

A valid product request is processed without defects.

```text
TEST: PASS
DIAGNOSIS: NONE
FIX APPLIED: NONE
RETEST: NOT REQUIRED
FINAL: PASS
```

### Scenario 2 — Recoverable Data Defect

A required product field is intentionally removed, causing validation to fail.

AgentReady:

1. Detects the failure
2. Diagnoses the defect
3. Applies a recovery
4. Retests the journey
5. Confirms whether the journey passes

---

## 💳 Razorpay TEST Integration

AgentReady also includes a **Razorpay TEST-mode payment flow** to demonstrate how a validated shopping journey can proceed toward checkout/payment.

The integration uses Razorpay's test environment and does not represent production payment processing.

---

## 🖥️ Streamlit Interface

AgentReady includes a Streamlit-based interface for interacting with the system.

The current Streamlit application provides the initial application shell.

The UI will be expanded to expose the AgentReady workflow, validation results, merchant defects, audit information, and payment flow.

Run the application with:

```bash
streamlit run streamlit_app.py
```

---

## 🏗️ Architecture

```text
                    ┌─────────────────────┐
                    │     Customer         │
                    │      Request         │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Requirement Parsing │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Product Retrieval   │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Constraint          │
                    │ Validation          │
                    └──────────┬──────────┘
                               │
                    ┌──────────▼──────────┐
                    │   Failure / Defect  │
                    │      Diagnosis      │
                    └──────────┬──────────┘
                               │
                       Recoverable?
                         /          \
                       Yes           No
                       │             │
                       ▼             ▼
                ┌────────────┐   ┌──────────┐
                │ Apply Fix  │   │  Report  │
                └─────┬──────┘   │ Failure  │
                      │          └──────────┘
                      ▼
                ┌────────────┐
                │   Retest   │
                └─────┬──────┘
                      │
                      ▼
                ┌────────────┐
                │ Readiness  │
                │   Result   │
                └────────────┘
```

---

## 🛠️ Technologies

* **Python**
* **Streamlit**
* **Pandas**
* **AI/LLM-based requirement processing**
* **Razorpay TEST API**
* **Git & GitHub**

---

## 📁 Project Structure

The exact structure may evolve as the Streamlit interface is expanded.

```text
AgentReady/
│
├── streamlit_app.py
│
├── backend/
│   ├── requirement parsing
│   ├── product retrieval
│   ├── constraint validation
│   ├── defect diagnosis
│   ├── recovery / fixing
│   └── audit / readiness
│
├── tests/
│   └── merchant defect scenarios
│
├── data/
│   └── merchant / product data
│
├── requirements.txt
│
└── README.md
```

---

## 🔍 Example Workflow

Customer request:

```text
I want wireless headphones under ₹3000
with rating above 4.
```

AgentReady processes the request:

```text
Requirement Parsing       → PASS
Product Retrieval        → PASS
Constraint Validation    → FAIL
Defect Diagnosis         → Missing selling price
Recovery                 → Applied
Retest                   → PASS
Final Result              → READY
```

This demonstrates the core principle of AgentReady:

> **Don't let unreliable merchant data reach the AI agent unchecked.**

---

## 🎯 Project Goal

The goal of AgentReady is to create a reliability layer for AI commerce by validating merchant data and shopping journeys before they are exposed to autonomous AI agents.

The system is designed around three principles:

**Detect → Recover → Verify**

---

## 🔮 Future Scope

* Full Streamlit merchant dashboard
* Real-time merchant readiness score
* Expanded data-quality checks
* More automated defect-recovery strategies
* Production payment integration
* Agent-to-merchant readiness APIs
* Monitoring and historical readiness reports
* Support for larger merchant datasets
* Deployment as a production service

---

## 👨‍💻 Project Status

**Current status:** Backend validation workflow implemented and tested; Streamlit interface initialized.

The project is currently being extended with the complete Streamlit customer and merchant experience.
