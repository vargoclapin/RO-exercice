from collections import defaultdict
from .models import Assignment, Caregiver, Visit
from .parser import load_visits, load_caregivers
from .tri import group_visits_customer

def match(customer : list[Visit], caregiver : Caregiver):
    score = 0
    list_visit= []
    for visit in customer:
        c_skill = False
        if visit.required_skill in caregiver.skills:
            c_skill = True
        c_hour = False
        if caregiver.hours + (visit.end - visit.start).total_seconds() / 3600.0 <= caregiver.max_hours:
            c_hour = True
        c_overlap = True
        for task in caregiver.tasks:
            if visit.overlaps(task):
                c_overlap = False
                break
        c_availability = False
        for avail in caregiver.availability:
            if avail.check_availability(visit):
                c_availability = True
                break
        if c_skill and c_hour and c_overlap and c_availability:
            score += 1
            list_visit.append(visit)
    return score, list_visit

custom = group_visits_customer(visits = load_visits(), listed = True)
caregivers = load_caregivers()
print(match(custom[0], caregivers[0]))