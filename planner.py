"""
MomFlow AI - Core Context-Aware Planning & Rescue Mode Engine
Provides Pot-in-Pot (Work, Baby/Care, Home, Self) task container management,
wake window tracking, energy scoring, and Rescue Mode day recalculation.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional
from enum import Enum
import datetime

class PotCategory(Enum):
    WORK = "Work 💼"
    BABY_CARE = "Baby/Care 👶"
    HOME = "Home 🏠"
    SELF = "Self 🧘"

class PriorityLevel(Enum):
    CRITICAL = 1  # Cannot be deferred (e.g. client deadline, baby feeding, diaper, core medicine)
    IMPORTANT = 2 # High value but flexible (e.g. team sync, meal prep)
    OPTIONAL = 3  # Nice to have (e.g. deep clean, extra admin)

@dataclass
class Task:
    id: str
    title: str
    category: PotCategory
    duration_mins: int
    priority: PriorityLevel
    is_completed: bool = False
    is_deferred: bool = False
    time_slot: Optional[str] = None
    notes: Optional[str] = None

@dataclass
class RescueSummary:
    timestamp: str
    trigger_reason: str
    kept_tasks: List[Task]
    deferred_tasks: List[Task]
    explanation: str
    saved_time_mins: int

class MomFlowPlanner:
    def __init__(self, baby_age_months: float = 6.0):
        self.baby_age_months = baby_age_months
        self.tasks: List[Task] = []
        self.energy_level: int = 3  # 1 (Exhausted) to 5 (High Energy)
        self.rescue_history: List[RescueSummary] = []
        self._init_sample_tasks()

    def _init_sample_tasks(self):
        """Initializes realistic baseline tasks for a working mom with a 6-month-old baby."""
        self.tasks = [
            # Baby Care Pot
            Task("b1", "Morning Milk Feed & 6M Carrot Purée", PotCategory.BABY_CARE, 30, PriorityLevel.CRITICAL, time_slot="07:30 AM"),
            Task("b2", "Morning Sleep Window (Nap 1)", PotCategory.BABY_CARE, 75, PriorityLevel.CRITICAL, time_slot="09:30 AM"),
            Task("b3", "Afternoon Milk Feed & Avocado Mash", PotCategory.BABY_CARE, 30, PriorityLevel.CRITICAL, time_slot="12:30 PM"),
            Task("b4", "Afternoon Sleep Window (Nap 2)", PotCategory.BABY_CARE, 75, PriorityLevel.CRITICAL, time_slot="02:30 PM"),
            
            # Work Pot
            Task("w1", "Review Q3 Client Executive Summary", PotCategory.WORK, 30, PriorityLevel.CRITICAL, time_slot="10:00 AM"),
            Task("w2", "Team Sync Meeting", PotCategory.WORK, 30, PriorityLevel.IMPORTANT, time_slot="11:30 AM"),
            Task("w3", "Clear Inbox & Send 3 Client Updates", PotCategory.WORK, 20, PriorityLevel.OPTIONAL, time_slot="01:30 PM"),
            Task("w4", "Draft Project Roadmap", PotCategory.WORK, 45, PriorityLevel.IMPORTANT, time_slot="03:30 PM"),

            # Home Pot
            Task("h1", "Dual 1-Pot Rice Cooker Dinner Prep", PotCategory.HOME, 20, PriorityLevel.IMPORTANT, time_slot="05:00 PM"),
            Task("h2", "Fold Laundry & Sterilize Bottles", PotCategory.HOME, 30, PriorityLevel.OPTIONAL, time_slot="06:00 PM"),

            # Self Care Pot
            Task("s1", "Morning Hydration Target (2 Glasses)", PotCategory.SELF, 5, PriorityLevel.CRITICAL, time_slot="08:15 AM"),
            Task("s2", "10-Min Postpartum Micro-Rest Window", PotCategory.SELF, 10, PriorityLevel.CRITICAL, time_slot="03:45 PM")
        ]

    def add_task(self, title: str, category: PotCategory, duration_mins: int, priority: PriorityLevel, time_slot: str = None) -> Task:
        task_id = f"t_{len(self.tasks) + 1}_{int(datetime.datetime.now().timestamp())}"
        task = Task(id=task_id, title=title, category=category, duration_mins=duration_mins, priority=priority, time_slot=time_slot)
        self.tasks.append(task)
        return task

    def get_tasks_by_pot(self, category: PotCategory) -> List[Task]:
        return [t for t in self.tasks if t.category == category]

    def set_energy_level(self, level: int):
        """Sets mom's current energy level (1-5) and adjusts plan accordingly."""
        self.energy_level = max(1, min(5, level))

    def trigger_rescue_mode(self, reason: str) -> RescueSummary:
        """
        🚨 THE WOW FEATURE: RESCUE MODE
        Recalculates the day when an interruption occurs (baby wakes, daycare call, meeting late).
        Protects critical tasks (Work deadlines & Baby Care), defers non-essentials, and provides empathetic explanation.
        """
        kept = []
        deferred = []
        saved_mins = 0

        for task in self.tasks:
            if task.is_completed:
                kept.append(task)
                continue

            # Critical tasks are ALWAYS kept (Baby Care, Critical Work, Self Micro-rest)
            if task.priority == PriorityLevel.CRITICAL:
                task.is_deferred = False
                kept.append(task)
            # If low energy or rescue triggered, defer OPTIONAL and flex IMPORTANT tasks
            elif task.priority == PriorityLevel.OPTIONAL:
                task.is_deferred = True
                deferred.append(task)
                saved_mins += task.duration_mins
            elif task.priority == PriorityLevel.IMPORTANT:
                # If reason is severe (e.g. baby sick or exhausted), defer IMPORTANT home/work admin
                if "sick" in reason.lower() or "fever" in reason.lower() or self.energy_level <= 2:
                    if task.category in [PotCategory.HOME, PotCategory.WORK]:
                        task.is_deferred = True
                        deferred.append(task)
                        saved_mins += task.duration_mins
                    else:
                        task.is_deferred = False
                        kept.append(task)
                else:
                    task.is_deferred = False
                    kept.append(task)

        now_str = datetime.datetime.now().strftime("%I:%M %p")
        explanation = (
            f"The day changed at {now_str} ({reason}). We are not trying to catch up or rush. "
            f"We have deferred {len(deferred)} non-essential task(s) to free up {saved_mins} minutes. "
            f"We are protecting the smallest, most useful version of today so you can focus on what matters most."
        )

        summary = RescueSummary(
            timestamp=now_str,
            trigger_reason=reason,
            kept_tasks=kept,
            deferred_tasks=deferred,
            explanation=explanation,
            saved_time_mins=saved_mins
        )
        self.rescue_history.append(summary)
        return summary

    def get_summary_stats(self) -> Dict:
        active_tasks = [t for t in self.tasks if not t.is_deferred]
        completed = [t for t in self.tasks if t.is_completed]
        deferred = [t for t in self.tasks if t.is_deferred]
        
        return {
            "total_tasks": len(self.tasks),
            "active_tasks": len(active_tasks),
            "completed_tasks": len(completed),
            "deferred_tasks": len(deferred),
            "energy_level": self.energy_level,
            "baby_wake_window": "2.25 Hours",
            "weaning_stage": "Stage 1 Single-Ingredient Purées"
        }

if __name__ == "__main__":
    p = MomFlowPlanner()
    print("\n--- MomFlow Planner Engine Demo ---")
    clean_stats = str(p.get_summary_stats()).encode('ascii', 'ignore').decode()
    print("Initial Stats:", clean_stats)
    res = p.trigger_rescue_mode("Baby woke up early from nap crying")
    print("\nRescue Triggered!")
    print("Saved Minutes:", res.saved_time_mins)
    clean_exp = str(res.explanation).encode('ascii', 'ignore').decode()
    print("Explanation:", clean_exp)


