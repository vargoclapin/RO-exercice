"""Solver module for the Bloom Care scheduling problem."""

from .models import Assignment, Caregiver, Visit
from .tri import group_visits_neighborhood, group_visits_customer, group_visits_duration
from .matching import match


def solve_matching(visits: list[Visit], caregivers: list[Caregiver]) -> list[Assignment]:
    customers = group_visits_customer(visits = visits, listed = True)
    solution = []
    while sum(len(c) for c in customers) > 0:
        c = customers[0]
        final_cg = caregivers[0]
        actual_match = match(c, final_cg)
        for cg in caregivers:
            if match(c, cg)[0] > actual_match[0]:
                final_cg = cg
                actual_match = match(c, cg)
        for visit in actual_match[1]:
            final_cg.tasks.append(visit)
            final_cg.hours += (visit.end - visit.start).total_seconds() / 3600.0
            solution.append(Assignment(caregiver_id=final_cg.id, visit_id=visit.id))
        c = [visit for visit in c if visit not in actual_match[1]] # on retire les visites allouées
        customers[0] = c
        customers = sorted(customers, key=len, reverse=True)
        print(f"Remaining visits: {c}")
    return solution

            





def solve_choix_tri(visits: list[Visit], caregivers: list[Caregiver], f) -> list[Assignment]:
    """
    Solve the scheduling problem.

    Args:
        visits: List of visits to be assigned
        caregivers: List of available caregivers
        f: function to apply to the visits before solving (tri)

    Returns:
        List of Assignment objects representing which caregiver
          is assigned to which visit : lets call it solution
    """
    visits = f(visits, listed = False) 
    
    solution = []
    for visit in visits:
        potential_caregivers = []
        optimize_caregiver = []
        avail_potential = []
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
                potential_caregivers.append((caregiver,0)) # on veut compter la récurrence du client
        # if len(potential_caregivers) > 1:
        #     for c,number in potential_caregivers:
        #         for task in c.tasks:
        #             if task.customer == visit.customer  :
        #                 number += 1
        #     final_caregiver = max(potential_caregivers, key=lambda x: x[1])[0]
        # else :
            # final_caregiver = potential_caregivers[0][0]        
        final_caregiver = potential_caregivers[0][0]
        final_caregiver.tasks.append(visit)
        final_caregiver.hours += (visit.end - visit.start).total_seconds() / 3600.0
        solution.append(Assignment(caregiver_id=final_caregiver.id, visit_id=visit.id))

    return solution

def solve_first(visits: list[Visit], caregivers: list[Caregiver]) -> list[Assignment]:
    solution = []
    for visit in visits:
        potential_caregivers = []
        optimize_caregiver = []
        avail_potential = []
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
                avail_potential.append(avail.duration_minutes())
                potential_caregivers.append((caregiver, avail.duration_minutes()))
        final_t = min(avail_potential)
        for c,t in potential_caregivers:
            if t == final_t:
                final_caregiver = c
                break
        #         optimize_caregiver.append((c,0))
        # if len(optimize_caregiver) > 1:
        #     for c, number in optimize_caregiver:
        #         for task in c.tasks:
        #             if task.customer == visit.customer  :
        #                 number += 1
        #     final_caregiver = max(optimize_caregiver, key=lambda x: x[1])[0]
        # else :
        #     final_caregiver = optimize_caregiver[0][0]        
        final_caregiver.tasks.append(visit)
        final_caregiver.hours += (visit.end - visit.start).total_seconds() / 3600.0
        solution.append(Assignment(caregiver_id=final_caregiver.id, visit_id=visit.id))
    return solution
