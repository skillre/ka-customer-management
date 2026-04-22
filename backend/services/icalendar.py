"""iCalendar generation service for schedule sync."""

from datetime import datetime
from typing import List, Dict, Any
from icalendar import Calendar, Event, vText
import uuid


def generate_icalendar(schedules: List[Dict[str, Any]], calendar_name: str = "KA Project Schedule") -> str:
    """Generate iCalendar content from schedule data."""
    cal = Calendar()
    cal.add("prodid", "-//KA Multi-Agent System//EN")
    cal.add("version", "2.0")
    cal.add("calscale", "GREGORIAN")
    cal.add("method", "PUBLISH")
    cal.add("x-wr-calname", calendar_name)
    cal.add("x-wr-timezone", "Asia/Shanghai")

    for schedule in schedules:
        event = Event()
        event.add("uid", schedule.get("ics_uid") or f"ka-{schedule['id']}")
        event.add("summary", schedule["title"])
        event.add("description", schedule.get("description") or "")
        event.add("dtstart", datetime.fromisoformat(schedule["start_time"].replace("Z", "+00:00")))
        event.add("dtend", datetime.fromisoformat(schedule["end_time"].replace("Z", "+00:00")))
        event.add("dtstamp", datetime.utcnow())
        event.add("status", _map_status_to_ical(schedule["status"]))
        event.add("organizer", vText(f"mailto:{schedule['assignee']}"))
        cal.add_component(event)

    return cal.to_ical().decode("utf-8")


def generate_ics_for_assignee(assignee: str, schedules: List[Dict[str, Any]]) -> str:
    """Generate iCalendar feed for a specific assignee."""
    return generate_icalendar(
        schedules,
        calendar_name=f"KA Schedule - {assignee}"
    )


def _map_status_to_ical(status: str) -> str:
    """Map internal status to iCal event status."""
    mapping = {
        "pending": "TENTATIVE",
        "in_progress": "CONFIRMED",
        "completed": "CONFIRMED",
        "cancelled": "CANCELLED",
    }
    return mapping.get(status, "TENTATIVE")