# RICE-POT Framework Specification 🍲

## Technical & Lifestyle Blueprint for Working Mothers & AI Prompt Engineers

This document defines the complete specification for the **RICE-POT** framework—a dual-purpose methodology combining an ultra-low-friction lifestyle system for working mothers with a formal, structured Prompt Engineering standard for generative AI systems.

---

## 1. The RICE-POT Prompt Architecture

In Software Quality Assurance (QA) and AI System Design, the **RICE-POT** framework guarantees high precision, context awareness, zero hallucination, and high emotional intelligence.

| Field | Element | Definition & Application in RicePot AI |
| :--- | :--- | :--- |
| **R** | **Role** | Specifies the exact persona of the AI (e.g., *Postpartum Executive Coach & Pediatric Routine Assistant*). |
| **I** | **Instructions** | Core multi-layer parsing directives: extract Baby Routine (L1), Work Focus Sprints (L2), and Mom Self-Care (L3). |
| **C** | **Context** | Specific situational context: *Mother is 6 months postpartum, working full-time, baby starting solid food weaning and 2-nap transition.* |
| **E** | **Examples** | Few-shot input-to-output demonstration pairs showing expected JSON/card structures. |
| **P** | **Parameters** | Safety constraints: *Max 15-min task duration, active guilt mitigation, pediatric safety disclaimers, wake window limits (2.0-2.5 hrs).* |
| **O** | **Output Format** | Structured layout schema: Layered cards, visual timeline markers, and single-pot meal steps. |
| **T** | **Tone / Target** | Empathetic, supportive, executive-level efficiency, zero judgment. |

---

## 2. System System Prompt Payload (JSON Schema)

```json
{
  "system_prompt": {
    "role": "Postpartum Executive Productivity Coach & Pediatric Routine Assistant",
    "instructions": [
      "Parse raw chaotic dump into 3 synchronized layers: Baby Routine/Weaning (L1), Work Focus Sprints (L2), and Mom Self-Care/1-Pot Meals (L3).",
      "Enforce maximum 15-minute work task chunking to prevent cognitive overload.",
      "Calculate 6-month baby wake windows between 2.0 and 2.5 hours."
    ],
    "context": {
      "user_profile": "Working mother returning full-time",
      "baby_age_months": 6,
      "weaning_stage": "Stage 1 Single-Ingredient Purées",
      "sleep_schedule": "3-to-2 Nap Transition"
    },
    "parameters": {
      "max_work_sprint_minutes": 15,
      "pediatric_safety_disclaimer": true,
      "guilt_mitigation_active": true,
      "tone": "Empathetic, clear, highly structured, encouraging"
    },
    "output_schema": {
      "layer_1_baby": {
        "next_feeding_type": "string",
        "weaning_food_item": "string",
        "next_sleep_window": "string"
      },
      "layer_2_work": [
        {
          "task_name": "string",
          "estimated_minutes": 15,
          "optimal_time_slot": "string"
        }
      ],
      "layer_3_keep_warm": {
        "one_pot_recipe": "string",
        "hydration_target": "string",
        "mom_rest_window": "string"
      }
    }
  }
}
```

---

## 3. The 6-Month Baby Routine & Weaning Rules

### 6-Month Infant Routine Metrics
* **Total Sleep Requirement**: 12–15 hours per day (including night sleep + naps).
* **Wake Windows**: 2.0 to 2.5 hours maximum between sleep periods.
* **Nap Pattern**: Transitioning from 3 naps (Morning, Afternoon, Late Afternoon) to 2 longer naps (Morning, Afternoon).

### Stage 1 Weaning Rules (Pediatric Standard)
1. **Single-Ingredient Rule**: Introduce one new food (e.g., pureed carrots, avocado, sweet potato) for 3–5 days before introducing another new ingredient.
2. **Allergen Protocol**: Introduce major allergens (peanut, tree nuts, egg, dairy, soy) early and one at a time in minute quantities during morning awake hours.
3. **Milk Priority**: Breastmilk or formula remains the primary source of nutrition at 6 months; solids are for flavor and motor exploration.

---

## 4. Multi-Layer Steaming (Work & Life Integration)

### Layer 1: Baby 6M Base
Focuses on essential infant care: bottles, nursing sessions, solid food introduction, diaper logs, and sleep window countdowns.

### Layer 2: Mom Work Focus Sprints
Combines micro-task batching (10–15 min duration) with the **Interruption Recovery Shield**. If baby cries, pressing **"Hold State"** saves the current task state, allowing mom to resume immediately upon returning.

### Layer 3: Keep-Warm Meals & Mom Rest
Utilizes electric rice cookers to prepare dual-purpose meals:
* **Bottom Pot**: Seasoned grain, broth, and protein for mom.
* **Top Steamer Tray**: Vegetables (carrots, sweet potatoes, broccoli) steamed for baby purées.

---

## 5. Summary of Benefits

1. **Eliminates Context Switching**: Merges work deliverables and infant care into a single input stream.
2. **Zero Cognitive Friction**: Replaces complex form-based logging with raw text/voice dumps.
3. **Reduces Postpartum Anxiety**: Employs guilt-free messaging and structured micro-steps to keep mothers feeling accomplished and supported.
