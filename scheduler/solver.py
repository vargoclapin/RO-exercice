"""Solver module for the Bloom Care scheduling problem."""

from .models import Assignment, Caregiver, Visit


def solve(visits: list[Visit], caregivers: list[Caregiver]) -> list[Assignment]:
    """
    Solve the scheduling problem.

    Args:
        visits: List of visits to be assigned
        caregivers: List of available caregivers

    Returns:
        List of Assignment objects representing which caregiver
          is assigned to which visit : lets call it solution
    """
    solution = []
    for visit in visits:
        potential_caregivers = []
        for caregiver in caregivers:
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
                potential_caregivers.append((caregiver, avail.duration_minutes()))
        final_caregiver, final_t = potential_caregivers[0]
        for c,t in potential_caregivers:
            if t < final_t:
                final_caregiver, final_t = c,t
        final_caregiver.tasks.append(visit)
        final_caregiver.hours += (visit.end - visit.start).total_seconds() / 3600.0
        solution.append(Assignment(caregiver_id=final_caregiver.id, visit_id=visit.id))
             
            


                


    return solution
